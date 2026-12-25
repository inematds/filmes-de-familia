from set import *
DUR = 5.2


def monta():
    H = marte("marte_poente"); sol((-.5, -.5, .5), 1.0, (1, .72, .52), 3); painel((-3, -6, 3.4), (0, 1, .8), 90, 3, (.70, .74, 1)); K = Casa((.7, 3.4, H(.7, 3.4)), 2.1, 170); R = [Robo(semente=k) for k in range(4)]; G = [(-1.9, 1.0, 118), (-1.05, -.15, 150), (2.65, .55, 222), (3.6, 2.2, 250)]; Fl = Flocos((0, 0, 1.4), 70, 4, (1, .62, .35), .5, .008, (.5, 0, .03))

    def quadro(t):
        Fl.anda(t); k = rampa(t, 1.9, 2.5) * (1 if t > 2.7 else .75 + .25 * math.sin(t * 30)); K.lig(k)
        for j, (r, (x, y, g)) in enumerate(zip(R, G)): d = .5 * (1 - rampa(t, 0, 1.5)); a = math.radians(g); x2, y2 = x - math.sin(a) * d, y + math.cos(a) * d; r.em(x2, y2, H(x2, y2) + .02, g).olha((.7, 2, 1.0 + .5 * rampa(t, 2.3, 3.0))).olhos_(t, 1, 1.2 + j * .4, 3.9 + j * .2); r.mao("d", ("t", -.16, -.42, .42 + .40 * rampa(t, 2.6, 3.2) * (j == 1))).mao("e", None)
        camera((-.2, -4.9 + .10 * t, 1.35), (.45, 2, 1.12), 34)
    return quadro
