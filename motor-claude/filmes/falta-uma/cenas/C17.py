from set import *
DUR = 5.2


def alto(x, y):
    """O alto da estrada e o vale lá embaixo."""
    return 0 if y < .8 else -7.5 * suave((y - .8) / 26) + noise.noise(V((x * .05, y * .05, 2))) * 1.6 * suave((y - 4) / 20) + 6 * suave((y - 60) / 90)


def chao(nome, xs, ys, mat):
    bm = bmesh.new(); X = [[bm.verts.new((x, y, alto(x, y))) for y in ys] for x in xs]
    for a, b in zip(X, X[1:]):
        for j in range(len(ys) - 1): bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]))
    return malha(nome, bm, mat)


def monta():
    ceu("noite", estrelas=1, luz=1.2); nevoa((.03, .042, .075), 40, 260, .85); luar(1.7); m = feltro((.07, .085, .045), var=.35, grao=5)
    chao("vale", [(-1 if k < 0 else 1) * abs(k / 40) ** 1.7 * 120 for k in range(-40, 41)], [-6 + .5 * j if j < 60 else 24 + (j - 60) * 3.2 for j in range(110)], m)
    c = chao("capim", [x * .25 for x in range(-34, 35)], [y * .25 for y in range(-24, 40)], m); c.location.z = .004; pelo(c, 150000, .13, feltro((.14, .155, .075), var=.4, relevo=0), .008, 1.1)
    hx, hy = 3.6, 40; z = alto(hx, hy); mo = feltro(CINZA); entre((hx, hy, z - .2), (hx, hy, z + 1.7), .11, mo); L = Lampiao(1500, tam=2.6); L.em((hx - .1, hy - .4, z + 2.1)); casa((hx - 7, hy + 7, alto(hx - 7, hy + 7)), 14, 0)
    for k in range(-6, 8):
        if k: x = hx + 2.4 * k; entre((x, hy, alto(x, hy) - .1), (x, hy, alto(x, hy) + 1.2), .07, mo)
    f = filho(4); M = mala(); painel((-3, -4, 3), (0, 0, 1.2), 45, 2.5, (.5, .64, 1)); painel((2.4, 2.6, 2.4), (0, 0, 1.4), 60, 1, (.55, .68, 1))

    def quadro(t):
        y = -1.7 + .8 * min(t, 2.0); f.em(-.35, y, alto(0, y) + .03, 176).passo(t * .9, 1 - rampa(t, 1.7, 2.1)); f.mao("d", ("t", -.31, 0, -.06)).mao("e", None); M.location = f.ponto_mao("d"); M.rotation_euler = (0, 0, math.pi / 2)
        f.olha((hx, hy, z + 2), k=rampa(t, 1.0, 2.2)); L.lig(1, t); L.mch.node_tree.nodes['Emission'].inputs[1].default_value = 70; camera((.95, -4.6 + .10 * t, 1.95), (.75, 6, .50), 40)
    return quadro
