from set import *
DUR = 5.2


def monta():
    """Teca, ao lado do portão, vê o senhor apertar com as duas mãos a mão suja do pai."""
    ceu("manha"); oficina(); L = luz_oficina("manha", (-1.9, .5, 1.2)); L.portao.data.energy = 260      # a Teca está perto do portão
    painel((-1.9, -2.0, 1.8), (-3.05, -.40, 1.22), 24, .8, (.86, .92, 1))         # ilumina o rosto da Teca
    p, s, f = alemao38(), senhor(), teca8()
    p.em(-1.50, .50, 0, -75); s.em(-2.42, .50, 0, 75); f.em(-3.05, -.40, 0, 88)

    def pousa(q, lado, palma, dedos_, cotovelo):
        """Leva a palma ao ponto e aponta os dedos na direção dada, sem seguir o antebraço."""
        d = V(dedos_).normalized(); q.mao(lado, V(palma) - d * .05, cotovelo=cotovelo); ossos()
        q.bracos[lado][2].rotation_quaternion = q.tronco.matrix_world.to_quaternion().inverted() @ d.to_track_quat("-Z", "Y")

    def quadro(t):
        forca = rampa(t, .3, .9) * (1 - rampa(t, 3.7, 4.5)); b = .038 * math.sin(2 * math.pi * .85 * (t - .3)) * forca
        resp = .5 * math.sin(t * 1.7)

        # o pai: a mão preta fica no meio, um pouco para o lado da câmera
        p.em(-1.50, .50, 0, -75); p.corpo_(frente=3 + resp * .5)
        p.mao("d", (-1.87, .46, 1.12 + b), cotovelo=(.5, .3, -.9)).mao("e", None)
        p.olha((-2.42, -.05, 1.60)).pisca_em(t, 1.6, 4.0, sorri=1, triste=.35)

        # o senhor: uma mão por baixo, a outra deitada por cima, as duas encostadas desde o começo
        s.em(-2.42, .50, 0, 75); s.corpo_(frente=8 + 14 * b)
        s.mao("d", (-1.99, .45, 1.055 + b), cotovelo=(.4, .3, -.9))
        pousa(s, "e", (-1.90, .43, 1.185 + b), (.72, -.52, -.30), (.9, .3, -.5))
        s.olha((-1.50, .25, 1.74)).pisca_em(t, 2.3, 4.6, sorri=1, triste=.5)

        # a Teca só observa: das mãos para o rosto do pai, com o rosto aberto para a câmera
        f.em(-3.05, -.40, 0, 88); f.corpo_(frente=1.5 + resp, torce=3 * rampa(t, 2.2, 3.4))
        f.mao("d", None).mao("e", None)
        f.olha(V((-1.90, -.38, 1.12)).lerp(V((-1.50, -.24, 1.70)), rampa(t, 2.2, 3.4))).pisca_em(t, 1.9, 3.6, triste=.4)

        a = .10 * suave(t / DUR)
        camera((-1.10 - .12 * a, -3.05 + a, 1.42), (-2.52, .75, 1.20), 36, foco=(-1.90, .45, 1.30), abertura=2.8)
    return quadro
