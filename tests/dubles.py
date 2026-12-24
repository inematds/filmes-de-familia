"""Dublês para os testes: um programa `codex` de mentira, numa pasta temporária, que anota o que recebeu. Sem rede, sem cota, sem custo."""
import json, os, stat, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ / "motor"), str(RAIZ / "kit")]
import comum          # lê o .env de quem roda; as opções dele não valem nos testes
for k in [k for k in os.environ if k.startswith("FILMES_")]: del os.environ[k]
SEM_COTA = ("You’ve hit your usage limit. Upgrade to Pro (https://chatgpt.com/explore/pro), visit https://chatgpt.com/settings/usage "
            "to purchase more credits or try again at Dec 26th, 2026 8:16 PM.")          # texto real do codex exec, 23/12/2026

CODEX = '''#!{python}
import json, os, sys
from pathlib import Path
P = Path(__file__).parent; reg = P / "pedidos.jsonl"; pedido = sys.stdin.read()
with open(reg, "a") as f: f.write(json.dumps({{"refs": [Path(sys.argv[i + 1]).name for i, x in enumerate(sys.argv) if x == "-i"], "pedido": pedido}}) + "\\n")
n = len(reg.read_text().splitlines()); fio = f"fio-{{os.getpid()}}"; print(json.dumps({{"type": "thread.started", "thread_id": fio}}))
if n > int((P / "limite").read_text()):
    print(json.dumps({{"type": "error", "message": {aviso!r}}})); print(json.dumps({{"type": "turn.failed", "error": {{"message": {aviso!r}}}}})); sys.exit(1)
import struct, zlib
G = Path(os.environ["CODEX_HOME"]) / "generated_images" / fio; G.mkdir(parents=True); bloco = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
linha = b"\\0" + bytes((70 + n * 37 % 150, 90 + n * 53 % 130, 110 + n * 29 % 110)) * 160          # uma cor clara para cada pedido
(G / "a.png").write_bytes(b"\\x89PNG\\r\\n\\x1a\\n" + bloco(b"IHDR", struct.pack(">IIBBBBB", 160, 90, 8, 2, 0, 0, 0)) + bloco(b"IDAT", zlib.compress(linha * 90)) + bloco(b"IEND", b"")); print(json.dumps({{"type": "turn.completed"}}))
'''


def codex(pasta, limite=10 ** 6):
    """Cria o codex de mentira. Desenha `limite` imagens e depois responde que acabou a cota. Devolve o ambiente que o usa."""
    pasta = Path(pasta); pasta.mkdir(parents=True, exist_ok=True); f = pasta / "codex"
    f.write_text(CODEX.format(python=sys.executable, aviso=SEM_COTA), encoding="utf-8"); f.chmod(f.stat().st_mode | stat.S_IXUSR); (pasta / "limite").write_text(str(limite))
    return {**os.environ, "PATH": f"{pasta}{os.pathsep}{os.environ['PATH']}", "CODEX_HOME": str(pasta / "casa")}


def pedidos(pasta):
    reg = Path(pasta) / "pedidos.jsonl"; return [json.loads(l) for l in reg.read_text().splitlines()] if reg.exists() else []
