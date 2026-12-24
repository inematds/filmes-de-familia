"""O contrato: No Colo escrito no formato do motor tem de dar os MESMOS pedidos, cenas, corte e cartão do original."""
import copy, json, tempfile, unittest
from pathlib import Path
from dubles import RAIZ
import contrato, telas

EXEMPLO = json.loads((RAIZ / "motor/exemplo.json").read_text(encoding="utf-8")); le = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))


class NoColo(unittest.TestCase):
    def test_mesmos_pedidos_cenas_corte_e_cartao(self):
        with tempfile.TemporaryDirectory() as T:
            T = Path(T); R = RAIZ / "roteiro"
            contrato.prepara(EXEMPLO, T, "magnific", [{"de": EXEMPLO["musica"]["de"], "ini": 0, "dur": 93.2, "entra": 1.0, "sai": 3.5, "ganho": 1.0}])
            self.assertEqual({p.name for p in (T / "listas").iterdir()}, {p.name for p in (R / "listas").glob("colo-*")})
            for p in (T / "listas").iterdir(): self.assertEqual(p.read_bytes(), (R / "listas" / p.name).read_bytes(), p.name)
            self.assertEqual(le(T / "cenas.json"), [c for c in le(R / "cenas.json") if c["filme"] == "colo"])
            self.assertEqual(le(T / "corte-colo.json"), le(R / "corte-colo.json"))
            uc = le(T / "cartao.json")["UC"]; self.assertEqual({**uc, "cor": tuple(uc["cor"])}, telas.CARTAO["UC"])

    def test_passa_na_conferencia(self): self.assertEqual(contrato.valida(EXEMPLO, 93), [])


class Conferencia(unittest.TestCase):
    """Cada erro comum da IA tem de voltar com o nome da cena e o conserto."""
    def erro(self, muda, trecho, alvo=93):
        F = copy.deepcopy(EXEMPLO); muda(F); E = contrato.valida(F, alvo); self.assertTrue(any(trecho in e for e in E), f"{trecho!r} não está em {E}")

    def test_erros(self):
        cena = lambda n, **k: (lambda F: F["cenas"][n - 1].update(k))
        self.erro(cena(4, frase={"ini": .4, "texto": "Quando eu pedia colo, ela nunca, nunca, em tempo algum, dizia não para mim."}), "C04: a frase não cabe")
        self.erro(cena(4, frase={"ini": 2.5, "texto": "Quando eu pedia colo, ela nunca dizia não."}), "C04: a frase tem 42 letras")
        self.erro(cena(5, quadro="Medium shot: {DORA31}, climbs."), "{DORA31} não está em pessoas")
        self.erro(cena(5, quadro="Medium shot: {DORA30, climbs."), "chave aberta")
        self.erro(cena(5, espelho="C09"), "C05: espelho é uma cena anterior")
        self.erro(cena(5, quadro="A mãe, tão forte, sobe a escada até lá em cima, com o menino no colo e a manta amarela já gasta."), "C05: quadro é em inglês")
        self.erro(cena(17, frase={"ini": .4, "texto": "Ele chorou."}), "o auge é só imagem")
        self.erro(cena(1, frase=None), "C01 precisa da frase")
        self.erro(cena(3, som="passarinho"), "C03: som é")
        self.erro(lambda F: F["cartao"].update(linhas=["Quem te carregou a vida inteira, todo santo dia, sem reclamar"]), "cartao.linhas")
        self.erro(lambda F: F["fichas"][1].update(de=["c-ninguem"]), "não é outra ficha")
        self.erro(lambda F: F["musica"].update(arquivo="hino.mp3"), "não está na lista de músicas")
        self.erro(lambda F: F["cenas"].pop(6), "em ordem, sem pular")
        self.erro(lambda F: F.pop("cenas"), "falta no JSON: cenas")
        self.erro(lambda F: F["cor"].update(rgb="amarelo"), "cor.rgb")
        self.erro(lambda F: F["cenas"][2].pop("tela"), "campo ausente ou de tipo errado")
        self.erro(lambda F: None, "o filme soma 93 s", alvo=60)

    def test_ordem_das_referencias(self):
        c = {"quadro": "{CAIO3} beside {DORA30|the same woman}", "espelho": "C04", "lugar": "c-alto"}
        self.assertEqual(contrato.refs(EXEMPLO, c), ["C04", "c-caio3", "c-dora30", "c-alto"])

    def test_contas_que_o_motor_acerta_sozinho(self):
        F = copy.deepcopy(EXEMPLO); F["cenas"][3].update(tela=3.2, frase={"ini": 1.2, "texto": "Quando eu pedia colo, ela nunca dizia não. Nem de noite."}); F["cenas"][15]["tela"] = 1.0
        for c in F["cenas"]: c["tela"] = round(c["tela"] * .85, 1)
        contrato.acerta(F, 93); self.assertEqual(contrato.valida(F, 93), []); self.assertEqual(F["cenas"][3]["frase"]["texto"], "Quando eu pedia colo, ela nunca dizia não.|Nem de noite."); self.assertEqual(contrato.acerta(copy.deepcopy(EXEMPLO), 93), EXEMPLO)

    def test_segundos_pedidos_cobrem_a_fusao(self):
        F = copy.deepcopy(EXEMPLO); F["cenas"][4].update(tela=5.0); F["cenas"][5].update(entra="funde")
        self.assertEqual(contrato.segundos(F)["C05"], 6)                  # 0,2 de folga + 5,0 na tela + 0,8 da fusão seguinte


if __name__ == "__main__": unittest.main()
