from set import *
DUR = 5.0


def monta():
    e = Escritorio(n=34); p = e.senta(lia()); e.tela.chat(); e.relogio.hora(20.6); f = caixa((.215, .285, .006), feltro((.70, .67, .60), var=.07, relevo=.12), None, (-.26, -.13, TAMPO + .006), .002); lapis = eixo("lapis"); entre((0, 0, 0), (.03, .07, .14), .008, feltro((.60, .10, .05)), lapis)

    def quadro(t):
        e.papeis.fluxo(5, voa=0); e.tela.conversa(1 + int(t > .5) + int(t > 2.2) + int(t > 2.8)); le = t < 1.7 or 2.8 < t < 3.7; q = V((-.30 + .03 * math.sin(t * 9) * (not le), -.12, TAMPO + .012)); lapis.location = q
        p.corpo_(frente=10); p.mao("d", q + V((0, .03, .085)), cotovelo=(.8, .3, -.5)).mao("e", (-.06, -.02, TAMPO + .055)); r = max(rampa(t, 1.6, 1.9) - rampa(t, 2.7, 3.0), rampa(t, 3.6, 3.9)); p.olha(e.tela.ponto().lerp(q, r)).pisca_em(t, 1.7, 2.8, 3.7, triste=.4); camera(**CAMERA_PERTO)
    return quadro
