from set import *
DUR = 6.4


def monta():
    H = marte("marte_noite"); estrela((.24, .55, 1), raio=.36, forca=18); painel((-2.5, -6, 3), (0, 0, 1.2), 115, 3.5, (.70, .68, 1)); painel((3.5, 3, 3), (.5, 0, 1.2), 80, 1.5, (1, .52, .34)); f = astronauta(); K = Casa((-5.6, 9, H(-5.6, 9)), 2.0, 120); K.lig(1); A, B = Robo(), Robo(semente=2)

    def quadro(t):
        k = rampa(t, .5, 1.8); f.em(.10, 0, H(.1, 0), 140); f.mao("d", V((.15, .3, .95)).lerp(V((.50, .36, H(0, 0) + 1.66)), k), cotovelo=(.5, .3, -.9)).mao("e", None); f.olha(PONTO).pisca_em(t, 3.4)
        for r, x, y, g, a in ((A, -.95, -.10, 118, 2.0), (B, 1.10, -.05, 158, 2.6)): q = rampa(t, a, a + 1.1); r.em(x, y, H(x, y) + .02, g).mao("d", None).mao("e", None).olha(V((.1, 0, 1.45)).lerp(PONTO, q)).olhos_(t, 1, a - .1, 5.2)
        camera(**{**QUADRO_COXILHA, "pos": (0, -4.7 + .16 * t / DUR, 1.30)})
    return quadro
