"""O kit: os três filmes continuam iguais e a falta de cota no Codex para tudo no primeiro aviso."""
import contextlib, io, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
import dubles
from dubles import RAIZ
from comum import cota, opcoes
import magnific


class Cota(unittest.TestCase):
    def test_diz_ate_quando(self):
        for txt, quer in ((dubles.SEM_COTA, "26/12 às 20:16"), ("You've hit your usage limit. Try again at 8:16 PM.", "20:16"), ("Weekly limit reached · resets Dec 27, 9:30am", "27/12 às 09:30"),
                          ("You've hit your 5-hour limit · resets 3am (America/Sao_Paulo)", "03:00"), ("You've hit your limit · resets Dec 27 at 3pm (America/Sao_Paulo)", "27/12 às 15:00"),          # o primeiro é o texto real do Claude, 24/12/2026
                          ("usage limit reached", "usage limit reached"), ("content policy", None)):
            self.assertEqual(cota(txt), quer, txt)


class Opcoes(unittest.TestCase):
    def test_env_guarda_opcao_e_o_comando_vence(self):
        with tempfile.TemporaryDirectory() as T, mock.patch.dict(os.environ, {"FILMES_IA": "claude"}):
            f = Path(T) / ".env"; f.write_text('AGNES_API_KEY=segredo\n# FILMES_SAIDA=/fora\nFILMES_ASSINATURA="um filme da família"\nFILMES_IA=codex\nFILMES_MUSICA=\n'); opcoes(f); opcoes(Path(T) / "nao-existe")
            self.assertEqual((os.environ["FILMES_ASSINATURA"], os.environ["FILMES_IA"]), ("um filme da família", "claude")); self.assertFalse({"AGNES_API_KEY", "FILMES_SAIDA", "FILMES_MUSICA"} & set(os.environ))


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


class Magnific(unittest.TestCase):
    def lote(self, respostas, **k):
        """Quantas vezes o lote pede a mesma cena, conforme o que o serviço responde. `gera` é dublê: nada sai daqui."""
        with tempfile.TemporaryDirectory() as T, mock.patch.object(magnific, "P", Path(T)), mock.patch.object(magnific, "passada", dict), mock.patch.object(magnific.time, "sleep"), \
             mock.patch.object(magnific, "gera", side_effect=lambda x: ("C01", respostas.pop(0) if respostas else "SEM ID: ")) as g, contextlib.redirect_stdout(io.StringIO()):
            plano = Path(T) / "plano.json"; plano.write_text('[{"id": "C01", "nome": "C01"}]'); magnific.lote([plano], **k); return g.call_count

    def test_pedido_sem_resposta_so_se_repete_se_for_permitido(self):
        self.assertEqual(self.lote([]), 4); self.assertEqual(self.lote([], vezes=1), 1)
        self.assertEqual(self.lote(["SEM ID: too many parallel generations"] * 3, vezes=1), 4)          # fila cheia não gera nem cobra: espera a vez


class TresFilmes(unittest.TestCase):
    def test_gera_nao_muda_nada(self):
        antes = {p: p.read_bytes() for p in [*(RAIZ / "roteiro/listas").glob("*.json"), RAIZ / "roteiro/cenas.json"]}
        subprocess.run([sys.executable, str(RAIZ / "roteiro/gera.py")], check=True, capture_output=True)
        self.assertEqual(antes, {p: p.read_bytes() for p in [*(RAIZ / "roteiro/listas").glob("*.json"), RAIZ / "roteiro/cenas.json"]})
        self.assertEqual(len(json.loads((RAIZ / "roteiro/cenas.json").read_text())), 58)


if __name__ == "__main__": unittest.main()
