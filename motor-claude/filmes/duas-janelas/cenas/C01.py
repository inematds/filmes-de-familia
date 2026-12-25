from set import *
DUR = 5.0


def monta():
    S = DuasSalas(); a, b = S.senta(rui(), 0), S.senta(nina(), 1); A, B = Copia(a, S.S[0]["tela"], S.X[0]), Copia(b, S.S[1]["tela"], S.X[1])

    def quadro(t):
        [S.placa(j, 2) for j in (0, 1)]; [x["papeis"].fluxo(2, voa=0) for x in S.S]; [x["tela"].conversa(3 + int(t > 1.5)) for x in S.S]; A.anda(t); B.anda(t, .4, .5); k = rampa(t, 0, 5) * .3; camera((0, -7.0 + k, 1.72), CAMERA_CASA["alvo"], 40)
    return quadro
