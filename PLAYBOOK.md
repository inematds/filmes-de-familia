# PLAYBOOK: da pasta vazia ao filme da sua família

**O que é:** o passo a passo para fazer um curta de animação com a sua história. **Para quem:** quem vai usar o Claude Code ou o Codex e topa colar comandos. Se quiser só entender, veja o [guia](https://inematds.github.io/filmes-de-familia/guia/).

## 1. O que você vai construir

Um filme de até um minuto e meio, com imagem, som, música e poucas frases na tela. Ninguém fala.

```text
 a sua lembrança
       │
 🧠 cenas, fichas e frases ──► roteiro/colo.py
       │
 ⚙️ gera.py ──► listas de trabalho
       │
 🤖 fichas ──► 🤖 desenho inicial de cada cena ──► 🧠 você confere
       │
 🧠 música e tempos ──► roteiro/corte-colo.json ──► ⚙️ ensaio com os desenhos parados
       │
 🤖 clipes: Agnes (US$ 0) ou Magnific (créditos) ──► 🧠 você olha e escuta
       │
 ⚙️ monta.py: frases, som, música ──► o filme ──► 🧠 alguém de fora assiste
```

🧠 você, com a sua IA · ⚙️ programa do kit · 🤖 IA que desenha ou anima

Há dois caminhos. **Com o motor**, você dá um assunto e ele faz este desenho inteiro, parando em cada etapa: é o atalho, logo depois do passo 2. **À mão**, passos 3 a 10, você decide cada palavra.

## 2. Antes de começar

| O quê | Como conferir | Resposta esperada |
|---|---|---|
| Python 3 | `python3 --version` | `Python 3.12.3` (a nossa) |
| ffmpeg | `ffmpeg -version` | `ffmpeg version 6.1.1` (a nossa) |
| Codex, por assinatura | `codex --version` | `codex-cli 0.179.0` (a nossa) |
| Um gerador de vídeo | chave do Agnes, ou Claude Code com o conector do Magnific | passo 2 |

**Quanto gasta** (medido em 22 e 23/12/2026): os desenhos usam a cota do Codex. O Agnes saiu a US$ 0 por clipe. O Magnific cobrou 110 créditos por segundo no MiniMax H3 e 280 no HappyWan. Confira antes de autorizar.

Os passos marcados com ✅ foram refeitos numa cópia limpa em 23/12/2026, sem gastar nada. Nos outros, a resposta mostrada vem dos registros da produção dos nossos filmes.

## 3. A árvore final

```text
filmes-de-familia/
  .env                      a sua chave do Agnes (nunca vai para o Git)
  motor/                    do assunto ao filme: as receitas e o programa
  roteiro/colo.py           a sua história, à mão: fichas, cenas e frases
  roteiro/corte-colo.json   ordem, tempo, som e música
  roteiro/listas/           feitas pelo gera.py
  kit/                      os programas
  output/musica/            a sua música
  output/quadros/           os desenhos; em ficha/, os retratos
  output/agnes/             os clipes do Agnes
  output/magnific/          os clipes do Magnific
  output/montagem/          o ensaio
  output/entrega/           o filme pronto
  output/<nome>/            um filme do motor, com tudo dele dentro: HISTORIA.md, quadros/, ver/, entrega/
```

## 4. Passos

### Passo 1. Baixar o kit e preparar o Python (⚙️) ✅

```bash
git clone https://github.com/inematds/filmes-de-familia
cd filmes-de-familia
python3 -m venv .venv && . .venv/bin/activate
pip install opencv-python-headless numpy pillow
python3 roteiro/gera.py
python3 kit/telas.py amostra output/amostra-telas
python3 kit/som.py amostra output/amostra-som
```

**Deu certo se** o `gera.py` responder `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros` e mais duas linhas, e se as duas pastas de amostra tiverem as frases em PNG e sete sons em WAV.

### Passo 2. Preparar o gerador de vídeo (🧠)

**Agnes:** crie a chave em https://agnes-ai.com, rode `cp .env.example .env` e preencha `AGNES_API_KEY`. Uma basta.

**Magnific:** no Claude Code, adicione o conector `https://mcp.magnific.com` e entre na sua conta. Não há chave para guardar.

**Deu certo se** `git status` não mostrar o `.env`.

### Atalho: do assunto ao filme, com o motor (🤖 faz, 🧠 aprova)

```bash
python3 motor/filme.py novo "a mãe que esperava no portão" --nome mae
```

Ele cria oito ideias, não escolhe as que fogem do assunto, escreve três por inteiro, escolhe uma, critica e reescreve. Nas nossas medidas levou de 8 a 12 minutos. No fim, mostra as frases da tela e para. Leia `output/mae/HISTORIA.md`: tem a história cena por cena, em português, e as outras ideias, caso você prefira uma delas.

Cada `segue` é o seu sim para o que você acabou de ver, e faz só a etapa seguinte:

| Comando | O que ele faz | O que olhar antes do próximo `segue` |
|---|---|---|
| `python3 motor/filme.py segue mae` | as fichas | `ver/fichas.jpg`: é essa pessoa? |
| o mesmo | os desenhos | `ver/quadros.jpg`: mãos, rosto, lugar, e nada que conte o final |
| o mesmo | a música e o ensaio | `montagem/mae-animatico.mp4`: dá tempo de ler? A música sobe junto? |
| `… segue mae --gerador agnes` | os clipes | os clipes, um por um, com som |
| `… segue mae` | o filme | `entrega/`: o mp4 e o `LEIA.md` |

- **Mudar uma coisa:** `python3 motor/filme.py refaz mae C04 "a mão dela está errada"`. Vale para cena (`C04`), ficha (`c-ana`), `cartao`, `titulo`, `musica` ou `historia`. Quer uma sugestão do leitor? `refaz mae historia "aceito a sugestão da C13"`. O antigo vai para `antigo/`, e só é refeito o que depende daquilo: um desenho novo pede clipe novo; uma frase nova, só a montagem.
- **Desfazer:** `python3 motor/filme.py volta mae` desfaz a última mudança. Os desenhos e clipes de antes voltam de `antigo/`, sem gerar nem cobrar de novo. Depois de cada `refaz` na história, quatro leitores da IA comparam a versão de antes com a nova, sem saber qual é qual, e ele mostra o resultado.
- **Cuidado com as sugestões do leitor.** Ele sempre acha alguma coisa. Nos nossos testes, aceitar todas deixou o filme mais explicado e mais fraco. Mude só o que incomodar você.
- **Segunda opinião:** `python3 motor/filme.py olha mae` manda a IA comparar cada desenho com a ficha e o pedido.
- **Sem o nome do gerador, ele para no ensaio.** No Magnific, mostra o preço e só gera com `--creditos` igual ou maior que o total. Refazer uma cena lá pede o preço de novo.
- **Sem parar:** `--direto` faz tudo em seguida, com a IA conferindo no seu lugar. As duas regras de cima continuam.
- **Mexer à mão:** a história mora em `output/mae/filme.json`. Mudou o arquivo? Rode `segue` ou `refaz`: ele percebe o que deixou de valer.
- **Filme mais curto ou mais longo:** `--segundos 60`. O padrão é 90.
- **Outro filme sai diferente:** quem cria as ideias recebe a lista dos seus filmes e dos três daqui. Não repete objeto nem gesto, nem a cor dos três últimos.

**Deu certo se** `python3 motor/filme.py estado` disser em que etapa o filme está e qual é o próximo comando. ✅ História, paradas, ensaio e montagem rodaram em 24/12/2026. Desenhar e animar um filme novo por este caminho ainda não.

**Trocar a receita:** a escrita está em `motor/ideias.md`, `fiel.md`, `historia.md`, `plateia.md` e `critica.md`, em português. Mudou? Teste com três assuntos bem diferentes. Peça a alguém de fora para escolher entre a versão antiga e a nova, sem dizer qual é qual, e pergunte: "é um filme sobre o quê?". A resposta tem de ser o assunto que você pediu.

### Passo 3. Transformar a lembrança em cenas, à mão (🧠)

O kit conhece três filmes: `fio`, `colo` e `ligo`. O caminho mais curto é reescrever um deles. Aqui, `colo`. Cole na sua IA:

```text
Leia roteiro/colo.py e roteiro/gera.py. Vou te contar quem cuidou de mim, um gesto dessa pessoa e o que
a família deve sentir no fim. Pergunte o que faltar, uma pergunta por vez. Depois reescreva
roteiro/colo.py com a MINHA história, sem deixar nada da antiga: estilo, fichas, cenas e frases.
Regras: ninguém fala; um objeto de cor viva volta na história inteira; cada cena tem um movimento só;
no máximo uma frase curta por cena; a frase nunca descreve o que já se vê. Mostre o roteiro em
português, cena por cena, antes de gravar. Não desenhe nada ainda.
```

O arquivo tem sempre estas seis partes. Este exemplo, com três cenas, funciona:

```python
"""O Lenço Verde: a avó que esperava no portão."""
FILME = "colo"
ESTILO = ("STYLE: original theatrical 3D animated feature film, believable proportions, soft natural light. "
          "No text, no letters, no logos. Landscape 16:9.")
ROSA80 = "ROSA at 80: small woman, light brown skin, short white hair, round glasses, a small scar on her chin, plain grey dress"
NETO8 = "PEDRO at 8: thin boy, light brown skin, short black hair, white t-shirt, blue shorts"
LENCO = "the bright green cotton scarf"

FICHAS = {
    "c-rosa80": f"Character sheet, half body, plain grey background: {ROSA80}, smiling, holding {LENCO}.",
    "c-pedro8": f"Character sheet, full body, plain grey background: {NETO8}, happy.",
    "c-casa": "The place, no people: a small white house with a low wooden gate, a dirt road and one mango tree.",
}
DERIVA = {}                      # {"c-rosa30": ["c-rosa80"]}: esta ficha sai daquela (a mesma pessoa, em outra idade)

C = [   # código, segundos, referências, o que se vê, o que se mexe
    ("C01", 5, ["c-rosa80", "c-casa"],
     f"Wide shot, late afternoon: {ROSA80}, stands at the gate and holds {LENCO}. The road is empty.",
     "She raises the scarf and waves it slowly. The leaves of the tree move a little."),
    ("C02", 5, ["c-pedro8", "c-casa"],
     f"Medium shot on the road: {NETO8}, runs towards the camera, laughing. The house is small behind him.",
     "He runs towards the camera and opens his arms."),
    ("C03", 5, ["c-rosa80", "c-pedro8", "C01"],
     f"Same place and light as the third reference picture: {ROSA80}, hugs {NETO8} at the gate. {LENCO} is around both.",
     "They hug and close their eyes. The scarf moves in the wind. Slow push-in."),
]
FRASES = [("C01", .7, "Todo dia ela me esperava no portão."), ("C03", .7, "Ainda procuro o verde na estrada.")]
```

- **Código de ficha tem hífen** (`c-casa`); código de cena não tem (`C01`) e não começa com `U`.
- **Cena sem referência** (`[]`) usa a ficha que termina em `casa`: é o lugar do filme.
- **Os pedidos são em inglês.** Foi assim que fizemos os três. As frases da tela ficam no seu idioma.
- **Frase comprida:** `|` quebra em duas linhas. Se ela cobrir alguém, um 4º valor muda a altura: `("C01", .7, "Texto.", 330)`. Cena clara demais? Um 5º valor escurece atrás da letra: `("C01", .7, "Texto.", None, 2.6)`.

**Deu certo se** você se emocionar lendo o roteiro, antes de existir qualquer imagem.

### Passo 4. Trocar o cartão final e gerar as listas (⚙️) ✅

O cartão do fim é o item `UC` de `CARTAO`, em `kit/telas.py`. Troque a frase, o título, a cor e o crédito da música. Troque também a assinatura `um filme do inema.club`, no mesmo arquivo. **Sem isso, o seu filme termina com a frase e a assinatura do nosso.** Depois:

```bash
rm -f roteiro/listas/colo-*.json      # sem isto, sobram listas do filme antigo
python3 roteiro/gera.py
python3 kit/telas.py amostra output/amostra-telas
```

**Deu certo se** a linha do `colo` tiver os seus números. No exemplo: `colo 3 cenas, 15 s a gerar; 3 fichas; 2 letreiros`. Abra `output/amostra-telas/UC.png`: a frase, o título, a assinatura e o crédito têm de ser os seus. Se uma frase não couber na tela, o programa para e avisa.

### Passo 5. Desenhar as fichas (🤖 desenha, 🧠 confere)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4
```

O `4` é quantas imagens ao mesmo tempo. Metade das nossas saiu em até 84 segundos; a mais lenta levou 177.

**Confira:** é essa pessoa? O cabelo, a marca do rosto, a idade. Para refazer, mude o texto da ficha, rode o `gera.py`, apague o PNG em `output/quadros/ficha/` e rode o lote de novo. O que já existe é pulado.

### Passo 6. Desenhar o começo de cada cena (🤖 desenha, 🧠 confere)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4
python3 kit/grade.py output/colo.jpg 4 480 output/quadros/C*.png
```

Abra `output/colo.jpg` e olhe uma por uma:

- o rosto e a roupa são os mesmos da ficha?
- a sala, a rua e a luz continuam iguais de uma cena para a outra?
- cada mão segura o que devia segurar?
- alguma imagem conta o final antes da hora?

**Mesmo lugar em duas cenas?** Ponha o código da primeira nas referências da segunda, como o `C01` dentro da `C03` do exemplo. **Este é o passo mais barato para consertar.** Depois dele, cada erro custa também um clipe.

### Passo 7. Escolher a música e acertar os tempos (🧠 decide, ⚙️ monta) ✅

Escolha uma música que você possa usar e salve em `output/musica/`. As nossas são de Scott Buckley, com licença CC-BY 4.0: uso livre, com crédito.

Reescreva `roteiro/corte-colo.json`. Para o exemplo de três cenas:

```json
{
 "filme": "colo",
 "musica": "with-these-hands.mp3",
 "motor": "agnes",
 "alvo": -35,
 "musicas": [{"de": 0, "ini": 0, "dur": 18.5, "entra": 1.0, "sai": 3.0, "ganho": 1.0}],
 "itens": [
  {"id": "C01", "dur": 4.6, "de": 0.2, "entra_preto": 0.8, "amb": "vento"},
  {"id": "C02", "dur": 4.4, "de": 0.2, "amb": "vento"},
  {"id": "C03", "dur": 4.5, "de": 0.2, "amb": "vento"},
  {"id": "UC", "dur": 5.0, "funde": 0.8}
 ]
}
```

| Campo | O que faz |
|---|---|
| `dur`, `de` | quantos segundos a cena fica na tela, e a partir de que segundo do clipe |
| `funde`, `entra_preto` | mistura com a cena anterior, ou começa no preto (segundos) |
| `amb` | som de reserva, se o clipe vier quase mudo: `vento`, `mar`, `chuva` ou `tempestade` |
| `alvo` | volume médio do som da cena, em dB. Mais perto de zero, mais alto |
| `"som": false` | desliga o som do clipe. `"som": ["magnific"]` deixa o som só na versão daquele gerador |
| `"de@agnes"` | muda um campo só para um gerador |
| `musicas` | trecho da música: `de` (segundo da música), `ini` (segundo do filme), `dur`, entrada e saída |

Veja o ritmo com os desenhos parados, sem gastar com clipes:

```bash
python3 kit/monta.py colo --animatico
```

Sai em `output/montagem/colo-animatico.mp4`. **Deu certo se** as frases derem tempo de ler e a virada da história cair junto com a virada da música.

### Passo 8a. Fazer os clipes no Agnes (🤖, US$ 0 por clipe em dezembro de 2026)

```bash
python3 kit/agnes.py tudo colo
```

Resposta, como nos nossos registros: `C02 enviado 5s AGNES_API_KEY tentativa 1`, depois `L10 baixado em 8.8 min`.

- **Diga sempre o filme ou a cena.** Sem isso, ele envia todas.
- Depois de 16 clipes no dia, o Agnes aceitou um pedido a cada 5 minutos. Aí use `--fila` no fim: um por vez.

### Passo 8b. Ou fazer os clipes no Magnific (🤖, gasta créditos)

Antes, confira `MOTOR` em `roteiro/gera.py`: é o modelo e o tamanho. Mudou? Rode o `gera.py` de novo.

```bash
python3 kit/magnific.py custo roteiro/listas/colo-magnific.json    # só pergunta o preço
python3 kit/magnific.py sobe colo                                  # envia os desenhos
python3 kit/magnific.py gera roteiro/listas/colo-magnific.json 1 --so C01   # UMA cena, para ver antes
python3 kit/magnific.py baixa
python3 kit/magnific.py lote roteiro/listas/colo-magnific.json     # o resto: gera e cobra
```

**Deu certo se** a última linha for `fim | sem clipe: []`. Cena pronta ou já enviada não é pedida de novo. Cena que falhou só volta com `gera … --so C04 --de-novo`. Pedido que volta sem resposta é repetido até 4 vezes, e um deles pode ter sido cobrado: para nunca repetir sozinho, acrescente `--uma-vez`. O motor sempre usa assim.

### Passo 9. Olhar e escutar cada clipe (🧠)

```bash
python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4
```

A folha mostra seis momentos de cada clipe. Depois abra os clipes, um por um, **com som**. Procure mão a mais, objeto que some, gente que muda de rosto, voz ou campainha que a história não pede.

- **O defeito está no fim?** Encurte `dur` no corte. É de graça.
- **O som atrapalha?** `"som": false` nessa cena.
- **Precisa refazer?** Mude o texto do movimento e rode o `gera.py`. Depois:

| Gerador | O que tirar do caminho antes de pedir de novo |
|---|---|
| Agnes | `output/agnes/C04.mp4` e `output/agnes/C04.task` |
| Magnific | `output/magnific/C04.mp4` e o item `"C04"` de `output/magnific/geracoes.json` |
| Magnific, se o desenho também mudou | além disso, o item `"C04"` de `output/magnific/ids.json`, e rode `sobe C04`. Sem isto, ele anima o desenho antigo |

No Magnific, cada refação é uma cobrança nova.

### Passo 10. Montar o filme (⚙️)

```bash
python3 kit/monta.py colo --motor agnes
bash kit/confere.sh output/entrega/colo-agnes.mp4
```

O filme é montado em pedaços de uns 10 segundos, três ao mesmo tempo (`--juntos`). Mexeu numa cena? Rode de novo: só o pedaço dela é refeito. Para trocar só a trilha, `--so-som`.

**Deu certo se** o `confere.sh` mostrar 1920×1080, volume perto de −14 LUFS e tela preta só onde você quis.

### Passo 11. Mostrar a alguém que não participou (🧠)

Chame uma pessoa que não viu o roteiro. Não explique nada antes. Pergunte: o que aconteceu? Quem é quem? Alguma imagem desmentiu a frase da tela? No nosso caso, o erro mais sério foi visto por quem não fez o filme.

### Passo 12. Comparar os geradores (⚙️, opcional)

```bash
python3 kit/compara.py lado C04        # a mesma cena nos dois, lado a lado, em guia/assets/
python3 kit/compara.py mede C04        # nitidez e movimento, só na tela
```

## 5. Agendamento e monitoramento

Não há nada para agendar: é um filme por vez. Para os lotes longos, deixe o terminal aberto e acompanhe as linhas. Se cair, rode o mesmo comando: o que está pronto é pulado, e o que foi enviado é só baixado.

## 6. Quando der errado

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| `faltam em …/output/agnes: C02 …` | a cena não foi gerada, ou falhou | rode `agnes.py tudo C02`, ou monte com `--animatico` |
| `falta a música …` | o arquivo citado no corte não está na pasta | salve a música em `output/musica/` com aquele nome |
| `não conheço ['X01']` | código que não está em `cenas.json` | rode o `gera.py` e confira o código |
| `referência que ninguém desenha` | a cena cita uma ficha que não existe | corrija o nome em `FICHAS` ou na cena |
| Aparece um desenho do filme antigo | o kit pula o que já existe | tire os PNG antigos de `output/quadros/` |
| O filme termina com a nossa frase | o cartão `UC` não foi trocado | passo 4 |
| Refiz a cena e voltou o clipe antigo | sobrou o registro da geração | tabela do passo 9 |
| A sala mudou de cor entre duas cenas | só a ficha do lugar foi como referência | mande também o desenho da cena anterior |
| Um desenho entrega o final | o pedido só dizia o que mostrar | escreva também o que não pode aparecer |
| Roupa molhada ficou transparente | tecido claro em cena de chuva | descreva um casaco fechado e o tecido |
| A imagem desmente a frase | quem fez já sabe a história | passo 11, e diga no pedido quem faz o gesto e para onde olha |
| Voz ou campainha fora de hora | o som veio com o clipe | `"som": false` na cena |
| O Codex avisa que acabou a cota | limite do seu plano | espere voltar e rode o mesmo comando |
| `PAREI: … sem cota até …` | o mesmo, no motor | rode `segue <nome>` depois da hora mostrada: ele continua na mesma etapa |
| `PAREI, falta a sua autorização` | falta dizer o gerador ou aprovar o preço | a própria mensagem traz o comando |
| `falta a música … em …` | a música escolhida não está na biblioteca | baixe no endereço mostrado e salve em `output/musica/` com aquele nome |
| `já há uma etapa rodando` | outro terminal está fazendo este filme | espere terminar |
| `a resposta ainda veio com erro` | a IA de texto errou o formato três vezes | rode de novo; a resposta crua fica em `cru/` |

## 7. Próximos passos

- **Outro filme:** `python3 motor/filme.py novo "outro assunto"`. À mão, reescreva `fio` ou `ligo` do mesmo jeito: os cartões deles são `UF` e `UL`.
- **Outro idioma:** ponha as frases em `roteiro/legendas.json` e o título e os rótulos do cartão em `roteiro/idiomas.json`, e rode `python3 kit/monta.py colo --motor agnes --idioma en`. Os clipes e a música são os mesmos; frase comprida quebra sozinha em duas linhas. Inglês e espanhol dos três filmes já vêm.
- **Só a legenda:** ponha as traduções em `roteiro/legendas.json` e rode `python3 kit/legenda.py colo en output/colo.en.srt`. O YouTube aceita esse arquivo.
- **Publicar:** ponha o crédito da música na descrição e leia os termos do gerador que você usou.
