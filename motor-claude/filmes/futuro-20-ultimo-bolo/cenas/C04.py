from set import *
DUR = 5.2


def monta():
    ceu("noite", estrelas=1, luz=.42); nevoa((.03, .03, .05), 60, 160, .3); sala(6.0, 4.0, 2.8, (.26, .20, .17), janela=(1.35, 1.6)); a, r = avo46(2), Robo(); m = feltro((.16, .22, .16), var=.12, relevo=.35); caixa((.86, .80, .32), m, None, (.15, .55, .24), .10, .01); caixa((.90, .24, .95), m, None, (.15, .98, .66), .12, .01); [caixa((.20, .80, .56), m, None, (x, .55, .36), .09, .01) for x in (-.34, .64)]
    painel((-.8, -3.6, 2.4), (.1, .3, .9), 46, 2.4, (.60, .68, 1)); painel((1.35, 1.8, 1.9), (.1, .3, 1), 26, 1, (.5, .64, 1)); mv, mr = luz_propria((.12, 1, .35), 10, False), luz_propria((1, .06, .03), 16, False); P1, P2 = aro(.062, .017, mv), aro(.066, .021, mr); l = lampada((0, 0, 0), 4, (.12, 1, .35), .05)

    def quadro(t):
        v = t > 1.9; pul = .55 + .45 * math.sin(t * 9); senta_em(a, .15, .42, .42).corpo_(frente=4 + .6 * math.sin(t * 1.6)); a.mao("d", (-.34, .02, .70), cotovelo=(.9, .2, -.6)).mao("e", (.40, .08, .70), cotovelo=(.9, .2, -.6)); a.olha(lado=14, cima=-20, tomba=8).rosto(pisca=1); q = a.ponto_mao("d") + V((.015, .075, .025)); [setattr(o, "location", q if on else (0, 0, -9)) for o, on in ((P1, not v), (P2, v))]; [setattr(o, "rotation_euler", (math.radians(75), 0, math.radians(-12))) for o in (P1, P2)]; l.location = q + V((0, -.14, .10)); l.data.color = (1, .06, .03) if v else (.12, 1, .35); l.data.energy = 4 + 14 * pul if v else 4; mr.node_tree.nodes["Emission"].inputs[1].default_value = 6 + 18 * pul
        k = rampa(t, 2.4, 4.0); r.em(mistura(-1.95, -.98, k), .02, 0, mistura(70, 82, k)).mao("e", ("t", .16, -.30 - .14 * k, .42 + .1 * k)).mao("d", None).olha((-.3, .05, .8) if t > 2.1 else (-1.6, -2, .9)).olhos_(t, 1, 2.05); camera((-.32, -3.1 + .06 * t, 1.22), (-.28, .4, .92), 37, abertura=4, foco=(-.1, .2, 1.0))
    return quadro
