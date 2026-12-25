from set import *
DUR = 5.2


def monta():
    """A avó pousa a segunda metade do último pão no prato da menina; os netos comem e o prato dela fica vazio. A C04 repete este quadro."""
    ceu("noite", estrelas=1); K = Cozinha(forno=0, lamp=22, enche=55, contra=24, pratos=("menina", "menino", "avo"))
    a, f, g = avo(1), neta(1, sentada=True), neto(1)
    pf, pg = meio_pao(1), meio_pao(-1)
    B = balaio(0); B.location = (1.85, 1.70, ALCA); B.rotation_euler = (0, 0, .35)                    # vazio no chão, à direita da mesa
    painel((1.6, -.1, 1.9), (1.85, 1.70, .1), 8, .6, (1, .62, .34), sombra=False)                      # só para o balaio não sumir no escuro

    sobe = V((0, 0, .013)); prato_f, prato_g = V(PRATOS["menina"]) + sobe, V(PRATOS["menino"]) + sobe
    oferta = V((-.20, .34, .98)); boca_f, boca_g = V((.05, .34, .965)), V((.61, .375, .885))           # logo abaixo da boca: o rosto fica livre
    vazio = V((-.30, -.24, .79)); pega_avo = V((-.07, .03, .13))

    def poe(m, lado, c, giro):
        """Pousa o centro da metade em c (a origem da peça fica no corte)."""
        r = math.radians(giro); m.location = (c.x - lado * .055 * math.cos(r), c.y - lado * .055 * math.sin(r), c.z); m.rotation_euler = (0, 0, r)

    def quadro(t):
        serve, solta = rampa(t, .2, 1.5), rampa(t, 1.65, 2.7)
        pega, come_f, come_g = rampa(t, 1.8, 2.35), rampa(t, 2.45, 3.45), rampa(t, 2.25, 3.25)

        # o caminho do pão: mão da avó -> prato -> boca da menina
        cf = oferta.lerp(prato_f, serve).lerp(boca_f, come_f) + V((0, 0, .010 * abs(math.sin(math.pi * 1.2 * t)) * come_f))
        cg = prato_g.lerp(boca_g, come_g) + V((0, 0, .010 * abs(math.sin(math.pi * 1.4 * t + .8)) * come_g))
        poe(pf, 1, cf, 65); poe(pg, -1, cg, -115)

        # a avó serve, solta o pão e recolhe as mãos no avental
        a.em(SERVE[0], SERVE[1], 0, SERVE[2]); a.corpo_(frente=mistura(22, 9, solta) + .4 * math.sin(t * 1.6)); ossos()
        colo = a.tronco.matrix_world @ V((-.04, -.26, .23)); m = oferta.lerp(prato_f, serve) + pega_avo
        m = m.lerp(colo, solta) + V((0, 0, .05 * math.sin(math.pi * solta)))
        a.mao("e", ("t", .05, -.25, .22)); a.mao("d", m)
        a.olha(oferta.lerp(prato_f, serve).lerp(V((.30, .10, 1.0)), solta), k=mistura(.4, .55, solta))
        a.pisca_em(t, 1.7, 3.9, triste=.45 + .2 * solta, sorri=.7 * solta)

        # a menina espera com as mãos na mesa, pega a metade dela e, comendo, olha o prato vazio da avó
        senta_no_banco(f, LUGAR_MENINA); f.corpo_(frente=8)
        for d, x in (("d", -1), ("e", 1)):
            f.mao(d, V((-.03 + x * .14, .39, .80)).lerp(cf + V((x * .09, .035, .03)), pega), cotovelo=(.6, .2, -.7))
        f.olha(cf.lerp(vazio, rampa(t, 3.6, 4.3)), k=.6).pisca_em(t, .9, 2.4, 4.4, triste=.35 + .35 * rampa(t, 3.6, 4.3))

        # o menino já está com as mãos na metade dele e come junto com a irmã
        senta_no_banco(g, LUGAR_MENINO); g.corpo_(frente=8)
        for d, x in (("d", -1), ("e", 1)):
            g.mao(d, cg + V((x * .08, .04, .028)), cotovelo=(.6, .2, -.7))
        g.olha(cg, k=.4).pisca_em(t, 1.3, 3.4, 4.7, sorri=.8 * come_g)

        K.vive(t); camera(**quadro_mesa(0))
    return quadro
