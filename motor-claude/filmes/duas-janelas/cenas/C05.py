from set import *
DUR = 5.2


def monta():
    S = DuasSalas(("chat", "terminal"), pedidos=[("> prepare tudo e", "eu"), ("  espere o meu ok", "eu"), ("pronto. confira.", "ela")]); S.senta(rui(), 0); b = S.senta(nina(), 1); mostra_papeis(S.S[1]["papeis"], False); x = S.X[1]; r = Revisao(b, x, saida=S.S[1]["papeis"].b)

    def quadro(t): S.placa(0, 2); S.placa(1, 4); r.anda(t); b.corpo_(frente=12); b.mao("e", (x + .10, 0, TAMPO + .055)); b.olha(CARIMBA + V((x, 0, .02))).pisca_em(t, 1.9, 4.0, sorri=.7); S.S[1]["tela"].escreve(9); camera(**camera_sala(1))
    return quadro
