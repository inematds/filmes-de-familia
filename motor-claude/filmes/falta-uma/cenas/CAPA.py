from set import *
DUR = 1.0


def monta():
    """A capa: o rosto do pai, o lampião aceso e o lugar do título no alto, à direita."""
    ceu("noite", estrelas=1, luz=1.2); H = campo(semente=1); luar(2.2); painel((-1.6, -2.6, 1.9), (0, 0, 1.6), 34, 1.2, (.75, .82, 1)); p = pai(2); z = H(0, 0); p.em(0, 0, z, 24)
    L = Lampiao(46, tam=1.5); ovelhas = bando(3, 5)
    for o, (x, y, g) in zip(ovelhas, ((1.55, 1.6, 10), (2.5, 2.2, -14), (3.3, 1.5, -30))): o.em(x, y, H(x, y), g)

    def quadro(t):
        p.mao("e", (.46, -.52, z + 1.40), cotovelo=(.9, .1, -.6)).mao("d", None); L.em((.46, -.52, z + 1.37)); L.lig(1, t); p.olha((.75, -1.6, z + 1.52)).rosto(triste=1); camera((.30, -2.05, z + 1.47), (.42, 0, z + 1.50), 40, abertura=3.5, foco=(0, -.2, z + 1.6))
    return quadro
