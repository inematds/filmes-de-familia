from set import *
DUR = 4.8


def monta():
    ceu("noite", estrelas=1, luz=1.1); H = campo(semente=1, capim=(.15, .16, .075)); luar(1.6); painel((1.4, -4, 1.0), (-.4, -.6, 1.4), 62, 1.6, (.5, .64, 1)); P, L = porteira(H, lamp=40); p = pai(2); p.em(-.62, -.55, H(-.6, -.55), 40); O = bando(4, 3)

    def quadro(t):
        for k, o in enumerate(O): x = -.6 + 1.45 * k - 1.0 * t; o.em(x, -1.95, H(x, -1.95) - .12, -90).passo(t * 1.1 + k * .4)
        n = rampa(t, 3.5, 4.2); b = abs(math.sin(math.pi * .75 * t)) * (1 - n); p.mao("d", ("t", -.12 - .12 * n, -.50 + .2 * n, .50 - .10 * b - .30 * n), cotovelo=(.8, 0, -.8)); lampiao_na_mao(p, L, alvo=("t", .40, -.26, .22)); L.lig(1, t)
        p.olha((.2 - .5 * math.sin(2.3 * t), -2.4, .75) if t < 3.6 else (-1.25, -1.0, .95)).pisca_em(t, 1.5, 3.6, triste=.5 + .5 * n); camera((-.55, -4.35, 1.42), (-.72, -.6, 1.20), 50, abertura=3.2, foco=(-.7, -.8, 1.4))
    return quadro
