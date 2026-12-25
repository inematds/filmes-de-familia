from set import *
DUR = 6.2


def monta():
    """A avó estende metade do pão; a neta sorri e faz que não. Mesmo quadro da C12."""
    ceu("manha", forca=.8, luz=.4)
    K = Cozinha(forno=1, lamp=20, enche=75, contra=24, pratos=("menina",))
    a, n, i = avo(2), neta(2), neto(2)
    dela, dada = meio_pao(1), meio_pao(-1)                  # juntas, são o pão inteiro da C12

    # cantos da boca da neta: sobem quando ela sorri
    R = n.R; mb = feltro([q * .45 for q in MORENA])
    cantos = [(capsula(R * .022, R * .16, mb, n.cabeca, R * .016, amassa=0), x) for x in (-1, 1)]

    def sorriso(k):
        for o, x in cantos:
            aponta(o, V((x * R * .09, -R * .905, R * .40)), V((x * R * .23, -R * .865, R * (.40 + .10 * k))))
            o.scale = (1, 1, .05 + .95 * k)

    def pousa(o, p, d, lado, ang):
        """Põe a metade em cima da palma, com o miolo virado para a câmera."""
        g = math.radians(ang); c = V((math.cos(g), math.sin(g), 0)) * (.055 * lado)
        o.location = p.ponto_mao(d) - c + V((0, 0, .018)); o.rotation_euler = (0, 0, g)

    ROSTO_NETA, ROSTO_AVO = V((-.44, .52, 1.57)), V((.08, .43, 1.25))

    def quadro(t):
        K.vive(t)
        of = rampa(t, .5, 1.8)                              # a avó oferece
        nao = rampa(t, 2.1, 2.5) * (1 - rampa(t, 4.3, 4.9)) # a neta recusa
        ri = rampa(t, 1.7, 2.4)
        cede = rampa(t, 4.8, 5.7)                           # a mão da avó descansa um pouco
        ar = math.sin(t * 1.9)

        # a avó, no lugar que era da menina
        senta_no_banco(a, LUGAR_MENINA)
        a.corpo_(frente=12 + .4 * ar, torce=-6 - 8 * of)
        m = V((-.03, .25, .91)).lerp(V((-.26, .27, 1.15)), of) + V((.015, 0, -.025)) * cede
        a.mao("d", m, cotovelo=(.7, .2, -.8))
        a.mao("e", V((.15, .25, .91)).lerp(V((.17, .25, .90)), of), cotovelo=(.7, .2, -.8))
        a.olha(V((.03, .24, .95)).lerp(ROSTO_NETA, rampa(t, .3, 1.3)), k=.6)
        a.pisca_em(t, 2.0, 4.7, triste=.45)
        pousa(dada, a, "d", -1, -25 - 25 * of)
        pousa(dela, a, "e", 1, 25 + 15 * of)

        # a neta, de pé no lugar de quem serve
        n.em(SERVE[0], SERVE[1], 0, 40)
        n.corpo_(frente=10 + .4 * math.sin(t * 1.7 + 1))
        n.mao("d", ("t", -.05, -.24, .17), cotovelo=(.8, .2, -.7))
        n.mao("e", ("t", .06, -.25, .15), cotovelo=(.8, .2, -.7))
        n.olha(lado=14 + 15 * nao * math.sin(2 * math.pi * (t - 2.1) / 1.4), cima=-15, tomba=3 * ri)
        n.pisca_em(t, 1.2, 3.5, 5.4, triste=.35 * ri)
        sorriso(ri)

        # o irmão, quieto, olha para as duas
        senta_no_banco(i, LUGAR_MENINO)
        i.corpo_(frente=7 + .4 * math.sin(t * 1.8 + 2))
        i.mao("d", (.51, .29, .825), cotovelo=(.7, .2, -.8))
        i.mao("e", (.74, .29, .825), cotovelo=(.7, .2, -.8))
        i.olha(ROSTO_AVO.lerp(ROSTO_NETA, rampa(t, 1.9, 2.9)), k=.6)
        i.pisca_em(t, .9, 3.0, 5.0, triste=.3)

        camera(**quadro_mesa(.28 * suave(t / DUR)))
    return quadro
