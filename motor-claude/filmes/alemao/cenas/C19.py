from set import *
DUR = 6.0


def monta():
    """Espelho da C04: o Alemão parado debaixo do carro, à noite. O celular acende no chão e ele atende."""
    ceu("noite", luz=.5); oficina(luzes_teto=False); luz_oficina("noite", alvo=(2.1, .7, .4))
    painel((3.0, 2.6, .75), (2.35, .65, .3), 20, .9, (.42, .60, 1))                      # contraluz frio, por baixo do carro
    p = alemao38(); px, py = OFICINA["deitado"]
    # carrinho de mecânico: prancha do ombro ao quadril, encostada nas costas, com quatro rodinhas no chão
    TOPO, GROSSA, RODA = .080, .024, .028; CORPO = TOPO + .172; SOBE = CORPO - .175      # CORPO = altura do eixo do corpo; SOBE = quanto ele subiu
    cx = 1.91; tabua((.70, .52, GROSSA), (.13, .082, .050), None, (cx, py, TOPO - GROSSA / 2), semente=4)
    borracha, cubo = liso((.030, .029, .029), .5), liso((.42, .43, .45), .35, .8)
    for x in (-.27, .27):
        for y in (-.225, .225):
            w = torno([(.0, -.014), (RODA * .85, -.014), (RODA, -.009), (RODA, .009), (RODA * .85, .014), (.0, .014)], borracha, None, (cx + x, py + y, RODA), lados=24, nome="rodinha"); w.rotation_euler = (math.pi / 2, 0, 0)
            entre((cx + x, py + y - .017, RODA), (cx + x, py + y + .017, RODA), .009, cubo)
    ch = chave(1.1); ch.parent = p.tronco; ch.location = (.035, -.200, .25); ch.rotation_euler = (0, math.radians(35), 0)
    pn = pano("chao"); pn.location = (1.25, .08, 0); pn.rotation_euler = (0, 0, math.radians(20))
    # o celular fica com a tela virada um pouco para a câmera; nada embaixo dele, para o chão ficar vazio depois
    cel = Celular(1.3); cel.raiz.rotation_mode = "QUATERNION"; chao = V((2.42, .13, .028))
    # moldura clara e câmera nas costas: é o que se vê do aparelho quando está no ouvido
    prata = liso((.50, .53, .57), .4, .2); caixa((.085, .163, .006), prata, cel.raiz, chanfro=.002)
    caixa((.032, .032, .005), prata, cel.raiz, (.017, .054, -.0070), .002)
    for y in (.047, .061): bola(.0055, liso((.012, .012, .014), .25), cel.raiz, (.017, y, -.0095), (1, 1, .4), sub=2, amassa=0)
    q_chao = (Matrix.Rotation(math.radians(28), 3, "X") @ Matrix.Rotation(math.pi / 2, 3, "Z")).to_quaternion()
    brilho = lampada((2.42, .08, .34), 0, (.35, .60, 1), .12)                            # o azul da tela que chega ao rosto
    descanso, pega = V((1.72, .33, .10)), V((2.36, .24, .080))
    # no fim, o cotovelo aponta para o alto: a manga fica à esquerda da cabeça e não tapa nem a mão nem o celular
    mao_orelha = V((2.375, .465, .225 + SOBE)); cot_a, cot_b = V((.6, -.8, -.4)), V((.15, -1.0, -.3)); LADO_FIM = 20
    cz = V((-1, 0, 0)); cy = V((0, .35, .94)).normalized(); cx_ = cy.cross(cz); q_cel = Matrix((cx_, cy, cz)).transposed().to_quaternion()

    def quadro(t):
        acende = rampa(t, .6, .85); vira = rampa(t, .9, 1.6); vai = rampa(t, 2.4, 3.2); leva = rampa(t, 3.35, 4.5); ar = math.sin(t * 1.7)
        deitado(p, px, py, CORPO); p.pose_pernas((26.4, 116.4), (-6, 14.5)); p.corpo_()  # uma sola plantada e o outro calcanhar encostado no chão
        p.roupa.scale = (1.14, 1.08 + .012 * ar, 1); ch.location.y = -.200 - .002 * ar
        p.mao("d", ("t", -.065, -.238 - .002 * ar, .30), cotovelo=(.9, .1, -.5))

        # o fim do gesto: celular encostado na orelha, medido com a cabeça já na pose final
        p.olha(lado=LADO_FIM); ossos(); M = p.cabeca.matrix_world.copy(); R = p.R
        orelha = M @ V((R * 1.12, -R * .25, R * .86)); q_orelha = M.to_quaternion() @ q_cel
        p.olha(lado=mistura(mistura(16, 56, vira), LADO_FIM, leva), cima=-6 * vira * (1 - leva))

        arco = math.sin(math.pi * leva); sobe = V((0, -.03, .05)) * arco
        m = descanso.lerp(pega, vai) + V((0, -.08, .05)) * math.sin(math.pi * vai)
        p.mao("e", tuple(m.lerp(mao_orelha, leva) + sobe), cotovelo=tuple(cot_a.lerp(cot_b, leva)))
        punho = p.bracos["e"][2]                                                         # gira a mão: dedos por fora do celular, à vista
        punho.rotation_quaternion = punho.rotation_quaternion @ Matrix.Rotation(math.radians(-45 * leva), 3, "Z").to_quaternion()
        cel.raiz.location = chao.lerp(orelha, leva) + sobe; cel.raiz.rotation_quaternion = q_chao.slerp(q_orelha, leva)

        toca = acende * (1 - .14 * (1 - leva) * (.5 + .5 * math.sin(t * 7))); cel.lig(toca * mistura(1, .6, leva))
        cel.luz.data.energy = cel.forca * toca * (1 - leva) ** 2                         # colada na pele, a luz da tela estoura: apaga no caminho
        brilho.location = (chao + V((0, -.05, .31))).lerp(orelha + V((-.02, -.32, .26)), leva); brilho.data.energy = 5.5 * toca * mistura(1, .45, leva)

        fecha = rampa(t, 1.75, 2.0) * (1 - rampa(t, 2.4, 2.65)); pisca = max([fecha] + [1 - abs(t - i) / .14 for i in (.4, 5.1) if abs(t - i) < .14])
        p.rosto(pisca=pisca, triste=mistura(.8, .4, leva))
        camera(**QUADRO_DEITADO)
    return quadro
