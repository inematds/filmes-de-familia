from set import *
DUR = 5.6


def monta():
    ceu("manha"); nuvens(cor=(.9, .78, .68)); H = campo(semente=1); sol((.8, .6, .32), 3.2, (1, .74, .48), 3); painel((-3, -5, 3), (.8, 0, 1), 110, 4, (.8, .88, 1)); P, L = porteira(H, 82, 0); L.lig(0)
    arvore(-9, 13, H(-9, 13)); arvore(12, 20, H(12, 20), 5.5, semente=4); p, f = pai(2), filho(3); M = mala(); p.em(2.5, -.62, H(2.5, -.6), 214)

    def quadro(t):
        x, y = 1.15, -.4 + .92 * t; vira = rampa(t, 3.0, 3.6) * (1 - rampa(t, 4.4, 5.0)); f.em(x, y, H(x, y) + .02, 180).passo(t * .95); f.mao("d", ("t", -.31, .0, -.06)).mao("e", None)
        M.location = f.ponto_mao("d"); M.rotation_euler = (.05 * math.sin(6 * t), 0, math.pi / 2); f.olha(lado=70 * vira, cima=2); g = rampa(t, 3.0, 3.8)
        p.mao("d", ("t", -.36, -.30, .34)).mao("e", ("t", .16 + .04 * math.sin(6 * t) * g, -.34, .10 + .60 * g), cotovelo=(.9, .1, -.5)); p.olha((x, y, 1.5)).pisca_em(t, 2, triste=1); camera((.55, -4.7, 1.55), (1.25, 1.0, 1.10), 36)
    return quadro
