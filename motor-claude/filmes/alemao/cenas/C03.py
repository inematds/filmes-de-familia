from set import *
DUR = 5.2


def palma(p, lado, dire, k):
    """Vira a mão, já posta por mao(), com o polegar para cima e os dedos na direção dire (do mundo). k = 0 deixa como estava."""
    m, x = p.bracos[lado][2:]; z = -V(dire).normalized(); u = V((0, 0, -x)); ex = (u - z * u.dot(z)).normalized(); ey = z.cross(ex)
    Q = p.tronco.matrix_world.to_quaternion().inverted() @ Matrix((ex, ey, z)).transposed().to_quaternion()
    m.rotation_quaternion = m.rotation_quaternion.slerp(Q, k)


def monta():
    """O avô põe o pano laranja nas mãos do menino e as fecha com as suas. Ao fundo, a cerca, a árvore e o canto da casa."""
    ceu("tardinha", luz=.8); L = quintal(bici=False); H = L.H; cx = -4.6; O = V((cx, 0, H(cx, 0)))          # ao lado da casa, para o sol baixo passar por trás
    sol((-.55, .75, .36), 3.0, (1, .64, .30), 3); painel((cx - .9, -3.9, 2.5), (cx, 0, .95), 110, 2.8, (.78, .85, 1)); painel((cx + 1.5, 1.3, 2.2), (cx, 0, 1.0), 60, 1.0, (1, .66, .34))
    a, f = avo40(), alemao7(); a.em(cx - .40, .06, H(cx - .40, .06), 78); f.em(cx + .38, .04, H(cx + .38, .04), -78)
    P = pano("mao"); P.scale = (.85,) * 3; y0 = -.04
    A, C = V((-.10, y0, .88)), V((.095, y0, .89))                                                            # o pano: de perto do peito do avô até ficar entre as mãos do menino

    def quadro(t):
        k = rampa(t, .3, 1.35); pega = rampa(t, 1.1, 1.6); abre = rampa(t, 1.55, 1.95); fecha = rampa(t, 1.95, 2.75); sobe = rampa(t, 3.0, 3.8); ve = rampa(t, 2.6, 3.3)
        aperta = .006 * math.sin(math.pi * rampa(t, 3.9, 4.7)); q = A.lerp(C, k) + V((0, 0, .05 * math.sin(math.pi * k)))

        # o avô: leva o pano pela ponta de cima, solta e recua, depois cobre as mãos do menino por fora
        a.ajoelha().corpo_(frente=8 + 2 * k)
        lado = .050 + .075 * abre - .020 * fecha - aperta; frente = -.10 - .07 * abre + .07 * fecha; baixo = .005 - .055 * abre - .025 * fecha
        a.mao("d", O + q + V((frente, -lado, baixo)), cotovelo=(.6, .2, -.8)); a.mao("e", O + q + V((frente, lado, baixo)), cotovelo=(.6, .2, -.8))
        palma(a, "d", (1, .2, .1), abre); palma(a, "e", (1, -.2, .1), abre)

        # o menino: as mãos esperam abertas e se juntam, uma de cada lado do pano, que passa a ser dele
        f.corpo_(frente=4 - 2 * sobe); m = V((.21, y0, .765)).lerp(V((.15, y0, .815)), k); junto = .078 - .043 * pega
        f.mao("d", O + m + V((0, junto, 0)), cotovelo=(.4, .2, -1.0)); f.mao("e", O + m + V((0, -junto, 0)), cotovelo=(.4, .2, -1.0))
        palma(f, "d", (-1, 0, .1), pega); palma(f, "e", (-1, 0, .1), pega)

        # os olhares: primeiro o pano, depois um ao outro, um pouco abertos para a câmera
        a.olha(O + V((.10, -.12, .86)).lerp(V((.36, -.14, 1.14)), ve), k=.85).pisca_em(t, 1.0, 2.8, 4.4, triste=.35, sorri=.4 + .6 * ve)
        f.olha(O + V((.02, -.12, .84)).lerp(V((-.24, -.14, 1.29)), sobe), k=.9).pisca_em(t, 1.8, 3.2, 4.7, triste=.2, sorri=.3 + .7 * sobe, espanto=.6 * sobe)

        P.location = O + q; P.rotation_euler = (0, .16 * math.sin(math.pi * k) + .02 * math.sin(t * 2.2), 0)
        camera(O + V((.06, -2.85 + .025 * t, 1.10)), O + V((0, 0, .96)), 50, foco=O + V((0, -.06, 1.05)), abertura=3.2)
    return quadro
