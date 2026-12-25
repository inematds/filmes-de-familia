from set import *
DUR = 4.4


def monta():
    e = Escritorio(n=0, lampada_=6); e.tela.terminal([("", "eu")], tam=.13, luz=4)

    def quadro(t): e.tela.escreve(0, t % 1.0 < .68); z = rampa(t, 0, 4.4); camera(V((-.06, -.62, 1.24)).lerp(V((.02, -.50, 1.24)), z), (.36, .10, 1.20), 38, abertura=5, foco=(.40, .12, 1.2))
    return quadro
