from set import *
DUR = 4.4


def monta():
    Mesa("noite", janela=(-1.35, 1.62), pendura=False, enche=19, contra=24); a = avo46(1); B = Bolo(7, forca=30, pos=(.08, .06, .765))

    def quadro(t):
        k = rampa(t, .6, 1.5); v = rampa(t, 2.6, 3.4); senta_em(a, -.10, .74, .46, 6).corpo_(frente=6 + 18 * k - 14 * v); a.mao("d", (-.36, .22, .81), cotovelo=(.8, .2, -.7)).mao("e", (.40, .30, .81), cotovelo=(.8, .2, -.7)); a.olha((.08, .05, 1.02) if t < 2.6 else V((.08, .05, 1.02)).lerp(V((.6, -1.6, 1.4)), v), k=.6).rosto(pisca=max(.8 * rampa(t, 1.2, 1.5) * (1 - rampa(t, 2.2, 2.5)), 0), triste=.2 + .6 * v); B.lig(1 - rampa(t, 1.75, 2.05), t); camera((.05, -1.95 + .03 * t, 1.36), (.0, .35, 1.12), 40, abertura=3, foco=(0, .45, 1.25))
    return quadro
