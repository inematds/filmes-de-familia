# Como escrever uma cena do estúdio de feltro

Você é o animador. Cada cena é um arquivo Python que roda dentro do Blender 4.0 (EEVEE) e usa só o estúdio que vem abaixo. Tudo o que aparece é código seu.

## O contrato

```python
from set import *          # o elenco e o lugar do filme, que por sua vez trazem todo o estúdio
DUR = 5.0
def monta():
    ceu("noite", estrelas=1)      # SEMPRE antes de criar objetos: a névoa entra no material de cada um
    ...                            # cria tudo uma vez
    def quadro(t):                 # posiciona tudo no segundo t; é chamada 12 vezes por segundo
        ...
    return quadro
```

- `quadro(t)` não guarda estado: o mesmo `t` dá sempre a mesma imagem. Nada de criar objeto dentro dela.
- Medidas em metros. z é para cima. Boneco e bicho com `graus=0` olham para -Y; 90 olha para +X; 180 olha para +Y (de costas para a câmera, que costuma ficar em -Y).
- O lado `"d"` é a mão direita do boneco, em x negativo do corpo dele; `"e"` é a esquerda.
- `mao(lado, ponto)`: ponto no mundo, `("t", x, y, z)` no tronco dele, ou None para o braço solto. O braço alcança 0,60 m a partir do ombro (ombro a cerca de 1,30 m do chão em pé). Mais longe, a mão não chega.
- Ordem em cada quadro: `em` → `passo`/`ajoelha`/`senta` → `corpo_` → `mao` → `olha` → `rosto`/`pisca_em`. Depois, o que está na mão: `obj.location = p.ponto_mao("d")`.
- `olha(ponto)` já limita o pescoço. Com chapéu, olhar muito para baixo esconde o rosto: use `k=.5`.
- `passo(fase)` mexe as pernas; quem anda é `em()`. Passo que não escorrega: fase = t × velocidade.
- O chão é `H(x, y)`. Todo mundo pisa em `H(x, y)`.

## O que faz a cena funcionar

1. **Um movimento só**, legível no celular: começa até 0,8 s e termina antes do fim. O resto é vida pequena: piscar, orelha, chama.
2. **O rosto e o objeto da história nunca ficam tapados**, nem no começo nem no fim do movimento. Confira cada um na linha da câmera.
3. **Três luzes:** a da história (lampião, sol, fogo), um `painel` fraco e frio na frente e um contraluz. À noite o `painel` frontal fica entre 25 e 80; de dia, perto de 100.
4. **Câmera quase parada**, com `abertura` entre 2,8 e 4 nos planos próximos. Nunca zoom que vai e volta.
5. Os 15% de baixo do quadro ficam sem rosto: ali entra a frase.
6. Cena-espelho usa a mesma constante de câmera, guardada em `set.py`.

## O que já deu errado

- Chuva perto da lente vira risco grosso: use `atras=` com o y da câmera mais 1,3.
- Interior sem luz de enchimento sai preto. Fogão com força acima de 50 estoura.
- Objeto visto pela janela: calcule a reta da câmera pelo vão até ele.
- `ceu("seca")` com sol acima de 3 fica branco.
- Tábua ou trilha deitada no capim fica escondida pelos fios.
- Abraço: 0,34 m entre os centros dos corpos, sem chapéu num dos dois.
