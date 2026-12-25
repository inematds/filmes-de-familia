from set import *
DUR = 6.2


def monta():
    E = Escada(); p = lia(); a = degrau(1); p.em(a.x, .45, a.z, 32); c = Cursor(12, 2.0)

    def quadro(t):
        E.luz([rampa(t, .4 + .62 * k, .95 + .62 * k) for k in range(6)]); k = limita((t - .5) / 3.6); p.corpo_(frente=-2 + respira(t)); p.mao("d", None).mao("e", None); p.olha(degrau(1).lerp(degrau(6), k) + V((0, -.6, .5))).pisca_em(t, 1.2, 4.9)
        c.lig(rampa(t, 4.0, 4.5), None).em(degrau(6) + V((0, -.2, 0))); z = rampa(t, 0, 6) * .5; olha_escada(z)
    return quadro
