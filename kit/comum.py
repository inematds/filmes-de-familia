"""Peças comuns: pastas, chaves em runtime, HTTP com nova tentativa, resposta crua gravada antes de ler."""
import json, os, re, time, urllib.error, urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = Path(os.environ.get("FILMES_SAIDA", RAIZ / "output"))
ENVS = [Path(p).expanduser() for p in os.environ.get("FILMES_ENV", str(RAIZ / ".env")).split(":")]
UA = {"User-Agent": "Mozilla/5.0"}
FILMES = ("fio", "colo", "ligo")


def chave(nome):
    if os.environ.get(nome): return os.environ[nome]
    for arq in ENVS:
        if arq.exists():
            for l in arq.read_text(encoding="utf-8").splitlines():
                m = re.match(rf"^{nome}=(.*)$", l.strip())
                if m and m[1].strip(): return m[1].strip().strip("\"'")
    raise SystemExit(f"falta a chave {nome} (variável de ambiente ou {ENVS[0]})")


def http(url, corpo=None, cab=None, timeout=60, tentativas=1, espera=8):
    dados = json.dumps(corpo).encode() if corpo is not None else None
    for n in range(tentativas):
        try:
            req = urllib.request.Request(url, data=dados, headers={**UA, "Content-Type": "application/json", **(cab or {})})
            with urllib.request.urlopen(req, timeout=timeout) as r: return r.status, json.loads(r.read().decode() or "{}")
        except urllib.error.HTTPError as e:
            txt = e.read().decode(errors="replace")[:600]
            if e.code in (429, 500, 502, 503, 504) and n + 1 < tentativas: time.sleep(espera * (n + 1)); continue
            return e.code, {"erro": txt}
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if n + 1 < tentativas: time.sleep(espera * (n + 1)); continue
            return 0, {"erro": str(e)[:300]}


def baixar(url, destino, timeout=240):
    destino = Path(destino); destino.parent.mkdir(parents=True, exist_ok=True); tmp = destino.with_suffix(destino.suffix + ".parte")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r, open(tmp, "wb") as f:
        while b := r.read(1 << 20): f.write(b)
    tmp.rename(destino); return destino


def cru(pasta, nome, obj):
    p = Path(pasta) / "cru"; p.mkdir(parents=True, exist_ok=True); f = p / f"{nome}-{time.strftime('%m%d-%H%M%S')}-{os.getpid()}.json"
    f.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8"); return f


def cenas(pedido=()):
    """Todas as cenas, ou só as pedidas: por filme (colo) ou por cena (C04)."""
    T = json.loads((RAIZ / "roteiro/cenas.json").read_text(encoding="utf-8")); p = set(pedido)
    erro = p - {c["id"] for c in T} - set(FILMES)
    if erro: raise SystemExit(f"não conheço {sorted(erro)}: use fio, colo, ligo ou o código da cena, como C04")
    return [c for c in T if not p or c["id"] in p or c["filme"] in p]


def corte(filme, motor):
    """O corte do filme. "de@agnes" vale só para os clipes do Agnes: o mesmo gesto pode cair em outro segundo em cada gerador."""
    C = json.loads((RAIZ / "roteiro" / f"corte-{filme}.json").read_text(encoding="utf-8"))
    for i, it in enumerate(C["itens"]):
        so = {k.split("@")[0]: v for k, v in it.items() if k.endswith("@" + motor)}; C["itens"][i] = {**{k: v for k, v in it.items() if "@" not in k}, **so}
    return C
