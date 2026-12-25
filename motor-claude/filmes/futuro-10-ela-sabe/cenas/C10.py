from set import *
DUR = 6.0


def monta():
    ceu("aurora", luz=.35); H = campo(semente=3, onda=.7, cor=(.15, .16, .05), capim=(.25, .25, .09), centro=(0, 12), raio=8, fios=120000); nevoa((.5, .4, .35), 60, 200, .3); sala(5, 3.4, 2.7, (.26, .27, .34), janela=(0, 1.5)); bola(9, luz_propria((1, .72, .34), 4, False), None, (26, 200, 27), sub=5, amassa=0); sol((.2, 1, .30), 3.4, (1, .70, .40), 2); cidade(y=(140, 185), larg=105, n=44, alto=(16, 34), semente=4, base=-4, corpo=(.30, .23, .25), acesa=0, livre=12); m, f = mae36(), filha36(); O = Orbe(3.4, tam=.85); painel((-1.0, -.6, 2.2), (-.25, 1.6, 1.0), 9, .8, (.62, .70, 1))

    def quadro(t):
        y = 10.4 + .30 * t; m.em(.15, y, H(.15, y), 180).passo(t * .7); f.em(.78, y, H(.78, y), 180).passo(t * .95); q = V((.50, y, H(.5, y) + .79)); m.mao("d", q).mao("e", None); f.mao("e", q).mao("d", None); O.em((-.30, 1.56, 1.055), 0).lig(.42 * rampa(t, 2.4, 4.4), t); camera((-.18, .12 + .02 * t, 1.42), (.04, 1.7, 1.34), 34, abertura=5.6, foco=(-.30, 1.5, 1.06))
    return quadro
