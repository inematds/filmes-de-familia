from set import *
DUR = 5.2


def monta():
    """A neta tira o primeiro pão da fornada, põe sozinho no balaio da avó e diz que não aos fregueses."""
    ceu("madrugada", luz=.5); P = Padaria()
    p = neta(2); f1, f2 = fregues(1), fregues(2)

    # a fornada: o lugar da frente, à direita, é o do primeiro pão
    T = tabuleiro(0); T.location = TABULEIRO_BALCAO
    for k, (x, y) in enumerate(((-.155, -.085), (0, -.085), (-.155, .092), (0, .092), (.155, .092))):
        o = pao(.72, T, (x, y, .012), k + 2); o.rotation_euler = (0, 0, math.pi / 2 + .12 * math.sin(k * 5))
    pr = pao(.86, semente=1)

    # o balaio velho, com o pano alto para o pão aparecer acima da borda
    B = balaio(0); B.location = BALAIO_BALCAO
    bola(.165, feltro(CRU, var=.1), B, (0, 0, -ALCA + .125), (1, 1, .2), amassa=.06, semente=6)

    bx, by, bz = BALAIO_BALCAO; tx, ty, tz = TABULEIRO_BALCAO; fundo = bz - ALCA + .15
    A = V((tx + .155, ty - .09, tz + .012))            # no tabuleiro
    A1 = A + V((0, .01, .135))                         # sobe reto
    P1 = V((.15, .10, 1.17))                           # recua por cima da fornada
    P2 = V((.38, .20, 1.17))                           # atrás da alça
    B1 = V((bx, by, fundo + .06)); B2 = V((bx, by, fundo))      # passa por baixo da alça e pousa
    NA_ALCA = V((bx + .01, by + .045, bz + .035)); FREGUESES = V((.75, -1.10, 1.52)); LADO = V((.85, .52, 0))

    def caminho(t):
        q = A.lerp(A1, rampa(t, .65, 1.10))
        for alvo, a, b in ((P1, 1.0, 1.6), (P2, 1.45, 2.1), (B1, 2.0, 2.55), (B2, 2.5, 2.85)): q = q.lerp(alvo, rampa(t, a, b))
        return q

    def quadro(t):
        P.vive(t); q = caminho(t); vira = rampa(t, 1.1, 2.0); solta = rampa(t, 2.95, 3.45)
        pr.location = q; pr.rotation_euler = (0, 0, math.pi / 2 * (1 - vira))

        # a neta
        p.em(*PADEIRA[:2], 0, PADEIRA[2]); p.corpo_(frente=mistura(20, 8, rampa(t, 1.0, 1.9)) - 4 * solta + .4 * math.sin(t * 2))
        pega = q + V((0, .03, .115)).lerp(V((0, .085, .08)), vira)
        chega = pega + V((.05, .08, .10)) * (1 - rampa(t, 0, .6))
        p.mao("e", chega.lerp(NA_ALCA, solta), cotovelo=(.9, .1, -.25)); p.mao("d", (-.22, .24, 1.0), cotovelo=(.6, .3, -.7))

        # o olhar vai do pão aos fregueses, e a cabeça faz que não
        g = rampa(t, 2.75, 3.25); nao = math.sin(2 * math.pi * (t - 3.2) / .75) * rampa(t, 3.15, 3.4) * (1 - rampa(t, 4.4, 4.75))
        p.olha((q + V((0, 0, .05))).lerp(FREGUESES, g) + LADO * (.45 * nao), k=mistura(.5, 1, g))
        p.pisca_em(t, 1.2, 2.85, 4.75, sorri=.3 + .7 * rampa(t, 2.7, 3.3))

        # os fregueses esperam: seguem o pão e depois olham para ela
        olho = (q + V((0, 0, .05))).lerp(V((.05, .45, 1.58)), rampa(t, 2.9, 3.5))
        for n, (f, m) in enumerate(zip((f1, f2), MARCA_FREGUES)):
            f.em(m[0], m[1], 0, m[2]).corpo_(frente=2 + .5 * math.sin(t * 1.7 + 2 * n), lado=.6 * math.sin(t * 1.1 + n))
            f.mao("d", None).mao("e", None); f.olha(olho, k=.8).pisca_em(t, 1.7 + .8 * n, 4.1 + .3 * n)

        x, y, z = QUADRO_PADARIA["pos"]; camera(**{**QUADRO_PADARIA, "pos": (x + .006 * t, y + .025 * t, z)})
    return quadro
