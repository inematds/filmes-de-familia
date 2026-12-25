from set import *
DUR = 4.8


def monta():
    Mesa("noite", janela=(-1.35, 1.62), pendura=False, parede=(.24, .20, .20), enche=17, contra=20); a, n = avo46(2), neto46(2); B = Bolo(7, forca=13, pos=(.08, .12, .765))

    def quadro(t):
        senta_em(a, -.26, .76, .46, 10).corpo_(frente=31 + .8 * math.sin(t * 1.5)); a.mao("d", (-.46, .26, .81), cotovelo=(.8, .2, -.7)).mao("e", (.02, .30, .81), cotovelo=(.8, .2, -.7)); a.olha((.0, .0, .80), k=.7).rosto(pisca=.45 + .55 * max(0, 1 - abs(t - 2.4) / .2), triste=1); k = rampa(t, .8, 1.9); senta_em(n, .46, .72, .54, -14).corpo_(frente=6); n.mao("d", V((.30, .30, .81)).lerp(V((.09, .28, .85)), rampa(t, 1.9, 2.9)), cotovelo=(.8, .2, -.7)).mao("e", (.62, .30, .81), cotovelo=(.8, .2, -.7)); n.olha(V((.1, .1, .95)).lerp(V((-.2, .55, 1.25)), k), k=.85).pisca_em(t, 1.0, 3.6, triste=1); B.lig(1, t); camera(**quadro_mesa(t / DUR, .55))
    return quadro
