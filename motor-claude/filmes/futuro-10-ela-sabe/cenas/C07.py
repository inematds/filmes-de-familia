from set import *
DUR = 5.0


def monta():
    SalaFutura(enche=9, contra=12, janela=.85); O = Orbe(26, tam=1.5); painel((1.2, -.4, 2.0), (0, 0, 1.35), 5, .5, (.55, .65, 1))

    def quadro(t): k = 1 - rampa(t, 1.3, 3.6); O.em((0, 0, 1.36 - .05 * (1 - k)), t).lig(k, t); camera((-.10, -1.25 + .03 * t, 1.42), (.10, 0, 1.38), 42, abertura=2.8, foco=(0, -.08, 1.36))
    return quadro
