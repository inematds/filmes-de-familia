from set import *
DUR = 5.8


def monta():
    E = Escada(); p, b = caio(), bia(); c = Cursor(12, 2.0); d = degrau(5)

    def quadro(t):
        E.luz([1, 1, 1, 1, 1, .35 + .65 * rampa(t, 1.2, 2.4)]); p.em(d.x - .28, .45, d.z, 14).corpo_(frente=respira(t)); b.em(d.x + .30, .40, d.z, 8).corpo_(frente=respira(t, 1)); m = V((d.x + .07, .22, d.z + .66)); p.mao("e", m).mao("d", None); b.mao("d", m).mao("e", None); r = rampa(t, 3.2, 4.0)
        p.olha((degrau(6) + V((0, -.6, .8))).lerp(V((d.x + .3, .1, d.z + 1.0)), r)).pisca_em(t, 1.4, 3.3, sorri=1); b.olha((degrau(6) + V((0, -.6, .6))).lerp(V((d.x - .28, .1, d.z + 1.6)), r)).pisca_em(t, 2.2, 4.4, sorri=1); c.lig(1, t).em(degrau(6) + V((0, -.1, 0))); olha_escada(rampa(t, 0, 6) * .4)
    return quadro
