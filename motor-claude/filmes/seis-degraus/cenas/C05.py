from set import *
DUR = 5.4


def monta():
    e = Escritorio(n=34, lampada_=7); p = e.senta(lia()); e.tela.terminal([("> leia os pedidos", "eu", 1.1, 11), ("  desta pasta", "eu", 2.7, 11)], tam=.074, luz=4)

    def quadro(t):
        e.tela.escreve(t); digita(p, t, 1 if 1 < t < 4 else 0); p.olha(e.tela.ponto()); z = rampa(t, 0, 5.4); camera(V((-.10, -.86, 1.24)).lerp(V((-.06, -.74, 1.22)), z), (.455, .16, 1.13), 38, abertura=5, foco=(.47, .16, 1.16))
    return quadro
