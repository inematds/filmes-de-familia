from set import *
DUR = 4.8


def monta():
    ceu("tempestade"); H = campo(cor=(.045, .06, .035), capim=(.075, .10, .045), semente=1, molhado=.7); sol((-.3, .7, .8), .8, (.6, .72, 1), 15)
    P, L = porteira(H, 82, 34); p = pai(1, molhado=.4); ch = Chuva((.6, 1.0, 0), 5200, 8, vento=.32, atras=-1.9)
    painel((-3, 5, 4), (1.2, 4, 1), 260, 3, (.5, .65, 1)); painel((-3, -4, 3), (.3, 0, 1), 45, 3, (.5, .65, 1)); raio = painel((6, 26, 16), (0, 0, 1), 0, 14, (.75, .85, 1))

    def quadro(t):
        y = .9 + 1.05 * t; x = 1.2 + .10 * y; p.em(x, y, H(x, y), 174).passo(t * .95).corpo_(frente=13, lado=2.5 * math.sin(6 * t)); p.mao("d", ("t", -.12, -.24, .52)); p.mao("e", ("t", .14, -.24, .46)); p.olha(cima=-8)
        L.em(P.gancho); L.raiz.rotation_euler = (.05 * math.sin(5 * t), .16 * math.sin(4.2 * t), 0); L.lig(1, t); ch.anda(t)
        raio.data.energy = 9000 * (max(0, 1 - abs(t - 2.6) * 7) + .7 * max(0, 1 - abs(t - 2.95) * 8)); camera((-.55, -3.1, 1.40), (.95, 1.2, 1.12), 38)
    return quadro
