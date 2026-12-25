from set import *
DUR = 1.0


def monta():
    """A capa: a avó mostra meio pão à luz do lampião; o prato dela está vazio."""
    ceu("noite", estrelas=1, forca=1.5, luz=.5); K = Cozinha(forno=1, pratos=("avo",)) if "avo" in PRATOS else Cozinha(forno=1)
    painel((-.9, -1.7, 1.6), (-.5, .4, 1.3), 26, .8, (1, .80, .58)); a = avo(1); P = pao(1.25)

    def quadro(t):
        x, y = SERVE[:2]; a.em(x, y, 0, 14).corpo_(frente=8, abaixa=.06); P.location = (x + .13, y - .40, 1.13); P.rotation_euler = (math.radians(28), 0, .2)
        a.mao("d", (x - .02, y - .40, 1.15), cotovelo=(.6, .2, -.7)).mao("e", (x + .28, y - .38, 1.15), cotovelo=(.6, .2, -.7)); a.olha((x + .5, y - 1.5, 1.25), k=.7).rosto(triste=.9, sorri=.6)
        K.vive(t); camera((x + .42, y - 1.75, 1.40), (x + .46, y, 1.24), 38, abertura=3.5, foco=(x, y - .15, 1.4))
    return quadro
