from set import *
DUR = 4.8


def monta():
    J = Jantar(); b = bia(); b.em(*J.FILHA[:2], 0, J.FILHA[2]); b.senta(.74)

    def quadro(t):
        b.corpo_(frente=3); b.mao("d", (-.72, -.02, .80)).mao("e", (-.40, .06, .80)); b.olha(V((-.52, -.05, .80)).lerp(V((.80, .32, 1.10)), rampa(t, 1.0, 1.9))).pisca_em(t, .8, 2.6, 4.0, triste=1); camera(**CAMERA_JANTAR)
    return quadro
