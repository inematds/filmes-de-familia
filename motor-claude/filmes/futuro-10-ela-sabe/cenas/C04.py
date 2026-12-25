from set import *
DUR = 5.0


def monta():
    SalaFutura(); G = [(pai36(), -.62, 0), (mae36(), 0, 1), (filha36(), .62, 2)]; O = [Orbe(5.5, tam=.85) for _ in G]

    def quadro(t):
        for (p, x, k), o in zip(G, O): senta_em(p, x, .34, SalaFutura.TOPO).corpo_(frente=5 + .5 * math.sin(t * 1.6 + k)); [p.mao(d, V((x + s * .12, -.02, .66)), cotovelo=(.8, .2, -.7)) for d, s in (("d", -1), ("e", 1))]; q = V((x + .02, -.20, (.44 + .92 * p.k) + (.0 if k < 2 else .06))); p.olha(q, k=.8).pisca_em(t, .9 + k * .8, 3.0 + k * .5); o.em(q, t, k * 2).lig(.95, t + k)
        camera((0, -3.5 + .08 * t, 1.38), (.08, .3, 1.08), 36, abertura=4.5, foco=(0, .2, 1.1))
    return quadro
