# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-23 | o fio azul nas mãos do pai parecia fio elétrico (três leituras do revisor) | a frase da tela diz "a linha do telefone"; nenhum clipe refeito | prompt |
| 2026-12-23 | frase branca sobre página clara, difícil de ler no celular | 5º valor em FRASES escurece atrás da letra, só naquela cena | prompt |
| 2026-12-23 | duas montagens ao mesmo tempo faziam o mesmo pedaço e uma apagava o temporário da outra | o nome do temporário leva o número do processo | infra |
| 2026-12-23 | sem os desenhos na pasta, o montador parava com um erro do OpenCV que não dizia nada | `exige()` confere desenhos, clipes e música antes de começar e diz o que falta | infra |
| 2026-12-23 | a mãe apontava para o mar logo antes da frase "Ela nem olhou para o mar" (achado do revisor) | o pedido de movimento passou a dizer quem aponta e para onde ela olha; um clipe refeito em cada gerador | prompt |
| 2026-12-23 | montagem de 93 s levava quase 10 min e qualquer retoque refazia tudo | `kit/monta.py` monta em pedaços com cache; refaz só o que mudou | infra |
| 2026-12-23 | letreiro da primeira cena passava por cima dos dois personagens | altura do letreiro por cena (4º valor em FRASES) | prompt |
| 2026-12-23 | som que veio com o clipe contradizia a história: voz ao telefone na cena em que ninguém atende e campainha com o telefone mudo | olhar o espectro de cada clipe e desligar o som dele no corte (`"som": false` ou só para um gerador); chuva em código no lugar | prompt |
| 2026-12-23 | cena da chuva: o vestido molhado saiu transparente | casaco de lã fechado no pedido; quadro refeito antes de gerar vídeo | prompt |
| 2026-12-23 | quadro da chegada mostrava o poste e o fio inteiros, e entregava o final | pedido diz o que não pode aparecer: sem poste e sem fio | prompt |
| 2026-12-22 | a sala mudou de cor entre duas cenas | mandar o quadro da cena anterior como referência, além da ficha do lugar | prompt |
| 2026-12-22 | letreiro longo passaria da borda da tela | `kit/telas.py` mede o texto e para; "\|" quebra em duas linhas | infra |
