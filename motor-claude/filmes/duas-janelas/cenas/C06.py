from set import *
DUR = 6.0


def monta():
    S = DuasSalas(("chat", "terminal"), escura=1, pedidos=[("> toda noite, às 20h:", "eu"), ("  separe os pedidos", "eu"), ("> estranho? me avise", "eu"), ("rodando...", "ok")]); a = S.senta(rui(), 0); A = Copia(a, S.S[0]["tela"], S.X[0]); acende(S.S[1]["luz"], 0); S.S[1]["teto"].data.energy = 3; c = Cursor(12)

    def quadro(t): S.placa(0, 2); S.placa(1, 5); S.S[0]["papeis"].fluxo(6, voa=0); S.S[1]["papeis"].fluxo(5 + 3.4 * t, voa=2.4); S.S[0]["tela"].conversa(4); S.S[1]["tela"].escreve(9, False); A.anda(t, .9); c.lig(1).anda(S.palco(1, -.45), S.palco(1, .60), t, 1.7, .06); camera(**CAMERA_CASA)
    return quadro
