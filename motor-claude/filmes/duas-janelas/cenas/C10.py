from set import *
DUR = 6.0


def monta():
    E = Escada(); a, b = rui(), nina(); c = Cursor(12, 2.0); d = degrau(5); b.em(d.x, .50, d.z, -34)

    def quadro(t):
        E.luz([1, 1, 1, 1, 1, .45 + .55 * rampa(t, 3.2, 4.2)]); k = limita((t - .5) / 2.4); sobe(a, 2, k); a.mao("d", None).mao("e", None)
        if k >= 1: a.pose_pernas()
        a.olha(degrau(5) + V((0, -.8, 1.4))).pisca_em(t, 1.6, 4.4, sorri=1); w = rampa(t, .8, 1.4); b.mao("d", V((d.x - .30, .30, d.z + .9)).lerp(V((d.x - .52, .02, d.z + 1.25 + .05 * math.sin(6 * t))), w), cotovelo=(.8, 0, -.6)).mao("e", None); b.olha(degrau(3).lerp(degrau(6), rampa(t, 3.4, 4.2)) + V((0, -.8, 1.3))).pisca_em(t, 2.1, 5.0, sorri=1); c.lig(1, t).em(degrau(6) + V((0, -.1, 0))); olha_escada(rampa(t, 0, 6) * .4)
    return quadro
