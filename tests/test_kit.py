"""O kit: os três filmes continuam iguais e a falta de cota no Codex para tudo no primeiro aviso."""
import json, subprocess, sys, tempfile, unittest
from pathlib import Path
import dubles
from dubles import RAIZ
from comum import cota


class Cota(unittest.TestCase):
    def test_diz_ate_quando(self):
        for txt, quer in ((dubles.SEM_COTA, "26/12 às 20:16"), ("You've hit your usage limit. Try again at 8:16 PM.", "20:16"), ("Weekly limit reached · resets Dec 27, 9:30am", "27/12 às 09:30"),
                          ("You've hit your limit · resets 3am (America/Sao_Paulo)", "3am (America/Sao_Paulo)"), ("usage limit reached", "usage limit reached"), ("content policy", None)):
            self.assertEqual(cota(txt), quer, txt)


class Desenho(unittest.TestCase):
    def lote(self, T, amb):
        listas = [str(RAIZ / f"roteiro/listas/colo-fichas-{n}.json") for n in (1, 2)]
        return subprocess.run([sys.executable, str(RAIZ / "kit/imagem.py"), "lote", *listas, "2"], capture_output=True, text=True, env={**amb, "FILMES_SAIDA": str(T / "filme")})

    def test_sem_cota_para_no_primeiro_aviso_e_continua_depois(self):
        with tempfile.TemporaryDirectory() as T:
            T = Path(T); r = self.lote(T, dubles.codex(T / "a", limite=3))
            self.assertEqual(r.returncode, 3, r.stdout + r.stderr); self.assertIn("sem cota até 26/12 às 20:16", r.stdout)
            prontos = {p.name for p in (T / "filme/quadros/ficha").glob("*.png")}; self.assertEqual(len(prontos), 3)
            self.assertLessEqual(len(dubles.pedidos(T / "a")), 5)                    # 3 desenhos e, no máximo, os 2 que já estavam no ar
            r = self.lote(T, dubles.codex(T / "b")); self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual(len(list((T / "filme/quadros/ficha").glob("*.png"))), 7); self.assertEqual(len(dubles.pedidos(T / "b")), 4)      # só o que faltava


class TresFilmes(unittest.TestCase):
    def test_gera_nao_muda_nada(self):
        antes = {p: p.read_bytes() for p in [*(RAIZ / "roteiro/listas").glob("*.json"), RAIZ / "roteiro/cenas.json"]}
        subprocess.run([sys.executable, str(RAIZ / "roteiro/gera.py")], check=True, capture_output=True)
        self.assertEqual(antes, {p: p.read_bytes() for p in [*(RAIZ / "roteiro/listas").glob("*.json"), RAIZ / "roteiro/cenas.json"]})
        self.assertEqual(len(json.loads((RAIZ / "roteiro/cenas.json").read_text())), 58)


if __name__ == "__main__": unittest.main()
