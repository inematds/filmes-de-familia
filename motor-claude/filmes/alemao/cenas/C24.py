from set import *
DUR = 5.8

LADO_T = {"d": -1, "e": 1}                 # Teca olha para +X: a direita dela fica do lado da câmera
LADO_A = {"d": 1, "e": -1}                 # o Alemão olha para -X: a esquerda dele fica do lado da câmera
MEIO = V((-.11, 0, .893))                  # o centro das palmas dele, já pousadas


def vira_mao(p, lado, dire, cima, k=1.0):
    """Dobra o pulso: dedos na direção dire, costas da mão para cima. k mistura com a pose natural. Chame depois de mao()."""
    m = p.bracos[lado][2]; z = -V(dire).normalized(); y = V(cima); y = (y - z * y.dot(z)).normalized(); x = y.cross(z)
    q = p.tronco.matrix_world.to_quaternion().inverted() @ Matrix((x, y, z)).transposed().to_quaternion()
    m.rotation_quaternion = m.rotation_quaternion.slerp(q, k)


def pega_dedos(p):
    """Os dedos e o polegar de cada mão, com a rotação de descanso."""
    return {d: [(o, o.rotation_quaternion.copy()) for o in p.bracos[d][2].children if o.name.startswith(("vara", "capsula"))] for d in "de"}


def fecha(L, graus, estica=0.0):
    """Dobra os dedos para o lado da palma."""
    giro = Matrix.Rotation(math.radians(-graus), 3, "X").to_quaternion()
    for o, q in L: o.rotation_quaternion = giro @ q; o.scale = (1, 1, 1 + estica)


def bezier(a, b, c, d, k): u = 1 - k; return a * u ** 3 + b * (3 * u * u * k) + c * (3 * u * k * k) + d * k ** 3


def monta():
    ceu("tardinha"); portao(60); luzes("dourado", (-.1, 0, 1.0))
    painel((1.2, -1.7, 1.55), (-.15, 0, .98), 20, .9, (1, .76, .50), sombra=False)          # enche o rosto dela e desenha as mãos pretas
    a, f = alemao38(), teca8(); banquinho((.38, 0, 0), .42)
    pn = pano("ombro", f.tronco); pn.location = (-.115, 0, .655); pn.scale = (.9, 1.7, 1.1)
    da, df = pega_dedos(a), pega_dedos(f)

    def quadro(t):
        oferece = rampa(t, .1, 1.0); segura = rampa(t, 4.0, 4.8); respira = math.sin(t * 1.7)
        # Teca estende as mãos abertas, palmas para cima, e espera
        f.em(-.42, 0, 0, 90).pose_pernas(); f.corpo_(frente=2 + 3 * oferece + .3 * respira)
        for d, s in LADO_T.items():
            fim = MEIO + V((-.04, s * .130, -.058)); p = V((-.23, s * .12, .74)).lerp(fim, oferece); ang = math.radians(mistura(8, 45, segura))
            f.mao(d, tuple(p), cotovelo=(.35, .25, -1.0)); vira_mao(f, d, (math.cos(ang), s * math.sin(ang), .03), (0, 0, -1)); fecha(df[d], mistura(6, 72, segura), .35 * segura)
        # o Alemão traz as mãos de trás do corpo, uma um pouco antes da outra
        senta_em(a, .38, 0, .42, -90); a.corpo_(frente=mistura(8, 12, rampa(t, 1.4, 3.4)) + .3 * respira); ossos(); M = a.tronco.matrix_world.copy()
        for d, s in LADO_A.items():
            x = a.bracos[d][3]; t0 = 1.45 if d == "d" else 1.70; k = rampa(t, t0, t0 + 2.1)
            fim = MEIO + V((.038, s * .115, 0)); p = bezier(M @ V((x * .10, .23, .10)), M @ V((x * .62, .15, .10)), fim + V((.15, s * .10, .12)), fim, k)
            a.mao(d, tuple(p), cotovelo=(mistura(.9, .45, k), .25, mistura(-.6, -.95, k))); vira_mao(a, d, (-1, 0, -.04), (0, 0, 1), rampa(k, .35, .9)); fecha(da[d], 4 + 16 * segura)
        # os olhares: ela espera olhando para ele, os dois olham as mãos, e no fim ele procura o rosto dela
        maos = V((-.11, 0, .90)); rosto_a, rosto_f = V((.17, 0, 1.40)), V((-.39, 0, 1.25))
        f.olha(rosto_a.lerp(maos, rampa(t, 2.7, 3.5)), k=.85).pisca_em(t, 1.3, 3.0, 5.0, triste=.45 * (1 - segura), sorri=.8 * segura)
        a.olha(maos.lerp(rosto_f, rampa(t, 4.6, 5.3)), k=.85).pisca_em(t, .9, 2.5, 4.6, triste=1 - .35 * segura, sorri=.5 * segura)
        camera((-.11, -2.46 + .016 * t, 1.74), (-.11, 0, 1.07), 50, abertura=3.5, foco=(-.11, -.08, .98))
    return quadro
