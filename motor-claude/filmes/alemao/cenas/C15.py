from set import *
DUR = 5.6


def monta():
    """O pai abre os braços, a filha recua um passo. A C25 usa este mesmo enquadramento, já sem o vazio no meio."""
    ceu("manha"); L = portao(45); H = L.H; luzes("tarde", (0, 0, 1.1))
    p, f = alemao38(), teca8(); PX, PY = .80, 0.0; GP, GF = -50, 68; S = .42                     # GP: três quartos para a câmera; S = o tamanho do passo para trás
    a = math.radians(GF); tras = V((-math.sin(a), math.cos(a), 0)); ini = V((-.42, -.08, 0)); perna = f.quadril * f.k

    # a boca do pai: uma linha que curva para cima no sorriso e para baixo quando ele some
    R = p.R; NB = 8; LB = R * .08; mb = feltro((.17, .055, .04), var=.08, relevo=.1); mostra(p.boca, False)
    labio = [capsula(R * .038, LB, mb, p.cabeca, nome="labio") for _ in range(NB)]

    def boca(k):
        """k = 1 sorriso aberto; k = 0 boca caída."""
        larg, curva = mistura(.21, .33, k), mistura(-.10, .21, k); P = []
        for i in range(NB + 1):
            u = i / NB * 2 - 1; x = larg * u; z = .42 + curva * (u * u - .4)
            y = -.95 * math.sqrt(1 - (x / .93) ** 2 - ((z - .92) / 1.06) ** 2) - .02
            P.append(V((x, y, z)) * R)
        for o, q, w in zip(labio, P, P[1:]): aponta(o, q, w); o.scale = (1, 1, (w - q).length / LB)

    def quadro(t):
        # o pai: abre os braços, espera, e o sorriso some; os braços continuam abertos
        abre = rampa(t, .1, 1.0); some = rampa(t, 2.7, 3.9); ar = .004 * math.sin(t * 2.2)
        p.em(PX, PY, H(PX, PY) + .03, GP).ajoelha(); p.corpo_(frente=mistura(3, 8, abre) - 6 * some)
        for d, x, lx, ly in (("d", -1, .50, -.42), ("e", 1, .58, -.30)):                          # a mão "e" abre mais, para fora do corpo na linha da câmera
            p.mao(d, ("t", x * mistura(.30, lx, abre), mistura(-.34, ly, abre), mistura(.20, .46, abre) - .06 * some + ar), cotovelo=(.7, .2, -.8))

        # a filha: um pé vai para trás, o corpo vai junto, o outro pé acompanha
        h = rampa(t, 1.7, 2.8); p1, p2 = rampa(t, 1.6, 2.2), rampa(t, 2.3, 2.9); q = ini + tras * (S * h)
        c1, c2 = (math.degrees(math.atan((h - k) * S / perna)) for k in (p1, p2)); s1, s2 = math.sin(math.pi * p1), math.sin(math.pi * p2)
        baixa = f.quadril * (1 - math.cos(math.radians(min(abs(c1), abs(c2)))))
        f.em(q.x, q.y, H(q.x, q.y), GF).pose_pernas((c1 + 11 * s1, 24 * s1), (c2 + 11 * s2, 24 * s2))
        f.corpo_(frente=-5 * h, abaixa=baixa); m = rampa(t, 1.5, 2.7)
        for d, x, y1, z1 in (("d", -1, -.215, .41), ("e", 1, -.19, .45)):                         # as mãos se recolhem, coladas no peito
            f.mao(d, ("t", x * mistura(.27, .05, m), mistura(-.03, y1, m), mistura(.04, z1, m) + ar * m), cotovelo=(.6, mistura(.3, 0, m), -.9))

        # os olhares: ela vai do rosto dele para as mãos; ele fica voltado para ela, em três quartos, com a boca à vista
        rosto_p = V((PX - .08, PY, 1.36)); maos = V((.38, -.10, .90))
        p.olha(V((-.33, -.82, 1.27)).lerp(V((-.33, -.82, 1.04)), some)).pisca_em(t, 1.3, 3.2, 4.7, triste=.9 * some); boca(1 - some)
        f.olha(rosto_p.lerp(maos, rampa(t, .7, 1.3)), k=.9).pisca_em(t, .6, 2.2, 4.1, triste=.7 * rampa(t, 1.2, 2.2), espanto=.4 * rampa(t, 1.2, 1.7))
        camera(**QUADRO_ABRACO)
    return quadro
