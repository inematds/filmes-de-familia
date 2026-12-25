from set import *
DUR = 5.0


def monta():
    ceu("nublado", luz=.35); nevoa((.40, .38, .34), 10, 60, .5); sala(7, 5, 3.2, parede=(.20, .15, .11), piso=(.12, .085, .06), janela=(-1.9, 1.9))
    painel((-1.9, 2.3, 2.0), (-.2, -.2, .5), 150, 1.2, (.82, .90, 1)); painel((-3, -3.5, 2.6), (0, 0, .9), 60, 3, (.80, .86, 1)); painel((3, -2.5, 2.4), (.4, 0, 1), 26, 2, (1, .72, .48))
    for k, q in enumerate(((1.75, 1.5, .32), (2.65, 1.45, .32), (2.2, 1.5, .92), (-2.9, .6, .32), (1.3, 1.65, 1.0), (2.75, .5, .32))): fardo(q, semente=k)
    fardo((0, .35, .27), (.95, .62, .54), 9)
    for k, (x, y, z, s) in enumerate(((-1.15, -.2, .14, .30), (-1.6, .25, .14, .34), (-1.25, .42, .38, .33), (.95, -.55, .14, .24), (-.85, -.62, .14, .2), (-1.42, .1, .38, .3))): velo((x, y, z), s, k)
    p = pai(1); p.em(0, .22, 0, 10); T = tesoura(); fl = Flocos((0, 0, 1.3), 70, 2.2, (.9, .92, 1), .5, .006, (.03, 0, -.02)); O = Ovelha(tosada=True, semente=6); O.em(1.28, .35, 0, -58)

    def quadro(t):
        k = rampa(t, 1.2, 3.0); p.senta(.48); p.tronco.rotation_euler = (math.radians(mistura(10, 20, k)), 0, 0)
        p.mao("d", (-.12, -.42, .72 - .10 * k), cotovelo=(.7, .3, -.5)).mao("e", (.22, -.36, .66), cotovelo=(.7, .3, -.5)); T.location = p.ponto_mao("d") + V((0, -.02, .02)); T.rotation_euler = (math.radians(-28), math.radians(18), .4)
        p.olha(V((-1.2, -.6, .5)).lerp(V((-.1, -.75, .35)), k), k=mistura(.9, .42, k)).pisca_em(t, 1.2, 3.5, triste=1); O.cabeca_(12 - 14 * rampa(t, 2.2, 3.2), -18); O.orelha(14 * max(0, math.sin(5 * t)) * (t > 3)); fl.anda(t)
        camera((-.35, -3.75 + .07 * t, 1.18), (.08, 0, .84), 42, abertura=4, foco=(0, 0, 1))
    return quadro
