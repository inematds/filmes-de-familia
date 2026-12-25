from set import *
DUR = 5.8


def monta():
    e = Escritorio(n=34, lampada_=.01); acende(e.luz, 0); e.tela.terminal([("> todo dia às 5h:", "eu"), ("  prepare os pedidos", "eu"), ("> estranho? me chame", "eu"), ("rodando...", "ok")], tam=.054, luz=5); s = Sino((-.62, -.28, TAMPO)); c = Cursor(9)

    def quadro(t):
        e.relogio.hora(5.0 + rampa(t, .3, 5.6) * 1.3); e.papeis.fluxo(4 + t * 4.2, voa=2.4); e.tela.escreve(9, False); c.lig(1).anda((-.42, -.26, TAMPO), (.72, -.26, TAMPO), t, 1.7, .06); s.toca(0, t); camera(V((.05, -3.05, 1.62)).lerp(V((.06, -2.80, 1.55)), t / 5.8), (.04, .10, 1.08), 36, abertura=5, foco=(0, -.1, 1))
    return quadro
