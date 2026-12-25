from set import *
DUR = 1


def monta():
    """A capa: Rui com a pilha no AL2; na sala da Nina, os cursores e a pilha pronta. O chão recebe o título."""
    S = DuasSalas(("chat", "terminal"), 34, pedidos=[("> separe os pedidos", "eu"), ("  desta pasta", "eu"), ("pronto.", "ok")]); a, b = S.senta(rui(), 0), S.senta(nina(), 1); C = [Cursor(7, 1.35, k) for k in range(3)]

    def quadro(t):
        S.placa(0, 2); S.placa(1, 5); S.S[0]["papeis"].fluxo(2, voa=0); S.S[1]["papeis"].fluxo(40, voa=0); S.S[0]["tela"].conversa(4); S.S[1]["tela"].escreve(9, False); [c.lig(1).em(S.palco(1, -.55 + .42 * k)) for k, c in enumerate(C)]; x, y = S.X
        a.corpo_(frente=14); a.mao("d", (x - .55, .16, 1.38), cotovelo=(1, -.2, -.6)).mao("e", (x - .04, -.02, TAMPO + .055)); a.olha((x - .3, -1.5, .8)).rosto(triste=1); b.corpo_(frente=-3); b.mao("d", (y - .60, .10, 1.0)).mao("e", (y, .10, 1.0)); b.olha((y - .4, -4, 1.5)).rosto(sorri=1); camera((0, -5.7, 1.45), (0, .2, .93), 37)
    return quadro
