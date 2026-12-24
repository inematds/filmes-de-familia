#!/usr/bin/env python3
"""Clipes no Magnific pelo MCP, sem script de API: cada passo é um `claude -p` que só pode usar o MCP do Magnific.
uso: magnific.py sobe [colo | C04 ...] | gera <plano.json> [paralelo] [--so C04,C15] [--de-novo] | lote <plano.json> [...] [--uma-vez] | baixa | saldo | custo <plano.json>
plano.json = [{"id": "C04", "nome": "C04", "slug": "minimax-video-3_0", "res": "2k", "seg": 5}]; "som": true pede o som da cena
Regra: UMA geração paga por chamada, resposta crua gravada antes de ler; o que já tem id não é gerado de novo.
Cena que falhou é avisada e só volta a ser pedida com --de-novo.
No lote, pedido que volta sem resposta é repetido até 4 vezes, e um deles pode ter sido cobrado. Com --uma-vez, nunca repete."""
import fcntl, io, json, os, re, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
from comum import RAIZ, SAIDA, baixar, cenas

P = SAIDA / "magnific"; CRU = P / "cru"; IDS = P / "ids.json"
SOM = " Sound: only the natural ambience of the scene, no music, no speech."
MCP = json.dumps({"mcpServers": {"magnific": {"type": "http", "url": "https://mcp.magnific.com"}}})


def le(f): return json.loads(f.read_text()) if f.exists() else {}
def poe(f, k, v):
    with open(str(f) + ".trava", "w") as tr:                        # várias gerações em paralelo gravam no mesmo arquivo
        fcntl.flock(tr, fcntl.LOCK_EX); d = le(f); d[k] = v; f.write_text(json.dumps(d, indent=1, ensure_ascii=False))


def pede(nome, texto, modelo="haiku", teto=170):
    """Devolve os resultados das ferramentas, na ordem: [(ferramenta, entrada, texto)]."""
    CRU.mkdir(parents=True, exist_ok=True); arq = CRU / f"{nome}-{time.strftime('%H%M%S')}-{os.getpid()}.jsonl"
    amb = dict(os.environ)
    if os.environ.get("FILMES_CLAUDE_PADRAO"): amb.pop("CLAUDE_CONFIG_DIR", None); amb["LONGRUN_AVISOS"] = "0"      # quem tem o MCP em outra conta
    with open(arq, "w") as f:
        try:
            subprocess.run(["claude", "-p", texto, "--model", modelo, "--output-format", "stream-json", "--verbose", "--allowedTools",
                            "mcp__magnific,ToolSearch", "--strict-mcp-config", "--mcp-config", MCP], stdout=f, stderr=subprocess.DEVNULL, env=amb,
                           timeout=teto, cwd=RAIZ)
        except subprocess.TimeoutExpired: pass
    usos, saida = {}, []
    for l in arq.read_text().splitlines():
        try: c = (json.loads(l).get("message") or {}).get("content")
        except ValueError: continue
        for x in c if isinstance(c, list) else []:
            if x.get("type") == "tool_use": usos[x["id"]] = (x["name"], x["input"])
            elif x.get("type") == "tool_result":
                t = x.get("content"); t = t if isinstance(t, str) else "".join(y.get("text", "") for y in t if isinstance(y, dict))
                saida.append((*usos.get(x["tool_use_id"], ("?", {})), t))
    return [s for s in saida if s[0].startswith("mcp__magnific")]


def sobe(ids):
    falta = [i for i in ids if i not in le(IDS)]
    if not falta: return print("nada a subir")
    R = pede("pede-envio", f"Load and call mcp__magnific__creations_request_upload exactly once with mimeType=image/png and count={len(falta)}. Then answer only: ok")
    ups = json.loads(R[-1][2]).get("uploads", [])
    if len(ups) < len(falta): return print("ERRO envio:", R[-1][2][:700])
    def put(k):
        im = Image.open(SAIDA / "quadros" / f"{falta[k]}.png").convert("RGB").resize((1920, 1080), Image.LANCZOS); b = io.BytesIO(); im.save(b, "PNG")
        return urllib.request.urlopen(urllib.request.Request(ups[k]["proxyUploadUrl"], data=b.getvalue(), method="PUT", headers={"Content-Type": "image/png"}), timeout=120).status
    with ThreadPoolExecutor(5) as ex: print("PUT", list(ex.map(put, range(len(falta)))))
    fecha([(falta[k], ups[k]["path"]) for k in range(len(falta))])


def fecha(pares):
    arg = {"uploads": [{"path": c, "fileName": f"filmesfam-{i}.png"} for i, c in pares], "visible": False}
    R = pede("fecha-envio", "Load and call mcp__magnific__creations_finalize_upload exactly once with these exact arguments: " + json.dumps(arg) + " Then answer only: ok")
    ids = re.findall(r'"identifier":\s*"([\w-]+)"', R[-1][2])
    t = pede("ve-envio", "Load and call mcp__magnific__creations_get exactly once with " + json.dumps({"creationIdentifiers": ids}) + " Then answer only: ok")[-1][2]
    for i, nome in re.findall(r'identifier: ([\w-]+)\s+name: filmesfam-([A-Z]\d\d)', t): poe(IDS, nome, i)   # casa pelo nome, nunca pela ordem
    print("ids:", len(le(IDS)), "" if ids else R[-1][2][:900])


def gera(x, de_novo=False):
    nome = x.get("nome", x["id"]); reg = P / "geracoes.json"; antes = le(reg).get(nome)
    if (P / f"{nome}.mp4").exists(): return nome, "ja gerado"
    if antes and not antes.get("falhou"): return nome, "ja enviado: rode magnific.py baixa"
    if antes and not de_novo: return nome, "FALHOU antes e nao foi pedido de novo: " + " ".join(antes["falhou"].split())[:160] + " | para tentar outra vez, acrescente --de-novo"
    c = cenas([x["id"]])[0]
    arg = {"slug": x["slug"], "prompt": (x.get("prompt") or c["movimento"]) + (SOM if x.get("som") else ""), "duration": x["seg"], "resolution": x["res"], "aspectRatio": "16:9", **({"withSoundEffects": True} if x.get("som") else {}),
           "keyframes": {"start": {"type": "image", "url": le(IDS)[x["id"]]}}}
    R = pede(f"gera-{nome}", "Load with ToolSearch and then call mcp__magnific__video_generate EXACTLY ONCE with exactly these arguments, unchanged:\n" + json.dumps(arg)
             + "\nIt spends credits: never call it a second time, never retry, even on error. After the single call, answer only: ok")
    t = " ".join(r[2] for r in R if r[0].endswith("video_generate")); m = re.search(r'(?:creationIdentifier|identifier|creationId|"id")"?\s*[:=]\s*"?([\w-]{6,})', t)
    if not m: return nome, "SEM ID: " + t[:400]
    poe(reg, nome, {**x, "criacao": m[1], "t": time.time()})
    return nome, "enviado " + m[1]


def passada():
    """Uma consulta: baixa o que ficou pronto, anota o que falhou. Devolve o que segue em andamento."""
    reg = P / "geracoes.json"; falta = {n: g["criacao"] for n, g in le(reg).items() if not (P / f"{n}.mp4").exists() and not g.get("falhou")}
    if not falta: return {}
    t = "".join(r[2] for r in pede("estado", "Load and call mcp__magnific__creations_get exactly once with " + json.dumps({"creationIdentifiers": list(falta.values())[:50]}) + " Then answer only: ok"))
    for n, i in list(falta.items()):
        k = t.find("identifier: " + i); trecho = t[k:] if k >= 0 else ""; prox = trecho.find("identifier: ", 20); trecho = trecho[:prox if prox > 0 else None]
        u = re.search(r'https://[^\s",]+\.mp4[^\s",]*', trecho); st = re.search(r"status: (\w+)", trecho)
        if u: baixar(u[0], P / f"{n}.mp4"); print(time.strftime("%H:%M:%S"), n, "baixado", flush=True); falta.pop(n)
        elif st and re.search(r"fail|error|reject|moderat|cancel", st[1], re.I): poe(reg, n, {**le(reg)[n], "falhou": trecho[:500]}); print(n, "FALHOU:", " ".join(trecho.split())[:300], flush=True); falta.pop(n)
    return falta


def baixa(teto=2400):
    t0 = time.time()
    while (falta := passada()) and time.time() - t0 < teto: time.sleep(20)
    print("pendentes:", list(falta), "| falharam:", [n for n, g in le(P / "geracoes.json").items() if g.get("falhou") and not (P / f"{n}.mp4").exists()])


def lote(planos, juntos=14, teto=3600, vezes=4):
    """O plano inteiro: manda no máximo `juntos` por vez (o serviço recusa por volta de 17), baixa e completa a fila."""
    L = [x for f in planos for x in json.loads(Path(f).read_text())]; t0 = time.time(); reg = P / "geracoes.json"; fora = {}
    while time.time() - t0 < teto:
        anda = passada(); g = le(reg); falta = [x for x in L if x["nome"] not in g and not (P / f"{x['nome']}.mp4").exists() and fora.get(x["nome"], 0) < vezes]
        if not falta and not anda: break
        with ThreadPoolExecutor(5) as ex:
            for n, r in ex.map(gera, falta[:max(0, juntos - len(anda))]):
                if not r.startswith("enviado"): fora[n] = fora.get(n, 0) + (0 if "parallel" in r.lower() else 1)
                print(time.strftime("%H:%M:%S"), n, r[:200], flush=True)
        time.sleep(15)
    print("fim | sem clipe:", [x["nome"] for x in L if not (P / f"{x['nome']}.mp4").exists()])


def saldo():
    m = re.search(r'available"?\s*[:=]\s*([\d.,]+)', "".join(r[2] for r in pede("saldo", "Load and call mcp__magnific__account_balance once. Answer only: ok"))); return m and m[1]


def custo(plano):
    """Pergunta o preço de cada modelo e duração do plano. É leitura: não gera e não cobra. Faltou o preço de uma duração: não há total, e sai com 3."""
    soma, falta = 0, []
    for slug, res, seg, som in sorted({(x["slug"], x["res"], x["seg"], bool(x.get("som"))) for x in plano}):
        arg = {"tool": "video_generate", "arguments": {"slug": slug, "prompt": "test", "duration": seg, "resolution": res, "aspectRatio": "16:9", **({"withSoundEffects": True} if som else {})}}
        t = "".join(r[2] for r in pede("custo", "Load with ToolSearch and call mcp__magnific__simulate_cost exactly once to get the price (it is read-only and free) of this video_generate call, adapting only the wrapper to the tool schema: "
                                       + json.dumps(arg) + " Then answer only: ok") if "simulate" in r[0])
        m = re.search(r'(?:cost|credits|total)\w*"?\s*[:=]\s*"?([\d.]+)', t, re.I); n = sum(1 for x in plano if (x["slug"], x["res"], x["seg"], bool(x.get("som"))) == (slug, res, seg, som))
        v = float(m[1]) if m else 0; soma += v * n; falta += [] if v else [f"{seg}s"]; print(slug, res, f"{seg}s", "com som" if som else "sem som", "=", v or t[:300], "créditos ×", n, flush=True)
    if falta: print(f"sem total: não veio o preço de {', '.join(falta)}"); sys.exit(3)
    print("total:", soma)


if __name__ == "__main__":
    so = sys.argv[sys.argv.index("--so") + 1].split(",") if "--so" in sys.argv else None
    a = [v for v in sys.argv[1:] if v not in ("--de-novo", "--so", "--uma-vez") and v.split(",") != so]
    if not a: raise SystemExit(__doc__)
    if a[0] == "sobe": sobe([c["id"] for c in cenas(a[1:])])
    elif a[0] == "gera":
        L = [x for x in json.loads(Path(a[1]).read_text()) if not so or x["id"] in so]
        with ThreadPoolExecutor(int(a[2]) if len(a) > 2 else 4) as ex:
            for r in ex.map(lambda x: gera(x, "--de-novo" in sys.argv), L): print(*r, flush=True)
    elif a[0] == "lote": lote(a[1:], vezes=1 if "--uma-vez" in sys.argv else 4)
    elif a[0] == "baixa": baixa()
    elif a[0] == "saldo": print(saldo())
    elif a[0] == "custo": custo(json.loads(Path(a[1]).read_text()))
    else: raise SystemExit(__doc__)
