from set import *
DUR = 5.2


def dobra(p, lado):
    """Os quatro dedos de uma mão, com a base de cada um guardada."""
    return [(o, o.location.copy()) for o in p.bracos[lado][2].children if o.name.startswith("vara")]


def fecha(D, graus, sobe=0.0):
    """Dobra os dedos para o lado da palma (+y da mão). Acima de 90 graus eles voltam por cima dela: punho. sobe levanta a base."""
    a = math.radians(graus)
    for o, b in D: q = b + V((0, sobe, 0)); aponta(o, q, q + V((0, math.sin(a), -math.cos(a))))


def vira_mao(p, lado, dedos_, palma):
    """Gira a mão no pulso: para onde vão os dedos e para onde olha a palma, em direções do mundo. Chame depois de mao()."""
    ossos(); z = -V(dedos_).normalized(); y = V(palma); y = (y - z * y.dot(z)).normalized(); x = y.cross(z)
    p.bracos[lado][2].rotation_quaternion = p.tronco.matrix_world.to_quaternion().inverted() @ Matrix((x, y, z)).transposed().to_quaternion()


def boca_que_sorri(p, n=8):
    """Troca a boca reta por uma curva. Devolve sorri(k): 0 = reta, 1 = cantos para cima."""
    mostra(p.boca, False); R = p.R

    def curva(k):
        P = []
        for i in range(n + 1):
            u = i / n * 2 - 1; dx = (.24 + .09 * k) * u; dz = -.53 - .03 * k + .17 * k * u * u
            P.append(no_rosto(p, dx, -math.sqrt(1 - dx * dx - dz * dz), dz) + V((0, -R * .02, 0)))
        return P
    P = curva(1); S = [entre(q, w, R * .028, p.boca.data.materials[0], p.cabeca) for q, w in zip(P, P[1:])]

    def sorri(k):
        P = curva(k)
        for o, q, w in zip(S, P, P[1:]): aponta(o, q, w)
    return sorri


def monta():
    """A senhora oferece as notas; o Alemão fecha a mão dela com a dele e balança a cabeça."""
    ceu("tardinha"); oficina(); luz_oficina("dourado", (-1.03, -.1, 1.35))
    painel((-.15, -2.4, 1.6), (-1.42, 0, 1.40), 24, 1.2, (1, .80, .60))      # abre o rosto dela, que está de costas para o portão
    a, s, N = alemao38(), senhora(), notas(4, 3)
    a.em(-.74, 0, 0, -46); s.em(-1.42, 0, 0, 65); da, ds = dobra(a, "e"), dobra(s, "d"); sorriso = boca_que_sorri(a)
    olho_a = V((-.80, -.10, 1.76)); inc = math.radians(35)

    def quadro(t):
        k = rampa(t, .5, 2.0); c = rampa(t, 1.3, 2.0); volta = rampa(t, 2.0, 3.0); empurra = V((-.05, 0, .01)) * volta
        resp = .004 * math.sin(t * 2.2)

        # ela: a mão estendida, os dedos que se fecham em punho com as notas dentro
        s.em(-1.42, 0, 0, 65).corpo_(frente=3)
        s.mao("d", tuple(V((-1.10, -.24, 1.02 + resp)) + empurra)).mao("e", ("t", .07, -.23, .20), cotovelo=(.7, .3, -.8))
        fecha(ds, mistura(12, 140, c), .022 * c)
        s.olha(V((-.98, -.28, 1.10)).lerp(olho_a, rampa(t, 1.9, 2.8)), k=mistura(.7, 1, rampa(t, 1.9, 2.8)))
        s.pisca_em(t, 1.9, 4.1, triste=mistura(.7, .35, volta), sorri=.8 * rampa(t, 3.0, 3.9), espanto=.4 * volta)
        aberta = s.ponto_mao("d") + V((.022, -.032, .034)); M = s.bracos["d"][2].matrix_world.copy()
        N.location = aberta.lerp(M @ V((.012, .026, -.045)), c); N.scale = (mistura(1, .5, c), mistura(1, .7, c), 1)
        N.rotation_euler = (math.radians(mistura(48, 25, c)), 0, mistura(-.15, 1.3, c))

        # ele: a mão sobe, pousa por cima da dela e a envolve; o lugar sai da própria mão dela
        ex, ey, ez = [M.col[i].to_3d().normalized() for i in range(3)]; frente = -ez; fora = ey * math.cos(inc) + ex * math.sin(inc)
        pousa = M.to_translation() + frente * .098 + fora * .082
        a.em(-.74, 0, 0, -46).corpo_(frente=mistura(3, 6, k))
        m = V((-.70, -.32, .98)).lerp(pousa, k) + V((0, 0, .09 * math.sin(math.pi * k)))
        a.mao("d", None).mao("e", tuple(m)); vira_mao(a, "e", V((-.62, -.31, -.72)).lerp(-frente, k), -fora); fecha(da, mistura(10, 42, c))

        # o "não" com a cabeça, manso, com o rosto em três quartos para a câmera
        nao = rampa(t, 2.2, 2.5) * (1 - rampa(t, 3.9, 4.4))
        a.olha(lado=-6 + 14 * math.sin(2 * math.pi * 1.1 * (t - 2.2)) * nao, cima=-14)
        a.pisca_em(t, .9, 3.1, 4.6, triste=.35); sorriso(mistura(.4, 1, rampa(t, 1.6, 2.6)))

        camera((-1.03, -3.12 + .018 * t, 1.45), (-1.03, 0, 1.37), 44, foco=(-1.03, -.12, 1.4), abertura=3.4)
    return quadro
