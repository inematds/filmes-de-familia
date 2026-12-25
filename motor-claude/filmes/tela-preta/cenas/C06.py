from set import *
DUR = 6.4


def monta():
    e = Escritorio(n=0, lampada_=7); p = e.senta(osvaldo()); e.tela.terminal([("> junte as notas", "eu", .6, 13), ("  por mês", "eu", 1.95, 13), ("posso abrir a pasta?", "ela", 3.3, 40), ("> sim", "eu", 4.6, 10)], tam=.064, luz=4)

    def quadro(t): e.tela.escreve(t); digita(p, t, 1 if t < 2.7 or 4.5 < t < 5.1 else 0); p.olha(e.tela.ponto()); camera(V((-.10, -.84, 1.24)).lerp(V((-.06, -.76, 1.22)), t / 6.4), (.455, .16, 1.13), 38, abertura=5, foco=(.47, .16, 1.16))
    return quadro
