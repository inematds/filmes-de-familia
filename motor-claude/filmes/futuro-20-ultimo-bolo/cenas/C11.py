from set import *
DUR = 5.8


def monta():
    Mesa("cidade", futuro=True, janela=(-1.05, 1.60), pendura=False, parede=(.28, .22, .20), enche=22, contra=40); a, b = avo46(3), bisneta(); n = neto46(4); n.em(.62, 1.26, -.15, -22).corpo_(frente=10); n.mao("d", (.24, 1.02, 1.10), cotovelo=(.8, .3, -.6)).mao("e", None); sorriso(n, .8); B = Bolo(70, raio=.26, alto=.17, forca=50, pos=(.0, -.06, .765)); s = sorriso(a, 1); sorriso(b, 1); painel((1.8, -1.6, 2.2), (.2, .4, 1.1), 15, .8, (.80, .62, 1))

    def quadro(t): i = rampa(t, .3, .9) * (1 - rampa(t, 1.7, 2.3)); v = rampa(t, 2.4, 3.6); senta_em(a, -.16, .72, .46, 14 * v).corpo_(frente=5 + 14 * i + 7 * v, lado=9 * v); a.mao("d", (-.46, .26, .81), cotovelo=(.8, .2, -.7)).mao("e", V((.24, .36, .82)).lerp(V((.38, .66, 1.02)), v), cotovelo=(.8, .3, -.6)); a.olha(V((.0, -.1, 1.02)).lerp(V((.46, .44, 1.15)), v), k=.8).rosto(pisca=max(.7 * i, 1 - abs(t - 4.4) / .14, 0)); senta_em(b, .46, .56, .74, -18).corpo_(frente=6 + 14 * i); b.mao("d", (.30, .26, .82), cotovelo=(.8, .2, -.7)).mao("e", (.60, .26, .82), cotovelo=(.8, .2, -.7)); b.olha(V((.05, .0, 1.0)).lerp(V((-.02, .5, 1.36)), v), k=.85).rosto(pisca=max(.6 * i, 1 - abs(t - 3.9) / .14, 0), espanto=.5 * v); B.lig(1 - rampa(t, 1.1, 1.6), t); n.olha((.1, .5, 1.2), k=.8).pisca_em(t, 1.9, 4.8); camera((.12, -2.05 + .04 * t, 1.40), (.12, .35, 1.01), 40, abertura=3.2, foco=(.1, .42, 1.2))
    return quadro
