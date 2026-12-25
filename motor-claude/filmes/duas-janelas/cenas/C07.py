from set import *
DUR = 4.8


def monta():
    S = DuasSalas(("chat", "terminal"), escura=1); a = S.senta(rui(), 0); S.S[1]["teto"].data.energy = 3; acende(S.S[1]["luz"], 0); brilho = lampada((-.25, -.55, 1.35), 10, (1, .70, .14), .2)

    def quadro(t):
        S.placa(0, 2); S.placa(1, 5); S.S[0]["papeis"].fluxo(7, voa=0); S.S[0]["tela"].conversa(4); x = S.X[0]; k = rampa(t, .9, 1.9); brilho.data.energy = 9 + 3 * math.sin(4 * t); a.corpo_(frente=mistura(10, 2, k)); a.mao("d", (x - .32, -.05, TAMPO + .06)).mao("e", (x - .06, -.02, TAMPO + .055)); a.olha(V((x - .3, -.12, TAMPO)).lerp(V((.4, -.9, 1.35)), k)).pisca_em(t, 1.2, 3.0, 3.4, triste=1); camera(**camera_sala(0))
    return quadro
