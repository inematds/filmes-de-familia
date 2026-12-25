from set import *
DUR = 5.6


def monta():
    e = Escritorio(n=40, lampada_=12, parede=(.26, .19, .25)); p = e.senta(cida()); e.tela.terminal([("proposta:", "ela"), ("juntar os iguais e", "ela"), ("conferir uma vez só", "ela")], tam=.062, luz=4); e.relogio.hora(20.5); c = Cursor(5); i = ideia(); painel((.1, -1.2, 1.5), (-.25, -.05, 1.15), 5, .6, (1, .95, .85))

    def quadro(t):
        e.papeis.fluxo(22, voa=0); e.tela.escreve(9); k = rampa(t, .3, 1.4); i.location = V((-.12, -.30, TAMPO + .012)).lerp(V((-.20, -.10, 1.00)), k); i.rotation_euler = (math.radians(58 * k), 0, 0); w = i.location; p.corpo_(frente=8); p.mao("d", w + V((-.165, .02, -.02 + .05 * (1 - k)))).mao("e", w + V((.165, .02, -.02 + .05 * (1 - k)))); p.olha(w + V((mistura(-.05, .05, .5 + .5 * math.sin(2 * t)), 0, .04)) if t < 4.2 else c.raiz.location + V((0, 0, .1))).pisca_em(t, 1.6, 3.4, 4.3, sorri=rampa(t, 3.4, 4.2)); c.lig(1).em((.30, -.30, TAMPO + .04 * abs(math.sin(3 * t)))); camera(**{**CAMERA_PERTO, "abertura": 4.5})
    return quadro
