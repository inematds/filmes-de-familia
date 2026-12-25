from set import *
DUR = 5.4


def monta():
    """O Alemão olha as mãos; a Teca chega pela esquerda com o pano no ombro e ele esconde as mãos atrás do corpo."""
    ceu("tardinha"); L = portao(24); H = L.H; luzes("dourado", (-.1, 0, .95))
    ax, ay, ag = .55, .10, -58; topo = .42; banquinho((ax, ay, H(ax, ay)), topo)
    p, f = alemao38(), teca8()
    # o pano fica no ombro do lado da câmera, com a ponta da frente virada para a lente
    P = pano("ombro", f.tronco); P.location = (-.185, 0, .628); P.rotation_euler = (0, 0, math.radians(-30)); P.scale = (1.2,) * 3
    a = math.radians(ag); frente = V((math.sin(a), -math.cos(a), 0)); colo = V((ax, ay, .60)) + frente * .42
    A, B, C = V((.13, -.296, .198)), V((.54, -.02, .13)), V((.13, .25, .10))          # joelho, volta por fora do corpo, costas

    def quadro(t):
        # Teca chega e para
        u = limita(t / 2.0); d = 1 - (1 - u) ** 1.6; x, y = mistura(-2.20, -.85, d), mistura(.38, -.05, d); anda = 1 - rampa(t, 1.45, 2.0)
        f.em(x, y, H(x, y), mistura(72, 62, rampa(t, 1.5, 2.2))).passo(d * 1.42 / .75, .85 * anda)
        for lado, s in (("d", -1), ("e", 1)): f.mao(lado, ("t", s * .27, -.03 + s * .08 * f.balanco, .05))
        rosto_dela = V((x, y, 1.25))

        # ele a vê e esconde as mãos
        ve = rampa(t, 1.45, 2.0); k = rampa(t, 1.9, 2.95); resp = .006 * math.sin(t * 1.9)
        senta_em(p, ax, ay, topo, ag); p.corpo_(frente=mistura(16, 5, k) + 40 * resp)
        for lado, s in (("d", -1), ("e", 1)):
            q = A * (1 - k) ** 2 + B * (2 * k * (1 - k)) + C * k ** 2
            alto = (.05 if s < 0 else 0) * k + resp * (1 - k)
            p.mao(lado, ("t", s * q.x, q.y, q.z + alto), cotovelo=(mistura(.35, .8, k), mistura(.25, .5, k), mistura(-1.0, -.5, k)))
        p.olha(colo.lerp(rosto_dela, ve)); p.pisca_em(t, .9, 1.6, 3.5, 4.6, triste=.6 + .4 * k, espanto=.8 * ve * (1 - rampa(t, 2.6, 3.4)))

        # ela olha as mãos e depois o rosto dele
        f.olha(colo.lerp(V((ax - .10, ay - .05, 1.40)), rampa(t, 2.5, 3.2))).pisca_em(t, 1.2, 3.1, 4.3, triste=.3 + .5 * rampa(t, 2.6, 3.4))
        camera((-.15, -4.0 + .018 * t, .80), (-.15, 0, .86), 42, foco=(-.15, -.02, 1.0), abertura=3.2)
    return quadro
