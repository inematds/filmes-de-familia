# Filmes de Família

[![Filmes de Família: conte a história de quem cuidou de você](guia/assets/banner.jpg)](https://inematds.github.io/filmes-de-familia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

**Filmes de Família são dezesseis curtas de animação feitos com IA, o kit que fez os três primeiros e um motor que faz o próximo: você
dá um assunto e ele leva até o filme.** Serve para quem guarda a história de alguém que cuidou da família e nunca editou
um vídeo. Você dá o assunto, ou conta a lembrança, e aprova cada etapa. A IA escreve as cenas, desenha e anima; os
programas deste repositório põem as frases, os sons e a música e montam o filme. Aqui estão o pedido de cada cena, a
montagem, quanto custou e o que deu errado. Você precisa do Claude Code e do Codex, por assinatura, e de um gerador de vídeo.

**O motor é novo.** Ele já escreveu histórias e já desenhou, animou e montou filmes com histórias que estavam escritas. As duas metades
ainda não rodaram juntas, do assunto ao filme pronto.

## 📖 Guia de uso

Guia completo, com os dezesseis filmes, os cinco formatos, imagens de cada etapa e a comparação dos geradores: **https://inematds.github.io/filmes-de-familia/guia/**

🎬 No YouTube: [O Fio Vermelho](https://www.youtube.com/watch?v=KcZjKSX1uVk) · [No Colo, versão Magnific](https://www.youtube.com/watch?v=3htawXAhC98) · [No Colo, versão Agnes](https://www.youtube.com/watch?v=NqIlMlyqRJE) · [Depois Eu Ligo, versão Magnific](https://www.youtube.com/watch?v=-xKpQa3Bl9M) · [Depois Eu Ligo, versão Agnes](https://www.youtube.com/watch?v=cZVBkYu6dq8) · [Falta Uma, versão bonecos](https://www.youtube.com/watch?v=9jri_jlFlUI) · [Falta Uma, versão Agnes](https://www.youtube.com/watch?v=qyLG3DtuBek) · [O Primeiro Pão, versão bonecos](https://www.youtube.com/watch?v=Z8rY-KsYOQw) · [O Primeiro Pão, versão Agnes](https://www.youtube.com/watch?v=DNSHClh6MFo) · [O Coração do Alemão](https://www.youtube.com/watch?v=8LL7Mdb39b0) · [O Coração do Alemão, versão longa](https://www.youtube.com/watch?v=gXxPiOOX9QU) · [Seis Degraus](https://www.youtube.com/watch?v=G9wJgdTo0lo) · [A Tela Preta](https://www.youtube.com/watch?v=Lw_j9W8bCAk) · [Duas Janelas](https://www.youtube.com/watch?v=MVwIloxinYM) · [Hoje Eu Janto em Casa](https://www.youtube.com/watch?v=KEGDN9bJg6Q) · [A Chave](https://www.youtube.com/watch?v=hu_U1kWYY4E) · [De Dia](https://www.youtube.com/watch?v=LgsWcUKHH_Q) · [Duas Batidinhas](https://www.youtube.com/watch?v=S27DlLHsCYM) · [Ela Sabe](https://www.youtube.com/watch?v=2BwUdKmakKE) · [O Pontinho Vermelho](https://www.youtube.com/watch?v=vRaMkJtJGc8) · [O Último Bolo](https://www.youtube.com/watch?v=AIu7OTpzgBQ)

- Construir do zero, da pasta vazia ao filme: [PLAYBOOK.md](PLAYBOOK.md)
- As cenas dos três primeiros filmes: [roteiro/](roteiro/) (conta o final dos três)
- Todos os números medidos: [docs/DADOS.md](docs/DADOS.md) (também conta o final)

## Para começar sem programar

No [aplicativo do Claude](https://claude.com/download) para computador, abra a aba **Code** e escolha uma pasta vazia. Os desenhos
saem do Codex, da sua conta do ChatGPT: a IA ajuda a ligar um ao outro. Só tem o ChatGPT? No
[aplicativo dele](https://chatgpt.com/download/), abra a pasta e escolha **Codex** na barra do lado; por esse caminho, escrever a
história ainda não foi testado. Preencha a linha do assunto e cole:

```text
Leia o repositório https://github.com/inematds/filmes-de-familia: o README e o arquivo skills/filme-de-familia/SKILL.md. Explique em linguagem simples o que o motor faz, o que eu preciso ter e quanto custa. Não instale, não crie conta e não gaste nada antes do meu sim.

O assunto do meu filme, ou a lembrança que eu quero contar: (escreva aqui)

Depois do meu sim, siga o SKILL.md. Faça uma etapa por vez, me mostre o resultado e espere o meu sim em cada uma: a história, as fichas das pessoas e dos lugares, os desenhos, o ensaio com a música, os clipes e o filme.

Antes de qualquer gasto, diga o serviço, a quantidade e o preço total, e espere o meu sim. Vale também para tentar de novo.

No fim, me entregue o filme, o crédito da música e a lista do que deu errado.
```

A IA lê este repositório, explica e pergunta antes de instalar ou gastar. Você responde e aprova.

## Sem gerador nenhum: o motor 100% Claude

Há um segundo motor neste repositório, que não usa gerador de imagem, de vídeo nem de música. O Claude escreve a história, os bonecos de
feltro, a animação e a trilha em código, e o Blender, grátis, desenha: [motor-claude/](motor-claude/README.md).

## Do assunto ao filme, com o motor

```bash
python3 motor/filme.py novo "o avô que consertava tudo"
```

Em 8 a 12 minutos ele cria oito ideias, não escolhe as que fogem do assunto, escreve três por inteiro, escolhe uma, critica e reescreve. Mostra a história, em
português, e para. Um exemplo de 24/12/2026: demos "o cachorro que envelheceu junto com o menino" e ele devolveu
"A Lanterna do Faísca", que começa assim na tela: *O nosso banheiro era no quintal. / Eu tinha medo de ir sozinho. / O Faísca só
saía dali comigo.* Daí em diante é uma etapa por vez, e nada anda sem você:

| Você digita | Ele faz e mostra |
|---|---|
| `segue <nome>` | o retrato de cada pessoa e de cada lugar |
| `segue <nome>` | o desenho inicial de cada cena |
| `segue <nome>` | o ensaio: desenhos parados, frases e música, com a música subindo na hora certa |
| `segue <nome> --gerador agnes` | os clipes, no gerador que **você** disser |
| `segue <nome>` | o filme montado, o crédito da música e a lista do que deu errado |

Todo comando começa com `python3 motor/filme.py`. Não gostou de alguma coisa? `refaz <nome> C04 "a mão está errada"`,
`refaz <nome> cartao "a frase que eu quero"` ou `refaz <nome> historia "quero esta: O portão"` (as outras ideias vêm no fim da história): só o que mudou é feito de novo. Arrependeu-se? `volta <nome>` desfaz a última mudança e
traz de volta os desenhos e clipes de antes, sem gerar nem cobrar de novo. `estado` diz onde cada filme parou.

- **Sem o nome do gerador, ele para no ensaio.** Não escolhe por você e não troca de serviço sozinho.
- **No Magnific, mostra o preço e para.** Só gera com `--creditos` igual ou maior que o total.
- **Acabou a cota do Codex?** Ele diz até quando e, depois, continua de onde parou.
- **Quer ir direto?** `--direto` não para entre as etapas: a IA confere no seu lugar. As três regras acima continuam.
- **Escreve em português do Brasil.** Para outra língua, traduza as frases em `filme.json` antes do ensaio.
- **Nunca publica.**

**O que já rodou, em 24/12/2026:** a história, as paradas, o ensaio e a montagem. Com histórias já escritas, também o desenho e os
clipes de três filmes: O Coração do Alemão, Falta Uma e O Primeiro Pão. **O que ainda não rodou:** tudo de uma vez, do assunto ao filme.

## Os três primeiros filmes

| | O Fio Vermelho | No Colo | Depois Eu Ligo |
|---|---|---|---|
| De quem fala | a avó, contada pela neta | a mãe, contada pelo filho | o pai, contado pela filha |
| Como começa | "Hoje a vovó esqueceu o meu nome." | "Minha mãe queria ver o mar mais uma vez." | "Todo domingo meu pai espera o telefone tocar." |
| A cor que conta a história | vermelho: a lã | amarelo: a mantinha | azul: o telefone |
| Duração | 84 s, 18 cenas | 93 s, 19 cenas | 96 s, 21 cenas |
| Versões | uma, no Magnific | duas: Agnes e Magnific | duas: Agnes e Magnific |

Ninguém fala nos filmes. A imagem, poucas frases na tela e a música contam tudo.

## Os outros filmes e os cinco formatos

São dezesseis histórias, em vinte e uma versões. Todas estão no [guia](https://inematds.github.io/filmes-de-familia/guia/#filmes). As que já saíram no YouTube têm o link.

| Grupo | Filmes |
|---|---|
| Família | O Fio Vermelho · No Colo · Depois Eu Ligo · Falta Uma · O Primeiro Pão · O Coração do Alemão (90 s e versão longa) |
| A escada da IA, do AL1 ao AL6 | Seis Degraus · A Tela Preta · Duas Janelas · Hoje Eu Janto em Casa · A Chave |
| O futuro da IA | De Dia (2028) · Duas Batidinhas (2031) · Ela Sabe (2036) · O Pontinho Vermelho (2041) · O Último Bolo (2046) |

| Formato | Quem desenha | Quem anima | Gasto, além das assinaturas | Onde usamos |
|---|---|---|---|---|
| 1 | Codex | Magnific | 110 ou 280 créditos por segundo de clipe | O Fio Vermelho, No Colo, Depois Eu Ligo |
| 2 | Codex | Agnes | US$ 0 por clipe, com limite por dia | No Colo e Depois Eu Ligo, segunda versão |
| 3 | Agnes | Magnific | 11.330 créditos no filme | O Coração do Alemão, 90 s |
| 4 | Agnes | Agnes | US$ 0 por desenho e por clipe; 12 créditos do Kie na música | Falta Uma e O Primeiro Pão, segunda versão |
| 5 | Claude, em código, com o Blender | o mesmo código | nada; 12 créditos do Kie quando a música é do Suno | O Coração do Alemão, versão longa; os cinco da escada; os cinco do futuro; Falta Uma e O Primeiro Pão, primeira versão |

O código do formato 5 está em [motor-claude/](motor-claude/README.md), com as histórias e as cenas dos filmes.

## Quanto custa

O kit é grátis. Para fazer o seu filme, você precisa já ter um plano pago do ChatGPT, que inclui o Codex, a IA que desenha.
No caminho que testamos, precisa também de um plano pago do Claude, que escreve a história e é obrigatório para o Magnific.
A história e os desenhos gastam a cota dessas assinaturas, sem cobrança por uso. Os clipes saíram a US$ 0 no Agnes; no Magnific,
gastam créditos. Os preços de hoje: [ChatGPT](https://chatgpt.com/pricing/), [Claude](https://claude.com/pricing) e
[Magnific](https://www.magnific.com/pricing).

**Quanto custaram os três primeiros,** medido em 22 e 23/12/2026:

| O quê | Custo |
|---|---|
| História, cenas e corte | cota da assinatura do Claude ou do Codex |
| Desenhos: 12 fichas e 40 quadros nos dois últimos filmes, mais 7 refeitos | cota da assinatura do Codex. Metade saiu em até 84 s |
| Clipes no Agnes, 1280×720 | US$ 0 por clipe. Depois de 16 no dia, aceita um pedido a cada 5 minutos |
| Clipes no Magnific, MiniMax H3, 2560×1440 | 110 créditos por segundo. No Colo: 11.990 créditos, com uma cena refeita. Depois Eu Ligo: 12.320 |
| Clipes no Magnific, HappyWan, 1080p | 280 créditos por segundo. O Fio Vermelho gerou 90 s: 25.200 créditos |
| Música | US$ 0, com crédito obrigatório ao autor |

As assinaturas ficam fora da conta.

## O que ele não faz

- **Não acerta de primeira.** Refizemos desenhos e clipes. Reserve tempo para olhar tudo.
- **Não copia o rosto de alguém.** O personagem nasce de uma descrição. Não testamos com foto de pessoa real.
- **Não garante preço nem prazo.** Os geradores têm fila, cota e tabela própria.
- **Não cuida dos direitos.** Leia os termos de cada gerador antes de publicar ou vender o seu filme.

## O que vem no kit

Este kit serve para transformar um assunto, ou a história de quem cuidou de você, num curta de animação, com a IA escrevendo, desenhando e animando e você aprovando cada etapa. Para isso, você recebe:

**As peças que fazem o filme**

- **[Motor](motor/filme.py)**: recebe um assunto, escreve a história e leva até o filme, usando as peças abaixo. Para em cada etapa e só anda com o seu sim.
- **[Roteiros dos três filmes](roteiro)**: traz fichas, cenas e frases para você trocar pelas suas, e um programa que as vira em listas de trabalho. Conta o final.
- **[Desenhista](kit/imagem.py)**: pede ao Codex o retrato de cada pessoa e lugar e o desenho inicial de cada cena. Pula o que já está pronto.
- **[Clipes no Agnes](kit/agnes.py)**: envia cada desenho com o pedido de movimento e baixa o clipe. Saiu a US$ 0 por clipe em 22/12/2026.
- **[Clipes no Magnific](kit/magnific.py)**: consulta o preço em créditos e, quando você manda gerar, pede e baixa os clipes pagos, usando o Claude Code.
- **[Frases e cartão final](kit/telas.py)**: escreve as frases sobre as cenas e cria o cartão do fim. Se uma frase não cabe na tela, para e avisa.
- **[Trilha de som](kit/som.py)**: junta a música que você escolheu ao som das cenas, acerta os volumes e cria sons como chuva, mar e vento.
- **[Montador](kit/monta.py)**: junta clipes, frases e trilha no filme pronto. Também faz um ensaio com os desenhos parados, antes dos clipes.
- **[Motor dos bonecos](motor-claude/README.md)**: faz o filme sem gerador de vídeo: o Claude escreve em código bonecos, cenas, animação e trilha, e o Blender, grátis, desenha. Vem com as cenas de treze filmes.

**O que vem junto**

- **[Skill](skills/filme-de-familia/SKILL.md)**: ensina o Claude Code ou o Codex a usar o motor com você, mostrando cada etapa na conversa.
- **[Conferência](kit/folha.py)**: reúne momentos de cada clipe numa imagem só, para você olhar. Outras peças juntam os desenhos e medem o filme pronto.
- **[Legendas em outro idioma](kit/legenda.py)**: cria o arquivo de legenda no tempo de cada frase. As traduções dos três filmes, em inglês e espanhol, já vêm.
- **[Comparador de geradores](kit/compara.py)**: põe a mesma cena do Agnes e do Magnific lado a lado e mede nitidez e movimento. Precisa dos dois clipes prontos.
- **[Playbook](PLAYBOOK.md)**: ensina o caminho da pasta vazia ao filme, com um exemplo de três cenas e uma tabela do que fazer quando dá errado.
- **[Custos e erros medidos](docs/DADOS.md)**: mostra quanto custou, quanto demorou e o que deu errado, com dados de 22 a 24/12/2026. Conta o final dos filmes.

---

## Instalação técnica

### Pré-requisitos

| O quê | Para quê | Onde testamos |
|---|---|---|
| Python com OpenCV, NumPy e Pillow | letreiros, som e montagem | Python 3.12, OpenCV 5.0, NumPy 2.4, Pillow 10.2, em Linux |
| ffmpeg | ler os clipes e gravar o filme | 6.1 |
| Claude Code **ou** Codex, com assinatura | escrever, criticar e conferir a história, no motor | Claude Code 2.1. O caminho pelo Codex ainda não rodou de verdade |
| Codex, com assinatura (o plano grátis do ChatGPT não inclui imagem no Codex) | desenhar fichas e quadros | codex-cli 0.179 |
| Chave do Agnes **ou** Claude Code com o conector do Magnific | gerar os clipes | dezembro de 2026 |

A montagem não usa placa de vídeo.

### Baixar e preparar

```bash
git clone https://github.com/inematds/filmes-de-familia
cd filmes-de-familia
python3 -m venv .venv && . .venv/bin/activate
pip install opencv-python-headless numpy pillow
cp .env.example .env                 # só para o Agnes: preencha AGNES_API_KEY
mkdir -p output/musica
```

- **Agnes:** crie a chave em https://agnes-ai.com e ponha no `.env`. Uma basta. O `.env` nunca vai para o Git.
- **Magnific:** não usa chave. No Claude Code, adicione o conector `https://mcp.magnific.com` e entre na sua conta.
- **Músicas:** baixe em https://www.scottbuckley.com.au e salve em `output/musica/` com estes nomes:
  `within-our-nature.mp3` (O Fio Vermelho), `with-these-hands.mp3` (No Colo) e `chasing-daylight.mp3` (Depois Eu Ligo).
  O motor conhece mais quatro do mesmo autor (`motor/musicas.json`) e, quando chega a hora, diz qual falta e onde baixar.

Tudo o que o kit gera fica em `output/`. Para usar outra pasta: `export FILMES_SAIDA=/caminho/da/pasta`.

### Conferir a instalação, sem gastar nada

```bash
python3 roteiro/gera.py                              # grava as cenas e as listas de desenho
python3 kit/telas.py amostra output/amostra-telas    # todas as frases e os cartões finais, em PNG
python3 kit/som.py amostra output/amostra-som        # sete sons feitos em código, em WAV
python3 -m unittest discover -s tests                # os testes do kit e do motor
```

A primeira linha responde `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros`, e depois o mesmo para `colo` e `ligo`.

### Ligar a skill, para pedir o filme conversando

A skill ensina o Claude Code ou o Codex a usar o motor. Na pasta do repositório:

```bash
ln -s "$PWD/skills/filme-de-familia" ~/.claude/skills/filme-de-familia     # Claude Code
ln -s "$PWD/skills/filme-de-familia" ~/.agents/skills/filme-de-familia     # Codex
```

Abra uma conversa nova e peça: "cria um filme sobre o avô que consertava tudo".

### Onde se troca o modelo

| Etapa | Onde |
|---|---|
| História, crítica e conferência, no motor | `FILMES_IA` (`claude` ou `codex`), `FILMES_IA_MODELO` e `FILMES_IA_ESFORCO`. Vazio = o padrão da sua conta |
| Desenhos | `model`, na configuração do seu Codex |
| Quem desenha | `FILMES_DESENHO=agnes` no `.env` (usa a sua `AGNES_API_KEY`); sem isso, o Codex |
| Clipes no Agnes | `kit/agnes.py`, no código |
| Clipes no Magnific, pelo motor | `FILMES_MAGNIFIC="minimax-video-3_0,2k"` (modelo e tamanho) |
| Clipes no Magnific, nos três filmes | `MOTOR`, em `roteiro/gera.py` |
| Quem chama o Magnific | `kit/magnific.py`, no código. Usa a cota do seu Claude Code |

### Arquivos

```text
motor/filme.py      do assunto ao filme: novo, segue, refaz, volta, olha, estado
  ideias.md         a receita para achar uma história dentro de um assunto
  historia.md       a receita para escrever as cenas, as frases e os pedidos de desenho
  fiel.md           confere se a história é mesmo sobre o assunto pedido
  plateia.md, critica.md    quem escolhe e quem critica: nunca quem escreveu
  muda.md, detalhe.md       como mudar uma cena, uma ficha, o cartão, o título ou a música
  olho.md           como a IA confere desenho e clipe
  exemplo.json      No Colo, no formato do motor
  musicas.json      as sete músicas que o motor conhece
  escrita.py, contrato.py, ia.py, olho.py    o programa que segue as receitas, confere o formato e chama a IA
skills/filme-de-familia/    para o Claude Code ou o Codex usarem o motor por você
tests/              os testes: sem rede, sem gasto
roteiro/            fio.py, colo.py, ligo.py: um filme em cada arquivo
  gera.py           transforma os três em cenas.json e listas/
  corte-*.json      ordem, tempo, som e música de cada filme
  legendas.json     as frases dos três filmes, em inglês e espanhol
kit/imagem.py       desenha, pelo Codex
kit/agnes.py        clipes a US$ 0
kit/magnific.py     clipes pagos em créditos
kit/telas.py        frases e cartões finais
kit/som.py          música, som das cenas e sons em código
kit/musica.py       acha o trecho em que a música sobe no auge
kit/listas.py       transforma um filme em listas de trabalho
kit/monta.py        monta o filme
kit/grade.py, folha.py, tira.py    folhas para conferir desenhos e clipes
kit/confere.sh      duração, tamanho, volume e tela preta do filme pronto
kit/legenda.py      legenda em outro idioma, para o YouTube (.srt) ou para um site (.vtt)
kit/compara.py      a mesma cena, nos dois geradores, lado a lado
docs/DADOS.md       custos, tempos e erros medidos
FALHAS.md           o que quebrou e a menor correção
output/             o que o kit gera (fora do Git). Cada filme do motor tem a sua pasta aqui dentro
```

Outras opções do motor: `FILMES_MUSICA` (onde estão as músicas; o padrão é `output/musica`) e `FILMES_ASSINATURA` (a linha
embaixo do título, no cartão final; o padrão é `um filme do inema.club`).

Para não repetir uma opção em todo comando, escreva a linha no arquivo `.env`, como `FILMES_ASSINATURA=um filme da família Silva`.
Vale para toda opção que começa com `FILMES_`. O que você disser no comando vence.

## O processo, do início ao fim

🧠 você, com a IA · ⚙️ programa · 🤖 IA geradora.

**Com o motor.** `mae` é o nome do filme, que ele diz no primeiro passo.

| # | Quem | O que acontece | Comando |
|---|---|---|---|
| 1 | 🧠 | Você dá o assunto | `python3 motor/filme.py novo "a mãe que esperava no portão" --nome mae` |
| 2 | 🤖 | Oito ideias, três histórias, uma escolhida, criticada e reescrita | no mesmo comando |
| 3 | 🧠 | Ler `output/mae/HISTORIA.md`. Se quiser, mudar | `python3 motor/filme.py refaz mae historia "o que mudar"` |
| 4 | 🤖 🧠 | Fichas: o retrato de cada um. Olhar `ver/fichas.jpg` | `python3 motor/filme.py segue mae` |
| 5 | 🤖 🧠 | O desenho de cada cena. Olhar `ver/quadros.jpg` | `python3 motor/filme.py segue mae` |
| 6 | ⚙️ 🧠 | Música e ensaio. Assistir | `python3 motor/filme.py segue mae` |
| 7 | 🤖 🧠 | Clipes, no gerador que você nomear. Olhar e escutar | `python3 motor/filme.py segue mae --gerador agnes` |
| 8 | ⚙️ | O filme, em `output/mae/entrega/` | `python3 motor/filme.py segue mae` |

**À mão, peça por peça,** como fizemos os três. O exemplo usa No Colo (`colo`).

| # | Quem | O que acontece | Comando |
|---|---|---|---|
| 1 | 🧠 | A história vira cenas, fichas e frases | editar `roteiro/colo.py` |
| 2 | ⚙️ | As cenas viram listas de trabalho | `python3 roteiro/gera.py` |
| 3 | 🤖 | O retrato de cada pessoa e lugar | `python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4` |
| 4 | 🤖 | O desenho inicial de cada cena | `python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4` |
| 5 | 🧠 | Olhar tudo e refazer o que saiu errado | `python3 kit/grade.py output/colo.jpg 5 480 output/quadros/C*.png` |
| 6 | 🧠 ⚙️ | Acertar o ritmo pela música, com os desenhos parados | editar `roteiro/corte-colo.json` e `python3 kit/monta.py colo --animatico` |
| 7a | 🤖 | Clipes no Agnes | `python3 kit/agnes.py tudo colo` |
| 7b | 🤖 | Ou no Magnific: ver o preço, enviar os desenhos, gerar | `python3 kit/magnific.py custo roteiro/listas/colo-magnific.json`, depois `sobe colo` e `lote roteiro/listas/colo-magnific.json` |
| 8 | 🧠 | Olhar e escutar cada clipe | `python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4` |
| 9 | ⚙️ | Montar | `python3 kit/monta.py colo --motor agnes` |
| 10 | ⚙️ 🧠 | Conferir os números e mostrar a quem não participou | `bash kit/confere.sh output/entrega/colo-agnes.mp4` |
| 11 | ⚙️ | O mesmo filme em outro idioma, sem refazer clipe nem música | `python3 kit/monta.py colo --motor agnes --idioma en` (ou `es`) |

- **O passo 7b gasta créditos.** O `custo` só pergunta o preço. O `lote` gera e cobra.
- **O que está pronto ou já foi enviado é pulado.** Refazer uma cena pede apagar também o registro dela: a tabela está no
  [passo 9 do PLAYBOOK](PLAYBOOK.md). No Magnific, cena que falhou só volta com `--de-novo`, e cada refação é cobrada.
- **No Agnes, diga sempre o filme ou a cena.** Sem isso, ele envia todas.
- **Depois da cota do dia no Agnes,** use `python3 kit/agnes.py tudo colo --fila`: um pedido por vez.
- **Mexeu numa cena?** Rode o `monta.py` de novo: só o pedaço dela é refeito. Para trocar só a trilha, `--so-som`.

## Como trocar a história pela sua

O caminho mais curto é o motor: ele cria a pasta do seu filme e não mexe nos nossos. Para decidir cada palavra à mão,
reescreva um dos três filmes do kit. O [PLAYBOOK](PLAYBOOK.md) mostra cada passo. Resumo, para `colo`:

1. Reescreva `roteiro/colo.py`: estilo, fichas, cenas e frases.
2. Apague as listas antigas dele (`roteiro/listas/colo-*`) e rode `python3 roteiro/gera.py`.
3. Reescreva `roteiro/corte-colo.json` com as suas cenas e a sua música.
4. Troque o cartão final em `kit/telas.py`: frase, título e crédito da música, no item `UC` de `CARTAO`, e a assinatura
   `um filme do inema.club`.
5. Comece com `output/` vazia. O kit pula o que já existe, e um desenho antigo entraria no seu filme.

## Licença e créditos

- **Código:** MIT. **Filmes e imagens:** INEMA.CLUB. Veja [LICENSE](LICENSE).
- **Fonte Sora:** SIL Open Font License.
- **Músicas**, com crédito obrigatório em quem usar:
  - 'Within Our Nature' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'With These Hands' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'Chasing Daylight' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
