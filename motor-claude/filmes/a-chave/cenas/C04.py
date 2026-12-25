from set import *
DUR = 5.2


def monta():
    e = Escritorio(n=0, lampada_=10, parede=(.26, .19, .25), bandeja_=False); p = e.senta(cida()); e.tela.terminal([("testando separado", "ela"), ("4 de 4 certos", "ok", 3.4, 20)], tam=.066, luz=4); e.relogio.hora(20.8); redoma = torno([(.30, 0), (.30, .26), (.27, .36), (.18, .44), (.06, .475), (0, .48)], vidro((.75, .88, 1), .16), None, (.02, -.20, TAMPO), lados=48); redoma.visible_shadow = False; g = redoma.active_material.node_tree.nodes['Principled BSDF'].inputs; g['Specular IOR Level'].default_value = 0; g['Base Color'].default_value = (0, 0, 0, 1); g['Emission Color'].default_value = (.70, .85, 1, 1); g['Emission Strength'].default_value = .20; torno([(.29, 0), (.33, 0), (.33, .02), (.29, .02)], feltro((.14, .09, .05)), None, (.02, -.20, TAMPO), lados=48)
    c = Cursor(6, .8); P = Papeis((-.15, -.20, TAMPO + .01), (.20, -.20, TAMPO + .01), 4, 4, alto=.10, frente=0); [setattr(l[0], "scale", (.55, .55, 1)) for l in P.L]; mostra(e.teclado, False)

    def quadro(t): e.tela.escreve(t, False); P.fluxo(max(0, t - .5) * 1.4, voa=1.1); c.lig(1).anda((-.08, -.34, TAMPO + .01), (.12, -.34, TAMPO + .01), t, 2.2, .04); p.corpo_(frente=11); p.mao("d", (-.50, -.04, TAMPO + .06)).mao("e", (.30, .06, TAMPO + .055)); p.olha((.02, -.2, .95) if t < 3.6 else e.tela.ponto()).pisca_em(t, 1.3, 3.6, sorri=rampa(t, 3.6, 4.2)); camera((.02, -2.15, 1.45), (.04, .15, 1.06), 40, abertura=5, foco=(0, 0, 1.05))
    return quadro
