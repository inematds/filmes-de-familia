from set import *
DUR = 5.6


def facho_visivel(L, comp=2.8, forca=.20, cor=(1, .84, .58)):
    """O cone de luz no ar molhado, da lente até o alvo. Devolve o nó cuja entrada 2 é o alcance (negativo)."""
    m = bpy.data.materials.new("facho"); m.use_nodes = True; m.blend_method = "BLEND"; m.shadow_method = "NONE"; m.show_transparent_back = True
    n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    co, sp, mr = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeMapRange")
    mr.inputs[1].default_value = 0; mr.inputs[2].default_value = -2; mr.inputs[3].default_value = 1; mr.inputs[4].default_value = 0
    l.new(co.outputs["Object"], sp.inputs[0]); l.new(sp.outputs[2], mr.inputs[0])
    lw = n.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .5                                         # borda macia
    inv = n.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1; l.new(lw.outputs["Facing"], inv.inputs[1])
    a = n.new("ShaderNodeMath"); a.operation = "MULTIPLY"; l.new(mr.outputs[0], a.inputs[0]); l.new(inv.outputs[0], a.inputs[1])
    b = n.new("ShaderNodeMath"); b.operation = "MULTIPLY"; b.inputs[1].default_value = forca; l.new(a.outputs[0], b.inputs[0])
    em, tr, so, out = n.new("ShaderNodeEmission"), n.new("ShaderNodeBsdfTransparent"), n.new("ShaderNodeAddShader"), n.new("ShaderNodeOutputMaterial")
    em.inputs[0].default_value = (*cor, 1); l.new(b.outputs[0], em.inputs[1])
    l.new(em.outputs[0], so.inputs[0]); l.new(tr.outputs[0], so.inputs[1]); l.new(so.outputs[0], out.inputs[0])
    c = torno([(.066 + comp * k / 8 * math.tan(math.radians(12)), -comp * k / 8) for k in range(9)], m, L.raiz, (0, 0, -.212), lados=48, nome="cone")
    c.visible_shadow = False; return mr


def monta():
    """Madrugada de chuva: o Alemão chega a pé pela estrada e a luz da lanterna levanta o rosto do homem."""
    ceu("noite", luz=.95); E = estrada(farol=.35); H = E.H
    luzes("noite", alvo=(-.8, 2.2, 1.1)); painel((-4.6, 4.3, 2.7), (-2.8, 1.9, 1.2), 45, 1.2, (.50, .66, 1))      # contraluz de quem chega
    p = alemao38(); L = Lanterna(150)
    # a lanterna: maior, de corpo claro, com a lente acesa visível de lado
    claro = liso((.66, .64, .58), .4)
    for o in L.raiz.children:
        if o.type != "MESH": continue
        o.scale = (1.8,) * 3; o.visible_shadow = False
        if o != L.vidro: o.data.materials[0] = claro
    L.luz.location = (0, 0, -.225)
    lente = bola(.062, L.vidro.data.materials[0], L.raiz, (0, 0, -.205), (1, 1, .55), amassa=0); lente.visible_shadow = False
    cone = facho_visivel(L)
    lampada((0, 0, -.28), 8, (1, .80, .54), .10, L.raiz)                                                          # o rebote da lanterna no rosto dele
    h = pessoa(1.72, (.64, .40, .29), roupa="casaco", cor_roupa=(.24, .17, .10), faixa=(.40, .33, .25), calca=(.10, .10, .12), cabelo=(.16, .12, .09), molhado=.5, semente=15)
    hx, hy = ESTRADA["homem"]; h.em(hx, hy, H(hx, hy), -38)
    C = Chuva((-.7, 1.2, 0), n=3200, raio=7, atras=-4.7)
    V0, T1, FREIA = .78, 2.9, .9                                             # anda a V0 até T1 e para em FREIA segundos
    rosto_h = V((hx - .16, hy - .20, 1.58))
    luz_baixa, luz_alta = V((hx - .26, hy - .34, 1.42)), V((hx - .16, hy - .30, 1.55))      # onde o facho bate: rosto baixo, rosto erguido

    def quadro(t):
        # o Alemão: um caminho só, da esquerda até perto do homem, de lado para a câmera para a lanterna aparecer inteira
        u = limita(t - T1, 0, FREIA); d = V0 * (min(t, T1) + u - u * u / (2 * FREIA))
        x, y = -4.05 + d, 2.10; anda = 1 - rampa(t, T1, T1 + FREIA)
        p.em(x, y, H(x, y), 80 + 8 * (1 - anda)).passo(d * .85, anda); b = p.balanco
        p.corpo_(frente=5 * anda + 2, lado=2.5 * b)
        p.mao("e", ("t", .30, -.03 - .15 * b, .06))
        p.mao("d", ("t", -.20, -.42, .28 + .012 * b), cotovelo=(.5, .3, -.8))
        p.olha(tuple(rosto_h), k=.45).pisca_em(t, 1.5, 4.5, sorri=rampa(t, 3.9, 4.7))

        # o facho sai do asfalto e sobe até o rosto do homem; a mão segura o cabo e a cabeça da lanterna fica à frente
        k = rampa(t, 3.0, 4.1)
        sobe = rampa(t, 2.1, 3.3); asfalto = V((x + 1.7, y - .28 + .10 * b, .02))
        alvo = asfalto.lerp(luz_baixa.lerp(luz_alta, k), sobe)
        pega = p.ponto_mao("d") + V((0, -.025, .02)); centro = pega + (alvo - pega).normalized() * .12
        L.aponta(centro, alvo); cone.inputs[2].default_value = -max(.3, (alvo - centro).length - .212)

        # o homem: encolhido, joelhos dobrados, abraçado ao próprio corpo, e então levanta a cabeça
        frio = math.sin(t * 17) * (1 - k); e = 1 - .6 * k
        h.pose_pernas((18 * e, 30 * e), (18 * e, 30 * e))
        h.corpo_(frente=mistura(28, 10, k), lado=.5 * frio, abaixa=.020 * e)
        h.mao("d", ("t", .15, -.27, .42), cotovelo=(.5, -.6, -.8)).mao("e", ("t", -.15, -.23, .36), cotovelo=(.5, -.6, -.8))
        for a, b_, m, s in h.bracos.values(): m.rotation_quaternion = V((-s * .6, .6, .2)).to_track_quat("-Z", "Y")      # as mãos agarram os braços
        h.olha(tuple(V((-.90, 1.80, .95)).lerp(V((-1.40, 1.80, 1.68)), k)))
        h.pisca_em(t, 1.1, 3.2, 4.9, triste=1 - .5 * k, espanto=.6 * k, sorri=.5 * rampa(t, 4.0, 4.8))

        C.anda(t)
        camera((-.70, -6.20 + .03 * t, 1.55), (-.70, 2.20, 1.18), 38)
    return quadro
