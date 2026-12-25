from set import *
DUR = 4.6


def monta():
    """Amanhece. A neta, de costas, leva o primeiro pão para a casa da avó, que tem a janela acesa."""
    ceu("madrugada"); E = Estrada(chuva=False); H = E.H
    n = neta(2); b = balaio(1); janela = E.pos_casa + V((0, 0, 1.4)); vel = .80

    def quadro(t):
        # ela já vem andando quando a imagem entra e segue pela direita da estrada, sem tapar a casa
        y = vel * t; x = meio_estrada(y) + .45; g = 180 - math.degrees(math.atan(.09 * math.cos(y * .10)))
        n.em(x, y, H(x, y), g).passo(t * vel, .75); a = n.balanco
        n.corpo_(frente=3, lado=2 * a)

        # braço direito dobrado, com a alça do balaio no antebraço; o esquerdo balança com o passo
        n.mao("d", ("t", -.46, -.27, .33), cotovelo=(.9, .1, -.5))
        n.mao("e", ("t", .29, -.03 - .13 * a, .06))
        n.olha(janela, k=.7).pisca_em(t, 1.6, 3.4, sorri=.5)

        ossos(); b.location = n.tronco.matrix_world @ V((-.46, -.13, .42))
        b.rotation_euler = (math.radians(2.5 * math.sin(4 * math.pi * t * vel - .6)), math.radians(2 * a), math.radians(g))

        E.vive(t); p = QUADRO_ESTRADA["pos"]
        camera(**{**QUADRO_ESTRADA, "pos": (p[0], p[1] + .05 * t, p[2]), "foco": (x, y, 1.2)})
    return quadro
