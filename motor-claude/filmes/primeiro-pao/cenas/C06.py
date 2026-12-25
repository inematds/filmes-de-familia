from set import *
DUR = 5.8


def monta():
    """Do escuro do quarto, pela porta: a avó junta os farelos do tabuleiro vazio e leva à boca."""
    ceu("noite", estrelas=1, luz=.35); F = Fresta()
    p = avo(1, sentada=True); x0, y0, z0 = TABULEIRO_FRESTA
    T = tabuleiro(0); T.location = TABULEIRO_FRESTA
    G = Farelos((x0, y0 + .03, z0 + .012), n=52, larg=.36, fundo=.17)            # um pouco para trás: a borda da frente não tapa
    for o, _, _ in G.L: o.scale = (1.5, 1.5, 1.5)                                # para ler no celular
    monte = V((x0 + .01, y0 + .03, z0 + .013))
    d0, d1 = V((-.10, .21, .848)), V((.06, .22, .848))                           # pulso direito: começo e fim da varrida
    e0, e1 = V((.42, .21, .848)), V((.27, .22, .848))                            # pulso esquerdo, que ajuda do outro lado
    pega = V((.078, .215, .826))

    def quadro(t):
        junta = rampa(t, .5, 2.6); desce = rampa(t, 2.6, 2.95); sobe = rampa(t, 3.1, 4.4); abre = rampa(t, 3.7, 4.3); come = rampa(t, 4.5, 4.9)
        senta_no_banco(p, LUGAR_FRESTA).corpo_(frente=13 - 4 * sobe + .4 * math.sin(t * 1.6))

        # a cabeça vem antes das mãos: a mão direita precisa saber onde está a boca
        p.olha(monte.lerp(V((-.05, -.60, 1.0)), sobe), k=.55).pisca_em(t, 1.7, 3.3, 4.75, triste=.8)
        g = 1 + 2.2 * abre; p.boca.scale = (g, g, 1); ossos()                    # a boca se abre para receber os farelos
        boca = p.cabeca.matrix_world @ V((0, -p.R * 1.03, p.R * .36)); dentro = p.cabeca.matrix_world @ V((0, -p.R * .85, p.R * .36))

        w = d0.lerp(d1, junta).lerp(pega, desce)
        w = w.lerp(boca + V((-.082, -.035, -.066)), sobe) + V((0, -.04 * math.sin(math.pi * sobe), 0))    # a ponta dos dedos encosta na boca e fica até o fim
        p.mao("d", w, cotovelo=(mistura(.9, .8, sobe), mistura(.2, .1, sobe), mistura(.3, -.6, sobe)))
        p.mao("e", e0.lerp(e1, junta) + V((.05, .01, 0)) * sobe, cotovelo=(.9, .2, .3))

        # os farelos: espalhados, no montinho, na ponta dos dedos (do lado da câmera)
        ossos(); ponta = p.bracos["d"][2].matrix_world @ V((0, 0, -.10)) + V((0, -.018, .004)) * sobe
        G.junta(junta, monte.lerp(ponta, rampa(t, 2.9, 3.1)))
        for k, (o, _, _) in enumerate(G.L):                                      # dois terços entram na boca; o resto continua à vista nos dedos
            vai = k % 3 != 0
            if vai: o.location = o.location.lerp(dentro, come)
            o.hide_render = vai and come >= 1

        F.vive(t); camera(**{**QUADRO_FRESTA, "pos": (-.20, -3.2 + .02 * t, 1.35)})
    return quadro
