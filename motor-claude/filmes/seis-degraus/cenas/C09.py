from set import *
DUR = 5.8


def monta():
    e = Escritorio("manha", dia=True, n=20); p = e.senta(lia()); e.tela.terminal([("tive uma ideia para", "ela"), ("fazer isto melhor.", "ela"), ("posso testar?", "ela")], tam=.058); e.relogio.hora(9.1); c = Cursor(3); Cofre((-.66, -.24, TAMPO), 8, .80); i = ideia()

    def quadro(t):
        e.papeis.fluxo(14, voa=0); u = rampa(t, .3, 1.7); x = V((.62, -.30, TAMPO)).lerp(V((.10, -.30, TAMPO)), u); c.lig(1).em(x + V((.20, 0, .05 * abs(math.sin(7 * t)) * (u < 1))), -5 * (u < 1)); i.location = x + V((-.02, .05, .155)); i.rotation_euler = (math.radians(62), 0, 0)
        p.corpo_(frente=10); p.mao("d", (-.62, -.12, TAMPO + .26), cotovelo=(.8, .3, -.4)).mao("e", (-.02, .06, TAMPO + .06)); p.olha(V(i.location).lerp(V((-.6, -.2, 1.0)), rampa(t, 3.0, 3.6) - rampa(t, 4.5, 5.0))).pisca_em(t, 1.5, 3.2, 4.7, sorri=.7); camera((.02, -2.45, 1.55), (-.04, .15, 1.08), 40, abertura=4.5, foco=(-.2, -.1, 1.05))
    return quadro
