from set import *
DUR = 6.4


def monta():
    e = Escritorio("tardinha", n=0, lampada_=7); p = e.senta(caio()); e.tela.terminal([("> todo dia às 18h:", "eu", .4, 15), ("  feche os relatórios", "eu", 1.7, 16), ("> conta estranha?", "eu", 3.2, 15), ("  toque o sino e pare", "eu", 4.4, 16)], tam=.060, luz=4)

    def quadro(t): e.tela.escreve(t); digita(p, t, 1 if t < 5.7 else 0); p.olha(e.tela.ponto()); camera(V((-.10, -.84, 1.24)).lerp(V((-.06, -.76, 1.22)), t / 6.4), (.455, .16, 1.13), 38, abertura=5, foco=(.47, .16, 1.16))
    return quadro
