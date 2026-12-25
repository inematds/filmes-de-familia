from set import *
DUR = 5.0


def monta():
    """Espelho da C01: agora é a neta, aos 16, quem tira o tabuleiro do forno. A avó, no banco, olha e sorri."""
    ceu("noite", estrelas=1, luz=.35); K = Cozinha(forno=1); T = tabuleiro()
    n, a = neta16(), avo70(); R = a.R
    # os cantos do sorriso da avó: crescem a partir da boca
    mb = feltro([q * .45 for q in MORENA]); cantos = []
    for x in (-1, 1):
        c = capsula(R * .022, R * .17, mb, a.cabeca, R * .015); aponta(c, V((x * R * .10, -R * .905, R * .40)), na_face(R, x * .25, .50, .03)); cantos.append(c)
    # o caminho do tabuleiro: dentro do forno, fora da boca, na frente do corpo dela
    A, B, C = K.forno.ponto(-.10, .645), K.forno.ponto(.24, .76), V((-1.14, .60, .97))

    def borda(ang, giro):
        """Ponto na borda do tabuleiro, em graus a partir da ponta de fora."""
        g = math.radians(ang); return T.location + Matrix.Rotation(giro, 3, "Z") @ V((.26 * math.cos(g), .21 * math.sin(g), .05))

    def quadro(t):
        K.vive(t); k = rampa(t, .5, 2.9); s = rampa(t, 2.5, 3.5); v = rampa(t, 3.1, 3.9); f = 1 - k
        # o tabuleiro sai do forno e sobe
        T.location = A * (f * f) + B * (2 * k * f) + C * (k * k); giro = math.radians(mistura(-15, -20, k)); T.rotation_euler = (0, 0, giro)
        # a neta: curvada na boca do forno, depois de pé, virada para a mesa
        n.em(FORNEIRA[0], FORNEIRA[1], 0, mistura(FORNEIRA[2], -20, k)); n.pose_pernas((28 * f, 50 * f), (28 * f, 50 * f))
        n.corpo_(frente=mistura(32, 3, k) + .4 * math.sin(t * 1.8), abaixa=.07 * f * f)
        n.mao("e", borda(mistura(-20, 10, k), giro), cotovelo=(.7, .2, -.8)); n.mao("d", borda(mistura(40, 170, k), giro), cotovelo=(.7, .2, -.8))
        n.olha((T.location + V((0, 0, .06))).lerp(V((.22, .55, 1.25)), v), k=.6).pisca_em(t, 1.5, 3.3, sorri=.3 * v)
        # a avó: mãos pousadas na mesa, o rosto na neta
        senta_no_banco(a, (.22, .62), -30); a.corpo_(frente=5 + .5 * math.sin(t * 1.5))
        a.mao("d", (.03, .29, .825), cotovelo=(.6, .2, -.8)); a.mao("e", (.17, .25, .825), cotovelo=(.6, .2, -.8))
        a.olha((-1.14, .60, mistura(1.10, 1.32, k)), tomba=4 * s, k=.62).pisca_em(t, 1.0, 2.5, 4.3)
        for c in cantos: c.scale = (1, 1, .05 + .95 * s)
        camera(**QUADRO_FORNO)
    return quadro
