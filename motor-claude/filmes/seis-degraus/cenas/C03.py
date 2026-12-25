from set import *
DUR = 4.6


def monta():
    e = Escritorio(n=34); p = e.senta(lia()); e.tela.apaga(); e.relogio.hora(22.4); f = caixa((.215, .285, .006), feltro((.70, .67, .60), var=.07, relevo=.12), None, (-.26, -.13, TAMPO + .006), .002); lapis = eixo("lapis"); entre((0, 0, 0), (.03, .07, .14), .008, feltro((.60, .10, .05)), lapis)
    risco = feltro((.10, .12, .20), relevo=0); L = [caixa((.15, .006, .002), risco, f, (0, .09 - .035 * k, .004), 0) for k in range(6)]

    def quadro(t):
        e.papeis.fluxo(2, voa=0); n = limita(t / 4.2) * 6; j = min(5, int(n)); u = n - int(n)
        for k, x in enumerate(L): q = limita(n - k); x.scale = (max(q, .001), 1, 1); x.location.x = -.075 * (1 - q)
        q = V((-.26 - .075 + .15 * u, -.13 + .09 - .035 * j, TAMPO + .012)); lapis.location = q; p.corpo_(frente=14); p.mao("d", q + V((.0, .03, .085)), cotovelo=(.8, .3, -.5)).mao("e", (-.10, -.05, TAMPO + .05)); p.olha(q).pisca_em(t, 1.3, 3.3, triste=.7); camera((-.02, -2.15, 1.55), (-.22, .15, 1.05), 40, abertura=3.5, foco=(-.36, .3, 1.15))
    return quadro
