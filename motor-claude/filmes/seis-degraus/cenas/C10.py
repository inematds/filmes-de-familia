from set import *
DUR = 5.8


def monta():
    E = Escada(); p = lia(); C = [Cursor(8, 1.7, k) for k in range(6)]

    def quadro(t):
        E.luz([1] * 6); k = limita((t - .5) / 2.6); sobe(p, 5, k); ch = rampa(t, 3.1, 3.9)
        if k >= 1: a = degrau(6); p.em(a.x, .55, a.z, mistura(70, -28, ch)); p.pose_pernas(); p.corpo_(frente=respira(t), abaixa=0)
        p.mao("d", None).mao("e", None); p.olha(degrau(6) + V((1.2, -.5, 1.5)) if ch < .3 else (-2, -5, 2.0)).pisca_em(t, 3.2, 5.0, sorri=1)
        for j, c in enumerate(C): a = degrau(j + 1); c.lig(1).em(a + V((-.40, -.05, .10 * abs(math.sin(3.6 * t - j * .7)))))
        z = rampa(t, 0, 5.8) * .7; olha_escada(z)
    return quadro
