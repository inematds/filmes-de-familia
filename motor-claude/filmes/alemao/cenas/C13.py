from set import *
DUR = 5.0


def sorriso(p):
    """Boca em arco pousada na pele, com os cantos para cima. Toma o lugar da boca reta do boneco."""
    R = p.R; m = p.boca.data.materials[0]; z0 = R * (.40 if p.crianca else .36); P = []
    for k in range(11):
        u = k / 5 - 1; x, z = u * R * .30, z0 + R * .15 * u * u
        P.append(V((x, -R * .95 * math.sqrt(1 - (x / (R * .93)) ** 2 - ((z - R * .92) / (R * 1.06)) ** 2) - R * .012, z)))
    for a, b in zip(P, P[1:]): entre(a, b, R * .032, m, p.cabeca, nome="sorriso", amassa=0)
    mostra(p.boca, False)


def monta():
    """A mãe endireita o laço da Teca, solta e pousa o rosto na cabeça dela. As luzes do quarto já vêm em quarto()."""
    ceu("manha"); quarto(); sol((-.55, .45, .60), 2.2, (1, .94, .82), 2)
    t8, m = teca8(), mae35(); R = t8.R; bx, by = QUARTO["banco"]
    sorriso(t8); sorriso(m)

    # o laço ganha um eixo próprio e vai para o lado esquerdo do cabelo, o que a câmera vê, na altura da orelha: abaixo do rosto da mãe
    c = V((0, R * 1.23 + .022, R * .55)); pecas = [o for o in t8.cabeca.children if o.location.y > R * 1.2]
    laco = eixo("laco", t8.cabeca, (.243, 0, R * .95))
    for o in pecas: o.location = o.location - c; o.parent = laco

    def quadro(t):
        a = rampa(t, .4, 2.0)                      # o laço fica reto
        k = rampa(t, 2.0, 3.5)                     # a mãe se inclina e encosta o rosto
        solta = rampa(t, 2.0, 3.0)                 # as mãos largam o laço, que fica preso no cabelo
        ar = math.sin(t * 1.9)                     # respiração

        # Teca de três quartos, virada para a janela: o rosto e o laço aparecem juntos
        senta_em(t8, bx, by, QUARTO["alt"], -42); t8.corpo_(frente=.5 * ar)
        t8.mao("d", ("t", -.07, -.29, .18), cotovelo=(.6, .3, -.8)).mao("e", ("t", .07, -.29, .18), cotovelo=(.6, .3, -.8))
        t8.olha(lado=0, cima=2 - 3 * k, tomba=4 * k); t8.pisca_em(t, .9, 2.7, 4.3, triste=0)
        puxa = math.sin(math.pi * a) * (1 + .3 * math.sin(t * 9))
        laco.rotation_euler = (0, math.radians(38 * (1 - a)), math.radians(-108)); laco.scale = (1.4 * (.84 + .16 * a), 1.4, 1.4)

        # a mãe, em pé atrás dela, curvada: o rosto termina acima e à direita da cabeça da filha, virado para a câmera
        m.em(.382, .62, 0, -16).corpo_(frente=mistura(40, 50, k) + .4 * ar, abaixa=0)
        # uma mão na alça de trás do laço, a outra na ponta da fita: as duas giram com ele e deixam o centro à vista
        ossos(); M = laco.matrix_world.copy(); alca, fita = M @ V((-.105, 0, 0)), M @ V((-.045, .004, -.135))
        d0 = alca + V((.01 + .015 * puxa, .09, .01)); e0 = fita + V((.07 + .03 * puxa, .01, -.025 - .02 * puxa))
        d1, e1 = V((-.02, .22, .95)), V((.27, -.04, .87))      # depois, a direita pousa nas costas da filha e a esquerda no braço, abaixo da fita
        m.mao("d", tuple(d0.lerp(d1, solta)), cotovelo=(-.8, .1, -.5)); m.mao("e", tuple(e0.lerp(e1, solta)), cotovelo=(.8, .1, -.6))
        m.olha(lado=mistura(12, 10, k), cima=mistura(16, 40, k), tomba=-8 * k)
        m.pisca_em(t, 1.3, 3.2, 4.6, triste=0)

        camera((.06, -2.78 + .02 * t, 1.22), (.08, 0, 1.13), 50, foco=(.06, .02, 1.22), abertura=3.2)
    return quadro
