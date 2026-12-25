from set import *
DUR = 5.2
X, Y = -1.0, -.6                                    # onde o Alemão fica, no centro livre da oficina


def sorriso(p, pele=CLARA):
    """Boca curva, com os cantos para cima, no lugar da boca reta."""
    m = feltro([c * .45 for c in pele]); P = []
    for k in range(9): u = k / 4 - 1; P.append(no_rosto(p, .30 * u, -.80, -.52 + .15 * u * u) + V((0, -p.R * .035, 0)))
    for a, b in zip(P, P[1:]): entre(a, b, p.R * .026, m, p.cabeca, amassa=0)
    mostra(p.boca, False)


def monta():
    ceu("manha"); oficina(); luz_oficina("dia", (X, Y, 1.75))
    p, f = alemao38(), teca4(); sorriso(p); sorriso(f); L = pano("mao")
    f.raiz.parent = p.tronco; f.raiz.scale = (f.k / p.k,) * 3          # ela vai presa ao tronco dele: gira junto

    def quadro(t):
        k = rampa(t, .3, .9) * (1 - rampa(t, 4.1, 4.7)); a = math.sin(2 * math.pi * (t - .3) / 4.4) * k; g = 17 * a
        p.em(X, Y, 0, g).corpo_(lado=2.5 * a)

        # Teca: quadril atrás do pescoço dele, coxas por cima dos ombros, canelas no peito
        f.em(0, .235, .425).senta(.45).corpo_(frente=8, lado=-3 * a)
        for (q, j), x in zip(f.pernas, (-1, 1)):
            q.rotation_euler = (math.radians(-88), 0, math.radians(13 * x)); q.scale = (1, 1, 2)
            j.rotation_euler = (math.radians(90), 0, 0); j.scale = (1, .5, 1)

        # ele segura os dois tornozelos
        p.mao("d", ("t", -.222, -.225, .515), cotovelo=(1, -.1, -.7)).mao("e", ("t", .222, -.225, .515), cotovelo=(1, -.1, -.7))
        p.olha((X, -3.7, 1.78), k=.75).pisca_em(t, 1.5, 3.7, espanto=.3)

        # uma mão dela na careca do pai, a outra balança o pano no alto
        ossos(); f.mao("e", tuple(p.cabeca.matrix_world @ V((.085, .05, .31))), cotovelo=(1, .3, -.3))
        v = .25 + .75 * rampa(t, .2, .8) * (1 - .7 * rampa(t, 4.2, 4.9)); s = math.sin(2 * math.pi * 1.1 * t) * v
        f.mao("d", ("t", -.44 - .06 * s, -.12, 1.01), cotovelo=(1, .2, -.3))
        f.olha((X, -3.7, 1.95), tomba=4 * a, k=.85).pisca_em(t, 2.3, 4.6, espanto=.4)
        atraso = math.sin(2 * math.pi * 1.1 * t - .9) * v
        L.location = f.ponto_mao("d"); L.rotation_euler = (math.radians(6 * atraso), math.radians(30 + 20 * atraso), math.radians(g))

        camera((X, -3.7 + .015 * t, 1.35), (X, Y, 1.68), 42, foco=(X, Y - .05, 1.85), abertura=4)
    return quadro
