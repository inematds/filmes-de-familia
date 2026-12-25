from set import *
DUR = 4.6


def monta():
    ceu("tardinha"); nuvens(cor=(.75, .42, .32)); H = campo(semente=1); sol((-.35, -.75, .38), 2.6, (1, .58, .32), 3); painel((2, -3, 2.4), (-.4, -.6, 1.2), 50, 2, (1, .8, .65))
    P, L = porteira(H); p, f = pai(1), filho(1); p.em(-.62, -.55, H(-.6, -.55), 40); z = H(-1.2, -.95)
    caixa((.5, .4, .42), feltro(MADEIRA, var=.3), None, (-1.22, -.95, z + .2), .03); f.em(-1.22, -.95, z + .41, 36); O = bando(8, 3)

    def quadro(t):
        for k, o in enumerate(O): x = 1.45 * k - 1.0 * t; o.em(x, -1.95, H(x, -1.95) - .12, -90).passo(t * 1.1 + k * .4)
        conta(p, t, .8); lampiao_na_mao(p, L, alvo=("t", .40, -.26, .22)); L.lig(1, t); a = -.24 * math.sin(math.pi * .8 * t)
        p.olha((.2 + a, -2.4, .75)).pisca_em(t, 1.7, 3.6)
        f.mao("d", ("t", -.10, -.44, .46 - .08 * abs(math.sin(math.pi * .8 * t - .35))), cotovelo=(.8, 0, -.8)); f.olha((.1 + a, -2.4, .7) if t < 2.9 else (-.55, -.7, 1.65)).pisca_em(t, .9, 2.9, sorri=1)
        camera((-.55, -4.35, 1.42), (-.72, -.6, 1.20), 50, abertura=3.2, foco=(-.7, -.8, 1.4))
    return quadro
