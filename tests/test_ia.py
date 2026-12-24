"""A conversa com a IA de texto: pela assinatura, sem chave de API, sem ferramenta, com resposta crua gravada. Os programas são dublês."""
import json, os, stat, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
import dubles
import ia

DUBLE = '''#!{python}
import json, os, sys
from pathlib import Path
P = Path(__file__).parent; pedido = sys.stdin.read()
(P / "visto.json").write_text(json.dumps({{"args": sys.argv[1:], "pedido": pedido, "pasta": os.getcwd(), "arquivos": sorted(os.listdir(".")), "chaves": [k for k in os.environ if k.endswith("_API_KEY")]}}))
R = json.loads((P / "respostas.json").read_text()); r = R.pop(0); (P / "respostas.json").write_text(json.dumps(R)); print(r["sai"]); sys.exit(r.get("rc", 0))
'''


class IA(unittest.TestCase):
    def setUp(s):
        t = tempfile.TemporaryDirectory(); s.addCleanup(t.cleanup); s.T = Path(t.name); s.bin = s.T / "bin"; s.bin.mkdir()
        for n in ("claude", "codex"): f = s.bin / n; f.write_text(DUBLE.format(python=sys.executable)); f.chmod(f.stat().st_mode | stat.S_IXUSR)
        p = mock.patch.dict(os.environ, {"PATH": f"{s.bin}{os.pathsep}{os.environ['PATH']}", "ANTHROPIC_API_KEY": "nunca", "OPENAI_API_KEY": "nunca", "FILMES_IA": "", "FILMES_IA_MODELO": "", "FILMES_IA_ESFORCO": ""}); p.start(); s.addCleanup(p.stop)

    def diz(s, *R): (s.bin / "respostas.json").write_text(json.dumps(R))
    def visto(s): return json.loads((s.bin / "visto.json").read_text())
    def claude(s, txt, **k): return {"sai": json.dumps({"type": "result", "is_error": False, "result": txt, **k})}
    def codex(s, txt): return {"sai": "\n".join(json.dumps(x) for x in ({"type": "thread.started"}, {"type": "item.completed", "item": {"type": "agent_message", "text": txt}}, {"type": "turn.completed"}))}

    def test_claude_limpo_e_sem_chave(s):
        s.diz(s.claude("oi")); s.assertEqual(ia.pergunta("pedido", s.T, "x"), "oi"); v = s.visto()
        s.assertEqual((v["chaves"], v["arquivos"], v["pedido"]), ([], [], "pedido")); s.assertEqual(v["args"][v["args"].index("--tools") + 1], ""); s.assertNotIn("--model", v["args"])
        s.assertEqual(sorted(p.name.split(".", 1)[1] for p in (s.T / "cru").iterdir()), ["pedido.txt", "resposta.txt"])

    def test_codex_e_modelo_escolhido(s):
        with mock.patch.dict(os.environ, {"FILMES_IA": "codex", "FILMES_IA_MODELO": "um-modelo"}): s.diz(s.codex("oi")); s.assertEqual(ia.pergunta("pedido", s.T, "x"), "oi")
        v = s.visto(); s.assertEqual(v["chaves"], []); s.assertIn("read-only", v["args"]); s.assertEqual(v["args"][v["args"].index("-m") + 1], "um-modelo")

    def test_sem_cota_diz_ate_quando(s):
        s.diz(s.claude("You've hit your 5-hour limit · resets 3am (America/Sao_Paulo)", is_error=True) | {"rc": 1})
        with s.assertRaisesRegex(ia.Parou, "sem cota até 03:00"): ia.pergunta("p", s.T, "x")
        s.diz({"sai": json.dumps({"type": "error", "message": dubles.SEM_COTA}), "rc": 1})
        with mock.patch.dict(os.environ, {"FILMES_IA": "codex"}), s.assertRaisesRegex(ia.Parou, "sem cota até 26/12 às 20:16"): ia.pergunta("p", s.T, "x")

    def test_json_com_erro_volta_para_a_ia(s):
        s.diz(s.claude("aqui está: {quebrado"), s.claude('```json\n{"a": 1}\n```'), s.claude('Pronto. {"a": 2}'))
        o = ia.json_da_ia("pedido", s.T, "x", lambda o: [] if o["a"] == 2 else ["a tem de ser 2"], avisa=lambda *_: None); s.assertEqual(o, {"a": 2}); s.assertIn("a tem de ser 2", s.visto()["pedido"])
        s.diz(*[s.claude("nada")] * 3)
        with s.assertRaisesRegex(ia.Parou, "depois de 3 tentativas"): ia.json_da_ia("pedido", s.T, "x", avisa=lambda *_: None)


if __name__ == "__main__": unittest.main()
