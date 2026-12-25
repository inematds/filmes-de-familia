from set import *
DUR = 5.6


def monta():
    Quarto("manha", cor=(.10, .17, .34), abajur=False, porta=.15); p, f = pai28(False), filho28(); cadeira((.10, .92, 0), 0)

    def quadro(t):
        a = rampa(t, .9, 1.6); v = rampa(t, 1.9, 2.9); deita_na_cama(f, .06, -.06, .66).olha(lado=mistura(52, 12, v), cima=mistura(-14, -30, v)); f.rosto(pisca=max(1 - a, *(1 - abs(t - i) / .14 for i in (2.0, 3.2)), 0), espanto=v); f.mao("d", None).mao("e", None)
        senta_em(p, .10, .86, .46, 24).corpo_(frente=14); p.mao("d", (.16, .36, .82), cotovelo=(.8, .2, -.7)).mao("e", (.42, .30, .82), cotovelo=(.8, .2, -.7)); p.olha((1.05, .0, .78), k=.85).pisca_em(t, 2.6, 4.4, triste=.5 * (1 - v)); camera(**quadro_quarto(t / DUR))
    return quadro
