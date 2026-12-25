from set import *
DUR = 6.0


def monta():
    Q = Quarto("manha", cor=(.10, .17, .34), abajur=False, porta=.1); p, f = pai28(False), filho28(); sp, sf = sorriso(p, 0), sorriso(f, 0); Q.cama.coberta.location.x = -.55

    def quadro(t):
        k = rampa(t, .5, 2.0); senta_em(p, .20, .22, .55, 84).corpo_(frente=6 + 6 * k); x = mistura(.98, .74, k); f.em(x, mistura(.10, -.06, k), .37, -88).ajoelha(.96).corpo_(frente=mistura(0, 12, k))
        f.mao("d", V((.70, .30, 1.1)).lerp(V((.24, .30, 1.06)), k), cotovelo=(.7, .1, -.6)).mao("e", V((.70, -.16, 1.1)).lerp(V((.24, -.02, 1.02)), k), cotovelo=(.7, .1, -.6)); p.mao("d", V((.46, -.14, .95)).lerp(V((.80, -.22, .84)), k), cotovelo=(.8, .2, -.7)).mao("e", V((.46, .42, 1.0)).lerp(V((.84, .08, .96)), k), cotovelo=(.8, .2, -.7))
        p.olha(lado=mistura(0, -62, k), cima=mistura(-8, -16, k), tomba=-6 * k); p.rosto(pisca=rampa(t, 2.1, 2.8), triste=.8); f.olha(lado=mistura(0, 62, k), cima=0, tomba=6 * k).rosto(pisca=.9 * rampa(t, 2.6, 3.3), triste=.3); sp(.8 * k); sf(k)
        camera((.42 - .04 * t, -2.35, 1.42), (.46, .1, 1.20), 46, abertura=3.2, foco=(.40, .05, 1.2))
    return quadro
