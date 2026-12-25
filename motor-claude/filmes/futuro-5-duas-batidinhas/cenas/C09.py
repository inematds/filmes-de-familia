from set import *
DUR = 6.4


def monta():
    Q = Quarto("noite", parede=(.30, .24, .24), peito=.24, vulto=.46, enche=36); a, n = avo31(), neta31(True); sa, sn = sorriso(a, 0), sorriso(n, 0); [aro(n.R * .30, n.R * .09, feltro((.95, .42, .04)), n.cabeca, (x * n.R * .58, n.R * .14, n.R * 1.74)) for x in (-1, 1)]; Q.cama.coberta.location.x = -.12

    def quadro(t):
        deita_na_cama(a, -.24, .27, .71, 20).olha(lado=46, cima=-8).rosto(pisca=max(.35, 1 - abs(t - 2.8) / .16), triste=.4); a.mao("d", None); deita_na_cama(n, -.17, -.25, .67).olha(lado=40, cima=-10); n.mao("d", None).mao("e", None); s = V((.84, -.24, 1.01)); sobe = rampa(t, .8, 2.2); b = batidas(t, 3.0, .95)
        a.mao("e", V((.50, .06, 1.06)).lerp(s, sobe) + V((0, 0, .16 * math.sin(math.pi * sobe) + .15 * b)), cotovelo=(.2, -.9, .5)); k = rampa(t, 3.6, 4.6); n.rosto(pisca=max(rampa(t, 4.9, 5.6), 1 - abs(t - 2.3) / .14, 0), triste=1 - .5 * k, espanto=.6 * rampa(t, 3.0, 3.3) * (1 - k)); sn(k); sa(.6 * k); camera((.72, -2.10 + .03 * t, 1.52), (.80, .0, .84), 38, abertura=4, foco=(.95, -.2, .85))
    return quadro
