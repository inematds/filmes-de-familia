from set import *
DUR = 6.2


def monta():
    """A C03 anos depois: a neta serve o pão inteiro e a avó o segura com as duas mãos. Mesmo quadro, com aproximação sem volta."""
    ceu("manha", forca=.8, luz=.4); K = Cozinha(forno=1, lamp=20, enche=75, contra=24, pratos=("menina",))      # mesma manhã da C13
    painel((.15, -1.5, 1.95), (0, .36, 1.05), 9, .6, (1, .74, .48))                # reforço quente no rosto da avó e no pão
    a, n, i = avo(2), neta(2), neto(2); P = pao()
    x, y, z = PRATOS["menina"]; ALTO, POUSO = V((-.33, .24, 1.19)), V((x, y, z + .012))      # o pão passa por cima do lampião e desce à direita dele

    def quadro(t):
        poe = rampa(t, .4, 2.3); solta = rampa(t, 2.4, 3.3); pega = rampa(t, 2.7, 4.0); ar = math.sin(t * 1.7)
        pp = ALTO.lerp(POUSO, poe); P.location = pp; P.rotation_euler = (0, 0, mistura(.16, 0, poe)); meio = pp + V((0, 0, .06))

        # a neta, de pé no lugar que era da avó: põe o pão e recolhe a mão
        n.em(*SERVE[:2], 0, SERVE[2]); n.corpo_(frente=mistura(12, 21, poe) - 4 * solta + .3 * ar, abaixa=.08)
        m = (pp + V((-.155, -.01, mistura(.05, .095, poe)))).lerp(V((-.54, .20, .825)), solta) + V((0, 0, .05 * math.sin(math.pi * solta)))
        n.mao("d", m, cotovelo=(.6, .2, -.8)).mao("e", (-.42, .36, .82), cotovelo=(.6, .3, -.7))
        n.olha(meio.lerp(V((.08, .40, 1.24)), solta), k=.6).pisca_em(t, 2.5, 5.0, sorri=.4 + .6 * solta, triste=.3 * solta)

        # a avó, no lugar que era da menina: segue o pão com os olhos e fecha as duas mãos nele
        senta_no_banco(a, LUGAR_MENINA).corpo_(frente=12 + 2 * pega + .4 * ar)
        a.mao("d", V((-.12, .39, .82)).lerp(V((-.185, .305, .865)), pega) + V((0, 0, .03 * math.sin(math.pi * pega))), cotovelo=(.6, .25, -.5))
        a.mao("e", V((.21, .37, .82)).lerp(V((.085, .305, .865)), pega) + V((0, 0, .03 * math.sin(math.pi * pega))), cotovelo=(.6, .25, -.5))
        a.olha(meio, k=.55).pisca_em(t, 1.0, 2.6, 4.6, triste=.35 + .45 * pega, sorri=pega)

        # o neto, quieto no lugar dele de criança
        senta_no_banco(i, LUGAR_MENINO, -10).corpo_(frente=6 + .4 * math.sin(t * 1.5 + 1))
        i.mao("d", (.52, .32, .835), cotovelo=(.5, .3, -.7)).mao("e", (.66, .31, .835), cotovelo=(.5, .3, -.7))
        i.olha(V((-.05, .26, 1.0)), k=.5).pisca_em(t, 1.7, 4.2, triste=.3, sorri=.5 * pega)

        K.vive(t); camera(**quadro_mesa(rampa(t, .5, 5.4)))
    return quadro
