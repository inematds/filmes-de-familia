from set import *
DUR = 4.6


def monta():
    S = DuasSalas(); a = S.senta(rui(), 0); b = S.senta(nina(), 1); A = Copia(a, S.S[0]["tela"], S.X[0])

    def quadro(t): [S.placa(j, 2) for j in (0, 1)]; [x["papeis"].fluxo(3, voa=0) for x in S.S]; S.S[0]["tela"].conversa(2 + int(t > .5) + int(t > 1.0)); A.anda(t); camera(**camera_sala(0))
    return quadro
