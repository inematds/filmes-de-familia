from set import *
DUR = 5.8


def monta():
    S = DuasSalas(("terminal", "terminal"), 34, pedidos=[("> separe os pedidos", "eu"), ("  desta pasta", "eu"), ("vamos juntos.", "ela")]); a, b = S.senta(rui(), 0), nina(); C = [[Cursor(5, 1, k + 3 * j) for k in range(3)] for j in (0, 1)]; X = S.X[0]

    def quadro(t):
        S.placa(0, 3); S.placa(1, 5)
        for j in (0, 1): S.S[j]["papeis"].fluxo(max(0, t - .3) * 7.0 + 3 * j, voa=5); S.S[j]["tela"].escreve(9, False); [c.lig(1).anda(S.palco(j, -.62 + .42 * k), S.palco(j, -.10 + .42 * k), t, 2.8, .08) for k, c in enumerate(C[j])]
        a.corpo_(frente=-2 + 1.5 * math.sin(3 * t)); a.mao("d", (X - .58, .02, 1.0)).mao("e", (X, .04, 1.0)); a.olha(V((X + mistura(-.8, .8, .5 - .5 * math.cos(1.6 * t)), -.4, 1.05)).lerp(V((X + 1, .4, 1.5)), rampa(t, 3.6, 4.3))).pisca_em(t, 1.6, 4.0, espanto=.6, sorri=1)
        b.em(X + 1.08, .62, 0, -30).corpo_(frente=respira(t)); b.mao("d", None).mao("e", None); b.olha((X - .36, .3, 1.3)).pisca_em(t, 2.0, 4.6, sorri=1); camera(V((0, -7.0, 1.72)).lerp(V((0, -6.4, 1.68)), t / 5.8), CAMERA_CASA["alvo"], 40)
    return quadro
