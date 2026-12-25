from set import *
DUR = 1.0


def monta():
    ceu("noite", luz=.35); F = Fabrica(bracos=((-.4, 1.6), (1.4, 1.6), (3.1, 1.6)), caixas=8); p = pai28(); painel((-2.6, -3.4, 2.4), (-.9, -.9, 1.5), 130, 1.4, (1, .88, .74)); painel((1.6, 1.0, 2.8), (-1, -1, 1.5), 130, 1.0, (.45, .72, 1))

    def quadro(t):
        F.anda(2.2); p.em(-.62, -1.05, 0, 14).corpo_(frente=3); p.mao("d", None).mao("e", None); p.olha((-.2, -3.4, 1.5)).rosto(triste=1); camera((-.15, -3.35, 1.60), (.02, .1, 1.62), 40, abertura=4, foco=(-.6, -1.1, 1.6))
    return quadro
