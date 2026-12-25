from set import *
DUR = 5.8

# ATENÇÃO: o arquivo da C26 não veio no pedido. O quadro aberto e o sorriso de perfil abaixo foram feitos aqui, não copiados dela.
# Para as duas cenas baterem, use os mesmos valores nas duas (o lugar certo de QUADRO_ABERTO e Sorriso é o set.py).
QUADRO_ABERTO = {**QUADRO_NARIZ, "pos": (-.45, 0, 1.55), "alvo": (-.45, 2.60, 1.36), "lente": 45, "foco": (-.45, 2.50, 1.45)}

DEDO = V((-.0125, -.010, -.136))                 # a ponta de um dedo do meio, na medida da mão


def toca(p, lado, ponto, cotovelo=(.35, .25, -1.0)):
    """Leva a PONTA DO DEDO (e não o pulso) até o ponto do mundo."""
    ponto = V(ponto); alvo = ponto.copy()
    for _ in range(6):
        p.mao(lado, tuple(alvo), cotovelo=cotovelo); ossos()
        alvo += ponto - p.bracos[lado][2].matrix_world @ DEDO


def ponta_nariz(p):
    ossos(); return p.nariz.matrix_world @ V((0, -.018, 0))


def caminho(a, b, k, folga):
    """De a até b, com uma barriga para +X no meio: a mão não raspa no corpo da Teca."""
    return a.lerp(b, k) + V((folga * 4 * k * (1 - k), 0, 0))


class Sorriso:
    """Boca que dá a volta no rosto e sobe pela bochecha: lê-se de perfil. em(k): 0 = traço quieto, 1 = riso aberto."""
    N, M = 28, 5

    def __init__(s, p):
        s.p = p; R = p.R; mostra(p.boca, False)                                  # a boca reta do estúdio some de perfil
        bm = bmesh.new(); X = [[bm.verts.new(c) for c in linha] for linha in s.pontos(0)]
        for a, b in zip(X, X[1:]):
            for j in range(s.M): bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]))
        s.boca = malha("sorriso", bm, feltro((.15, .032, .028), var=.10, relevo=.1), p.cabeca)
        s.macas = []; c = V((0, 0, R * .92)); m = feltro((.76, .37, .27), var=.08, relevo=.22, grao=46)
        for x in (-1, 1):
            q = c + (no_rosto(p, x * .75, -.65, -.10) - c) * .90
            s.macas.append(bola(R * .19, m, p.cabeca, q, sub=3, amassa=.01))
        s.em(0)

    def pontos(s, k):
        """A boca pousada na pele: cantos altos, meio aberto."""
        R = s.p.R; A = math.radians(mistura(15, 56, k)); z0 = R * (.44 if s.p.crianca else .42); L = []
        for i in range(s.N + 1):
            u = i / s.N * 2 - 1; a = u * A; alto = z0 + R * .24 * k * u * u
            esp = R * (.035 + (.012 + .20 * k) * max(0, 1 - u * u) ** .7); linha = []
            for j in range(s.M + 1):
                z = alto - esp * j / s.M; h = (z - R * .92) / (R * 1.06); r = math.sqrt(max(0, 1 - h * h)) * 1.03
                linha.append((R * .93 * r * math.sin(a), -R * .95 * r * math.cos(a), z))
            L.append(linha)
        return L

    def em(s, k):
        k = limita(k); me = s.boca.data
        me.vertices.foreach_set("co", [c for linha in s.pontos(k) for q in linha for c in q]); me.update()
        for b in s.macas: b.scale = (mistura(.45, 1, k),) * 3                     # quieta, a maçã do rosto fica dentro da cabeça
        return s


def monta():
    """A brincadeira da graxa no nariz, em quadro aberto: a bancada, as mãos e os dois rostos."""
    ceu("tardinha"); oficina(); luz_oficina("dourado", alvo=(-.45, 2.6, 1.45))
    painel((.15, .70, 1.90), (-.70, 2.6, 1.45), 32, 1.0, (1, .74, .48))          # enche o rosto da Teca, que está de costas para o portão
    p, f = alemao38(), teca4(); riso_p, riso_f = Sorriso(p), Sorriso(f)
    descanso_p, descanso_f = V((-.64, 2.40, .945)), V((-.56, 2.50, 1.03))        # as pontas dos dedos: ele na beira da bancada, ela no colo

    def quadro(t):
        vai_p = rampa(t, .5, 1.5) * (1 - rampa(t, 1.95, 2.8))                    # o dedo dele no nariz dela
        vai_f = rampa(t, 2.8, 3.75) * (1 - rampa(t, 4.2, 5.0))                   # a mãozinha dela no nariz dele
        perto = rampa(t, 2.6, 3.6); volta = rampa(t, 4.2, 5.0); ar = math.sin(t * 1.7)

        # corpos: ele de joelhos dobrados, na altura dela; ela na ponta da bancada
        p.em(.06, 2.6, 0, -90); p.pose_pernas((32, 72), (32, 72)); p.corpo_(frente=16 + 3 * perto - 1.5 * volta + .25 * ar, abaixa=.18)
        senta_em(f, -.75, 2.6, OFICINA["topo"], 90); f.corpo_(frente=5 + 7 * perto - 4 * volta + .3 * ar)

        # as mãos de trás ficam apoiadas
        p.mao("d", (-.58, 2.80, .97)); f.mao("e", (-.60, 2.70, 1.03))

        # um olha para o outro, com o rosto um nada virado para a câmera
        p.olha((-.70, 2.53, 1.46), tomba=2 * volta); f.olha((-.25, 2.53, 1.56), tomba=-3 * volta)

        # as mãos do lado da câmera fazem a brincadeira: sobem pelo vão entre os dois, por baixo dos rostos
        toca(p, "e", caminho(descanso_p, ponta_nariz(f), vai_p, .12))
        toca(f, "d", caminho(descanso_f, ponta_nariz(p), vai_f, .05))

        # a pinta nasce debaixo do dedo e aparece quando ele sai
        mostra(f.nariz, t > 1.6); mostra(p.nariz, t > 3.9)

        p.pisca_em(t, .4, 3.95, 5.3)
        f.pisca_em(t, 1.65, 3.0, 4.9, espanto=.8 * rampa(t, 1.1, 1.5) * (1 - rampa(t, 1.9, 2.5)))

        # os dois abrem o sorriso com a primeira pinta, e mais ainda com a segunda
        abre, mais = rampa(t, 1.6, 2.2), rampa(t, 3.9, 4.4)
        riso_p.em(.15 + .60 * abre + .25 * mais); riso_f.em(.10 + .70 * abre + .20 * mais)
        camera(**QUADRO_ABERTO)
    return quadro
