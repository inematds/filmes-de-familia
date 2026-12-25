from set import *
DUR = 5.4


def monta():
    ceu("cidade", estrelas=.4, luz=.85); cidade(y=(26, 95), larg=72, n=78, alto=(12, 32), base=-15, livre=3); C = Voadores(30, y=(12, 52), z=(-3, 10), larg=40, semente=5, tam=1.15); D = Voadores(3, y=(6.5, 8.5), z=(.4, 3.0), larg=13, semente=8, tam=1.1); m = feltro((.22, .23, .29), relevo=.25); caixa((14, 4, .3), m, None, (0, -.6, -.15), .05); caixa((14, .16, .10), m, None, (0, 1.05, 1.0), .03); [entre((x, 1.05, 0), (x, 1.05, 1.0), .03, m) for x in (-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5)]; caixa((14, .03, .03), luz_propria(AZUL_LUZ, 1.6), None, (0, .96, .94), .005)
    a = avo46(1); painel((-2.6, -4.4, 3), (0, 0, 1.3), 150, 2, (1, .72, .5)); painel((2.8, 4, 3), (0, 0, 1.4), 170, 1.5, (.8, .48, 1))

    def quadro(t): C.anda(t); D.anda(t); k = rampa(t, .9, 1.8); a.em(-.75, .42, 0, 152).corpo_(frente=4); a.mao("e", V((-.95, .85, 1.07)), cotovelo=(.8, .2, -.7)).mao("d", V((-.45, .8, 1.07)).lerp(V((-.30, .50, 1.44)), k) + V((0, 0, .05 * k * math.sin(t * 9) * (1 - rampa(t, 3.2, 3.8)))), cotovelo=(.8, .1, -.6)); a.olha(lado=-42 + 14 * math.sin(t * .9), cima=9).pisca_em(t, 1.7, 3.9, triste=-.6); camera((.1, -3.7 + .07 * t, 1.55), (.25, 2, 1.72), 32)
    return quadro
