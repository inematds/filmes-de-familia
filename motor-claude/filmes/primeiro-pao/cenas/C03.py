from set import *
DUR = 4.8


def monta():
    """No portão, a avó entrega um pão ao vizinho. A neta segura o lampião e a mão do irmão."""
    ceu("madrugada", estrelas=.25); P = Portao(lamp=24); H = P.H; P.abre(0)
    av, na, no, vi = avo(1), neta(1), neto(1), vizinho()
    bal = balaio(6); bal.scale = (.85,) * 3; b = pao(.88, semente=9); geada = Flocos((-.5, 1.6, 1.2), 45, 2.2, (.75, .84, 1), .8, .004, (.10, 0, -.04), 7)
    h = H(MARCA_AVO[0], MARCA_AVO[1])

    # o caminho do pão (a base dele): perto da avó, por cima do portão, já com o vizinho
    B0, BM, B1 = V((.20, -.50, 1.10 + h)), V((.46, -.66, 1.11 + h)), V((.47, -.79, 1.14 + h))
    PEGA_AVO, PEGA_VIZ = V((-.05, .06, -.02)), V((.09, -.06, -.01))             # cada um segura por baixo, na sua ponta
    AVO_FIM, VIZ_INI = V((.24, -.42, 1.02 + h)), V((.60, -.95, 1.00 + h))
    LUGAR_NETO = (-1.18, -.05, 24)                                               # mais à esquerda que MARCA_NETO: abre um vão entre os irmãos
    MAOS = V((-.86, -.17, .61 + H(-.86, -.17)))                                  # as mãos dadas, no meio do vão, longe da saia e da calça

    def poe(p, marca, graus=None):
        x, y, g = marca; p.em(x, y, H(x, y), g if graus is None else graus); return p

    def quadro(t):
        vai, leva, solta = rampa(t, .4, 1.7), rampa(t, 2.3, 3.4), rampa(t, 2.4, 3.5)
        pega = rampa(t, .7, 1.7); aceno = math.sin(math.pi * limita((t - 3.5) / .8))
        B = B0.lerp(BM, vai).lerp(B1, leva)
        b.location = B; b.rotation_euler = (0, 0, mistura(.25, -.10, vai))

        # avó: a mão esquerda dá o pão, o balaio fica no braço direito
        poe(av, MARCA_AVO).corpo_(frente=6 + 6 * vai - 3 * rampa(t, 2.6, 3.8))
        av.mao("e", (BM + PEGA_AVO).lerp(AVO_FIM, solta) if t > 2.3 else B + PEGA_AVO, cotovelo=(.5, .2, -.9))
        av.mao("d", ("t", -.30, -.44, .36), cotovelo=(.5, .25, -1.0))
        av.olha(V((.50, -.75, 1.25)).lerp(V((.74, -1.10, 1.60)), rampa(t, 1.5, 2.3)), k=.8)
        av.pisca_em(t, 1.5, 3.9, triste=.25, sorri=.4 + .6 * rampa(t, 2.2, 3.0))
        ossos(); bal.location = av.bracos["d"][2].matrix_world.translation + V((0, 0, .05))
        bal.rotation_euler = (math.radians(1.5 * math.sin(t * 2.2)), 0, math.radians(MARCA_AVO[2]))

        # vizinho: de costas para a câmera e de frente para a avó, por isso o ângulo da marca entra negativo
        poe(vi, MARCA_VIZINHO, -MARCA_VIZINHO[2]).corpo_(frente=3 + 5 * pega - 3 * leva)
        vi.mao("e", VIZ_INI.lerp(BM + PEGA_VIZ, pega) if t < 2.3 else B + PEGA_VIZ, cotovelo=(.1, .1, -1.0))
        vi.mao("d", None).olha((.02, -.25, 1.42), cima=0, k=.8)
        vi.cabeca.rotation_euler.x += math.radians(9 * aceno)                    # agradece com a cabeça
        vi.rosto()

        # neta: lampião na mão esquerda, o irmão na direita, com o braço quase esticado até ele
        poe(na, MARCA_NETA).corpo_(lado=.6 * math.sin(t * 1.3)); lampiao_na_mao(na, P.L, "e", ("t", .06, -.50, .42)); P.L.lig(1, t)
        na.mao("d", MAOS + V((.028, 0, .008)), cotovelo=(.1, .6, -.5))
        na.olha(B + V((0, 0, .06)), k=.6).pisca_em(t, 1.1, 3.6, sorri=.3)

        # neto: com sono, de mão dada
        poe(no, LUGAR_NETO).corpo_(lado=1.2 * math.sin(t * 1.1 + 1)); no.mao("e", MAOS + V((-.026, -.012, -.005)), cotovelo=(.1, .6, -.5)).mao("d", None)
        no.olha(B + V((0, 0, .06)), tomba=4, k=.55).pisca_em(t, .6, 2.1, 4.1, triste=.3)

        geada.anda(t)
        camera((-.10, -4.2, 1.25), (-.10, -.15, 1.09), 38, abertura=4.0, foco=(.02, -.25, 1.40))
    return quadro
