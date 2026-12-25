from set import *
DUR = 4.6


def monta():
    ceu("seca", luz=.5); nevoa((.80, .60, .36), 9, 90, .95); H = campo(cor=(.36, .24, .13), capim=(.46, .34, .16), fios=0, semente=3, racha=.035); tufos(H, 26, (-5, 6, -1.5, 6), (.50, .37, .17), .22, 3); sol((.5, .35, .8), 2.9, (1, .84, .60), 1); arvore(4.6, 5.2, H(4.6, 5.2), 4.8, seca=True, semente=3)
    p = pai(1, roupa="camisa", cor_roupa=(.40, .36, .29), lenco=(.22, .20, .17)); B = [balde(agua=1), balde(agua=1)]; O = [Ovelha(magra=.9, tosada=True, semente=k + 4, la=(.56, .49, .38)) for k in range(4)]; fl = Flocos((0, 0, 1.4), 110, 4, (1, .85, .6), .9, .006, (.7, 0, .03))
    for o, (x, y, g) in zip(O, ((2.2, .7, -80), (2.9, 1.9, -68), (3.3, .1, -96), (3.9, 1.1, -80))): o.em(x, y, H(x, y), g)

    def quadro(t):
        x = -2.6 + .72 * t; p.em(x, .2, H(x, .2), 84).passo(t * .85, .8).corpo_(frente=11, lado=2 * math.sin(5.3 * t))
        for d, b, s in (("d", B[0], -1), ("e", B[1], 1)): p.mao(d, ("t", s * .33, -.04, -.10)); b.location = p.ponto_mao(d); b.rotation_euler = (.09 * math.sin(5.3 * t + s), 0, math.radians(84))
        p.olha((2.4, .5, .9), k=.8).pisca_em(t, 1.4, 3.1, triste=.8)
        for k, o in enumerate(O): o.cabeca_(16 - 14 * rampa(t, .8 + k * .4, 1.8 + k * .4), 10 * math.sin(k + t * .5))
        fl.anda(t); camera((.35, -6.1, 1.25), (.55, .3, .92), 38)
    return quadro
