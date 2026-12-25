from set import *
DUR = 1


def monta():
    """A capa: Lia no alto da escada, com o céu livre à esquerda para o título."""
    E = Escada(); p = lia(); a = degrau(5); C = [Cursor(9, 2.0, k) for k in range(6)]

    def quadro(t):
        E.luz([1] * 6); p.em(a.x, .50, a.z, -30); p.mao("d", None).mao("e", None); p.olha((-1.5, -5, 3)).rosto(sorri=1); [c.lig(1).em(degrau(j + 1) + V((.40, -.1, 0))) for j, c in enumerate(C)]; camera((.35, -11.6, 2.6), (.35, .4, 2.50), 45)
    return quadro
