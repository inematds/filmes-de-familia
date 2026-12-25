"""O motor 100% Claude, sem chamar IA nem Blender."""
import json, sys, unittest
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent; M = RAIZ / "motor-claude"
import importlib.util
def carrega(nome, arq): s = importlib.util.spec_from_file_location(nome, arq); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
filme = carrega("filme_claude", M / "filme.py"); musica = carrega("musica_claude", M / "musica.py")
OK = "from set import *\nDUR = 4\ndef monta():\n    def quadro(t): pass\n    return quadro\n"


class Codigo(unittest.TestCase):
    def test_cena_boa_passa_e_a_perigosa_nao(self):
        self.assertEqual(filme.proibido(OK, True), "")
        for ruim in ("import os\n", "from subprocess import run\n", "x = open('/etc/passwd')\n", "x = ().__class__\n", "import bpy\n", "x = eval('1')\n", "bpy.ops.wm.quit_blender()\n", "def f(:\n"): self.assertTrue(filme.proibido(OK + ruim, True), ruim)
        self.assertIn("monta", filme.proibido("DUR = 4\n", True)); self.assertIn("DUR", filme.proibido("def monta(): pass\n", True))

    def test_as_cenas_do_filme_passam_na_mesma_regra(self):
        for f in sorted((M / "filmes/falta-uma/cenas").glob("*.py")): self.assertEqual(filme.proibido(f.read_text(encoding="utf-8"), f.stem != "set"), "", f.name)


class Historia(unittest.TestCase):
    F = json.loads((M / "filmes/falta-uma/filme.json").read_text(encoding="utf-8")); F = {**F, "elenco": {"P": "x"}, "lugares": {"p": "x"}}
    def confere(self, **k): return filme.Filme("x").confere({**self.F, **k})

    def test_o_filme_pronto_passa(self): self.assertEqual(self.confere(), [])

    def test_acusa_frase_sem_tempo_som_inventado_e_auge_com_frase(self):
        C = json.loads(json.dumps(self.F["cenas"])); C[0]["dur"] = 3.0; C[1]["som"] = "trombeta"; C[17]["frase"] = "Oi."; e = " ".join(self.confere(cenas=C))
        for x in ("C01: não dá tempo", "trombeta", "C18: o auge"): self.assertIn(x, e)


class Trilha(unittest.TestCase):
    def test_o_motor_usa_o_compositor_dele_e_nao_o_do_kit(self): self.assertTrue(hasattr(filme.compositor(), "acorde"))

    def test_acordes_notas_e_tamanho_do_filme_pronto(self):
        self.assertEqual(musica.midi("A4"), 69); self.assertEqual(musica.midi("G#4"), 68); self.assertEqual(musica.acorde("G/B")[0] % 12, 11)
        T = json.loads((M / "filmes/falta-uma/musica.json").read_text(encoding="utf-8")); F = Historia.F; total = sum(c["dur"] for c in F["cenas"]) + 6.5; self.assertLess(abs(T["compasso"] * len(T["partes"]) - total), T["compasso"])
        for p in T["partes"]: musica.acorde(p["acorde"]); self.assertLessEqual(sum(float(x.split(":")[1]) for x in p["melodia"].split()), 4)

    def test_o_primeiro_tempo_forte_cai_no_abraco(self):
        T = json.loads((M / "filmes/falta-uma/musica.json").read_text(encoding="utf-8")); t = 0
        for c in Historia.F["cenas"]:
            if c["id"] == "C19": break
            t += c["dur"]
        n = next(k for k, p in enumerate(T["partes"]) if p["violao"] == 1.0); self.assertLess(abs(n * T["compasso"] - t), .25)


if __name__ == "__main__": unittest.main()
