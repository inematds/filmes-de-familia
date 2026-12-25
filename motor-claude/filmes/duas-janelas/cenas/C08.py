from set import *
DUR = 5.2


def monta():
    S = DuasSalas(("terminal", "terminal"), pedidos=[("", "eu")]); a, b = S.senta(rui(), 0), nina(); x = S.X[0]

    def quadro(t):
        S.placa(0, 2); S.placa(1, 5); S.S[0]["papeis"].fluxo(7, voa=0); S.S[0]["tela"].escreve(0, t % 1.0 < .68); k = rampa(t, .6, 1.4); b.em(x + 1.04, .56, 0, -30).corpo_(frente=6 * k); b.mao("d", V((x + .94, .25, 1.0)).lerp(V((x + .66, .13, 1.53)), k), cotovelo=(.6, .3, -.2)).mao("e", None); r = rampa(t, 2.8, 3.4); b.olha(S.S[0]["tela"].ponto(0, .1).lerp(V((x - .36, .3, 1.35)), r)).pisca_em(t, 2.7, 4.3, sorri=1)
        a.corpo_(frente=6); a.mao("d", (x - .30, -.03, TAMPO + .06)).mao("e", (x - .04, -.02, TAMPO + .055)); a.olha(V((x + 1.0, .3, 1.45)).lerp(S.S[0]["tela"].ponto(), rampa(t, 1.3, 2.0))).pisca_em(t, 1.5, 3.8, espanto=.6, sorri=.5); camera((x + .16, -2.75, 1.60), (x + .20, .20, 1.17), 38, abertura=4.5, foco=(x, .3, 1.2))
    return quadro
