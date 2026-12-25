from set import *
DUR = 4.6


def monta():
    Mesa("cidade", futuro=True, janela=(-1.35, 1.62), pendura=False, parede=(.28, .22, .20), enche=26, contra=30); a, n = avo46(1), neto46(3); B = Bolo(15, forca=34, pos=(.08, .12, .765)); sorriso(a, .8); s = sorriso(n, 0)

    def quadro(t): k = rampa(t, .6, 1.3); b = math.sin(math.pi * 2.0 * (t - 1.3)) * rampa(t, 1.3, 1.5) * (1 - rampa(t, 2.9, 3.2)); senta_em(a, -.26, .74, .46, 8).corpo_(frente=4); a.mao("d", V((-.46, .24, .81)).lerp(V((-.52, .34, 1.42 + .05 * b)), k), cotovelo=(.9, .1, -.6)).mao("e", (.0, .32, .81), cotovelo=(.8, .2, -.7)); a.olha(V((.1, .1, .95)).lerp(V((.5, .3, 1.5)), k), k=.8).pisca_em(t, 1.2, 3.4, espanto=.6); senta_em(n, .50, .80, .46, -14).corpo_(frente=4); n.mao("d", (.32, .34, .81), cotovelo=(.8, .2, -.7)).mao("e", (.68, .34, .81), cotovelo=(.8, .2, -.7)); r = rampa(t, 2.0, 2.7); n.olha(V((.1, .1, .95)).lerp(V((-.2, .55, 1.4)), rampa(t, .9, 1.7)), tomba=-8 * r).rosto(pisca=.7 * r); s(r); B.lig(1, t); camera(**quadro_mesa(t / DUR, .45))
    return quadro
