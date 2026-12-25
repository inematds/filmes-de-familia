from set import *
DUR = 5.4

# O mesmo eixo da QUADRO_NARIZ, mais aberto e mais baixo: entram a ponta da bancada e as pernas dela penduradas.
QUADRO = {**QUADRO_NARIZ, "pos": (-.57, .30, 1.32), "alvo": (-.57, 2.60, 1.244), "lente": 36}


def so_o_indicador(p, lado="d"):
    """Encolhe os outros dedos e põe o indicador no eixo da mão: é ele que deixa a pinta."""
    m = p.bracos[lado][2]; D = [q for q in m.children if q.location.z < -.06]; ind = max(D, key=lambda q: q.location.x)
    for q in D:
        if q is ind: aponta(q, V((.010, 0, -.070)), V((0, 0, -.135)))
        else: q.scale = (1, 1, .35)


def ponta_no(p, lado, alvo, dica):
    """Leva a PONTA do indicador até o ponto do mundo. dica = para onde vai o cotovelo, nas medidas do tronco."""
    ossos(); x = p.bracos[lado][3]; o = V((x * p.ombro[0], 0, p.ombro[1])); v = p.tronco.matrix_world.inverted() @ V(alvo) - o
    A, B = p.la, p.lb + .12; u = v.normalized(); L = limita(v.length, B - A + .02, A + B - .006); h = (A * A - B * B + L * L) / (2 * L)
    q = V(dica); q = (q - u * q.dot(u)).normalized(); c = u * h + q * math.sqrt(max(0, A * A - h * h)); m = o + c + (u * L - c).normalized() * p.lb
    p.mao(lado, ("t", m.x, m.y, m.z), cotovelo=(x * c.x, c.y, c.z))


def ponta_do_nariz(p):
    ossos(); R = p.R; r = R * (.17 if p.crianca else .23); return p.cabeca.matrix_world @ V((0, -R * .99 - r * 1.10, R * .81))


class Sorriso:
    """Boca em arco pousada na pele, no lugar do tracinho: os cantos sobem até a bochecha e se leem de lado. abre(0..1)."""
    N = 12

    def __init__(s, p, pele=CLARA):
        s.p = p; s.c = p.R * .12; s.meio = -.453 if p.crianca else -.49; mostra(p.boca, False); m = feltro([c * .26 for c in pele], var=.08, relevo=.1)
        s.L = [capsula(p.R * .042, s.c, m, p.cabeca, sub=10, nome="sorriso", amassa=0) for _ in range(s.N)]

    def ponto(s, u, k):
        """u de -1 a 1, de um canto ao outro."""
        R = s.p.R; a = math.radians(mistura(8, 46, k)) * u; z = s.meio - .05 * k + .22 * k * u * u; h = math.sqrt(1 - z * z) * 1.01
        return V((R * .93 * h * math.sin(a), -R * .95 * h * math.cos(a), R * (.92 + 1.06 * z * 1.01)))

    def abre(s, k):
        P = [s.ponto(2 * i / s.N - 1, k) for i in range(s.N + 1)]
        for o, a, b in zip(s.L, P, P[1:]): aponta(o, a, b); o.scale = (1, 1, (b - a).length / s.c)
        return s


def monta():
    """Espelho da C11: agora é ela quem suja o nariz do pai, e depois o próprio."""
    ceu("tardinha"); oficina(); luz_oficina("dourado", alvo=(-.45, 2.6, 1.4)); painel((.02, .90, 1.9), (-.65, 2.6, 1.55), 12, .8, (1, .78, .55))
    f, p = teca8(sujas=True), alemao38(); so_o_indicador(f); sf, sp = Sorriso(f), Sorriso(p)
    pn = pano("ombro", f.tronco); pn.location = (-.115, 0, .655); pn.scale = (.9, 1.7, 1.1)       # o mesmo pano da C24
    for m in f.marcas: mostra(m)                       # as marcas do abraço continuam no vestido
    descanso, fim = V((-.50, 2.42, 1.29)), V((-.47, 2.42, 1.23))

    def quadro(t):
        k1, k2, k3 = rampa(t, .5, 1.4), rampa(t, 1.95, 2.9), rampa(t, 3.35, 4.2); r = math.sin(t * 1.7)
        # o pai, curvado até a altura dela; o braço da frente fica solto para não tapar o colo dela nem a bancada
        p.em(.03, 2.6, 0, -90).corpo_(frente=10 + .3 * r, abaixa=.10)
        p.mao("e", None).mao("d", (-.50, 2.90, .97))
        # no fim os dois rostos se abrem um pouco para a câmera, ainda um de frente para o outro
        p.olha((-.68, 2.52 - .22 * k3, 1.60 - .02 * k3), tomba=-3 * k3).pisca_em(t, 1.5, 3.7); sp.abre(.12 + .88 * rampa(t, 1.5, 2.2))
        # a Teca, sentada na ponta da bancada
        senta_em(f, -.75, 2.6, OFICINA["topo"], 90); f.corpo_(frente=6 + 1.5 * k1 * (1 - k2) + .3 * math.sin(t * 1.9 + 1))
        f.mao("e", ("t", .13, -.30, .08))
        f.olha((-.13, 2.52 - .22 * k3, 1.65), tomba=4 * k3).pisca_em(t, .3, 3.0, 4.7); sf.abre(.12 + .88 * rampa(t, 2.8, 3.6))
        # um gesto só: do nariz dele ao nariz dela
        a, b = ponta_do_nariz(p), ponta_do_nariz(f)
        d = descanso.lerp(a, k1).lerp(b, k2) - V((0, 0, .06 * math.sin(math.pi * k2))); d = d.lerp(fim, k3)
        perto = k2 * (1 - k3); ponta_no(f, "d", d, V((-.35, .10, -1.0)).lerp(V((-.40, -1.0, -.50)), perto))
        mostra(p.nariz, t >= 1.45); mostra(f.nariz, t >= 2.95)
        camera(**QUADRO)
    return quadro
