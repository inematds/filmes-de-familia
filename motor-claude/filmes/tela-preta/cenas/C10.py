from set import *
DUR = 6.0


def monta():
    E = Escada(); p = osvaldo(); c = Cursor(10, 1.9)

    def quadro(t):
        E.luz([1, 1] + [rampa(t, 1.7 + .5 * k, 2.3 + .5 * k) for k in range(4)]); k = limita((t - .4) / 2.4); sobe(p, 2, k); p.mao("d", None).mao("e", None)
        if k >= 1: p.pose_pernas()
        p.olha(degrau(3).lerp(degrau(6), rampa(t, 2.8, 4.4)) + V((.6, -1, 1.4))).pisca_em(t, 1.5, 4.6, sorri=1); q = limita((t - 2.9) / 2.4) * 3; n = min(2, int(q)); u = degrau(3) + V((.38, -.15, 0)); a, b = (u if n == 0 else degrau(3 + n) + V((0, -.15, 0))), degrau(4 + n) + V((0, -.15, 0)); c.lig(1).pula(a, b, limita(q - n) if q < 3 else 1, .16); olha_escada(rampa(t, 0, 6) * .4)
    return quadro
