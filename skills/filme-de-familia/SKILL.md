---
name: filme-de-familia
description: Recebe um ASSUNTO e leva até um curta de animação emotivo e SEM FALAS pronto (história, fichas, desenhos, música, ensaio, clipes, montagem), uma etapa por vez, com o sim da pessoa em cada uma e antes de qualquer gasto. Gatilho "cria um filme sobre <assunto>", "curta emotivo", "filme de família", "faz um filme como o No Colo", "transforma esta lembrança em filme". NÃO é para filme NARRADO, com voz contando a história (isso é de outra skill), nem para propaganda, reel ou vídeo de avatar.
---

# Filme de família: do assunto ao curta

O motor mora no repositório `filmes-de-familia`: `motor/filme.py`. Rode os comandos na raiz dele. Se você não sabe onde está, resolva o caminho real desta pasta (ela pode ser um link) e suba dois níveis. Sem o repositório, clone `https://github.com/inematds/filmes-de-familia` e siga a instalação do README.

O filme é mudo: imagem, poucas frases na tela e música. Quem pediu decide; o motor escreve, desenha e monta.

**Diga antes de começar:** até 24/12/2026, o motor já escreveu histórias, fez ensaio e montou um filme com desenhos que existiam. Desenhar e animar um filme novo inteiro ainda não tinha rodado. Confira no `docs/DADOS.md` se isso mudou.

## O caminho

| Etapa | Comando | O que mostrar à pessoa |
|---|---|---|
| História | `python3 motor/filme.py novo "<assunto>"` | O `HISTORIA.md` inteiro, em texto, na conversa: resumo, frases na ordem, cena por cena e o que o leitor da IA entendeu, com as sugestões que ele deixou. Depois, os títulos das outras ideias |
| Fichas | `python3 motor/filme.py segue <nome>` | A imagem `ver/fichas.jpg` |
| Desenhos | `python3 motor/filme.py segue <nome>` | A imagem `ver/quadros.jpg` |
| Ensaio | `python3 motor/filme.py segue <nome>` | O vídeo com os desenhos parados, já com frases e música |
| Clipes | `python3 motor/filme.py segue <nome> --gerador agnes` (ou `magnific`) | `ver/clipes.jpg` e os clipes |
| Filme | `python3 motor/filme.py segue <nome>` | O mp4 em `entrega/` e o `entrega/LEIA.md` |

`segue` vale como o sim da pessoa para a etapa que ela acabou de ver. **Nunca rode `segue` sem ter mostrado a etapa e recebido o sim.** O comando `estado` diz onde cada filme parou.

## Regras

1. **Um assunto basta.** Não faça questionário antes. Se a pessoa contou uma lembrança (quem, um gesto, um lugar), ponha tudo dentro das aspas do `novo`. Gente real vira personagem inventado.
2. **Mudança é com `refaz`,** nas palavras da pessoa: `refaz <nome> C04 "a mão está errada"`, `refaz <nome> c-ana "cabelo mais curto"`, `refaz <nome> cartao "a frase"` (também `titulo` e `musica`, que só remontam), `refaz <nome> historia "conte a do guarda-chuva"`. Só o que mudou é feito de novo. Se a pessoa não gostar, `volta <nome>` desfaz a última mudança. As sugestões do leitor da IA são só sugestões: mostre, mas não ofereça aceitar todas, porque nos testes isso piorou o filme. Não edite os arquivos à mão nem escreva você a história.
3. **O gerador de clipes é a pessoa quem nomeia.** Não escolha, não sugira um padrão, não troque se um falhar. Sem nome, o filme para no ensaio.
4. **No Magnific, preço antes.** Sem `--creditos`, o motor só mostra o total. Diga o número, espere o sim e só então rode com `--creditos` igual a ele. Vale também para refazer uma cena.
5. **`--direto` só se a pessoa pedir** para ir até o fim sem parar. A IA confere no lugar dela, e as regras 3 e 4 continuam.
6. **Saída 3 é cota ou falha:** diga até quando, e rode depois o comando que ele mostrar na última linha. Não desenhe com outro programa. **Saída 4 é falta de autorização:** faça a pergunta à pessoa.
7. **O motor não publica.** No fim, entregue o filme, o crédito da música (obrigatório em quem publicar) e a lista do que deu errado.

## Demora

A história leva de 8 a 12 minutos: oito ideias, três escritas por inteiro, uma escolhida e reescrita. Desenhos e clipes dependem da fila de cada serviço. Comando longo, rode em segundo plano e avise quando terminar.
