# O que muda na receita quando o filme é todo do Claude

Você acabou de ler a receita de história do estúdio. Aqui o filme não sai de um gerador de imagem: cada cena é **modelada e animada em código**, no Blender, com bonecos de feltro de lã em stop-motion. A receita continua valendo na história, no golpe, nas frases e no cartão. Mudam a imagem e o formato da resposta.

## O que o estúdio faz bem

- Gente de feltro de corpo inteiro, meio corpo ou rosto: anda, para, ajoelha, senta, estende o braço, segura e entrega, olha para um ponto, pisca, abraça. O rosto tem olhos, sobrancelha e boca pequena: a emoção vem do olhar, da cabeça que baixa e da pausa.
- Ovelha, cordeiro, cachorro. Outro bicho ou objeto pode ser feito com peças simples (bola, cápsula, caixa, torno).
- Campo, coxilha, céu de qualquer hora, chuva, geada, seca, noite de lua, cozinha com fogão a lenha, sala com janela.
- **Luz que conta a história:** lampião, fogo, janela acesa, lua. É o ponto mais forte. Escolha um objeto que se acende, se apaga, se move ou muda de mãos.

## O que evitar

- Dedos fazendo trabalho miúdo, multidão (mais de quatro pessoas), água corrente, tecido solto voando, texto na imagem, choro com lágrima.
- Cena que só se entende pelo detalhe do rosto. O gesto tem de ser lido de longe, no celular.

## Se o assunto é uma luta ou um ofício

Quem pede quer ver **tudo o que a pessoa enfrenta**. Use a pesquisa que vem abaixo: cada dificuldade real vira uma cena curta, com um fato na frase ("Teve ano em que a lã não pagou a tesoura."). Para o filme não virar lista, um gesto só atravessa todas, e a última dificuldade é a que mais dói. Não invente número: só o que está na pesquisa.

## Responda só com este JSON

```json
{"titulo": "até 24 letras", "resumo": "a história inteira, com o final", "pecas": ["no máximo três"], "virada": "C14", "auge": "C18",
 "cartao": {"linhas": ["até 38 letras", "a segunda é opcional"], "cor": [1.0, 0.62, 0.18], "forma": "fio | mar | linha"},
 "elenco": {"PAI1": "homem de 40, poncho marrom com faixas claras, chapéu de aba larga, bigode preto"},
 "lugares": {"porteira": "o que há nela e para que lado fica cada coisa"},
 "cenas": [{"id": "C01", "ve": "o que se vê, em português, uma a três frases", "lugar": "porteira", "espelho": null, "camera": "plano, altura e de que lado", "luz": "hora do dia e de onde vem a luz",
            "dur": 5.0, "frase": "até 42 letras, com | para quebrar, ou null", "ini": 0.6, "som": "vento | chuva | tempestade | mar | fogo | noite | motor | null", "entra": "preto | corte | funde"}]}
```

`dur` vai de 3,6 a 6,5 segundos. `espelho` é o código da cena anterior com o mesmo enquadramento. `entra` é `preto` só na primeira.
