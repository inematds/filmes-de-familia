from set import *
DUR = 5.0


def monta():
    """O Alemão atrás do capô, ao telefone, acalma o cliente com a palma da mão. A C27 repete este enquadramento."""
    ceu("manha"); L = oficina(capo=True); H = L.H; luz_oficina("dia", (-.40, .80, 1.30))
    painel((-.70, -1.70, 2.60), (-.70, .95, 1.60), 26, 1.4, (1, .93, .84))
    ax, ay = OFICINA["capo_alemao"]; cx, cy = OFICINA["capo_cliente"]
    p, c, cel = alemao38(), cliente(), Celular()
    apoio, palma = V((-.88, .78, 1.07)), V((-.55, .72, 1.17))          # a mão no para-lama; o pulso no vão livre entre os dois, abaixo do cotovelo do telefone

    # a mão aberta: dedos para cima, palma entre o cliente e a câmera, polegar para o lado do cliente
    dedo = V((.10, .06, 1)).normalized(); frente = V((.53, -.85, 0)); frente = (frente - dedo * frente.dot(dedo)).normalized()
    aberta = Matrix((dedo.cross(frente), frente, -dedo)).transposed().to_quaternion()

    def quadro(t):
        k = rampa(t, .6, 1.7); s = rampa(t, 1.9, 3.1); respira = math.sin(t * 2.1)

        # o Alemão: celular no ouvido esquerdo; o tronco vira para o cliente e a palma direita sobe e fica
        p.em(ax, ay, H(ax, ay), 14); p.corpo_(frente=2 + 5 * k + .4 * respira, torce=36 * k)
        m = apoio.lerp(palma, k) + V((0, -.05 * math.sin(math.pi * k), .006 * math.sin(t * 2.6) * k))
        p.mao("d", m, cotovelo=(.30, .10, -1.0))
        ossos(); pulso = p.bracos["d"][2]; no_tronco = p.tronco.matrix_world.to_quaternion().inverted() @ aberta
        pulso.rotation_quaternion = pulso.rotation_quaternion.slerp(no_tronco, k)
        p.olha(lado=12 - 26 * k, cima=-2 + 5 * k, tomba=3 * k).pisca_em(t, .5, 2.6, 4.3, triste=.35, sorri=.4 + .6 * s)      # desconta o giro do tronco: o rosto e o celular continuam à vista
        fala = abs(math.sin(t * 8.5)) * (1 - k); p.boca.scale = (1 + .7 * fala, 1 + .7 * fala, p.boca.scale.z)
        na_orelha(p, cel, "e")

        # o cliente: torce as mãos de ombros encolhidos; depois solta o ar e baixa os ombros
        c.em(cx, cy, H(cx, cy), -58); c.corpo_(frente=mistura(9, 1.5, s) + .4 * respira); c.ombro = (.20, mistura(.585, .525, s))
        a = (1 - s) * .026; g = t * 7.5; z = mistura(.31, .13, s)
        c.mao("d", ("t", -.050 + a * .5 * math.sin(g), -.29, z + .018 + a * math.cos(g)), cotovelo=(.6, .25, -.9))
        c.mao("e", ("t", .050 + a * .5 * math.sin(g), -.29, z - .018 - a * math.cos(g)), cotovelo=(.6, .25, -.9))
        c.olha((ax, ay, mistura(1.35, 1.75, k)), k=.30, tomba=2 * (1 - s) * math.sin(t * 3)).pisca_em(t, .9, 2.2, 3.6, triste=1 - .6 * s, espanto=.6 * (1 - s), sorri=.5 * s)

        camera(**QUADRO_CAPO)
    return quadro
