#!/usr/bin/env python3
"""Música própria pelo Kie (Suno), só com autorização de quem pediu o filme. 12 créditos por pedido, 2 versões.
uso: kie.py <pedido.json> <pasta>     pedido.json = {"titulo": "...", "estilo": "em inglês, sem voz", "segundos": 125}
A chave KIE_API_KEY é lida na hora de FILMES_ENV e nunca aparece. O número do pedido fica em <pasta>/pedido.txt: rodar de novo só baixa, não cobra outra vez."""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "kit"))
from comum import baixar, chave, http
API = "https://api.kie.ai/api/v1"


def links(o):
    if isinstance(o, str):
        if o.startswith(("{", "[")):
            try: return links(json.loads(o))
            except ValueError: return []
        return [o] if o.startswith("http") and o.split("?")[0].endswith((".mp3", ".wav", ".m4a")) else []
    return [u for v in (o.values() if isinstance(o, dict) else o if isinstance(o, list) else []) for u in links(v)]


def main(pedido, pasta):
    P = Path(pasta); P.mkdir(parents=True, exist_ok=True); cab = {"Authorization": "Bearer " + chave("KIE_API_KEY")}; reg = P / "pedido.txt"; q = json.loads(Path(pedido).read_text(encoding="utf-8"))
    if not reg.exists():
        print("saldo antes:", http(API + "/chat/credit", cab=cab)[1].get("data"), flush=True)
        st, r = http(API + "/jobs/createTask", {"model": "ai-music-api/generate", "input": {"custom_mode": True, "instrumental": True, "model": q.get("modelo", "V6_1"), "title": q["titulo"], "style": q["estilo"], "duration": q["segundos"], "negative_tags": "vocals, singing, lyrics, choir words, speech, rap, drum kit, edm"}}, cab)
        if st != 200 or r.get("code") != 200: raise SystemExit(f"o Kie recusou ({st}): {str(r)[:300]}")
        reg.write_text(r["data"]["taskId"]); print("pedido feito", flush=True)
    for _ in range(80):
        d = (http(API + "/jobs/recordInfo?taskId=" + reg.read_text(), cab=cab, tentativas=3)[1].get("data") or {})
        if d.get("state") in ("success", "fail"): break
        time.sleep(10)
    (P / "resposta.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    if d.get("state") != "success": raise SystemExit(f"não saiu: {d.get('state')} {d.get('failMsg')}")
    n = 0
    for u in dict.fromkeys(links(d.get("resultJson"))):
        try: print(baixar(u, P / f"v{n}.mp3"), flush=True); n += 1
        except Exception as x: print("um link não baixou:", type(x).__name__, flush=True)
    print(f"{n} versões, {d.get('creditsConsumed')} créditos")


if __name__ == "__main__":
    if len(sys.argv) != 3: raise SystemExit(__doc__)
    main(*sys.argv[1:])
