"""Peças comuns: pastas, chaves em runtime, HTTP com nova tentativa, resposta crua gravada antes de ler."""
import hashlib, json, os, re, time, urllib.error, urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def opcoes(arq):
    """As linhas FILMES_… do .env valem como opção do kit e do motor. O que veio no comando vence."""
    for l in arq.read_text(encoding="utf-8").splitlines() if arq.exists() else []:
        if m := re.match(r"(FILMES_\w+)=(.+)$", l.strip()): os.environ.setdefault(m[1], m[2].strip().strip("\"'"))


opcoes(RAIZ / ".env")
SAIDA = Path(os.environ.get("FILMES_SAIDA", RAIZ / "output")).expanduser()
ROTEIRO = Path(os.environ.get("FILMES_ROTEIRO", RAIZ / "roteiro")).expanduser()          # o motor dá a cada filme novo a sua pasta
ENVS = [Path(p).expanduser() for p in os.environ.get("FILMES_ENV", str(RAIZ / ".env")).split(":")]
UA = {"User-Agent": "Mozilla/5.0"}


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


def marca(arq): return hashlib.sha256(Path(arq).read_bytes()).hexdigest()[:16] if Path(arq).exists() else None      # o conteúdo do arquivo, em 16 letras


def cru(pasta, nome, obj):
    p = Path(pasta) / "cru"; p.mkdir(parents=True, exist_ok=True); f = p / f"{nome}-{time.strftime('%m%d-%H%M%S')}-{os.getpid()}.json"
    f.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8"); return f


MES = {m: n for n, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
def cota(txt):
    """Até quando a assinatura (Codex ou Claude) está sem cota, em português; None se o texto não fala de cota."""
    if not re.search(r"\b(usage|session|weekly|rate|hour) limit|(hit|reached) your [\w -]{0,20}limit|limit reached|out of (credits|quota)", txt, re.I): return None
    m = re.search(r"(?:try again (?:at|in)|resets?(?: at| in)?) ([^\"\\\n]+)", txt, re.I)
    if not m: return " ".join(txt.split())[:300]                                       # sem data: mostra o texto como veio
    q = m[1].strip(" ."); d = re.match(r"(?:([a-z]{3})[a-z]* (\d+)[a-z]*,? (?:(\d{4}),? )?(?:at )?)?(\d+)(?::(\d\d))? ?([ap])m", q, re.I)
    if not d or d[1] and d[1].lower() not in MES: return q
    return (f"{int(d[2]):02d}/{MES[d[1].lower()]:02d} às " if d[1] else "") + f"{int(d[4]) % 12 + 12 * (d[6].lower() == 'p'):02d}:{d[5] or '00'}"


def cenas(pedido=()):
    """Todas as cenas, ou só as pedidas: por filme (colo) ou por cena (C04)."""
    T = json.loads((ROTEIRO / "cenas.json").read_text(encoding="utf-8")); p = set(pedido); filmes = list(dict.fromkeys(c["filme"] for c in T))
    erro = p - {c["id"] for c in T} - set(filmes)
    if erro: raise SystemExit(f"não conheço {sorted(erro)}: use {', '.join(filmes)} ou o código da cena, como C04")
    return [c for c in T if not p or c["id"] in p or c["filme"] in p]


def corte(filme, motor):
    """O corte do filme. "de@agnes" vale só para os clipes do Agnes: o mesmo gesto pode cair em outro segundo em cada gerador."""
    C = json.loads((ROTEIRO / f"corte-{filme}.json").read_text(encoding="utf-8"))
    for i, it in enumerate(C["itens"]):
        so = {k.split("@")[0]: v for k, v in it.items() if k.endswith("@" + motor)}; C["itens"][i] = {**{k: v for k, v in it.items() if "@" not in k}, **so}
    return C
