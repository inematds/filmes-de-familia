from set import *
DUR = 1.0


def monta():
    """A capa: o Alemão triste, as duas mãos sujas de graxa abertas na frente, e o lugar do título à direita."""
    ceu("tardinha"); portao(60); luzes("dourado", (0, 0, 1.3)); a = alemao38()
    painel((-1.1, -2.2, 1.7), (-.35, 0, 1.4), 60, .9, (1, .84, .66), sombra=False); painel((1.2, .9, 2.3), (-.3, 0, 1.6), 55, .5, (.65, .80, 1.0))

    def quadro(t):
        a.em(-.36, .1, 0, 14).corpo_(frente=6)
        a.mao("d", (-.475, -.40, 1.25), cotovelo=(.8, .1, -.8)).mao("e", (-.135, -.40, 1.25), cotovelo=(.8, .1, -.8))
        for d in "de":
            m = a.bracos[d][2]; q = a.tronco.matrix_world.to_quaternion().inverted(); ossos()
            z = V((0, -.10, -1)).normalized(); y = V((0, 1, 0)); y = (y - z * y.dot(z)).normalized(); x = y.cross(z); m.rotation_quaternion = q @ Matrix((x, y, z)).transposed().to_quaternion(); m.scale = (1.25,) * 3
        a.olha((-.42, -.75, 1.10), k=.55).rosto(triste=1); camera((.04, -1.95, 1.52), (.10, 0, 1.47), 40, abertura=4, foco=(-.42, -.2, 1.55))
    return quadro
