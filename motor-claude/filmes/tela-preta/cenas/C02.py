from set import *
DUR = 4.8


def monta():
    E = Escada(); p = osvaldo(); a = degrau(2)

    def quadro(t): E.luz([1, 1, 0, 0, 0, 0]); p.em(a.x, .45, a.z, 34).corpo_(frente=respira(t)); p.mao("d", None).mao("e", None); p.olha(degrau(2).lerp(degrau(5), rampa(t, .8, 2.4)) + V((.3, -.8, 1.2))).pisca_em(t, .7, 2.6, 4.1, triste=.6); olha_escada(rampa(t, 0, 4.8) * .5)
    return quadro
