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
        junta = rampa(t, .5, 2.6); desce = rampa(t, 2.6, 2.95); sobe = rampa(t, 3.1, 4.5); solta = rampa(t, 4.9, 5.5)
        senta_no_banco(p, LUGAR_FRESTA).corpo_(frente=13 - 4 * sobe + .4 * math.sin(t * 1.6))

        # a cabeça vem antes das mãos: a mão direita precisa saber onde está a boca
        p.olha(monte.lerp(V((-.05, -.60, 1.0)), sobe), k=.55).pisca_em(t, 1.7, 3.3, 4.75, triste=.8); ossos()
        boca = p.cabeca.matrix_world @ V((0, -p.R * 1.03, p.R * .36))

        w = d0.lerp(d1, junta).lerp(pega, desce)
        w = w.lerp(boca + V((-.068, -.020, -.050)), sobe) + V((0, -.04 * math.sin(math.pi * sobe), 0))
        w = w + V((-.03, -.03, -.09)) * solta                                    # no fim a mão baixa e o rosto fica livre
        p.mao("d", w, cotovelo=(mistura(.9, .8, sobe), mistura(.2, .1, sobe), mistura(.3, -.6, sobe)))
        p.mao("e", e0.lerp(e1, junta) + V((.05, .01, 0)) * sobe, cotovelo=(.9, .2, .3))

        # os farelos: espalhados, no montinho, na ponta dos dedos
        ossos(); ponta = p.bracos["d"][2].matrix_world @ V((0, 0, -.10))
        G.junta(junta, monte.lerp(ponta, rampa(t, 2.9, 3.1))).some(t > 4.65)

        F.vive(t); camera(**{**QUADRO_FRESTA, "pos": (-.20, -3.2 + .02 * t, 1.35)})
    return quadro
