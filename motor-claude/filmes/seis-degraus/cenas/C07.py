from set import *
DUR = 5.6


def monta():
    e = Escritorio("tardinha", n=0); p = e.senta(lia()); e.tela.terminal([("> prepare tudo e", "eu"), ("  espere o meu ok", "eu"), ("pronto. confira.", "ela")], tam=.058); e.relogio.hora(18.2); r = Revisao(p)

    def quadro(t): r.anda(t, .1, 1.0); p.corpo_(frente=12); p.mao("e", (.10, .0, TAMPO + .055)); p.olha(CARIMBA + V((0, 0, .02))).pisca_em(t, 1.9, 4.0, sorri=.6); camera(**CAMERA_PERTO)
    return quadro
