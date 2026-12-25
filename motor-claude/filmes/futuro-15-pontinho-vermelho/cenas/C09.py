from set import *
DUR = 5.4


def monta():
    H = marte("marte_noite"); estrela((.24, .55, 1), raio=.36, forca=18); painel((-2.5, -6, 3), (0, 0, 1.2), 110, 3.5, (.70, .68, 1)); painel((3.5, 3, 3), (.5, 0, 1.2), 80, 1.5, (1, .52, .34)); f = astronauta(); K = Casa((-5.6, 9, H(-5.6, 9)), 2.0, 120); K.lig(1)

    def quadro(t): k = rampa(t, .9, 2.4); f.em(.55, -.05, H(.55, -.05), 150); f.mao("d", None).mao("e", None); f.olha(V((-1, 2.5, 1.2)).lerp(PONTO, k)).pisca_em(t, 1.0, 3.5); camera(**{**QUADRO_COXILHA, "pos": (0, -4.7 + .16 * t / DUR, 1.30)})
    return quadro
