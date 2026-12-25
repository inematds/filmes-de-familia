from set import *
DUR = 5.0


def monta():
    ceu("tardinha", luz=.8); H = campo(semente=4, onda=.9); sol((.7, .75, .30), 3.0, (1, .58, .30), 2); painel((-1.5, -6, 2.6), (0, 0, 1), 95, 3, (.72, .76, 1)); Porteira(H=H, y=1.3).abre(-70); cerca([(0, 1.3), (-15, 1.9)], H); cerca([(2.3, 1.3), (17, 2.1)], H); casa((-9, 17, H(-9, 17)), 16, 1.0); a, r = avo31(), Robo()

    def quadro(t):
        x = -2.6 + 2.12 * rampa(t, 0, 3.0); v = rampa(t, 2.5, 3.5); r.em(x, .05, H(x, 0) + .04, 80).mao("e", ("t", .10, -.42, .62), polo=(.6, .2, -.6)).mao("d", None).olha((.55, 0, 1.4)).olhos_(t, 1, 2.2)
        a.em(.55, 0, H(.55, 0), mistura(24, -52, v)).corpo_(frente=8); a.mao("d", V((.38, -.22, H(.5, 0) + 1.05)).lerp(r.ponto_mao("e") + V((.03, 0, .04)), rampa(t, 3.3, 4.3)), cotovelo=(.8, .2, -.8)).mao("e", ("t", .05, -.22, .33), cotovelo=(.8, .2, -.8)); a.olha(lado=mistura(28, 0, v) - 18 * math.sin(t * 1.4) * (1 - v), cima=mistura(4, -10, v)).pisca_em(t, 1.1, 2.6, 4.2, triste=1); camera((-.15, -4.7 + .05 * t, 1.42), (-.18, 0, 1.02), 38, abertura=5, foco=(.4, 0, 1.2))
    return quadro
