from set import *
DUR = 6.0


def monta():
    J = Jantar(); b, p = bia(), caio(); b.em(*J.FILHA[:2], 0, J.FILHA[2]); b.senta(.74); p.em(*J.PAI[:2], 0, J.PAI[2]); p.senta(.50)

    def quadro(t):
        r = .5 - .5 * math.cos(2 * math.pi * max(0, t - 1) / 1.6); b.corpo_(frente=3 + 2 * r * (t > 1), torce=0); b.mao("d", (-.72, -.02, .80)).mao("e", V((-.40, .06, .80)).lerp(V((-.18, -.06, .82)), rampa(t, 2.9, 3.8))); b.olha((.66, .20, 1.30)).pisca_em(t, 1.7, 4.0, sorri=1)
        k = rampa(t, 2.6, 3.5); p.corpo_(frente=4 + 7 * k); p.mao("d", V((.42, .04, .80)).lerp(V((.10, -.06, .81)), k)).mao("e", (.76, -.04, .80)); p.olha((-.66, .20, 1.10)).pisca_em(t, 2.3, 5.0, sorri=1); camera(**{**CAMERA_JANTAR, "pos": V(CAMERA_JANTAR["pos"]) + V((0, .25 * rampa(t, 0, 6), 0))})
    return quadro
