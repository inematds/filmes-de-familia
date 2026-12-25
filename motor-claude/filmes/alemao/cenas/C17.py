from set import *
DUR = 5.8


def monta():
    """Noite, oficina fechada: ele esfrega as mãos na bacia, ergue as duas contra a lâmpada, e elas continuam pretas."""
    ceu("noite", luz=.6); nevoa((.03, .028, .03), 50, 90, .1)
    oficina(capo=False, erguido=False, luzes_teto=False)
    luz_oficina("noite", (-.6, 2.6, 1.4))

    # ele fica na ponta livre da bancada, de três quartos para a câmera
    PX, PY, G = -.34, 2.74, -78; a = math.radians(G)
    def lugar(d, s, z):
        """d = metros à frente dele; s = metros para a esquerda dele; z = altura."""
        return V((PX + d * math.sin(a) + s * math.cos(a), PY - d * math.cos(a) + s * math.sin(a), z))

    topo = OFICINA["topo"]; p = alemao38()
    for q in p.tronco.children:                                                  # o zíper, com o tronco curvado, parecia uma haste solta
        if q.name.startswith("vara"): mostra(q, False)
    B = bacia(); B.location = lugar(.56, 0, topo)
    S = sabao(); S.scale = (1.6,) * 3; S.data.materials[0] = liso((.92, .78, .40), .4)      # barra grande e clara, que se lê de longe
    lp = lugar(.80, -.10, 2.08); _, luz = lampada_pendurada(lp.x, lp.y, lp.z, 22)
    painel((-1.75, 1.55, 1.15), lugar(.35, 0, 1.65), 9, .7, (1, .72, .42))       # o rebatido quente da água, no rosto curvado

    # espuma na água: uma camada só, encostada, no lado da bacia que a câmera vê, com um vão para o sabão
    longe, direita = V((.566, .824, 0)), V((.824, -.566, 0))                      # vistos da câmera
    esp = feltro((.80, .79, .74), var=.05, relevo=.2); r = random.Random(17)
    for k in range(120):
        w, v = r.uniform(-.155, .155), r.uniform(-.02, .155)
        if math.hypot(w, v) > .158 or (abs(w) < .075 and v < .075): continue
        c = direita * w + longe * v
        bola(r.uniform(.012, .025), esp, B, (c.x, c.y, r.uniform(.076, .088)), (1, 1, .7), sub=2, amassa=.05, semente=k)

    na_agua = lugar(.56, 0, topo + .097) + longe * .03                           # o sabão boiando, acima da linha da borda

    def quadro(t):
        k = rampa(t, 2.3, 3.7)                                                   # as mãos saem da bacia
        e = 1 - rampa(t, 1.95, 2.35); w = 2 * math.pi * 1.3 * t                  # o esfregar, que vai parando
        p.em(PX, PY, 0, G)
        p.corpo_(frente=mistura(30, 8, k) + 1.2 * e * math.sin(w))

        # uma mão por cima da outra, com o sabão no meio; depois as duas abertas, lado a lado, diante da lâmpada
        vida = .006 * math.sin(t * 1.9) * k
        d0 = lugar(.53 - .025 * e * math.sin(w), -.03, 1.01)
        e0 = lugar(.54 + .040 * e * math.sin(w), .03 + .020 * e * math.cos(w), 1.145)
        d1, e1 = lugar(.47, -.17, 1.50 + vida), lugar(.47, .07, 1.50 - vida)
        cot = (mistura(.9, .4, k), .2, mistura(.1, -1.0, k))
        p.mao("d", d0.lerp(d1, k), cotovelo=cot).mao("e", e0.lerp(e1, k), cotovelo=cot)

        p.olha(lugar(.54, -.02, 1.05).lerp(lugar(.52, -.05, 1.56), k), k=mistura(.5, .85, k))
        p.pisca_em(t, 1.2, 4.0, 5.1, triste=.45 + .55 * rampa(t, 3.5, 4.4))

        # a barra aparece entre as palmas, do lado da câmera, e escorrega para a água quando as mãos começam a subir
        q = rampa(t, 2.42, 2.72); frente = lugar(1, 0, 0) - lugar(0, 0, 0); esquerda = lugar(0, 1, 0) - lugar(0, 0, 0)
        preso = (p.ponto_mao("d") + p.ponto_mao("e")) / 2 + frente * .068 + esquerda * .015
        S.location = preso.lerp(na_agua, q) + frente * (.06 * math.sin(math.pi * q))
        S.rotation_euler = (math.radians(8 * q), 0, math.radians(G + 43))

        luz.data.energy = 22 * (1 + .025 * treme(t, 5))
        camera((-2.50 + .010 * t, .10 + .015 * t, 1.50), (-.745, 2.654, 1.49), 37, abertura=3.2, foco=(-.72, 2.66, 1.60))
    return quadro
