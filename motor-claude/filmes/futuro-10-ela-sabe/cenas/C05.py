from set import *
DUR = 5.8


def monta():
    SalaFutura(enche=26); G = [(pai36(), -.62, 0), (mae36(), 0, 1), (filha36(), .62, 2)]; O = [Orbe(5.5, tam=.85) for _ in G]

    def quadro(t):
        e = rampa(t, .7, 1.7); v = rampa(t, 1.6, 2.5)
        for (p, x, k), o in zip(G, O):
            senta_em(p, x, .34, SalaFutura.TOPO, -34 * v if k == 2 else 0).corpo_(frente=5); q = V((x + .02, -.20, (.44 + .92 * p.k) + (.0 if k < 2 else .06)))
            if k < 2: [p.mao(d, V((x + s * .12, -.02, .66)), cotovelo=(.8, .2, -.7)) for d, s in (("d", -1), ("e", 1))]; p.olha(q, k=.8).pisca_em(t, .9 + k * .8, 3.0 + k * .5); o.em(q, t, k * 2).lig(.95, t + k)
            else: q = q + V((.62 * e, .02, -.12 * e)); p.mao("e", V((x + .12, -.02, .66)).lerp(q + V((-.13, .06, -.02)), limita(e * 1.6) * (1 - rampa(t, 2.2, 3.0))), cotovelo=(.8, .2, -.6)).mao("d", V((x - .12, -.02, .66)).lerp(V((.26, .06, .74)), v), cotovelo=(.8, .2, -.7)); p.olha(lado=mistura(0, -42, v), cima=12 * v).pisca_em(t, 1.6, 4.2); o.em(q, t, 4).lig(.95 - .93 * rampa(t, 1.7, 2.6), t)
        camera((.24, -3.1 + .06 * t, 1.36), (.28, .3, 1.08), 38, abertura=4.5, foco=(.4, .2, 1.1))
    return quadro
