from set import *
DUR = 5.2


def monta():
    ceu("noite", estrelas=1.3, luz=1.1); H = campo(semente=1, fios=30000); painel((-.6, -2.6, .9), (0, 0, 1.45), 26, 1.0, (1, .70, .40)); painel((2.4, 2.4, 2.8), (0, 0, 1.5), 90, 1.2, (.5, .64, 1)); painel((-2.4, 2.4, 2.6), (0, 0, 1.5), 60, 1.2, (.5, .64, 1)); p, f = pai41(2), astronauta(False); z = H(0, 0); s = sorriso(p, 0)

    def quadro(t):
        sim = math.sin(math.pi * rampa(t, .7, 1.2)) + math.sin(math.pi * rampa(t, 1.25, 1.75)); v = rampa(t, 2.6, 3.8); p.em(-.40, 0, z, 46).corpo_(frente=3); p.mao("d", None).mao("e", None); p.olha(lado=mistura(26, -76, v), cima=-2 - 13 * sim - 6 * v).pisca_em(t, 2.5, 3.9, 4.6, triste=.6 + .4 * v); s(.7 * (1 - v)); f.em(.42, -.02, z, -52).corpo_(frente=3); f.mao("d", None).mao("e", None); f.olha((-.35, 0, 1.56)).pisca_em(t, 1.9, 4.3, triste=1); camera((.02, -2.55 + .04 * t, 1.52), (.0, 0, 1.44), 40, abertura=3.5, foco=(-.3, -.1, 1.55))
    return quadro
