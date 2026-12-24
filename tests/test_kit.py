"""O kit: os três filmes continuam iguais e a falta de cota no Codex para tudo no primeiro aviso."""
import contextlib, io, json, os, re, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
import dubles
from dubles import RAIZ
from comum import cota, opcoes
import agnes, magnific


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


    def test_custo_sem_um_dos_precos_nao_tem_total(self):
        plano = [{"id": "C01", "slug": "m", "res": "2k", "seg": 5}, {"id": "C02", "slug": "m", "res": "2k", "seg": 6}]; diz = lambda *L: mock.patch.object(magnific, "pede", side_effect=[[("mcp__magnific__simulate_cost", {}, t)] for t in L]); tela = io.StringIO()
        with diz("cost: 550", ""), contextlib.redirect_stdout(tela), self.assertRaises(SystemExit) as x: magnific.custo(plano)
        self.assertEqual(x.exception.code, 3); self.assertNotIn("\ntotal:", tela.getvalue()); self.assertIn("não veio o preço de 6s", tela.getvalue()); tela = io.StringIO()
        with diz("cost: 550", "cost: 660"), contextlib.redirect_stdout(tela): magnific.custo(plano)
        self.assertIn("total: 1210.0", tela.getvalue())


class ExemploDoEnv(unittest.TestCase):
    def test_exemplo_do_env_sem_o_cerquilha(self):
        """Quem tira o # de uma linha do .env.example recebe só o valor: comentário na mesma linha iria parar no cartão do filme."""
        t = re.sub(r"(?m)^# (FILMES_\w+=)", r"\1", (RAIZ / ".env.example").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as T, mock.patch.dict(os.environ, clear=True):
            (Path(T) / "env").write_text(t, encoding="utf-8"); opcoes(Path(T) / "env"); self.assertEqual({k: v for k, v in os.environ.items() if k.startswith("FILMES_")}, {"FILMES_ASSINATURA": "um filme da família Silva", "FILMES_IA": "claude", "FILMES_CLAUDE_PADRAO": "1", "FILMES_DESENHO": "agnes"})
            os.environ.clear(); (Path(T) / "env").write_text('FILMES_ASSINATURA=""\n', encoding="utf-8"); opcoes(Path(T) / "env"); self.assertEqual(os.environ["FILMES_ASSINATURA"], "")


class DesenhoAgnes(unittest.TestCase):
    def test_no_maximo_duas_referencias_e_ninguem_fica_de_fora(self):
        import imagem
        from PIL import Image
        with tempfile.TemporaryDirectory() as T:
            def r(*nomes):
                for n in nomes: Image.new("RGB", (160, 90)).save(Path(T) / f"{n}.png")
                return [q for _, q in imagem.duas([Path(T) / f"{n}.png" for n in nomes])]
            a = r("c-pai40", "c-mae37", "c-teca4", "c-oficina"); self.assertEqual(len(a), 2); self.assertIn("3 different characters", a[0]); self.assertEqual(a[1], "the place")
            b = r("C11", "c-pai40", "c-teca8", "C17"); self.assertEqual(len(b), 2); self.assertIn("earlier shot", b[0]); self.assertIn("2 different characters", b[1])
            self.assertEqual(r("c-pai40"), ["the character, for face, hair and clothes only"]); self.assertEqual(r(), [])


class Agnes(unittest.TestCase):
    def envia(self, *respostas):
        """Uma cena, com o serviço respondendo o que for dito. Nada sai daqui: http, sleep e o desenho são dublês."""
        with tempfile.TemporaryDirectory() as T, mock.patch.object(agnes, "PASTA", Path(T)), mock.patch.object(agnes, "CHAVES", ["UMA", "OUTRA"]) as K, mock.patch.object(agnes, "LIVRE", {}), mock.patch.object(agnes, "FORA", []), mock.patch.object(agnes, "quadro", lambda i: "x"), mock.patch.object(agnes, "chave", lambda k: k), \
             mock.patch.object(agnes.time, "sleep"), mock.patch.object(agnes, "http", side_effect=[*respostas, *[respostas[-1]] * 400]) as h, contextlib.redirect_stdout(io.StringIO()): return agnes.envia({"id": "C01", "seg": 5, "movimento": "m"}, 0)[1], h.call_count, list(K)

    def test_chave_recusada_para_na_hora_e_servico_fora_desiste(self):
        r, n, k = self.envia((401, {})); self.assertIn("não aceitou a chave", r); self.assertEqual((n, k), (2, []))
        r, n, k = self.envia((401, {}), (200, {"task_id": "t"})); self.assertTrue(r.startswith("enviado")); self.assertEqual(k, ["OUTRA"])          # a outra chave continua
        r, n, _ = self.envia((503, {})); self.assertIn("não respondeu direito", r); self.assertEqual(n, 12)
        r, n, _ = self.envia(*[(429, {})] * 30, (200, {"task_id": "t"})); self.assertTrue(r.startswith("enviado")); self.assertEqual(n, 31)          # fila cheia é normal: espera a vez
        r, n, _ = self.envia(*[(503, {"erro": '{"code":"video_queue_full"}'})] * 30, (200, {"task_id": "t"})); self.assertTrue(r.startswith("enviado")); self.assertEqual(n, 31)          # fila de vídeo cheia também


class TresFilmes(unittest.TestCase):
    def test_gera_nao_muda_nada(self):
        antes = {p.relative_to(RAIZ): p.read_bytes() for p in [*(RAIZ / "roteiro/listas").glob("*.json"), RAIZ / "roteiro/cenas.json"]}
        with tempfile.TemporaryDirectory() as T:
            for d in ("roteiro", "kit"): shutil.copytree(RAIZ / d, Path(T) / d)
            subprocess.run([sys.executable, str(Path(T) / "roteiro/gera.py")], check=True, capture_output=True); self.assertEqual(antes, {a: (Path(T) / a).read_bytes() for a in antes})
        self.assertEqual(len(json.loads((RAIZ / "roteiro/cenas.json").read_text())), 58)


class Idioma(unittest.TestCase):
    def test_todo_texto_da_tela_tem_traducao_e_cabe(self):
        import telas
        from comum import cenas
        for i in ("en", "es"):
            with mock.patch.dict(os.environ, {"FILMES_IDIOMA": i}):
                os.environ.pop("FILMES_ASSINATURA", None)
                for c in cenas():
                    if "frase" not in c: continue
                    q = telas.frase_traduzida(c["id"], c["frase"]); L = q["texto"].split("|"); self.assertLessEqual(len(L), 2); self.assertTrue(all(telas.cabe(x) for x in L), q)
                    self.assertEqual({**q, "texto": ""}, {**c["frase"], "texto": ""}); self.assertNotEqual(q["texto"], c["frase"]["texto"])          # só o texto muda
                for n in telas.CARTAO:
                    c = telas.cartao(n); self.assertEqual(len(c["linhas"]), len(telas.CARTAO[n]["linhas"])); self.assertTrue(all(telas.cabe(x, c["tam"], 700) for x in c["linhas"]), c)
                    self.assertNotEqual((c["titulo"], c["linhas"], c["assina"]), (telas.CARTAO[n]["titulo"], telas.CARTAO[n]["linhas"], "um filme do inema.club")); self.assertEqual(c["musica"], telas.CARTAO[n]["musica"])

    def test_portugues_nao_muda_e_idioma_sem_traducao_para(self):
        import telas
        with mock.patch.dict(os.environ):
            os.environ.pop("FILMES_IDIOMA", None); q = {"ini": 1, "texto": "Oi."}; self.assertIs(telas.frase_traduzida("C01", q), q)
            self.assertEqual({k: telas.cartao("UC")[k] for k in telas.CARTAO["UC"]}, telas.CARTAO["UC"]); self.assertEqual(telas.cartao("UC")["rotulo"], "Música")
            r = subprocess.run([sys.executable, str(RAIZ / "kit/monta.py"), "colo", "--idioma", "fr"], capture_output=True, text=True); self.assertNotEqual(r.returncode, 0); self.assertIn("não há tradução para fr", r.stderr)


if __name__ == "__main__": unittest.main()
