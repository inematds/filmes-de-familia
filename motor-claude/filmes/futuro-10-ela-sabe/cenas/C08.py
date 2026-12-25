from set import *
DUR = 6.2


def monta():
    SalaFutura(enche=5, contra=22, janela=1.35); m, f = mae36(), filha36(); painel((2.0, -1.3, 2.2), (.1, .2, 1.1), 20, .8, (.56, .68, 1)); s = sorriso(m, 0)

    def quadro(t):
        k = rampa(t, 1.6, 2.7); v = rampa(t, 3.2, 4.3); senta_em(m, -.10, .34, SalaFutura.TOPO).corpo_(frente=mistura(10, 5, v)); m.mao("d", (-.20, -.08, .80), cotovelo=(.8, .2, -.7)).mao("e", (.06, -.10, .82), cotovelo=(.8, .2, -.7)); m.olha(lado=mistura(4, 36, v), cima=mistura(-34, -9, v)).pisca_em(t, 1.0, 3.1, 5.0, triste=1 - .4 * v); s(.6 * v)
        senta_em(f, .52, .30, SalaFutura.TOPO, -24).corpo_(frente=5); f.mao("d", V((.40, -.06, .72)).lerp(V((.10, -.12, .87)), k), cotovelo=(.7, .2, -.6)).mao("e", (.60, -.06, .66), cotovelo=(.8, .2, -.7)); f.olha((-.05, .2, 1.34)).pisca_em(t, 2.4, 4.6); camera((.46, -2.25 + .04 * t, 1.34), (.48, .3, 1.08), 50, abertura=3.2, foco=(.1, .15, 1.2))
    return quadro
