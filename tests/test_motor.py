"""O motor de ponta a ponta, sem rede e sem gasto: Codex, Agnes, Magnific, montagem e IA de texto são dublês que anotam o que recebem.
O que se prova aqui são as paradas: sem gerador, sem preço aprovado, sem cota. E que refazer uma cena não mexe nas outras."""
import contextlib, hashlib, io, json, os, re, shutil, subprocess, tempfile, unittest
from pathlib import Path
from unittest import mock
import dubles
from dubles import RAIZ
import escrita, filme, ia

EXEMPLO = json.loads((RAIZ / "motor/exemplo.json").read_text(encoding="utf-8"))
ANOTA = '''import json, os, sys
from pathlib import Path
S = Path(os.environ["FILMES_SAIDA"]); a = sys.argv[1:]
with open(S / "chamadas.txt", "a") as f: f.write(json.dumps([Path(__file__).stem, *a]) + "\\n")
def toca(p): p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b"clipe")
'''
KIT = {
 "grade.py": ANOTA + 'toca(Path(a[0]))\n', "folha.py": ANOTA + 'toca(Path(a[0]))\n',
 "agnes.py": ANOTA + '''import hashlib
A = S / "agnes"; A.mkdir(exist_ok=True); lento = (S / "lento").exists()
for i in a[1:]:
    t = A / f"{i}.task"; f = A / f"{i}.mp4"
    if f.exists(): continue
    if not t.exists(): t.write_text(hashlib.sha256((S / "quadros" / f"{i}.png").read_bytes()).hexdigest())
    if not lento: f.write_text("clipe do desenho " + t.read_text())
''',
 "monta.py": ANOTA + 'toca(S / (f"montagem/{a[0]}-animatico.mp4" if "--animatico" in a else f"entrega/{a[0]}-{a[2]}.mp4"))\n',
 "magnific.py": ANOTA + '''import hashlib
M = S / "magnific"; M.mkdir(exist_ok=True); g = lambda n: M / n
if a[0] == "custo" and (S / "preco-parcial").exists(): print("minimax-video-3_0 2k 5s com som = 550.0 créditos"); print("sem total: não veio o preço de 6s"); sys.exit(3)
if a[0] == "custo":
    L = json.loads(Path(a[1]).read_text()); t = 0 if (S / "sem-preco").exists() else sum(110 * x["seg"] for x in L); print("minimax-video-3_0 2k 5s com som =", t or "service unavailable", "créditos"); print("total:", float(t))
if a[0] == "sobe": d = json.loads(g("ids.json").read_text()) if g("ids.json").exists() else {}; g("ids.json").write_text(json.dumps({**{i: hashlib.sha256((S / "quadros" / f"{i}.png").read_bytes()).hexdigest() for i in a[1:]}, **d}))          # o que já tem número não sobe de novo
if a[0] == "lote":
    d = json.loads(g("geracoes.json").read_text()) if g("geracoes.json").exists() else {}
    for x in json.loads(Path(a[1]).read_text()):
        if x["id"] in d: continue
        if (S / "mudo").exists() and x["id"] == "C02": print("10:00:00 C02 SEM ID: "); continue
        ruim = (S / "falha").exists() and x["id"] == "C02"; d[x["id"]] = {**x, "criacao": "1", **({"falhou": "status: failed"} if ruim else {})}
        if not ruim and not (S / "lento").exists(): (M / (x["id"] + ".mp4")).write_text("clipe do desenho " + json.loads(g("ids.json").read_text())[x["id"]])
    g("geracoes.json").write_text(json.dumps(d))
''',
}


class Motor(unittest.TestCase):
    def setUp(s):
        s.tmp = tempfile.TemporaryDirectory(); s.addCleanup(s.tmp.cleanup); s.T = T = Path(s.tmp.name); s.base = T / "saida"; shutil.copytree(RAIZ / "kit", T / "kit")
        for n, txt in KIT.items(): (T / "kit" / n).write_text(txt, encoding="utf-8")
        (T / "kit/confere.sh").write_text("echo confere ok\n"); (T / "musica").mkdir(); (T / "musica/with-these-hands.mp3").write_bytes(b"musica"); s.respostas = {}; s.perguntas = []
        for p in (mock.patch.object(filme, "BASE", s.base), mock.patch.object(filme, "KIT", T / "kit"), mock.patch.object(filme, "MUSICA", T / "musica"), mock.patch.object(ia, "pergunta", s.ia), mock.patch.dict(os.environ, dubles.codex(T / "codex"))): p.start(); s.addCleanup(p.stop)

    # a IA de mentira: responde pelo nome da pergunta
    def ia(s, texto, pasta, nome, imagens=(), teto=0):
        s.perguntas.append(nome)
        if nome in s.respostas: r = s.respostas[nome]; return json.dumps(r.pop(0) if isinstance(r, list) else r)
        if nome == "ideias": return json.dumps({"ideias": [{"sobre": "o assunto", "titulo": f"Ideia {n}", "ferida": "f", "historia": f"história {n}", "gesto": "g", "corpo": "c", "pecas": ["a"], "ultima": "u"} for n in range(8)]})
        if nome.startswith("fiel"): return json.dumps({"notas": [{"letra": l, "sobre": "um filme sobre o assunto", "nota": 9} for l in re.findall(r"^## Opção (\w)", texto, re.M)]})
        if nome.startswith("plateia"): L = re.findall(r"^## Opção (\w)", texto, re.M); return json.dumps({"ordem": L, "porque": "p", "cuidado": "c"})
        if nome.startswith("historia"): return json.dumps({k: v for k, v in EXEMPLO.items() if k not in ("nome", "assunto")})
        if nome.startswith("critica"): return json.dumps({"recontou": "a mãe e o filho", "perguntas": [], "melhor": "C19", "trava": [], "nota": 9.0})
        if nome.startswith("olho"): return json.dumps({"vejo": "a cena", "aprova": True})
        raise AssertionError("pergunta inesperada: " + nome)

    def roda(s, *a):
        s.tela = io.StringIO()
        with contextlib.redirect_stdout(s.tela): r = filme.main(list(a))
        s.tela = s.tela.getvalue(); return r

    def chamadas(s, prog): f = s.base / "mae/chamadas.txt"; return [c[1:] for c in map(json.loads, f.read_text().splitlines()) if c[0] == prog] if f.exists() else []
    def estado(s): return json.loads((s.base / "mae/estado.json").read_text())
    def ate(s, etapa):
        s.assertEqual(s.roda("novo", "a mãe que carregou o filho", "--nome", "mae", "--segundos", "93"), 0, s.tela)
        for e in filme.ETAPAS[1:filme.ETAPAS.index(etapa) + 1]: s.assertEqual(s.roda("segue", "mae", *(["--gerador", "agnes"] if e in ("clipes", "filme") else [])), 0, s.tela)

    def test_uma_etapa_por_vez(s):
        s.ate("historia"); s.assertIn("Minha mãe queria ver o mar", s.tela); s.assertIn("contou assim: a mãe e o filho", s.tela); s.assertIn("Nota: 9. Ela é severa", (s.base / "mae/HISTORIA.md").read_text()); s.assertIn("segue mae", s.tela); s.assertTrue((s.base / "mae/HISTORIA.md").exists()); s.assertFalse((s.base / "mae/quadros").exists())
        for nome in ("mae", "musica"):
            with s.assertRaises(SystemExit): s.roda("novo", "a mãe que carregou o filho", "--nome", nome)          # já existe; nome de pasta do kit
        s.assertEqual(s.roda("segue", "mae"), 0); s.assertEqual(len(dubles.pedidos(s.T / "codex")), 7); s.assertEqual(s.estado()["etapa"], "fichas")
        s.assertEqual(s.roda("segue", "mae"), 0); s.assertEqual(len(dubles.pedidos(s.T / "codex")), 26); s.assertTrue((s.base / "mae/ver/quadros.jpg").exists())
        s.assertEqual(s.roda("segue", "mae"), 0); s.assertEqual(s.chamadas("monta"), [["mae", "--animatico"]]); s.assertIn("--gerador agnes", s.tela)

    def test_sem_gerador_nenhum_clipe(s):
        s.ate("ensaio")
        for _ in range(2): s.assertEqual(s.roda("segue", "mae"), 4); s.assertIn("quem faz os clipes?", s.tela)
        s.assertEqual((s.chamadas("agnes"), s.chamadas("magnific")), ([], [])); s.assertEqual(s.estado()["etapa"], "ensaio")
        s.assertEqual(s.roda("segue", "mae", "--direto"), 4); s.assertEqual((s.chamadas("agnes"), s.chamadas("magnific")), ([], []))

    def test_agnes_ate_o_filme(s):
        s.ate("filme"); s.assertEqual(s.chamadas("agnes"), [["tudo", *[f"C{n:02d}" for n in range(1, 20)]]]); s.assertEqual(s.chamadas("magnific"), [])
        t = (s.base / "mae/entrega/LEIA.md").read_text(); s.assertIn("'With These Hands' by Scott Buckley - released under CC-BY 4.0", t); s.assertIn("Nada anotado", t)
        s.assertEqual(s.roda("segue", "mae"), 0); s.assertIn("já está pronto", s.tela)

    def test_magnific_so_com_o_preco_aprovado(s):
        s.ate("ensaio"); total = 110 * 102
        for extra in ([], ["--creditos", str(total - 1)]):
            s.assertEqual(s.roda("segue", "mae", "--gerador", "magnific", *extra), 4); s.assertIn(f"custam {total} créditos", s.tela); s.assertEqual({c[0] for c in s.chamadas("magnific")}, {"custo"})
        s.assertEqual(s.roda("segue", "mae", "--creditos", str(total)), 0, s.tela); s.assertEqual([c[0] for c in s.chamadas("magnific")][-2:], ["sobe", "lote"]); s.assertEqual(s.estado()["creditos"], total)

    def test_magnific_sem_preco_nao_gera(s):
        s.ate("ensaio"); (s.base / "mae/sem-preco").touch(); s.assertEqual(s.roda("segue", "mae", "--gerador", "magnific", "--creditos", "999999"), 3); s.assertEqual({c[0] for c in s.chamadas("magnific")}, {"custo"})

    def test_magnific_sem_confirmacao_nao_repete_sozinho(s):
        s.ate("ensaio"); (s.base / "mae/mudo").touch(); s.assertEqual(s.roda("segue", "mae", "--gerador", "magnific", "--creditos", "99999"), 3); s.assertIn("sem clipe: C02", s.tela)
        L = [c for c in s.chamadas("magnific") if c[0] == "lote"]; s.assertEqual(len(L), 1); s.assertEqual(L[0][-1], "--uma-vez"); s.assertTrue(any("C02" in x and "Veja no site se foi cobrado" in x for x in s.estado()["errado"]))
        s.assertEqual(s.roda("segue", "mae"), 4); s.assertIn("1 clipes no Magnific custam", s.tela); s.assertEqual(len([c for c in s.chamadas("magnific") if c[0] == "lote"]), 1)          # outra vez, só com outro sim

    def test_o_kit_roda_sem_chave_de_ia(s):
        (s.T / "kit/monta.py").write_text(KIT["monta.py"] + '(S / "chaves.txt").write_text(" ".join(sorted(k for k in os.environ if k.endswith("_API_KEY"))))\n')
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": "nunca", "OPENAI_API_KEY": "nunca", "AGNES_API_KEY": "sim"}): s.ate("ensaio")
        chaves = (s.base / "mae/chaves.txt").read_text().split(); s.assertIn("AGNES_API_KEY", chaves); s.assertFalse({"ANTHROPIC_API_KEY", "OPENAI_API_KEY"} & set(chaves))

    def test_magnific_cena_que_falhou_pede_preco_de_novo(s):
        s.ate("ensaio"); (s.base / "mae/falha").touch(); s.assertEqual(s.roda("segue", "mae", "--gerador", "magnific", "--creditos", "99999"), 3); s.assertIn("sem clipe: C02", s.tela); (s.base / "mae/falha").unlink()
        s.assertEqual(s.roda("segue", "mae"), 4); s.assertIn("1 clipes no Magnific custam 550 créditos", s.tela); s.assertEqual(s.roda("segue", "mae", "--creditos", "550"), 0, s.tela); s.assertEqual(s.estado()["etapa"], "clipes")

    def test_sem_cota_para_e_continua_na_mesma_etapa(s):
        s.ate("historia"); (s.T / "codex/limite").write_text("3"); s.assertEqual(s.roda("segue", "mae"), 3); s.assertIn("26/12 às 20:16", s.tela); s.assertEqual((s.estado()["etapa"], s.estado()["fazendo"]), ("historia", "fichas"))
        s.roda("estado"); s.assertIn("parou no meio de fichas", s.tela); (s.T / "codex/limite").write_text("999")
        s.assertEqual(s.roda("segue", "mae"), 0); s.assertEqual((s.estado()["etapa"], s.estado()["fazendo"]), ("fichas", None)); s.assertFalse(list((s.base / "mae/quadros").glob("C*.png")))      # voltou para as fichas, não pulou para os quadros
        s.assertTrue(any("sem cota" in x for x in s.estado()["errado"]))

    def muda(s, i, refazer, **k): c = {**{a: b for a, b in next(c for c in EXEMPLO["cenas"] if c["id"] == i).items() if a not in ("seg", "refs", "ajuste")}, **k}; s.respostas[f"muda-{i}"] = {"refazer": refazer, "cena": c}

    def test_refaz_so_a_cena_e_quem_depende_dela(s):
        s.ate("filme"); Q = s.base / "mae/quadros"; antes = {p.name: p.stat().st_mtime_ns for p in Q.glob("C*.png")}; n = len(dubles.pedidos(s.T / "codex"))
        s.muda("C04", "desenho", quadro=EXEMPLO["cenas"][3]["quadro"] + " No other child in the picture."); s.assertEqual(s.roda("refaz", "mae", "C04", "apareceu", "outra", "criança"), 0, s.tela)
        s.assertEqual({k for k, v in antes.items() if (Q / k).stat().st_mtime_ns != v}, {"C04.png", "C14.png"})          # C14 é o espelho de C04
        s.assertEqual(len(dubles.pedidos(s.T / "codex")), n + 2); s.assertEqual(len(list((s.base / "mae/antigo").glob("*quadros-C*.png"))), 2); s.assertEqual(s.estado()["etapa"], "quadros")
        s.roda("segue", "mae"); s.assertEqual(s.roda("segue", "mae"), 0, s.tela); s.assertEqual(s.chamadas("agnes")[-1], ["tudo", "C04", "C14"])

    def test_refaz_frase_so_monta_de_novo(s):
        s.ate("filme"); n = len(dubles.pedidos(s.T / "codex")); s.muda("C15", "montagem", frase={"ini": 1.0, "texto": "Ela pesava tão pouco."}); s.assertEqual(s.roda("refaz", "mae", "C15", "troca a frase"), 0)
        s.assertEqual(len(dubles.pedidos(s.T / "codex")), n); s.assertEqual(len(s.chamadas("agnes")), 1); s.assertEqual(s.chamadas("monta")[-1], ["mae", "--motor", "agnes"]); s.assertIn("Ela pesava tão pouco.", (s.base / "mae/HISTORIA.md").read_text())

    def test_refaz_historia_leva_o_parecer_e_nao_reaproveita_desenho(s):
        """Quem reescreve recebe o que o leitor disse. E o desenho de uma rodada interrompida, sem registro, não vale para a história nova."""
        s.respostas["critica-1"] = {"recontou": "a mãe e o filho", "perguntas": [], "melhor": ["C19"], "trava": [{"cena": c, "problema": "p", "conserto": "k"} for c in ("C13", "C17", "C13")], "nota": 7.9}; s.respostas.update({f"plateia-v2-{k}": {"ordem": ["A", "B"] if k % 2 else ["B", "A"]} for k in range(1, 5)})          # a antiga ganha: as sugestões ficam para a pessoa
        s.ate("historia"); s.assertIn('O leitor deixou 2 sugestões no HISTORIA.md: C13, C17.', s.tela); s.assertEqual(s.roda("segue", "mae"), 0)
        f = s.base / "mae/estado.json"; E = s.estado(); E["feito"] = {}; f.write_text(json.dumps(E)); n = len(dubles.pedidos(s.T / "codex")); vistos = {}; antes = s.ia
        nova = json.loads(json.dumps({k: v for k, v in EXEMPLO.items() if k not in ("nome", "assunto")})); nova["fichas"][0]["pedido"] += " He wears a green shirt."; s.respostas["historia-dono1"] = nova
        def ia_(texto, pasta, nome, **k): vistos[nome] = texto; return antes(texto, pasta, nome, **k)
        with mock.patch.object(ia, "pergunta", ia_): s.assertEqual(s.roda("refaz", "mae", "historia", "aceito a sugestão da C13"), 0, s.tela)
        s.assertIn("Contou assim o que entendeu: a mãe e o filho", vistos["historia-dono1"]); s.assertIn("aceito a sugestão da C13", vistos["historia-dono1"])
        s.assertEqual(s.roda("segue", "mae"), 0, s.tela); s.assertGreater(len(dubles.pedidos(s.T / "codex")), n); s.assertTrue(list((s.base / "mae/antigo").glob(f"*{nova['fichas'][0]['id']}.png")))

    def clipe_do_desenho_de_agora(s, g, i): return (s.base / f"mae/{g}/{i}.mp4").read_text() == "clipe do desenho " + hashlib.sha256((s.base / f"mae/quadros/{i}.png").read_bytes()).hexdigest()

    def test_preco_pela_metade_nao_vale(s):
        s.ate("ensaio"); (s.base / "mae/preco-parcial").touch(); s.assertEqual(s.roda("segue", "mae", "--gerador", "magnific", "--creditos", "99999"), 3); s.assertIn("sem o preço inteiro nada é gerado", s.tela); s.assertEqual({c[0] for c in s.chamadas("magnific")}, {"custo"})

    def test_desenho_trocado_depois_do_pedido(s):
        """O clipe tem de sair do desenho novo: o número do desenho enviado e o pedido antigo não podem ser reaproveitados."""
        s.ate("ensaio"); P = s.base / "mae"; (P / "falha").touch(); s.assertEqual(s.roda("segue", "mae", "--gerador", "magnific", "--creditos", "99999"), 3); (P / "falha").unlink()
        s.muda("C02", "desenho", quadro=EXEMPLO["cenas"][1]["quadro"] + " No rain."); s.assertEqual(s.roda("refaz", "mae", "C02", "tira a chuva"), 0, s.tela); s.assertEqual(s.roda("segue", "mae"), 0, s.tela)
        s.assertEqual(s.roda("segue", "mae", "--creditos", "99999"), 0, s.tela); s.assertTrue(s.clipe_do_desenho_de_agora("magnific", "C02"))

    def test_desenho_trocado_com_clipe_do_agnes_a_caminho(s):
        s.ate("ensaio"); P = s.base / "mae"; (P / "lento").touch(); s.assertEqual(s.roda("segue", "mae", "--gerador", "agnes"), 3); (P / "lento").unlink()
        s.muda("C04", "desenho", quadro=EXEMPLO["cenas"][3]["quadro"] + " No dog."); s.roda("refaz", "mae", "C04", "tira o cachorro"); s.roda("segue", "mae"); s.assertEqual(s.roda("segue", "mae"), 0, s.tela)
        for i in ("C04", "C14", "C05"): s.assertTrue(s.clipe_do_desenho_de_agora("agnes", i), i)
        s.assertTrue(any("C04: o desenho ou o movimento mudou depois do pedido ao Agnes" in x for x in s.estado()["errado"]))

    def test_mudanca_a_mao_com_a_etapa_parada_no_meio(s):
        """Parou nos clipes; a pessoa muda o quadro no filme.json; o próximo segue redesenha antes de pagar qualquer clipe."""
        s.ate("ensaio"); f = s.base / "mae/filme.json"; (s.base / "mae/falha").touch(); s.roda("segue", "mae", "--gerador", "magnific", "--creditos", "99999"); (s.base / "mae/falha").unlink(); m = len(s.chamadas("magnific"))
        F = json.loads(f.read_text()); F["cenas"][1]["quadro"] += " No dog."; f.write_text(json.dumps(F)); s.assertEqual(s.roda("segue", "mae", "--creditos", "99999"), 0, s.tela); s.assertEqual((s.estado()["etapa"], len(s.chamadas("magnific"))), ("quadros", m))

    def test_mudar_o_tempo_nao_derruba_o_clipe(s):
        s.ate("filme"); n = len(s.chamadas("agnes")); s.muda("C05", "montagem", ajuste={"de": 0.5}); s.assertEqual(s.roda("refaz", "mae", "C05", "começa um pouco depois"), 0, s.tela)
        s.assertEqual((s.estado()["etapa"], len(s.chamadas("agnes"))), ("filme", n)); c = next(c for c in EXEMPLO["cenas"] if c["id"] == "C05"); longo = {"refazer": "montagem", "cena": {**{k: v for k, v in c.items() if k not in ("seg", "refs", "ajuste")}, "tela": 6.8, "ajuste": {"de": 3}}}
        s.respostas["muda-C05"] = longo; s.respostas["muda-C05-conserto1"] = s.respostas["muda-C05-conserto2"] = longo; s.assertEqual(s.roda("refaz", "mae", "C05", "começa bem depois"), 3); s.assertIn("o clipe pronto tem", s.tela); s.assertEqual(len(s.chamadas("agnes")), n)

    def test_cena_longa_de_antes_nao_trava_as_outras(s):
        """A C07 já passava um pouco do clipe dela. Mudar o som da C12 não pode ser recusado por causa disso."""
        s.ate("filme"); f = s.base / "mae/filme.json"; F = json.loads(f.read_text()); seg = s.estado()["tamanho"]["agnes/C07"]; c = F["cenas"][6]; import contrato; c["tela"] = round(c["tela"] + seg + .3 - contrato.precisa(F)["C07"], 2); f.write_text(json.dumps(F)); n = len(s.chamadas("agnes"))
        s.assertGreater(contrato.precisa(F)["C07"], seg); s.muda("C12", "montagem", ajuste={"som": False}); s.assertEqual(s.roda("refaz", "mae", "C12", "desliga o som"), 0, s.tela); s.assertEqual((s.perguntas.count("muda-C12"), len(s.chamadas("agnes"))), (1, n))

    def test_assinatura_nova_remonta(s):
        s.ate("filme"); m = len(s.chamadas("monta"))
        with mock.patch.dict(os.environ, {"FILMES_ASSINATURA": "um filme da família"}): s.assertEqual(s.roda("segue", "mae"), 0, s.tela)
        s.assertEqual(len(s.chamadas("monta")), m + 1)

    def test_ajuste_sobrevive_a_historia_reescrita(s):
        s.ate("historia"); s.muda("C05", "montagem", ajuste={"som": False}); s.assertEqual(s.roda("refaz", "mae", "C05", "desliga o som"), 0, s.tela); base = {k: v for k, v in EXEMPLO.items() if k not in ("nome", "assunto")}
        s.respostas["historia-dono1"] = {**base, "titulo": "Outro"}; s.assertEqual(s.roda("refaz", "mae", "historia", "outro título"), 0, s.tela); F = json.loads((s.base / "mae/filme.json").read_text()); s.assertEqual((F["titulo"], F["cenas"][4]["ajuste"]), ("Outro", {"som": False}))

    def test_falha_no_refaz_manda_repetir_o_pedido(s):
        """Sem cota no meio de um refaz: dizer segue seria aprovar o que a pessoa reprovou."""
        s.ate("quadros"); antes = (s.base / "mae/filme.json").read_text(); cai = lambda so: lambda texto, pasta, nome, **k: (_ for _ in ()).throw(ia.Parou("o claude está sem cota até 03:00")) if nome.startswith(so) else s.ia(texto, pasta, nome)
        with mock.patch.object(ia, "pergunta", cai("muda")): s.assertEqual(s.roda("refaz", "mae", "C04", "a mão está errada"), 3)
        s.assertIn('Quando puder: python3 motor/filme.py refaz mae C04 "a mão está errada"', s.tela); s.assertEqual((s.base / "mae/filme.json").read_text(), antes)
        s.respostas["historia-dono1"] = {**{k: v for k, v in EXEMPLO.items() if k not in ("nome", "assunto")}, "titulo": "Outro"}
        with mock.patch.object(ia, "pergunta", cai(("critica", "plateia"))): s.assertEqual(s.roda("refaz", "mae", "historia", "outro título"), 0, s.tela)          # a crítica caiu, a história reescrita ficou
        s.assertEqual(json.loads((s.base / "mae/filme.json").read_text())["titulo"], "Outro")

    def test_cartao_titulo_e_musica_so_remontam(s):
        s.ate("filme"); d, c = len(dubles.pedidos(s.T / "codex")), len(s.chamadas("agnes"))
        for alvo, valor, tem in (("cartao", {"linhas": ["Vem cá, mãe."]}, "Vem cá, mãe."), ("titulo", "Outro Nome", "# Outro Nome"), ("musica", {"arquivo": "with-these-hands.mp3", "clima": "calma do começo ao fim"}, "calma do começo ao fim")):
            m = len(s.chamadas("monta")); s.respostas[f"detalhe-{alvo}"] = {"valor": valor}; s.assertEqual(s.roda("refaz", "mae", alvo, "troca isto"), 0, s.tela); s.assertIn(tem, (s.base / "mae/HISTORIA.md").read_text()); s.assertEqual((s.estado()["etapa"], len(s.chamadas("monta"))), ("filme", m + 1))
        s.assertEqual((len(dubles.pedidos(s.T / "codex")), len(s.chamadas("agnes"))), (d, c)); s.assertEqual(json.loads((s.base / "mae/filme.json").read_text())["cartao"]["forma"], EXEMPLO["cartao"]["forma"])

    def test_olha_sem_nada_para_olhar(s):
        s.ate("historia"); s.assertEqual(s.roda("olha", "mae"), 0); s.assertIn("não há desenho nem clipe para olhar", s.tela); s.assertNotIn("tudo aprovado", s.tela); s.roda("segue", "mae"); s.roda("olha", "mae"); s.assertIn("tudo aprovado", s.tela)

    def test_volta_desfaz_a_historia(s):
        """A história de antes volta igual, com o parecer dela. A plateia compara as duas sem saber qual é a nova e só informa."""
        s.ate("historia"); H = s.base / "mae/HISTORIA.md"; antes = H.read_text(); nova = {**{k: v for k, v in EXEMPLO.items() if k not in ("nome", "assunto")}, "titulo": "Outro"}; s.respostas["historia-dono1"] = nova
        s.respostas.update({f"plateia-dono-{k}": {"ordem": ["A", "B"] if k % 2 else ["B", "A"]} for k in range(1, 5)}); s.assertEqual(s.roda("refaz", "mae", "historia", "outro título"), 0, s.tela)
        s.assertIn("OUTRO", s.tela); s.assertIn("Preferiram a de antes: 4 a 0.\nNão gostou? python3 motor/filme.py volta mae", s.tela); s.assertNotEqual(H.read_text(), antes)
        s.assertEqual(s.roda("volta", "mae"), 0, s.tela); s.assertEqual(H.read_text(), antes); s.assertEqual(len(list((s.base / "mae/antigo").glob("*-desfeito.json"))), 1)
        with s.assertRaisesRegex(SystemExit, "nada para desfazer"): s.roda("volta", "mae")
        s.assertEqual(H.read_text(), antes)
        for e in ("fichas", "quadros", "ensaio"): s.assertEqual(s.roda("segue", "mae"), 0); s.assertEqual(s.estado()["etapa"], e)
        n, m = len(dubles.pedidos(s.T / "codex")), len(s.chamadas("monta")); s.roda("refaz", "mae", "historia", "outro título"); s.assertEqual(s.estado()["etapa"], "historia"); s.assertEqual(s.roda("volta", "mae"), 0, s.tela)
        s.assertEqual((s.estado()["etapa"], len(dubles.pedidos(s.T / "codex")), len(s.chamadas("monta"))), ("ensaio", n, m))          # volta direto para onde estava, sem desenhar nem montar

    def test_volta_traz_desenhos_e_clipes_sem_fazer_nem_pagar_de_novo(s):
        s.ate("ensaio"); s.roda("segue", "mae", "--gerador", "magnific", "--creditos", "99999"); s.assertEqual(s.roda("segue", "mae"), 0, s.tela); P = s.base / "mae"; olha = lambda: {p.relative_to(P): p.read_bytes() for p in [*(P / "quadros").rglob("*.png"), *(P / "magnific").glob("*.mp4")]}
        for p in (P / "magnific").glob("*.mp4"): p.write_bytes(p.name.encode() + b" primeiro")          # para reconhecer os clipes de antes
        antes = olha(); s.muda("C04", "desenho", quadro=EXEMPLO["cenas"][3]["quadro"] + " No dog."); s.assertEqual(s.roda("refaz", "mae", "C04", "tira o cachorro"), 0, s.tela); s.roda("segue", "mae"); s.assertEqual(s.roda("segue", "mae"), 4); s.assertIn("2 clipes no Magnific custam", s.tela)
        s.assertEqual(s.roda("segue", "mae", "--creditos", "9999"), 0, s.tela); s.assertNotEqual(olha(), antes); d, c = len(dubles.pedidos(s.T / "codex")), len([c for c in s.chamadas("magnific") if c[0] in ("custo", "lote")])
        s.assertEqual(s.roda("volta", "mae"), 0, s.tela)
        for e in ("ensaio", "clipes", "filme"): s.assertEqual(s.roda("segue", "mae"), 0, s.tela); s.assertEqual(s.estado()["etapa"], e)
        s.assertEqual(olha(), antes); s.assertEqual((len(dubles.pedidos(s.T / "codex")), len([c for c in s.chamadas("magnific") if c[0] in ("custo", "lote")])), (d, c))          # nenhum desenho pedido, nenhum preço consultado

    def test_outra_tentativa_com_o_mesmo_pedido(s):
        """Recusado não volta sozinho; com o comando volta, sim."""
        s.ate("quadros"); C5 = s.base / "mae/quadros/C05.png"; um = C5.read_bytes(); s.muda("C05", "desenho"); s.assertEqual(s.roda("refaz", "mae", "C05", "tenta outra vez"), 0, s.tela); dois = C5.read_bytes(); s.assertNotEqual(um, dois)
        s.assertEqual(s.roda("volta", "mae"), 0, s.tela); s.assertEqual(C5.read_bytes(), um); s.assertEqual(s.roda("refaz", "mae", "C05", "mais uma"), 0, s.tela); s.assertNotIn(C5.read_bytes(), (um, dois))

    def test_mudanca_a_mao_no_filme_json(s):
        s.ate("ensaio"); f = s.base / "mae/filme.json"; F = json.loads(f.read_text()); n = len(dubles.pedidos(s.T / "codex")); F["cenas"][4]["quadro"] += " No dog."; f.write_text(json.dumps(F)); s.assertEqual(s.roda("segue", "mae"), 0)
        s.assertEqual(s.estado()["etapa"], "quadros"); s.assertEqual(len(dubles.pedidos(s.T / "codex")), n + 1); s.roda("segue", "mae"); m = len(s.chamadas("monta"))
        F["cenas"][14]["frase"]["texto"] = "Ela pesava tão pouco."; f.write_text(json.dumps(F)); s.assertEqual(s.roda("segue", "mae", "--gerador", "agnes"), 0); s.assertEqual((s.estado()["etapa"], len(s.chamadas("monta")), s.chamadas("agnes")), ("ensaio", m + 1, []))
        s.assertEqual(s.roda("segue", "mae"), 0); s.assertEqual(s.estado()["etapa"], "clipes")

    def test_refaz_movimento_no_magnific_cobra_so_o_clipe(s):
        s.ate("ensaio"); s.roda("segue", "mae", "--gerador", "magnific", "--creditos", "99999"); s.roda("segue", "mae"); s.muda("C05", "movimento", movimento="She climbs slowly. Static camera.")
        s.assertEqual(s.roda("refaz", "mae", "C05", "ela sobe rápido demais"), 4); s.assertIn("1 clipes no Magnific custam 550 créditos", s.tela); s.assertEqual(len([c for c in s.chamadas("magnific") if c[0] == "lote"]), 1)
        s.assertEqual(s.roda("segue", "mae", "--creditos", "550"), 0, s.tela); s.assertEqual([c for c in s.chamadas("magnific") if c[0] == "sobe"][-1], ["sobe", "C05"])

    def test_direto_a_ia_confere_e_refaz(s):
        ruim, bom = {"vejo": "outra mulher", "aprova": False, "problema": "não é a Dora", "conserto": "say it is the same woman"}, {"vejo": "a Dora", "aprova": True}
        s.respostas["olho-quadros-C02"] = [ruim, bom]; s.respostas["olho-quadros-C03"] = ruim; s.muda("C02", "desenho"); s.muda("C03", "desenho")
        s.assertEqual(s.roda("novo", "a mãe que carregou o filho", "--nome", "mae", "--segundos", "93", "--direto", "--gerador", "agnes"), 0, s.tela)
        s.assertEqual(s.perguntas.count("olho-quadros-C02"), 2); s.assertEqual(s.perguntas.count("olho-quadros-C03"), 3); s.assertEqual(s.perguntas.count("olho-quadros-C05"), 1)      # quem passou não é olhado de novo
        t = (s.base / "mae/entrega/LEIA.md").read_text(); s.assertIn("C02 reprovado na conferência: não é a Dora", t); s.assertIn("C03 ficou assim depois de 2 nova(s) tentativa(s)", t)

    def test_historia_para_no_meio_e_continua(s):
        chamou = []
        def cai(texto, pasta, nome, **k):
            chamou.append(nome)
            if nome.startswith("critica"): raise ia.Parou("o claude está sem cota até 03:00")
            return s.ia(texto, pasta, nome)
        with mock.patch.object(ia, "pergunta", cai): s.assertEqual(s.roda("novo", "a mãe que carregou o filho", "--nome", "mae", "--segundos", "93"), 3)
        s.assertIn("sem cota até 03:00", s.tela); s.assertEqual(sorted(x for x in s.perguntas if x.startswith("historia")), ["historia-h1", "historia-h2", "historia-h3"]); s.perguntas.clear()
        s.assertEqual(s.roda("segue", "mae"), 0, s.tela); s.assertEqual(s.perguntas, ["critica-1"]); s.assertEqual(s.estado()["etapa"], "historia")          # nada do que já estava escrito foi pedido de novo

    def test_ideias_sabem_dos_filmes_que_ja_existem(s):
        s.ate("historia"); vistos = {}; antes = s.ia; (filme.BASE / "quebrado").mkdir(); (filme.BASE / "quebrado/filme.json").write_text("{")
        def ia_(texto, pasta, nome, **k): vistos[nome] = texto; return antes(texto, pasta, nome, **k)
        with mock.patch.object(ia, "pergunta", ia_): s.assertEqual(s.roda("novo", "o pai pescador", "--segundos", "93"), 0, s.tela)
        s.assertIn("- O Fio Vermelho: vermelho", vistos["ideias"]); s.assertEqual(vistos["ideias"].count("- No Colo: amarelo, a mantinha"), 2)          # o do repositório e o que acabou de ser feito nesta pasta
        votos = [t for n, t in vistos.items() if n.startswith("plateia-")]; s.assertGreaterEqual(len(votos), 6); s.assertTrue(all("# O assunto que você pediu\n\no pai pescador\n" in t for t in votos))          # quem escolhe sabe o que foi pedido

    def test_plateia_aos_pares(s):
        """Cada par é visto nas duas ordens; quem gosta da segunda história a escolhe, venha ela primeiro ou depois."""
        vistos = []
        def voto(texto, pasta, nome, **k):
            op = re.findall(r"^## Opção (\w)\n\n(.+)$", texto, re.M); vistos.append(tuple(x for _, x in op)); op.sort(key=lambda x: ["a boa", "a média", "a fraca"].index(x[1])); return json.dumps({"ordem": [l for l, _ in op], "porque": "gostei de " + op[0][1]})
        with mock.patch.object(ia, "pergunta", voto): D = escrita.plateia("um assunto", ["a fraca", "a boa", "a média"], s.T, "x", 2, pares=True)
        s.assertEqual((D["ordem"], D["pontos"], D["porque"]), ([1, 2, 0], [0, 4, 2], "gostei de a boa")); s.assertEqual(len(vistos), 6); s.assertEqual(len(set(vistos)), 6)

    def test_historia_que_foge_do_assunto_fica_de_fora(s):
        """A plateia sempre prefere a que foge. Mesmo assim ela não entra, a não ser que nenhuma seja sobre o assunto."""
        base = {k: v for k, v in EXEMPLO.items() if k not in ("nome", "assunto")}; s.respostas.update({f"historia-h{n}": {**base, "titulo": x} for n, x in ((1, "Fora"), (2, "Dentro"), (3, "Fora Também"))}); antes = s.ia
        for nome, nota_dentro, fica in (("mae", 9, "Dentro"), ("outra", 5.5, "Dentro")):
            def ia_(texto, pasta, n, **k):
                op = re.findall(r"^## Opção (\w)\n\n(.*?)(?=^## Opção|\Z)", texto, re.M | re.S)
                if n.startswith("fiel-historias"): return json.dumps({"notas": [{"letra": l, "sobre": "outra coisa" if "Fora" in x else "o assunto", "nota": 5 if "Fora" in x else nota_dentro} for l, x in op]})
                if n.startswith("plateia-historias"): return json.dumps({"ordem": [l for l, x in sorted(op, key=lambda y: "Fora" not in y[1])], "porque": "p"})
                return antes(texto, pasta, n, **k)
            with mock.patch.object(ia, "pergunta", ia_): s.assertEqual(s.roda("novo", "o avô relojoeiro", "--nome", nome, "--segundos", "93"), 0, s.tela)
            s.assertEqual(json.loads((s.base / nome / "filme.json").read_text())["titulo"], fica); s.assertIn("fora: Fora fugiu do assunto (é outra coisa)", s.tela); s.assertEqual("nenhuma das três ficou bem no assunto" in s.tela, nota_dentro < 7)

    def test_no_assunto(s):
        N = lambda *L: [{"nota": x} for x in L]; s.assertEqual(escrita.no_assunto(N(9, 5, 7, 8), 3), [0, 2, 3]); s.assertEqual(escrita.no_assunto(N(9, 6.5, 3, 5), 3), [0, 1, 3]); s.assertEqual(escrita.no_assunto(N(5, 6, 2), 1), [1])

    def test_observacao_do_leitor_sem_ingles(s):
        ruim = {"recontou": "r", "perguntas": [], "melhor": ["C19"], "trava": [{"cena": "cartao", "problema": 'Tirar o "stands completely still".', "conserto": "c"}], "nota": 7.9}; bom = {**ruim, "trava": [{"cena": "cartao", "problema": "Parece propaganda.", "conserto": "Tirar."}]}
        with mock.patch.object(ia, "pergunta", side_effect=[json.dumps(ruim), json.dumps(bom)]) as p: C = escrita.critica(EXEMPLO, s.T)
        s.assertEqual(p.call_count, 2); s.assertIn("- Cartão final: Parece propaganda.", escrita.parecer(C)); s.assertEqual(escrita.leitor(C)["sugere"], ["cartão final"])

    def test_reescrita_so_fica_se_ganhar(s):
        trava = {"recontou": "r", "perguntas": [], "melhor": ["C19"], "trava": [{"cena": "C05", "problema": "cena solta", "conserto": "tirar"}], "nota": 7.9}; nova = {**{k: v for k, v in EXEMPLO.items() if k not in ("nome", "assunto")}, "titulo": "Outro"}
        s.respostas.update({"critica-1": trava, "historia-v2": nova}); voto = lambda melhor: {f"plateia-v2-{k}": {"ordem": ["B", "A"] if (k % 2 == 1) == melhor else ["A", "B"], "porque": "p"} for k in range(1, 5)}      # a nova é B nos votos 1 e 3, e A nos votos 2 e 4
        for ganha, titulo in ((False, "No Colo"), (True, "Outro")):
            s.respostas.update(voto(ganha)); s.assertEqual(s.roda("novo", "a mãe que carregou o filho", "--nome", f"mae{ganha}", "--segundos", "93"), 0, s.tela)
            s.assertEqual(json.loads((s.base / f"mae{str(ganha).lower()}/filme.json").read_text())["titulo"], titulo)


class Nome(unittest.TestCase):
    def test_pasta_do_filme(s):
        for a, b in (("o cachorro que envelheceu junto com o menino", "cachorro-que-envelheceu-junto"), ("saudade de quem foi morar longe", "saudade-de-quem-foi-morar-longe"), ("Avó", "avo"), ("O dia em que a gente vendeu a casa", "dia-em-que-a-gente-vendeu-a-casa"), ("!!!", "")): s.assertEqual(filme.apelido(a), b)


class Musica(unittest.TestCase):
    def test_a_subida_cai_no_auge(s):
        import musica
        with tempfile.TemporaryDirectory() as T:
            f = f"{T}/m.wav"; subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "sine=300:d=140", "-af", "volume='if(between(t,80,100),0.8,0.05)':eval=frame", f], check=True)
            r = musica.encaixa(f, 60, 35, 55); s.assertAlmostEqual(r["de"] + 35, 80, delta=1.5); s.assertGreater(r["sobe"], 10); r = musica.encaixa(f, 160, 90); s.assertEqual((r["de"], r["ini"]), (0, 20.0))


if __name__ == "__main__": unittest.main()
