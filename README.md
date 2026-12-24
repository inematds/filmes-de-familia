# Filmes de Família

[![Filmes de Família: conte a história de quem cuidou de você](guia/assets/banner.jpg)](https://inematds.github.io/filmes-de-familia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

**Filmes de Família são três curtas de animação feitos com IA, e o kit que fez os três.** Serve para quem guarda a
história de alguém que cuidou da família e nunca editou um vídeo. Você conta a história e aprova cada etapa. A IA
escreve as cenas, desenha e anima; os programas deste repositório põem as frases, os sons e a música e montam o filme.
Aqui estão o pedido de cada cena, a montagem, quanto custou e o que deu errado. Você precisa do Codex, por assinatura,
e de um gerador de vídeo.

## 📖 Guia de uso

Guia completo, com os três filmes inteiros, imagens de cada etapa e a comparação dos geradores: **https://inematds.github.io/filmes-de-familia/guia/**

- Construir do zero, da pasta vazia ao filme: [PLAYBOOK.md](PLAYBOOK.md)
- As cenas dos nossos filmes: [roteiro/](roteiro/) (conta o final dos três)
- Todos os números medidos: [docs/DADOS.md](docs/DADOS.md) (também conta o final)

## Para começar sem programar

No [aplicativo do ChatGPT](https://developers.openai.com/codex/app) para computador, abra uma pasta vazia e escolha **Codex** na barra
do lado. Ou, no [aplicativo do Claude](https://code.claude.com/docs/en/desktop-quickstart), abra a aba **Code** e escolha a
pasta. Preencha as três linhas e cole:

```text
Leia o repositório https://github.com/inematds/filmes-de-familia: o README, o PLAYBOOK e a pasta roteiro. Explique em linguagem simples o que o kit faz, o que eu preciso ter e quanto custa. Não instale, não crie conta e não gaste nada antes do meu sim.

Quem cuidou de mim: (escreva aqui)
Um gesto que essa pessoa sempre fazia: (escreva aqui)
No fim, a minha família deve sentir: (escreva aqui)

Se faltar alguma coisa para contar a história, me pergunte, uma pergunta por vez.

Faça uma etapa por vez e espere o meu sim em cada uma:
1. A história em cenas, com as frases da tela e sem nenhuma fala.
2. A ficha de cada pessoa e de cada lugar, a partir da minha descrição.
3. O desenho inicial de cada cena.
4. A música, com licença de uso, e um ensaio do filme com os desenhos parados.
5. Os clipes, começando pelo gerador de US$ 0.
6. As frases e os sons que faltarem.
7. A montagem.

Antes de qualquer gasto, diga o serviço, a quantidade e o preço total, e espere o meu sim. Vale também para tentar de novo.

Confira cada desenho e cada clipe antes de me mostrar. No fim, me entregue o filme, o crédito da música e a lista do que deu errado.
```

A IA lê este repositório, explica e pergunta antes de instalar ou gastar. Você responde e aprova.

## Os três filmes

| | O Fio Vermelho | No Colo | Depois Eu Ligo |
|---|---|---|---|
| De quem fala | a avó, contada pela neta | a mãe, contada pelo filho | o pai, contado pela filha |
| Como começa | "Hoje a vovó esqueceu o meu nome." | "Minha mãe queria ver o mar mais uma vez." | "Todo domingo meu pai espera o telefone tocar." |
| A cor que conta a história | vermelho: a lã | amarelo: a mantinha | azul: o telefone |
| Duração | 84 s, 18 cenas | 93 s, 19 cenas | 96 s, 21 cenas |
| Versões | uma, no Magnific | duas: Agnes e Magnific | duas: Agnes e Magnific |

Ninguém fala nos filmes. A imagem, poucas frases na tela e a música contam tudo.

## Quanto custou

Medido em 22 e 23/12/2026. O preço dos serviços muda: confira antes de autorizar.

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

Este kit serve para transformar a história de quem cuidou de você num curta de animação, com a IA desenhando e animando e você aprovando cada etapa. Para isso, você recebe:

**As peças que fazem o filme**

- **[Roteiros dos três filmes](roteiro)**: traz fichas, cenas e frases para você trocar pelas suas, e um programa que as vira em listas de trabalho. Conta o final.
- **[Desenhista](kit/imagem.py)**: pede ao Codex o retrato de cada pessoa e lugar e o desenho inicial de cada cena. Pula o que já está pronto.
- **[Clipes no Agnes](kit/agnes.py)**: envia cada desenho com o pedido de movimento e baixa o clipe. Saiu a US$ 0 por clipe em 22/12/2026.
- **[Clipes no Magnific](kit/magnific.py)**: consulta o preço em créditos e, quando você manda gerar, pede e baixa os clipes pagos, usando o Claude Code.
- **[Frases e cartão final](kit/telas.py)**: escreve as frases sobre as cenas e cria o cartão do fim. Se uma frase não cabe na tela, para e avisa.
- **[Trilha de som](kit/som.py)**: junta a música que você escolheu ao som das cenas, acerta os volumes e cria sons como chuva, mar e vento.
- **[Montador](kit/monta.py)**: junta clipes, frases e trilha no filme pronto. Também faz um ensaio com os desenhos parados, antes dos clipes.

**O que vem junto**

- **[Conferência](kit/folha.py)**: reúne momentos de cada clipe numa imagem só, para você olhar. Outras peças juntam os desenhos e medem o filme pronto.
- **[Legendas em outro idioma](kit/legenda.py)**: cria o arquivo de legenda no tempo de cada frase. As traduções dos três filmes, em inglês e espanhol, já vêm.
- **[Comparador de geradores](kit/compara.py)**: põe a mesma cena do Agnes e do Magnific lado a lado e mede nitidez e movimento. Precisa dos dois clipes prontos.
- **[Playbook](PLAYBOOK.md)**: ensina o caminho da pasta vazia ao filme, com um exemplo de três cenas e uma tabela do que fazer quando dá errado.
- **[Custos e erros medidos](docs/DADOS.md)**: mostra quanto custou, quanto demorou e o que deu errado, com dados de 22 e 23/12/2026. Conta o final dos filmes.

---

## Instalação técnica

### Pré-requisitos

| O quê | Para quê | Onde testamos |
|---|---|---|
| Python com OpenCV, NumPy e Pillow | letreiros, som e montagem | Python 3.12, OpenCV 5.0, NumPy 2.4, Pillow 10.2, em Linux |
| ffmpeg | ler os clipes e gravar o filme | 6.1 |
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

Tudo o que o kit gera fica em `output/`. Para usar outra pasta: `export FILMES_SAIDA=/caminho/da/pasta`.

### Conferir a instalação, sem gastar nada

```bash
python3 roteiro/gera.py                              # grava as cenas e as listas de desenho
python3 kit/telas.py amostra output/amostra-telas    # todas as frases e os cartões finais, em PNG
python3 kit/som.py amostra output/amostra-som        # sete sons feitos em código, em WAV
```

A primeira linha responde `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros`, e depois o mesmo para `colo` e `ligo`.

### Onde se troca o modelo

| Etapa | Onde |
|---|---|
| Desenhos | `model`, na configuração do seu Codex |
| Clipes no Agnes | `kit/agnes.py`, no código |
| Clipes no Magnific | `MOTOR`, em `roteiro/gera.py` (modelo e tamanho de cada filme) |
| Quem chama o Magnific | `kit/magnific.py`, no código. Usa a cota do seu Claude Code |

### Arquivos

```text
roteiro/            fio.py, colo.py, ligo.py: um filme em cada arquivo
  gera.py           transforma os três em cenas.json e listas/
  corte-*.json      ordem, tempo, som e música de cada filme
  legendas.json     as frases dos três filmes, em inglês e espanhol
kit/imagem.py       desenha, pelo Codex
kit/agnes.py        clipes a US$ 0
kit/magnific.py     clipes pagos em créditos
kit/telas.py        frases e cartões finais
kit/som.py          música, som das cenas e sons em código
kit/monta.py        monta o filme
kit/grade.py, folha.py, tira.py    folhas para conferir desenhos e clipes
kit/confere.sh      duração, tamanho, volume e tela preta do filme pronto
kit/legenda.py      legenda em outro idioma, para o YouTube (.srt) ou para um site (.vtt)
kit/compara.py      a mesma cena, nos dois geradores, lado a lado
docs/DADOS.md       custos, tempos e erros medidos
FALHAS.md           o que quebrou e a menor correção
output/             o que o kit gera (fora do Git)
```

## O processo, do início ao fim

🧠 você, com a IA · ⚙️ programa · 🤖 IA geradora. O exemplo usa No Colo (`colo`).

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

- **O passo 7b gasta créditos.** O `custo` só pergunta o preço. O `lote` gera e cobra.
- **O que está pronto ou já foi enviado é pulado.** Refazer uma cena pede apagar também o registro dela: a tabela está no
  [passo 9 do PLAYBOOK](PLAYBOOK.md). No Magnific, cena que falhou só volta com `--de-novo`, e cada refação é cobrada.
- **No Agnes, diga sempre o filme ou a cena.** Sem isso, ele envia todas.
- **Depois da cota do dia no Agnes,** use `python3 kit/agnes.py tudo colo --fila`: um pedido por vez.
- **Mexeu numa cena?** Rode o `monta.py` de novo: só o pedaço dela é refeito. Para trocar só a trilha, `--so-som`.

## Como trocar a história pela sua

O kit conhece três filmes: `fio`, `colo` e `ligo`. O caminho mais curto é reescrever um deles. O
[PLAYBOOK](PLAYBOOK.md) mostra cada passo. Resumo, para `colo`:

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
