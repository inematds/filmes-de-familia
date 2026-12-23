# DADOS: fatos medidos do projeto (fonte do guia, do README e do PLAYBOOK)

Tudo aqui foi medido em 22 e 23/12/2026, neste projeto. Número que não está aqui não entra em página nenhuma.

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

## Créditos obrigatórios
- 'Within Our Nature' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
- 'With These Hands' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
- 'Chasing Daylight' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
