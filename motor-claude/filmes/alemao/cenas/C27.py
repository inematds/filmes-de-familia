from set import *
DUR = 6.4


def sorriso(p):
    """Boca curva, colada na pele, no lugar da boca reta. Devolve poe(k): 0 = quase reta, 1 = sorriso aberto."""
    R, N = p.R, 8; m = feltro((.11, .03, .025), var=.08, relevo=.1); mostra(p.boca, False)
    L = [capsula(R * .038, R * .10, m, p.cabeca, amassa=0, nome="sorriso") for _ in range(N)]

    def poe(k):
        w = R * mistura(.20, .38, k); alto = R * .17 * k; z0 = R * ((.44 if p.crianca else .40) - .05 * k); P = []
        for i in range(N + 1):
            u = i / N * 2 - 1; x = u * w; z = z0 + alto * u * u
            y = -R * .95 * math.sqrt(max(0, 1 - (x / (R * .93)) ** 2 - ((z - R * .92) / (R * 1.06)) ** 2)) - R * .025
            P.append(V((x, y, z)))
        for o, a, b in zip(L, P, P[1:]): aponta(o, a, b); o.scale = (1, 1, (b - a).length / (R * .10))
    return poe


def celular_visivel(p, cel):
    """Depois de na_orelha: o aparelho encosta na bochecha e mostra as costas pretas para a câmera; a mão segura por baixo."""
    R = p.R; p.mao("e", tuple(p.cabeca.matrix_world @ V((R * 1.60, -R * .42, R * .08))), cotovelo=(.9, -.3, -.8)); ossos(); M = p.cabeca.matrix_world
    a = math.radians(40); n = V((math.cos(a), -math.sin(a), 0)); lado = V((math.sin(a), math.cos(a), 0))
    cz = -n; cy = (lado * .34 + V((0, 0, .94))).normalized(); cx = cy.cross(cz); Q = Matrix((cx, cy, cz)).transposed().to_quaternion()
    cel.raiz.location = M @ (n * R * 1.0 + lado * R * .45 + V((0, 0, R * .80)))
    cel.raiz.rotation_mode = "QUATERNION"; cel.raiz.rotation_quaternion = M.to_quaternion() @ Q


def monta():
    """Espelho da C06: o mesmo capô, e no lugar do cliente está a Teca, que põe a chave na mão do pai."""
    ceu("tardinha"); oficina(capo=True); luz_oficina("dourado", (-.4, .9, 1.4))
    lampada_pendurada(-2.35, 2.3, 2.42, 45); lampada_pendurada(-.28, 2.4, 2.48, 40)
    p, f = alemao38(), teca8(sujas=True, manchado=True, nariz=True); cel = Celular(); K = chave(1.1)
    cel.raiz.scale = (1.2,) * 3; ri_p, ri_f = sorriso(p), sorriso(f)
    f.nariz.location = (0, -f.R * 1.10, f.R * .82); f.nariz.scale = (1.3,) * 3      # a pinta sai da ponta do nariz e aparece também de lado
    for m in f.marcas: mostra(m)
    cx, cy, topo = .18, .66, .34; caixote((cx, cy, 0), (.56, .44, topo), -8)
    pn = pano("ombro", f.tronco); pn.location = (.135, 0, .655); pn.scale = (1.2, 1.5, 1.2)
    po = Flocos((-.5, 1.0, 1.6), 36, 1.7, (1, .74, .42), .8, .004, (.03, 0, .015))

    # a mão dele: espera, aberta, depois recolhe com a chave
    A0, A1, A2 = V((-.52, .70, 1.12)), V((-.44, .78, 1.22)), V((-.49, .73, 1.29))
    # a mão dela: junto do corpo, sobre a palma dele, de volta
    T0, T1, T2 = V((-.06, .50, 1.16)), V((-.25, .76, 1.29)), V((.0, .49, 1.12))

    def quadro(t):
        abre = rampa(t, .2, 1.2); leva = rampa(t, .5, 2.0); solta = rampa(t, 2.4, 3.3); fim = rampa(t, 2.7, 3.7); resp = math.sin(t * 1.9)
        feliz_p = mistura(.35, 1, rampa(t, 2.2, 3.2)); feliz_f = mistura(.45, 1, rampa(t, 2.0, 3.0))

        # o pai: celular no ouvido, a mão direita estendida sem olhar
        p.em(-.80, 1.12, 0, 50).corpo_(frente=3 + .5 * resp)
        p.mao("d", tuple(A0.lerp(A1, abre).lerp(A2, fim)), cotovelo=(.5, .2, -1.0))
        p.olha(V((-1.15, -1.5, 1.42)).lerp(V((-1.15, -1.5, 1.58)), rampa(t, 3.0, 4.1)), tomba=1.2 * math.sin(t * 1.4) + 4 * fim)
        na_orelha(p, cel, "e"); celular_visivel(p, cel); cel.lig(.25)
        p.pisca_em(t, 1.5, 3.2, 5.3, sorri=feliz_p, triste=-.35, espanto=.7 * feliz_p); ri_p(feliz_p)

        # a Teca, em cima do caixote
        f.em(cx, cy, topo, -42).corpo_(frente=2 + 5 * leva * (1 - solta) + .5 * resp)
        f.mao("d", tuple(T0.lerp(T1, leva).lerp(T2, solta)), cotovelo=(.5, .2, -1.0))
        f.mao("e", ("t", .15, -.25, .13), cotovelo=(.7, .2, -.8))
        f.olha(V((-.35, .10, 1.32)).lerp(V((-.47, -.34, 1.73)), rampa(t, 2.5, 3.4)))
        f.pisca_em(t, .4, 2.5, 4.6, sorri=feliz_f, triste=-.35, espanto=.7 * feliz_f); ri_f(feliz_f)

        # a chave: na mão dela, depois na palma dele
        g = math.radians(mistura(-35, -82, leva)); d = V((math.sin(g), 0, math.cos(g)))
        dela = f.ponto_mao("d") + d * .07; dele = p.ponto_mao("d") + V((.035, -.01, .05))
        K.location = dela.lerp(dele, rampa(t, 1.9, 2.2)); K.rotation_euler = (0, g, 0)

        po.anda(t); camera(**{**QUADRO_CAPO, "pos": (-.55, -4.10 + .025 * t, 1.62)})
    return quadro
