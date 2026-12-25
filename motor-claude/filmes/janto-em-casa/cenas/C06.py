from set import *
DUR = 5.0


def monta():
    e = Escritorio("tardinha", n=0); p = e.senta(caio()); e.tela.terminal([("> prepare tudo e", "eu"), ("  espere o meu ok", "eu"), ("pronto. confira.", "ela")], tam=.060); e.relogio.hora(19.2); r = Revisao(p)

    def quadro(t): e.tela.escreve(9); r.anda(t); p.corpo_(frente=12); p.mao("e", (.10, .0, TAMPO + .055)); p.olha(CARIMBA + V((0, 0, .02))).pisca_em(t, 1.9, 4.0, sorri=.5); camera(**CAMERA_PERTO)
    return quadro
