# DADOS: fatos medidos do projeto (fonte do guia, do README e do PLAYBOOK)

Tudo aqui foi medido de 22 a 25/12/2026, neste projeto. Número que não está aqui não entra em página nenhuma.

## Os três filmes

Animação 3D, 16:9, sem falas. A história é contada pela imagem, por poucas frases na tela e pela música.
Os três falam de quem cuidou da gente: a avó, a mãe e o pai. Cada filme tem uma cor só, que carrega a história.

| Filme | Quem | A cor | Começa assim | Frase do fim | Duração | Cenas | Clipes |
|---|---|---|---|---|---|---|---|
| O Fio Vermelho | a avó, contada pela neta | vermelho: a lã e o cabelo | "Hoje a vovó esqueceu o meu nome." | "Quem ama deixa um fio." | 84 s | 18 | HappyWan, no Magnific |
| No Colo | a mãe, contada pelo filho de 56 anos | amarelo: a mantinha | "Minha mãe queria ver o mar mais uma vez." | "Quem te carregou a vida inteira também precisa de colo." | 93 s | 19 | duas versões: Agnes e Magnific (MiniMax H3) |
| Depois Eu Ligo | o pai, contado pela filha de 56 anos | azul: o telefone, o fio e o lápis | "Todo domingo meu pai espera o telefone tocar." | "Tem alguém segurando a linha por você. Liga hoje." | 96 s | 21 | duas versões: Agnes e Magnific (MiniMax H3) |

### A história, sem contar o final
- **O Fio Vermelho:** a avó esquece o nome da neta ruiva. A menina estende um fio de lã pela casa, para ela achar o caminho. Numa noite de nevasca, a avó some.
- **No Colo:** a mãe sempre levou o menino no colo até o alto do morro, para ver o mar. Um dia ela o pôs no chão, e foi a última vez. Ninguém avisou. Cinquenta anos depois, ela está na cadeira de rodas, diante da mesma escada.
- **Depois Eu Ligo:** o pai se arruma todo domingo e senta ao lado do telefone. A filha vê a chamada e pensa: depois eu ligo. Um domingo, ele não liga. Ela telefona, e ninguém atende.

### O final (só depois de um aviso, nunca no topo do guia nem na chamada)
- O Fio Vermelho: a menina solta o cabelo ruivo na nevasca e a avó a vê de longe. A avó não lembra o nome, mas as mãos lembram a trança.
- No Colo: a mãe levanta os braços como o menino levantava, e o filho a carrega escada acima. Lá no alto, ela nem olha para o mar: olha para ele.
- Depois Eu Ligo: a filha acha a poltrona vazia e um caderno em que cada ligação não atendida virou um desenho. O pai está no quintal: a tempestade partiu o fio, e ele segura as duas pontas, para o caso de ela ligar.

## Como foi feito, em ordem
1. **História e cenas** (Claude): cada filme num arquivo só, `roteiro/<filme>.py`, com as fichas, o quadro inicial e o movimento de cada cena. `python3 roteiro/gera.py` grava as listas que os programas usam.
2. **Fichas** (Codex, imagem): o retrato de cada pessoa e lugar. A mesma pessoa em outra idade é desenhada a partir da ficha anterior: a mãe de 85 anos sai da mãe de 30; o filho de 56, do menino de 3.
3. **Quadros iniciais** (Codex, imagem): um por cena, com as fichas como referência. As cenas-espelho usam o quadro do começo como molde: a mãe idosa de braços abertos repete o enquadramento do menino.
4. **Música**: três peças de Scott Buckley, licença CC-BY 4.0 (uso livre com crédito). O corte foi feito em cima da música: em No Colo, o último acorde cai aos 81 s, na entrada da última cena; em Depois Eu Ligo, a música para enquanto ninguém atende.
5. **Clipes**: o mesmo quadro e o mesmo pedido de movimento nos dois geradores.
6. **Letreiros e cartões** em código (`kit/telas.py`): a IA nunca escreve na imagem.
   **Som** (`kit/som.py`): os dois geradores entregam o clipe com o som da cena (a risada do menino, o disco do telefone, a chuva). O programa nivela o volume de cada um e põe em código o que a cena não traz: o telefone chamando e ninguém atende (425 Hz, 1 s de toque e 4 s de silêncio) e a chuva na sala vazia. A música é a mesma nas duas versões.
7. **Montagem** num comando: `python3 kit/monta.py colo --motor agnes`. Mesma cor, mesmo grão, volume em −14 LUFS.

## Custos medidos
- **Imagens:** cota da assinatura do Codex. Nos dois filmes novos: 12 fichas e 40 quadros, mais 7 quadros refeitos. Mediana de 84 s por imagem (de 43 a 177 s, nas 59), até 10 ao mesmo tempo.
- **Agnes** (agnes-video-2.5-flash): US$ 0 por clipe, 1280×720, com o som da cena. Tem fila e cota: depois de 16 clipes no dia, aceita 1 pedido a cada 5 minutos.
- **Magnific, MiniMax H3 em 2K (2560×1440):** 110 créditos por segundo, com ou sem o som da cena. No Colo gerou 109 s, com uma cena refeita: 11.990 créditos. Depois Eu Ligo gerou 112 s: 12.320.
- **Magnific, HappyWan em 1080p:** 280 créditos por segundo, com ou sem som. O Fio Vermelho gerou 90 s: 25.200 créditos.
- **Música:** US$ 0, com crédito obrigatório na descrição do vídeo.
- Assinaturas do Claude e do Codex ficam fora da conta.

## O que deu errado (contar no guia)
- **A roupa molhada ficou transparente** na cena da chuva de No Colo. Refizemos com um casaco de lã fechado.
- **O quadro contou o final antes da hora:** na chegada da filha, o poste e o fio apareciam inteiros, e o final depende do fio partido. Tiramos o poste do quadro.
- **A sala mudou de cor** entre duas cenas de Depois Eu Ligo. O conserto foi mandar como referência o quadro da cena anterior, e não só a ficha do lugar.
- **A subida parecia um abraço parado.** Pusemos a escada descendo atrás deles e a cadeira vazia pequena lá embaixo.
- **O alto do morro virou penhasco** no plano final de No Colo. O pedido passou a dizer o que não podia aparecer.
- **O pai saiu de mãos vazias** no plano aberto; sem o fio na mão, ninguém entenderia a cena.
- **O som desmentia a imagem:** os geradores puseram uma voz ao telefone na cena em que ninguém atende, e uma campainha quando ele devia estar mudo. Achamos olhando o desenho do som (espectro) de cada clipe e desligamos o som deles.
- **A mãe apontava para o mar** logo antes da frase "Ela nem olhou para o mar". Quem viu foi o revisor, não quem fez. Refizemos: agora é o filho que aponta, como apontava aos três anos, e ela olha para ele.
- **O fio do telefone parecia fio elétrico.** Três leituras do revisor tropeçaram na mesma cena. A imagem ficou; a frase passou de "Ele estava segurando a linha." para "Ele estava segurando a linha do telefone."
- **Letreiro que não cabia na tela:** o programa para e avisa. Quebramos a frase em duas linhas.
- **O fio flutuou no fim de um clipe** de O Fio Vermelho: usamos só os primeiros 3,6 s.

## O motor: do assunto ao filme (medido em 24/12/2026)

O que rodou: a história, as paradas, o ensaio e a montagem. Ainda em 24/12, o motor também desenhou, animou e montou três filmes com
histórias que já estavam escritas: O Coração do Alemão (Agnes e Magnific), Falta Uma e O Primeiro Pão (só Agnes). **O que ainda não rodou:**
as duas metades juntas, do assunto ao filme pronto.

- **A história leva de 8 a 12 minutos,** com o computador ocupado em outros trabalhos. São de 19 a 29 perguntas à IA (medido com Claude
  Opus 5.6), cada uma num processo novo: uma cria oito ideias, dois leitores dizem quais são sobre o assunto, uma plateia de três votos escolhe três, as
  três são escritas ao mesmo tempo, o assunto é conferido de novo, a plateia compara as histórias aos pares, um leitor frio critica, e a versão reescrita só fica se ganhar da anterior em quatro
  votos.
- **Três assuntos de teste,** um depois do outro, na mesma pasta: "saudade de quem foi morar longe", "o cachorro que envelheceu
  junto com o menino" e "o primeiro dia depois da aposentadoria". Um leitor que não conhece a receita leu cada história três vezes.
  A menor nota de cada uma foi 8,6, 8,6 e 8,4. (O motor tem o próprio crítico, mais severo: a nota dele, perto de 8 nas três, aparece no
  `HISTORIA.md`.)
- **Bonito não basta: tem de ser sobre o que foi pedido.** Numa versão da receita, as histórias tiravam nota alta e fugiam do
  assunto: pedimos um cachorro que envelhece e veio um pai que passava fome. Outro leitor deu de 4 a 6, em 10, para "é sobre isto?".
  A receita passou a começar pelo assunto, e quem escolhe sabe o que foi pedido. Ainda assim, para "o primeiro dia depois da
  aposentadoria" ganhou uma história linda sobre uma mãe e uma filha: 6. Agora o motor confere o assunto antes de cada escolha, e ela
  ficou de fora. As três histórias finais tiraram 9, 9 e 8.
- **Nota não separa.** O leitor deu de 8,0 a 8,9 a tudo o que leu, com e sem receita. No Colo tirou 8,6.
- **O duelo separa melhor.** O leitor vê dois filmes, sem saber de quem são, e diz qual ficou com ele, nas duas ordens. Somando
  oito votos, as três do motor ganharam por 6 a 2 das que a mesma IA escreveu sem a receita (a da saudade perdeu os dois dela). Contra
  No Colo, feito cena por cena, fora do motor, perderam por 7 a 1.
- **Escolher aos pares também.** Votando em três histórias de uma vez, num dos assuntos nove votos ainda davam empate. Duas
  a duas, 14 de 18 comparações saíram por 4 a 0.
- **Uma ideia que não funcionou:** uma etapa só para cortar a frase que explica a imagem. O filme piorou em 4 de 6 duelos. A frase
  que parece sobrar costuma ser a confissão.
- **Aceitar todas as sugestões do leitor piorou o filme.** Em duas histórias, a versão com as sugestões perdeu da original por 4 a 0. Ele
  achou confusa a dúvida "será que o pai morreu?", e era ela que fazia o reencontro emocionar. Por isso o motor só mostra as
  sugestões, compara a versão de antes com a nova às cegas e tem o comando `volta`.
- **O leitor também é uma IA.** Falta mostrar as histórias a gente de verdade.
- **No Colo no formato do motor** gera os mesmos pedidos, o mesmo corte e o mesmo cartão. Montado pelo motor com os desenhos e clipes
  que já existiam, deu o mesmo arquivo, byte a byte.
- **A música.** O programa que procura a subida achou 39,0 s em "With These Hands". O trecho escolhido à mão, em No Colo, começa
  em 39,2 s.
- **O olho da IA** viu os 19 desenhos de No Colo e mais seis trocados de propósito. Pegou os seis e aprovou 18 dos 19. No que reprovou
  havia um erro que ninguém tinha visto: a mãe devia olhar para o alto da escada, e a escada sobe atrás dela.
- **Custo:** cota da assinatura de quem escreve: de 135 a 207 mil tokens de entrada e de 111 a 143 mil de saída por história. Medimos com o Claude Code; escrever pelo Codex ainda não rodou de verdade.

## Os outros treze filmes e os cinco formatos (24 e 25/12/2026)

São dezesseis histórias em vinte e uma versões. As três primeiras estão no começo deste arquivo. As outras:

| Filme | Duração | Cenas | Versões |
|---|---|---|---|
| Falta Uma | 113 s | 21 | bonecos em código (música do Suno) e Agnes |
| O Primeiro Pão | 73 s; 72 s no Agnes | 13 | bonecos em código (música do Suno) e Agnes |
| O Coração do Alemão | 90 s | 19 | desenhos do Agnes, clipes do Magnific |
| O Coração do Alemão, versão longa | 154 s | 27 | bonecos em código |
| Seis Degraus, A Tela Preta, Duas Janelas, Hoje Eu Janto em Casa, A Chave | 66, 59, 60, 66 e 59 s | 11, 10, 10, 11 e 10 | bonecos em código |
| De Dia, Duas Batidinhas, Ela Sabe, O Pontinho Vermelho, O Último Bolo | 55, 56, 60, 66 e 64 s | 9, 9, 10, 11 e 11 | bonecos em código |

- **Desenho no Agnes** (`FILMES_DESENHO=agnes`): US$ 0 por desenho. Entrou quando a cota do Codex acabou, em O Coração do Alemão.
- **Magnific em O Coração do Alemão:** 11.330 créditos (103 s de clipe, a 110 por segundo).
- **Só Agnes:** o serviço recusou pedidos por limite no meio do trabalho; um programa esperou e retomou. Na primeira leva, o lampião
  apareceu em todos os retratos e ninguém envelhecia: a frase de estilo citava o objeto, e o retrato jovem, usado como referência, travava a
  idade. Refizemos os retratos sem referência de um para o outro.
- **Bonecos em código:** o Claude escreve personagens, cenários e movimento, e o Blender 4.0 desenha. Um filme de 20 cenas levou cerca de
  25 minutos para desenhar e montar, com a placa de vídeo dividida com outros trabalhos. Sem placa, 45 s por quadro de teste, contra 0,75 s.
- **Música do Suno, pelo Kie:** 12 créditos do Kie por pedido. Foram dois pedidos, um por história.
- **O que passou na conferência cena a cena e só apareceu no filme inteiro:** erro entre cenas. Em O Primeiro Pão, as prateleiras estavam
  cheias antes da primeira fornada, e uma cena era de noite no meio da manhã. Corrigimos.

## Créditos obrigatórios
- 'Within Our Nature' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
- 'With These Hands' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
- 'Chasing Daylight' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
- 'There Was a Time' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au (O Coração do Alemão, 90 s)
