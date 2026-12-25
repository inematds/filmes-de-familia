from set import *
DUR = 5.0


def monta():
    ceu("tempestade"); H = campo(cor=(.05, .06, .04), capim=(.085, .11, .05), semente=2, molhado=.7); sol((-.4, .5, 1), .6, (.6, .72, .95), 20)
    p = pai(1, molhado=.35); z = H(0, 0); p.em(0, 0, z, 14); o = Ovelha(cordeiro=True, molhado=.6, semente=30); L = Lampiao(34); L.em((.82, -.62, H(.8, -.6) + .30)); ch = Chuva((0, -.6, 0), 5200, 7, vento=.3, atras=-1.9)
    painel((-3, -3.6, 2.2), (0, 0, .8), 90, 3, (.5, .65, 1)); painel((2.4, 3, 2.6), (0, 0, 1), 230, 1.5, (.55, .7, 1))

    def quadro(t):
        k = rampa(t, .9, 3.0); p.ajoelha(); p.corpo_(frente=mistura(34, 6, k), abaixa=.40); c = V((-.10, -.60, H(0, -.6) + .02)).lerp(V((.02, -.40, z + .50)), k)
        o.em(c.x, c.y, c.z, 82).deita(); o.raiz.rotation_euler.y = math.radians(-8 * k); o.cabeca_(mistura(50, 22, rampa(t, 3.2, 4.2)), 10); o.olhos_fechados(t < 3.7)
        p.mao("d", c + V((-.19, -.02, .11)), cotovelo=(.7, .2, -.5)).mao("e", c + V((.20, -.02, .11)), cotovelo=(.7, .2, -.5)); p.olha(c + V((.1, 0, .12)), k=.55).pisca_em(t, 1.6, triste=1)
        ch.anda(t); L.lig(1, t); camera((-.95, -3.25, .62), (.08, -.15, .80), 44, abertura=3.2, foco=(0, -.4, .7))
    return quadro
