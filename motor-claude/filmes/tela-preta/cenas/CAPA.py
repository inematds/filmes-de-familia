from set import *
DUR = 1


def monta():
    """A capa: a tela preta grande, que recebe o título, e o Osvaldo de olhos arregalados com o cursor na mesa."""
    e = Escritorio(n=30, lampada_=12); p = e.senta(osvaldo()); e.tela.terminal([("", "eu")], tam=.05, luz=6); c = Cursor(8, 1.3)
    e.tela.raiz.scale = (1.45,) * 3; e.tela.raiz.location = (.72, .25, TAMPO)

    def quadro(t): e.papeis.fluxo(5, voa=0); e.tela.escreve(0, False); p.corpo_(frente=-4); p.mao("d", (-.64, .0, 1.12)).mao("e", (-.02, .02, 1.12)); p.olha((-.1, -2, 1.15)).rosto(espanto=1, sorri=.5); c.lig(1).em((-.12, -.26, TAMPO)); camera((.16, -2.25, 1.45), (.20, .20, 1.16), 38, abertura=5, foco=(-.3, .3, 1.2))
    return quadro
