from set import *
DUR = 1


def monta():
    """A capa: pai e filha à mesa; a parte de baixo recebe o título."""
    J = Jantar(); b, p = bia(), caio(); b.em(*J.FILHA[:2], 0, J.FILHA[2]); b.senta(.74); p.em(*J.PAI[:2], 0, J.PAI[2]); p.senta(.50)

    def quadro(t): b.corpo_(frente=5); b.mao("d", (-.72, -.02, .80)).mao("e", (-.18, -.06, .82)); b.olha((.5, -.5, 1.3)).rosto(sorri=1); p.corpo_(frente=11); p.mao("d", (.10, -.06, .81)).mao("e", (.76, -.04, .80)); p.olha((-.6, -.3, 1.15)).rosto(sorri=1); camera((0, -2.65, 1.35), (0, .10, .90), 34, abertura=6, foco=(0, .2, 1.1))
    return quadro
