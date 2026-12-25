from set import *
DUR = 5.6


def monta():
    """O avô, agachado ao lado da bicicleta, recusa a nota do vizinho com a palma aberta. O menino vê tudo de perto."""
    ceu("manha"); L = quintal(); H = L.H; luzes("manha", (.75, -.2, 1.1))
    a, m, v = avo40(), alemao7(), vizinho(); P = pano("mao"); N = notas(1); N.scale = (1.25,) * 3
    za, zm, zv = H(.42, -.20), H(-.06, .08), H(1.72, -.30)
    joelho, palma = V((.70, -.36, za + .56)), V((.86, -.31, za + 1.14))              # a mão limpa de pano: do joelho para o alto
    perto, longe = V((1.50, -.36, zv + .93)), V((1.32, -.34, zv + 1.06))             # a mão do vizinho

    def quadro(t):
        oferece = rampa(t, .25, 1.2) - .30 * rampa(t, 3.7, 4.7); ergue = rampa(t, 1.2, 2.1)
        nega = rampa(t, 2.0, 2.4) * (1 - rampa(t, 3.8, 4.4)); resp = math.sin(t * 1.9)

        # o vizinho estende a nota
        v.em(1.72, -.30, zv, -58); v.corpo_(frente=5 + 4 * oferece); v.mao("e", None)
        v.mao("d", perto.lerp(longe, oferece), cotovelo=(.3, .2, -1))
        v.olha((.50, -.90, za + 1.25), k=.6).pisca_em(t, 1.7, 4.2, triste=.35, sorri=.5 * rampa(t, 3.7, 4.5))
        N.location = v.ponto_mao("d") + V((-.10, -.028, .012)); N.rotation_euler = (math.radians(70), math.radians(6 + 1.5 * resp), 0)

        # o avô: pano na mão de perto, palma aberta na outra
        a.em(.42, -.20, za, 48).ajoelha(); a.corpo_(frente=5 - 3 * ergue + .4 * resp)
        a.mao("d", (.30, -.66, za + .64), cotovelo=(.5, .4, -.8))
        a.mao("e", joelho.lerp(palma, ergue), cotovelo=(.1, 0, -1))
        a.olha(V((1.20, -.85, za + 1.02)).lerp(V((1.60, -1.00, zv + 1.52)), rampa(t, .9, 1.6)))
        a.cabeca.rotation_euler.z += math.radians(14) * nega * math.sin(2 * math.pi * 1.05 * (t - 2.0))
        a.pisca_em(t, 1.1, 3.1, 4.7, triste=.2, sorri=ergue)
        P.location = a.ponto_mao("d"); P.rotation_euler = (math.radians(1.5 * resp), math.radians(2 * math.sin(t * 1.4)), math.radians(8))

        # o menino acompanha: primeiro a nota, depois a palma do pai
        m.em(-.06, .08, zm, 50); m.corpo_(frente=7 + .5 * resp); m.mao("d", None).mao("e", None)
        m.olha(V((1.20, -.80, zm + 1.06)).lerp(V((.86, -.65, zm + 1.20)), rampa(t, 1.4, 2.2)))
        m.pisca_em(t, .9, 2.7, 4.9, espanto=.5 * ergue, sorri=rampa(t, 2.8, 3.8))

        k = t / DUR
        camera((.85, -4.75 + .12 * k, 1.14), (.85, 0, .97), 42, foco=(.62, -.25, 1.15), abertura=4)
    return quadro
