from set import *
DUR = 4.8


def monta():
    ceu("noite", estrelas=1, luz=1.1); H = campo(semente=5, onda=.35, capim=(.13, .14, .07)); lua((44, 330, 72), 25); luar(1.7); crista = lambda x: 1.75 + .22 * math.sin(x * .5)
    bm = bmesh.new(); q = [[bm.verts.new((x, 9 + j * 1.6, crista(x) if j == 2 else crista(x) * .62 if j in (1, 3) else -.2)) for j in range(5)] for x in (k * .6 - 15 for k in range(51))]
    for a, b in zip(q, q[1:]):
        for j in range(4): bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]))
    mo = malha("coxilha", bm, feltro((.05, .06, .035), var=.3)); pelo(mo, 30000, .14, feltro((.07, .08, .04)), .008, 1.0)
    D = [Cachorro(1.15, semente=k, olho=(1, .75, .25), fios=.6) for k in range(4)]; O = bando(7, 12); p = pai(1); L = Lampiao(60); painel((-3, -4, 2.5), (0, 0, 1), 34, 3, (.5, .62, 1)); r = random.Random(2)
    G = [(2.0 + (k % 3) * .85 + r.uniform(-.1, .1), -.9 + (k // 3) * .85, r.uniform(-30, 30) - 60) for k in range(7)]

    def quadro(t):
        for k, d in enumerate(D): para = 2.8 + .15 * k; x = -1.6 + 1.5 * k + .42 * min(t, para); anda = t < para; d.em(x, 12.2, crista(x) - .06, 88 if anda else 30).passo(t * 1.1 + k * .3, .8 * anda); d.cabeca.rotation_euler = (math.radians(12), 0, 0)
        for o, (x, y, g) in zip(O, G): o.em(x + .03 * treme(t, int(g)), y, H(x, y), g); o.cabeca_(-4 + 3 * treme(t, int(g) + 1), 12 * math.sin(g))
        x = .2 - 1.75 * rampa(t, 0, 2.0); s = rampa(t, 2, 2.6); p.em(x, .5, H(x, .5), mistura(-90, -168, rampa(t, 1.5, 2.3))).passo(t * 1.35, 1 - rampa(t, 1.6, 2.1))
        lampiao_na_mao(p, L, "d", ("t", mistura(-.35, -.30, s), mistura(-.30, -.36, s), mistura(.10, .72, s))); p.mao("e", ("t", .52, -.1, .32) if t > 2 else None); p.olha((2, 12, 2.4), k=rampa(t, .8, 1.6)); L.lig(1, t)
        camera((.45, -5.4, 1.15), (.15, 3, 1.38), 36)
    return quadro
