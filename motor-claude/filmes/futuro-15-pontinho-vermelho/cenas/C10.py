from set import *
DUR = 6.2


def monta():
    ceu("noite", estrelas=1.5, luz=1.1); H = campo(semente=1, capim=(.15, .16, .075)); luar(1.6); painel((-2.5, -6, 3), (0, 0, 1.2), 55, 3.5, (.55, .67, 1)); cerca([(-14, 5.5), (14, 6.2)], H); estrela(raio=.34); p = pai41(3); L = Lampiao(48, tam=1.15); s = sorriso(p, 0); p.chapeu.rotation_euler = (math.radians(10), 0, 0)

    def quadro(t):
        k = rampa(t, 1.0, 3.2); z = H(-.42, 0); p.em(-.42, 0, z, 34).corpo_(frente=mistura(9, -5, k)); p.mao("e", V((.02, -.18, z + .86)).lerp(V((-.02, -.24, z + 1.86)), k), cotovelo=(.7, .1, -.6)).mao("d", None); L.em(p.ponto_mao("e") + V((0, -.02, .30 * k - .03))); L.lig(1 + .5 * k, t); p.olha(V((.1, -.6, 1.0)).lerp(V((1.4, -2.6, 4.2)), k)).pisca_em(t, 1.0, 3.5, 5.1, triste=.8); s(.7 * rampa(t, 3.4, 4.4)); camera((.05, -3.7 + .10 * t, 1.18), (.08, 0, 1.58), 32)
    return quadro
