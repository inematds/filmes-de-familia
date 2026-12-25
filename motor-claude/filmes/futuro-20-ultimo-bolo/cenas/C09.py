from set import *
DUR = 5.6


def monta():
    Mesa("cidade", futuro=True, janela=(-1.35, 1.62), pendura=False, parede=(.28, .22, .20), enche=22, contra=34); a, n, b = avo46(3), neto46(4), bisneta(); B = Bolo(70, raio=.26, alto=.17, forca=62, pos=(.02, .02, .765)); sorriso(n, .8); sorriso(b, 1); s = sorriso(a, .3)

    def quadro(t): senta_em(a, -.08, .84, .46, 0).corpo_(frente=11); a.mao("d", (-.42, .36, .81), cotovelo=(.8, .2, -.7)).mao("e", (.30, .40, .81), cotovelo=(.8, .2, -.7)); a.olha((.02, .0, 1.05), k=.55).pisca_em(t, 1.8, 4.0, espanto=.7 * rampa(t, .6, 1.4)); n.em(.60, 1.28, 0, -20).corpo_(frente=6); n.mao("d", (.18, .98, 1.12), cotovelo=(.8, .3, -.6)).mao("e", None); n.olha((-.05, .6, 1.3), k=.8).pisca_em(t, 2.6); senta_em(b, .62, .66, .70, -24).corpo_(frente=8); b.mao("d", (.44, .34, .82), cotovelo=(.8, .2, -.7)).mao("e", (.74, .34, .82), cotovelo=(.8, .2, -.7)); b.olha((.05, .0, 1.0), k=.8).pisca_em(t, 1.2, 3.4, espanto=1); B.lig(rampa(t, -.4, .8), t); camera(**quadro_mesa(t / DUR, .40))
    return quadro
