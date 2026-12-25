from set import *
DUR = 4.6


def monta():
    Quarto("noite", parede=(.30, .24, .24), enche=34); r = Robo(); painel((-3.0, -1.4, 1.6), (-1.7, 1.2, .8), 16, .8, (.7, .8, 1))

    def quadro(t):
        r.em(-1.62, 1.18, 0, 34); k = rampa(t, .9, 2.0); r.mao("d", None).mao("e", None); r.olha(lado=16, cima=-3 + 2 * k, tomba=17 * k).olhos_(t, 1, .7, 3.0); camera((-.72 - .03 * t, -1.42 + .05 * t, 1.12), (-1.50, 1.2, .80), 42, abertura=2.8, foco=(-1.55, 1.05, .95))
    return quadro
