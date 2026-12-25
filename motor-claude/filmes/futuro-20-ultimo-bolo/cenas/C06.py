from set import *
DUR = 5.0


def monta():
    ceu("manha", luz=.9); H = campo(semente=7, onda=.9, cor=(.17, .19, .06), capim=(.28, .31, .10), fios=0); faixa([(-16, .3), (-6, .1), (0, 0), (6, .1), (16, .4)], H, 1.5, (.46, .33, .20)); tufos(H, 130, (-9, 9, -3.4, 12), cor=(.24, .28, .09), alto=.24, evita=lambda x, y: abs(y - .1) < 1.05); sol((-.6, -.6, .55), 4.4, (1, .86, .64), 1); painel((2, -6, 2.6), (0, 0, 1), 80, 3, (.8, .88, 1)); arvore(-9, 15, H(-9, 15), 5); arvore(10, 17, H(10, 17), 5.4); nuvens(7, cor=(.95, .88, .82)); a, n = avo46(1), neto46(3); sorriso(a, 1)

    def quadro(t): x = -.35 + .62 * t; a.em(x, .05, H(x, .05) + .03, 86).passo(t * 1.15, 1.1).corpo_(frente=7); a.mao("d", ("t", -.27, -.22 * math.sin(t * 7), -.02)).mao("e", ("t", .27, .22 * math.sin(t * 7), -.02)); a.olha(lado=-10, cima=2).pisca_em(t, 1.4, 3.6); y = -1.75 + .50 * t; n.em(y, .12, H(y, .12) + .03, 86).passo(t * .80, .8).corpo_(frente=24 + 3 * math.sin(t * 5)); n.mao("d", ("t", -.25, -.16, -.04)).mao("e", ("t", .26, -.12, -.04)); n.olha((x, .05, 1.4)).pisca_em(t, 2.2, 4.1, triste=.8); camera((.35 + .30 * t, -4.6, 1.30), (.05 + .30 * t, 0, 1.10), 34)
    return quadro
