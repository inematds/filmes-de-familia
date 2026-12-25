from set import *
DUR = 1.0


def monta():
    SalaFutura(enche=30, janela=1.35); m = mae36(); O = Orbe(16, tam=1.5)

    def quadro(t): senta_em(m, -.45, .34, SalaFutura.TOPO).corpo_(frente=4); [m.mao(d, V((-.45 + s * .12, -.02, .66))) for d, s in (("d", -1), ("e", 1))]; m.olha((.05, -.25, 1.32)).rosto(triste=.7, espanto=.8); O.em((.08, -.22, 1.30), 0).lig(1); camera((.02, -1.95, 1.38), (.10, .3, 1.30), 40, abertura=3.5, foco=(-.4, .15, 1.35))
    return quadro
