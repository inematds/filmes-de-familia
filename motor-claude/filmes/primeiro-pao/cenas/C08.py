from set import *
DUR = 5.0


def monta():
    """Espelho da C01: agora é a neta, aos 16, quem tira o tabuleiro do forno. A avó, no banco, olha e sorri."""
    ceu("noite", estrelas=1, luz=.35); K = Cozinha(forno=1); T = tabuleiro()
    n, a = neta16(), avo70(); R = a.R
    # a boca da avó: um arco grosso que abre de um traço curto até o sorriso largo (toma o lugar da boca do estúdio)
    a.boca.hide_render = True; mb = feltro([q * .28 for q in MORENA], var=.05, relevo=.1); GOMO = R * .10
    boca = [capsula(R * .042, GOMO, mb, a.cabeca, sub=10, amassa=0) for _ in range(8)]
    # as bochechas que sobem com o sorriso, e o pé do vinco que some para não se confundir com a boca
    mr = feltro((.50, .255, .165), var=.08, relevo=.2, grao=46)
    bochechas = [bola(R * .19, mr, a.cabeca, na_face(R, x * .50, .66, -.04), (1, .65, .80), amassa=.02, semente=9) for x in (-1, 1)]
    vincos = [o for o in a.cabeca.children if o.name.startswith("vara") and abs(o.location.z - .56 * R) < .01 * R]

    def sorriso(s):
        """s de 0 a 1: do traço neutro ao sorriso aberto, com os cantos para cima."""
        P = [na_face(R, u * mistura(.11, .35, s), .40 + s * (.21 * u * u - .06), .04) for u in (-1 + j / 4 for j in range(9))]
        for c, p, q in zip(boca, P, P[1:]): aponta(c, p, q); c.scale = (1, 1, (q - p).length / GOMO)
        for b, x in zip(bochechas, (-1, 1)): b.scale = (.3 + .7 * s,) * 3; b.location = na_face(R, x * .50, .60 + .07 * s, -.04)
        for o in vincos: o.scale = (max(.001, 1 - s),) * 3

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
        # a avó: mãos pousadas na mesa, o rosto na neta, em três quartos para a câmera ler a boca inteira
        senta_no_banco(a, (.22, .62), -30); a.corpo_(frente=5 + .5 * math.sin(t * 1.5))
        a.mao("d", (.03, .29, .825), cotovelo=(.6, .2, -.8)); a.mao("e", (.17, .25, .825), cotovelo=(.6, .2, -.8))
        a.olha((-1.14, .60, mistura(1.10, 1.32, k)), tomba=4 * s, k=.30).pisca_em(t, 1.0, 2.5, 4.3, espanto=.8 * s)
        sorriso(s)
        camera(**QUADRO_FORNO)
    return quadro
