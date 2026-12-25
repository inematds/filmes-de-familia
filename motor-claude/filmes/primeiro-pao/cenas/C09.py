from set import *
DUR = 5.0


def monta():
    """A neta adulta leva um palito aceso ao lampião do balcão; o pavio pega e a padaria inteira clareia."""
    ceu("noite", estrelas=1, luz=.4); P = Padaria(); p = neta(2)
    for o in list(bpy.context.scene.collection.objects):      # antes da primeira fornada: prateleiras vazias, como na C10
        if o.name.startswith("pao"):
            for c in o.children: c.hide_render = True
    # o palito: vara fina de 0,17 m, com a ponta em (0, 0, -.17), e a chaminha que anda na ponta
    C = .17; palito = capsula(.0055, C, feltro((.46, .33, .19), var=.2), None, .0045, nome="palito"); palito.rotation_mode = "QUATERNION"
    chama = bola(.013, luz_propria((1.0, .52, .16), 12, False), None, (0, 0, 0), (.75, .75, 1.7), sub=2, amassa=0, nome="chaminha"); chama.visible_shadow = False
    luzinha = lampada((0, 0, 0), 2.2, (1, .55, .20), .03)
    # mão e ponta do palito em três momentos: diante do peito, no pavio, pousada no balcão
    M0, M1, M2 = V((-.14, .22, 1.30)), V((-.27, .17, 1.18)), V((-.15, .22, 1.03))
    T0, T1, T2 = V((-.24, .13, 1.36)), V((-.40, .085, 1.105)), V((-.27, .11, 1.02))
    PAVIO, SALA = V((-.42, .08, 1.14)), V((.35, -2.4, 1.58))

    def quadro(t):
        vai, volta = rampa(t, .3, 1.4), rampa(t, 2.1, 3.1); acende = rampa(t, 1.55, 2.8); ergue = rampa(t, 2.7, 3.7)
        p.em(*PADEIRA[:2], 0, PADEIRA[2]).passo(0, 0); p.corpo_(frente=2 + 7 * vai * (1 - volta) + .4 * math.sin(t * 1.6), torce=-4 * vai * (1 - volta))
        p.mao("d", M0.lerp(M1, vai).lerp(M2, volta), cotovelo=(.8, .2, -.7)); p.mao("e", (.29, .23, 1.02), cotovelo=(.7, .3, -.7))
        p.olha(PAVIO.lerp(SALA, ergue), k=.9); p.pisca_em(t, 2.75, 4.3, sorri=.2 + .8 * ergue)

        ponta = T0.lerp(T1, vai).lerp(T2, volta); d = (ponta - p.ponto_mao("d")).normalized()
        palito.location = ponta - d * C; palito.rotation_quaternion = d.to_track_quat("-Z", "Y")
        f = 1 - rampa(t, 2.15, 2.5)                                             # o palito se apaga quando sai do lampião
        chama.location = luzinha.location = ponta + V((0, 0, .014)); chama.scale = (f, f, f * (1 + .15 * treme(t, 11))) if f > .02 else (.001,) * 3
        luzinha.data.energy = 2.2 * f * (1 + .10 * treme(t, 12))

        P.vive(t, lamp=acende); k = suave(t / DUR); q = QUADRO_PADARIA
        camera(**{**q, "pos": (q["pos"][0], q["pos"][1] + .14 * k, q["pos"][2])})
    return quadro
