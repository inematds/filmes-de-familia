from set import *
DUR = 5.2


def monta():
    S = DuasSalas(("chat", "terminal"), pedidos=[("> separe os pedidos", "eu", .6, 13), ("  desta pasta", "eu", 2.2, 13)]); b = S.senta(nina(), 1); S.senta(rui(), 0)

    def quadro(t): S.placa(0, 2); S.placa(1, 2 if t < 3.8 else 3); [x["papeis"].fluxo(3, voa=0) for x in S.S]; S.S[1]["tela"].escreve(t); S.digita(b, 1, t, 1 if .5 < t < 3.3 else 0); b.corpo_(frente=8); b.olha(S.S[1]["tela"].ponto()).pisca_em(t, 1.4, 3.6, sorri=.6); camera(**camera_sala(1))
    return quadro
