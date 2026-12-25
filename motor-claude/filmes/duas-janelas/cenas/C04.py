from set import *
DUR = 5.6


def monta():
    S = DuasSalas(("chat", "terminal"), pedidos=[("> separe os pedidos", "eu"), ("  desta pasta", "eu"), ("vamos juntas.", "ela")]); a, b = S.senta(rui(), 0), S.senta(nina(), 1); A = Copia(a, S.S[0]["tela"], S.X[0]); c = Cursor(7)

    def quadro(t):
        S.placa(0, 2); S.placa(1, 3); S.S[0]["papeis"].fluxo(4, voa=0); S.S[1]["papeis"].fluxo(4 + t * 2.0, voa=2); S.S[0]["tela"].conversa(4); S.S[1]["tela"].escreve(9, False); A.anda(t); c.lig(1).anda(S.palco(1, -.10), S.palco(1, .55), t, 2.0); x = S.X[1]; m = .5 + .5 * math.sin(4 * t)
        b.corpo_(frente=9); b.mao("d", (x - .62 + .28 * m, -.05, TAMPO + .09 + .05 * m)).mao("e", (x - .02, -.03, TAMPO + .06)); b.olha(c.raiz.location + V((0, 0, .1))).pisca_em(t, 1.8, 4.2, sorri=1); camera(**CAMERA_CASA)
    return quadro
