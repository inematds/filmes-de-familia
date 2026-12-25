from set import *
DUR = 5.0


def monta():
    """O pano caído no portão: os sapatos claros chegam, ela se agacha, pega o pano e olha para dentro."""
    ceu("tardinha"); L = portao(62); H = L.H; luzes("dourado", (-.35, .45, .75))
    painel((2.7, -1.5, 1.5), (-.4, .5, .7), 42, 1.6, (1, .80, .58))                       # enche o rosto, que olha para a direita
    painel((1.0, 3.6, 2.3), (-.3, .6, .7), 40, 1.2, (1, .62, .30))                        # o quente que vem de dentro
    p = teca8(); G = 72; k_ = p.k; f = V((math.sin(math.radians(G)), -math.cos(math.radians(G)), 0))
    INI, FIM = V((-1.55, -.35, 0)), V((-.35, .50, 0)); COMP = (FIM - INI).length
    centro, pega = FIM + f * .35, FIM + f * .28 + V((0, 0, .10)); lado = V((-f.y, f.x, 0))   # lado = a esquerda dela
    chao = pano("chao"); chao.location = (centro.x, centro.y, H(centro.x, centro.y) + .004); chao.rotation_euler = (0, 0, math.radians(G + 14))
    mao = pano("mao"); mostra(mao, False); po = Flocos((.1, 1.9, 1.0), 36, 1.2, (1, .72, .36), .9, .004, (.03, 0, .02))
    dentro = V((3.0, 1.95, .95)); PEGOU = 2.62
    colo = p.saia.sent; colo.scale = (1.08, 1, 1.15)                                      # a saia agachada, com folga para cobrir os joelhos

    def quadro(t):
        # chega e para
        u = limita(t / 1.5); a = 1 - (1 - u) ** 1.3; q = INI.lerp(FIM, a); g = mistura(125, G, rampa(t, .85, 1.5))
        # agacha com os pés parados no lugar
        k = rampa(t, 1.5, 2.4); c, j = math.radians(110 * k), math.radians(130 * k)
        recua = (.38 * math.sin(c) - .405 * math.sin(j - c)) * k_; q = q - f * recua
        desce = .785 - (.38 * math.cos(c) + .405 * math.cos(j - c)) - .185 * math.sin(j - c)
        p.em(q.x, q.y, H(q.x, q.y), g)
        if t < 1.5: p.passo(a * COMP, 1 - rampa(t, 1.1, 1.5))
        else: p.pose_pernas((110 * k, 130 * k), (110 * k, 130 * k))
        sobe = rampa(t, 2.7, 3.55); frente = mistura(50 * k, 12, sobe) + .5 * math.sin(t * 2.2) * sobe
        if t < 1.5: p.corpo_(frente=2)
        else: p.corpo_(frente=2 * (1 - k) + frente, abaixa=desce)
        # a saia acompanha as coxas: os joelhos ficam sempre dentro dela
        p.saia.sentada(k > .45)
        colo.location = (0, -.20 * math.sin(c), p.quadril - .20 * math.cos(c)); colo.rotation_euler = (math.pi / 2 - c, 0, 0)
        # as duas mãos: soltas, no pano, no peito
        if t < 1.6: p.mao("d", None).mao("e", None)
        else:
            ossos(); M = p.tronco.matrix_world.copy(); vai = rampa(t, 1.6, 2.5)
            arco = f * (.12 * math.sin(math.pi * sobe))                                   # sobe por fora dos joelhos
            for d, x, peito in (("d", -1, V((-.055, -.25, .55))), ("e", 1, V((.050, -.27, .52)))):
                solta = M @ V((x * (p.ombro[0] + .07), -.03, p.ombro[1] - .50)); alvo = solta.lerp(pega + lado * (x * .045), vai).lerp(M @ peito, sobe) + arco
                p.mao(d, tuple(alvo), cotovelo=(.7, .2, -.8))
        # o pano sai do chão junto com as mãos
        tem = t >= PEGOU; mostra(chao, not tem); mostra(mao, tem)
        if tem:
            m = (p.ponto_mao("d") + p.ponto_mao("e")) / 2; mao.location = m + f * .015 + V((0, 0, .025))
            mao.rotation_euler = (0, 0, math.radians(G)); mao.scale = (mistura(.95, .80, sobe), 1, limita((m.z - .01) / .36, .15, .42))
        # olha o pano, depois para dentro da oficina
        r = rampa(t, 3.45, 4.15); p.olha((centro + V((0, 0, .08))).lerp(dentro, r), k=mistura(.75, .95, r))
        p.pisca_em(t, 1.45, 3.5, 4.55, triste=.4 + .4 * r)
        po.anda(t); s = rampa(t, 1.3, 2.6)
        camera((1.90, -1.55, .30), (-.15, .45, mistura(.36, .55, s)), 42, foco=(-.30, .45, .55), abertura=3.2)
    return quadro
