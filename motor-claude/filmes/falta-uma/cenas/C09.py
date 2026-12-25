from set import *
DUR = 5.0


def monta():
    ceu("noite", estrelas=.6, luz=.95); H = campo(semente=6, onda=.3, capim=(.13, .14, .07)); luar(1.3); T = cerca([(-13, 2.0), (13, 2.0)], H, caida=(5, 6)); arame = liso((.20, .20, .20), .5, .6)
    for s, x in ((1, T[5].x), (-1, T[7].x)):                                  # o arame cortado, caído dos dois lados
        for h in (.35, .65, .95):
            Q = [V((x + s * .22 * j, 2.0 - .05 * j * h, H(x, 2) + h * (1 - (j / 5) ** .6) + .03)) for j in range(6)]
            for a, b in zip(Q, Q[1:]): entre(a, b, .006, arame)
    c = caminhao(); p = pai(1); L = Lampiao(55); O = [Ovelha(tam=.95, semente=k + 2, fios=.6) for k in range(5)]; painel((-3, -5, 2.6), (0, 0, 1), 34, 3, (.5, .62, 1)); lugar = (-.75, -.25, .3, .8, 0)
    for x in (-.95, .3): caixa((.30, 24, .02), feltro((.10, .075, .05)), None, (x, 12.4, H(0, 6) + .035), .005)

    def quadro(t):
        y = 7.4 + .55 * t + .42 * t * t; c.location = (.3, y, H(.3, min(y, 14)) * .3 + .02 * treme(t, 3)); c.rotation_euler = (0, .008 * treme(t, 4), math.pi)
        for k, o in enumerate(O): o.em(.3 + lugar[k], y - 2.95 + .9 * (k // 4), .92 + .03 * treme(t, k), 8 * math.sin(k * 3)); o.cabeca_(-10, 14 * math.sin(k * 2 + t))
        a = min(t, 2.3); x = -4.0 + 1.22 * a; k = 1 - rampa(t, 1.9, 2.4); p.em(x, -.35 + .25 * a, H(x, 0), mistura(105, 160, rampa(t, 1.8, 2.5))).passo(t * 1.6, 1.15 * k).corpo_(frente=12 * k + 3)
        lampiao_na_mao(p, L, "d", ("t", -.36, -.32, .28 - .22 * rampa(t, 3, 4.2))); p.olha((.3, y, 1.3)).rosto(triste=1); L.lig(1, t); camera((-.5, -5.2 + .08 * t, 1.45), (-.05, 3, 1.22), 36)
    return quadro
