from set import *
DUR = 5.0


def monta():
    ceu("manha", luz=.55); nevoa((.4, .35, .3), 60, 160, .3); sala(6.2, 4.2, 2.8, (.42, .36, .28), janela=(1.15, 1.6)); painel((1.15, 1.9, 1.9), (0, -.4, .8), 110, 1.3, (1, .86, .64)); painel((-.6, -4, 2.6), (0, 0, 1), 95, 2.8, (.95, .95, 1)); a, r = avo31(), Robo(); c = xicara()
    caixa((1.0, .66, .86), feltro((.62, .60, .55), relevo=.2), None, (-1.15, 1.62, .43), .04); caixa((1.04, .70, .04), liso((.04, .04, .045), .2), None, (-1.15, 1.60, .88), .015); g = luz_propria((1, .16, .03), 9); aro(.12, .014, g, None, (-1.15, 1.48, .905)); aro(.07, .012, g, None, (-1.15, 1.48, .905)); chaleira((-1.15, 1.52, .92)); l = lampada((-1.15, 1.2, 1.05), 14, (1, .3, .08), .1)

    def quadro(t):
        o = 1 - rampa(t, 2.6, 3.0); g.node_tree.nodes["Emission"].inputs[1].default_value = .02 + 9 * o; l.data.energy = 14 * o; r.em(-1.98, 1.02, 0, 122).mao("e", V((-1.75, 1.0, .9)).lerp(V((-1.52, 1.20, .93)), rampa(t, 1.2, 2.5)), polo=(.6, .2, -.3)).mao("d", None).olha((-1.2, 1.4, .95)).olhos_(t, 1, 3.6)
        a.em(.42, -.10, 0, 6).corpo_(frente=7, lado=.6 * math.sin(t)); a.mao("d", ("t", -.06, -.33, .32), cotovelo=(.8, .2, -.8)).mao("e", None); c.location = a.ponto_mao("d") + V((0, -.035, -.01)); a.olha(lado=mistura(-38, 40, rampa(t, .8, 2.6)) - 30 * rampa(t, 3.4, 4.6), cima=-4).pisca_em(t, .9, 2.9, 4.2, triste=1); camera((-.15, -3.9 + .06 * t, 1.46), (-.18, .4, 1.06), 38, abertura=4.5, foco=(.4, -.1, 1.3))
    return quadro
