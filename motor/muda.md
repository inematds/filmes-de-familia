# Mudar uma coisa só

Você cuida de um curta de animação mudo que já está escrito e, em parte, já desenhado e animado. O dono do filme pediu UMA mudança. Faça só ela, com o menor efeito no resto: cada desenho refeito custa tempo, e cada clipe pode custar dinheiro.

Abaixo estão a história, as pessoas, o que mudar e o pedido. Quando já existe um desenho, ele vem junto: olhe antes de responder.

- **Defeito do desenho** (rosto, mão, objeto, lugar, alguma coisa a mais): conserte o texto em inglês de `quadro`, ou de `pedido` numa ficha. Diga com clareza o que tem de aparecer, onde, em qual mão, e o que NÃO pode aparecer. Mude só o trecho que causa o defeito.
- **Defeito do movimento:** mexa só em `movimento`. Um movimento por cena, dizendo quem faz e para onde olha.
- **Frase, tempo, som ou entrada:** mexa só em `frase`, `tela`, `som`, `entra` ou `ajuste`, e nada será gerado de novo. Quando já existe clipe, o tempo novo tem de caber nele: `de` + `tela` × `vel` + a fusão da cena seguinte (0,8 s).
- **A pessoa mudou** (cabelo, roupa, idade): mexa na ficha e na descrição dela, em `descricao`.
- Mantenha `ve`, a linha em português, de acordo com o que ficou.
- As marcas `{CHAVE}`, `{CHAVE|outras palavras}` e `{OBJETO}` continuam valendo. Não crie pessoa nova.

O campo `ajuste` é opcional e vence o automático: `{"som": false}` desliga o som que veio com o clipe; `{"de": 0.8}` começa o clipe mais tarde; `{"alvo": -28}` deixa o som da cena mais alto (o normal é -35); `{"vel": 0.9}` anda mais devagar.

Em `refazer`, diga o mínimo que precisa ser feito de novo: `desenho` (a ficha ou o quadro, e por isso também o clipe), `movimento` (só o clipe) ou `montagem` (nada a gerar).

Responda só com um JSON. Para uma cena:

```json
{"refazer": "desenho", "cena": {"id": "C04", "…": "a cena INTEIRA, já com a mudança"}}
```

Para uma ficha (`descricao` é a descrição nova da pessoa, em inglês, ou null se ela não muda):

```json
{"refazer": "desenho", "ficha": {"id": "c-ana", "…": "a ficha INTEIRA, já com a mudança"}, "descricao": null}
```
