from set import *
DUR = 4.6


def monta():
    """A mãe olha para a filha, que perguntou, e depois procura a resposta na luz. O lugar do pai fica fora do quadro."""
    SalaFutura(enche=30, janela=1.2); m, f = mae36(), filha36(); O = Orbe(9); q = V((.36, -.30, 1.50))

    def quadro(t):
        k = rampa(t, 1.5, 2.6); senta_em(m, 0, .34, SalaFutura.TOPO).corpo_(frente=4); [m.mao(d, V((s * .12, -.02, .66)), cotovelo=(.8, .2, -.7)) for d, s in (("d", -1), ("e", 1))]; m.olha(V((.62, .20, .98)).lerp(q, k)).pisca_em(t, .5, 1.5, 3.7, triste=.8, espanto=.9 - .4 * k)
        senta_em(f, .66, .34, SalaFutura.TOPO, -36).corpo_(frente=5); f.mao("d", (.30, .06, .74), cotovelo=(.8, .2, -.7)).mao("e", (.78, -.02, .66), cotovelo=(.8, .2, -.7)); f.olha((.02, .2, 1.34)).pisca_em(t, 1.1, 3.1); O.em(q, t).lig(1, t); camera((.36, -1.95, 1.40), (.36, .3, 1.24), 47, abertura=3.2, foco=(.1, .16, 1.35))
    return quadro
