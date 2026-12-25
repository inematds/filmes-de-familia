from set import *
DUR = 6.0


def monta():
    ceu("manha", luz=.9); H = campo(semente=2, onda=.8, cor=(.16, .19, .06), capim=(.27, .31, .10)); sol((-.55, -.62, .60), 4.6, (1, .86, .62), 1.0); painel((2.4, -6, 2.6), (0, -1, 1), 90, 3, (.8, .88, 1)); casa((-7.5, 13, H(-7.5, 13)), 14, .2); arvore(4.6, 6.5, H(4.6, 6.5), 4.6); nuvens(7, cor=(.95, .88, .82)); p, f = pai28(False), filho28(); sp = sorriso(p, .7); sorriso(f, 1)

    def quadro(t):
        y = 1.6 - .62 * t; k = rampa(t, 1.6, 2.6); p.em(-.26, y, H(-.26, y), 4).passo(t * .95); f.em(.42, y - .02, H(.42, y), -4).passo(t * 1.25 + .3); q = V((.13, y - .04, H(.1, y) + .80)); p.mao("e", q, cotovelo=(.6, .3, -1)).mao("d", None); f.mao("d", q + V((.02, 0, -.02)), cotovelo=(.6, .3, -1)).mao("e", None)
        p.olha(lado=-14 * k, cima=24 * k).rosto(pisca=.45 * k + (.5 if abs(t - 4.2) < .1 else 0)); f.olha(lado=-38, cima=26).pisca_em(t, 2.2, 4.8); sp(.4 + .6 * k); camera((.35, y - 3.35, 1.18), (.06, y, 1.12), 38, abertura=4, foco=(0, y, 1.3))
    return quadro
