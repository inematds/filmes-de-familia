"""Pergunta à IA num processo novo, pela assinatura (Claude Code ou Codex), nunca por chave de API.
O processo nasce numa pasta vazia e sem ferramenta. No Claude Code, também sem as instruções do seu computador; no Codex, as da sua conta (AGENTS.md) continuam valendo.
FILMES_IA escolhe claude ou codex; FILMES_IA_MODELO e FILMES_IA_ESFORCO passam adiante o que você quiser. Vazio = o padrão da sua conta."""
import json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "kit"))
from comum import cota
from PIL import Image

PAPEL = "Você trabalha num estúdio de curtas de animação mudos. Siga o pedido à risca e responda só no formato pedido."


class Parou(Exception):
    """A IA não respondeu: sem cota, sem login ou sem resposta. O texto diz o que fazer."""


def ambiente():
    """O ambiente sem as chaves de API da IA de texto e de desenho: aqui só vale a assinatura. A do Agnes continua, porque é ela que faz os clipes."""
    return {k: v for k, v in os.environ.items() if k not in ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "CODEX_API_KEY")}


def qual(): return os.environ.get("FILMES_IA") or next((x for x in ("claude", "codex") if shutil.which(x)), "claude")


def pergunta(texto, pasta, nome, imagens=(), teto=1500):
    """Devolve o texto da resposta. O pedido e a resposta crua ficam em <pasta>/cru antes de qualquer leitura."""
    ia = qual(); modelo, esforco = os.environ.get("FILMES_IA_MODELO"), os.environ.get("FILMES_IA_ESFORCO")
    cru = Path(pasta) / "cru"; cru.mkdir(parents=True, exist_ok=True); base = cru / f"{nome}-{time.strftime('%m%d-%H%M%S')}-{os.getpid()}"
    amb = {**ambiente(), "CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1"}
    with tempfile.TemporaryDirectory(prefix="filme-") as vazia:
        fotos = [reduz(f, Path(vazia) / f"{n}-{Path(f).stem}.jpg") for n, f in enumerate(imagens, 1)]
        if fotos and ia == "claude": texto += "\n\nAs imagens estão nesta pasta. Abra cada uma com a ferramenta Read antes de responder:\n" + "\n".join(str(f) for f in fotos)
        base.with_suffix(".pedido.txt").write_text(texto, encoding="utf-8")
        if ia == "claude":
            cmd = ["claude", "-p", "--tools", "Read" if fotos else "", "--setting-sources", "project,local", "--strict-mcp-config", "--no-session-persistence", "--output-format", "json", "--system-prompt", PAPEL,
                   *(["--model", modelo] if modelo else []), *(["--effort", esforco] if esforco else [])]
        elif ia == "codex":
            cmd = ["codex", "exec", "--json", "-s", "read-only", "--skip-git-repo-check", "--ephemeral", *(["-m", modelo] if modelo else []), *(["-c", f"model_reasoning_effort={esforco}"] if esforco else []), *(x for f in fotos for x in ("-i", str(f))), "-"]
            texto = PAPEL + "\n\n" + texto
        else: raise SystemExit(f"FILMES_IA é claude ou codex, não {ia}")
        try: r = subprocess.run(cmd, input=texto, capture_output=True, text=True, timeout=teto, cwd=vazia, env=amb)
        except FileNotFoundError: raise Parou(f"não achei o programa {ia}. Instale e entre na sua conta, ou troque com FILMES_IA.")
        except subprocess.TimeoutExpired: raise Parou(f"a IA passou de {teto // 60} minutos sem responder. Rode de novo.")
    base.with_suffix(".resposta.txt").write_text(r.stdout + (f"\n--- erro (saída {r.returncode})\n{r.stderr[-3000:]}" if r.returncode or not r.stdout.strip() else ""), encoding="utf-8")
    s, erro = (_claude if ia == "claude" else _codex)(r.stdout)
    if r.returncode or erro or not s.strip():
        txt = erro or s or r.stderr[-400:] or r.stdout[-400:]; ate = cota(txt)
        raise Parou(f"o {ia} está sem cota até {ate}. Rode de novo depois disso." if ate else f"o {ia} não respondeu: {' '.join(txt.split())[:400]}")
    return s


def _claude(saida):
    try: j = json.loads(saida)
    except ValueError: return "", saida.strip()[-400:]
    j = j if isinstance(j, dict) else j[-1]; return (j.get("result") or "", "") if not j.get("is_error") else ("", str(j.get("result") or j.get("subtype")))


def _codex(saida):
    L = []
    for l in saida.splitlines():
        try: L.append(json.loads(l))
        except ValueError: pass
    erro = next((str(x.get("message") or x.get("error")) for x in L if x.get("type") in ("error", "turn.failed")), "")
    return next((x["item"].get("text", "") for x in reversed(L) if x.get("type") == "item.completed" and x.get("item", {}).get("type") == "agent_message"), ""), erro


def reduz(arq, destino, lado=1280):
    im = Image.open(arq).convert("RGB"); im.thumbnail((lado, lado)); im.save(destino, quality=88); return destino


def objeto(s):
    """O JSON que veio na resposta, mesmo com conversa em volta."""
    a, b = s.find("{"), s.rfind("}")
    if a < 0 or b < a: raise ValueError("não veio nenhum objeto JSON")
    return json.loads(re.sub(r"[\x00-\x09\x0b-\x1f]", " ", s[a:b + 1]))


def json_da_ia(texto, pasta, nome, confere=None, voltas=3, avisa=print, **k):
    """Pergunta e lê o JSON. Se vier quebrado, ou se `confere` achar erro, devolve o erro à IA e pede de novo. confere(obj) = lista de erros."""
    pedido = texto
    for v in range(1, voltas + 1):
        s = pergunta(pedido, pasta, nome if v == 1 else f"{nome}-conserto{v - 1}", **k)
        try: o = objeto(s); erros = confere(o) if confere else []
        except ValueError as x: o, erros = None, [f"o JSON não abre: {x}"]
        if not erros: return o
        avisa(f"  a resposta veio com {len(erros)} erro(s); a IA conserta: {erros[0][:150]}")
        pedido = f"{texto}\n\n---\nVocê já respondeu, e a resposta foi esta:\n\n{s}\n\n---\nO programa que lê a resposta achou estes erros:\n" + "\n".join(f"- {e}" for e in erros[:40]) + "\n\nConserte todos sem piorar o resto e responda de novo com o JSON COMPLETO, só ele."
    raise Parou(f"depois de {voltas} tentativas a resposta ainda veio com erro: " + "; ".join(erros[:5]) + ". A resposta crua está na pasta cru.")
