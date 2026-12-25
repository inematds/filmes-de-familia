from set import *
DUR = 6.2


def monta():
    Mesa("cidade", futuro=True, janela=(-1.35, 1.62), pendura=False, parede=(.28, .22, .20), enche=20, contra=36); a, b = avo46(3), bisneta(); n = neto46(4); n.em(.62, 1.26, -.15, -22).corpo_(frente=10); n.mao("d", (.24, 1.02, 1.10), cotovelo=(.8, .3, -.6)).mao("e", None); sorriso(n, .8); B = Bolo(70, raio=.26, alto=.17, forca=50, pos=(.0, -.06, .765)); s = sorriso(a, 0); sb = sorriso(b, 1)

    def quadro(t): i = rampa(t, .6, 1.8); v = rampa(t, 1.9, 2.9); senta_em(a, -.16, .72, .46, 6 * v).corpo_(frente=mistura(8, 0, i) + 5 * v); a.mao("d", (-.46, .26, .81), cotovelo=(.8, .2, -.7)).mao("e", V((.22, .32, .82)).lerp(V((.34, .52, 1.0)), v), cotovelo=(.8, .3, -.6)); a.olha(V((.0, -.1, 1.05)).lerp(V((.62, .30, 1.15)), v), k=.95).pisca_em(t, 2.3, 4.3, espanto=.6 * i * (1 - v), triste=.7 * v); s(rampa(t, 3.8, 5.0)); senta_em(b, .46, .56, .74, -18).corpo_(frente=6); b.mao("d", (.30, .26, .82), cotovelo=(.8, .2, -.7)).mao("e", (.60, .26, .82), cotovelo=(.8, .2, -.7)); b.olha(V((.05, .0, 1.0)).lerp(V((-.12, .5, 1.36)), rampa(t, 3.2, 4.1)), k=.85).pisca_em(t, 1.5, 3.3, 5.3); B.lig(1, t); n.olha((.1, .5, 1.2), k=.8).pisca_em(t, 1.9, 4.8); camera((.12, -2.05 + .04 * t, 1.40), (.12, .35, 1.01), 40, abertura=3.2, foco=(.1, .42, 1.2))
    return quadro
