from set import *
DUR = 5.6


def monta():
    ceu("aurora", luz=.8); H = campo(semente=3, onda=.7, cor=(.14, .15, .05), capim=(.25, .25, .09)); s = bola(13, luz_propria((1, .66, .26), 5, False), None, (6, 200, 6), sub=5, amassa=0); sol((.03, 1, .16), 4.4, (1, .68, .36), 2); painel((-3, -5, 3), (0, 0, 1), 50, 3, (.75, .70, 1)); nuvens(8, y=230, alto=(34, 62), cor=(1, .56, .40)); cidade(y=(140, 185), larg=105, n=44, alto=(16, 34), semente=4, base=-4, corpo=(.30, .23, .25), acesa=0, livre=26); m, f = mae36(), filha36()

    def quadro(t):
        s.location.z = 5 + 2.1 * t; y = -1.0 + .34 * min(t, 3.4); a = 1 - rampa(t, 3.0, 3.6); m.em(-.24, y, H(-.24, y), 176).passo(t * .7, a); f.em(.36, y - .03, H(.36, y), 184).passo(t * .95 + .3, a); q = V((.10, y + .02, H(.1, y) + .79)); m.mao("d", q, cotovelo=(.6, .3, -1)).mao("e", None); f.mao("e", q + V((.02, 0, -.02)), cotovelo=(.6, .3, -1)).mao("d", None); v = rampa(t, 3.7, 4.7); m.olha(lado=-40 * v, cima=8 - 14 * v); f.olha(lado=52 * v, cima=10 + 14 * v); camera((.10, -4.5 + .12 * t, 1.18), (.12, 2, 1.28), 38)
    return quadro
