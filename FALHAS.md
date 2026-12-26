# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-26 | O guia mostrava O Último Bolo e Hoje Eu Janto em Casa em versão antiga: o vídeo foi copiado antes do conserto e ninguém recopiou | filme no guia é link do YouTube, gerado da fila; quem remonta um filme já copiado recopia no mesmo passo | infra |
| 2026-12-25 | Motor-claude: frase branca caiu em cima do cursor amarelo e do objeto da cena (conta vermelha, folha azul) em cinco cenas; só apareceu na folha do filme montado | frase em uma linha com `y` de 990 a 1030 no `filme.json`; remonta sem desenhar de novo. Antes de trocar a frase, medir com `telas.cabe` (uma não coube e a montagem falhou três vezes) | prompt |
| 2026-12-25 | Compressão para o v3 em `pesado.slice` foi congelada pela guarda de calor; o `timeout` de 10 min matou o pai e o envio não saiu | trabalho em `pesado.slice` roda sem `timeout`, em segundo plano, e marca o envio para não mandar duas vezes | infra |
| 2026-12-25 | motor-claude: três dos cinco filmes do futuro passaram na minha folha e foram reprovados pelo revisor por erro entre cenas (pessoa que some no plano de perto, manhã com cidade de noite) ou frase branca sobre objeto claro | conferir na folha do filme montado: quem estava na cena anterior, hora do dia e o que há atrás de cada frase (`y` e `fundo` no filme.json) | prompt |
| 2026-12-25 | desenho final morreu junto com a sessão, e a pasta temporária com as ferramentas foi apagada | rodar com `setsid nohup` e guardar ferramentas em `output/claude/_futuro/` | infra |
| 2026-12-25 | motor-claude, O Coração do Alemão: o pano laranja sumia dos ombros da menina no abraço (C25) e no banco (C26) e voltava na C27; mão com graxa virava luva preta | a mesma linha do `pano` da C24 nas duas cenas; pele e unha aparecendo entre as manchas no `suja_maos`; objeto que passa de uma cena a outra se confere na folha do filme inteiro | prompt |
| 2026-12-24 | motor-claude: a conferência cena a cena aprovou erro entre cenas (prateleira cheia antes da primeira fornada; noite no meio da manhã) | olhar a folha do filme inteiro antes do desenho final; avisado no README do motor | prompt |
| 2026-12-24 | Agnes: lenço da avó e lampião em todas as fichas, ninguém envelhecia, mãos sujas | estilo sem citar o objeto; ficha de outra idade sem a ficha jovem como referência (`de: []`); regra da graxa só quando o pedido fala em graxa (`kit/imagem.py`) | prompt |
| 2026-12-24 | motor-claude: com `DISPLAY` de tela remota, o Blender desenhava sem a placa de vídeo, 45 s por quadro | o motor tira o `DISPLAY` antes de chamar; caiu para 0,75 s | infra |
| 2026-12-24 | motor-claude: `import musica` pegava o `kit/musica.py`, de mesmo nome, e a etapa da trilha parava | carrega pelo caminho do arquivo; um teste confere | infra |
| 2026-12-24 | motor-claude: fio de lã com relevo no material saía preto | material próprio para o fio, sem relevo | infra |
| 2026-12-24 | `kit/agnes.py`: com a fila de vídeo cheia (503 `video_queue_full`), ele achava que o serviço estava fora e desistia de tudo | fila cheia é espera, como o 429; um teste confere | infra |
| 2026-12-24 | desenho no Agnes: ele só segue duas referências, e nas cenas com três pessoas alguém ficava sem rosto certo | as pessoas viram uma folha só, e a segunda referência é o lugar ou a cena anterior; um teste confere | infra |
| 2026-12-24 | desenho no Agnes: "mãos pretas de graxa" virou luva preta | o pedido diz mão nua, com pele e unha entre as manchas | prompt |
| 2026-12-24 | desenho consertado por fora do motor: o `refaz` seguinte refez as cenas que usam aquele desenho como referência, por cima dos consertos | nada se perdeu, estavam em `antigo/`; depois de consertar por fora, marcar os desenhos com o pedido de agora antes de outro comando | infra |
| 2026-12-24 | guia em espanhol: o conserto do nome do filme trocou também duas falas da filha, "Después lo llamo." | o nome só vale em título; as falas são conferidas com as legendas do filme | infra |
| 2026-12-24 | motor: uma cena que já passava do clipe travava o `refaz` de todas as outras | só acusa a cena que a mudança alongou | infra |
| 2026-12-24 | `.env.example`: comentário na mesma linha da opção iria parar no cartão do filme | comentário na linha de cima, e um teste que tira o # e lê o valor | infra |
| 2026-12-24 | motor: a história mais bonita ganhava mesmo falando de outra coisa (nota 6 em "é sobre isto?") | dois leitores conferem o assunto antes de cada escolha; abaixo de 7, fica de fora | prompt |
| 2026-12-24 | `kit/magnific.py custo`: se o preço de uma duração não vinha, o total saía menor e valia como preço | sem um dos preços não há total, e o motor para | infra |
| 2026-12-24 | motor: desenho refeito depois do pedido, e o clipe saía do desenho antigo | cada pedido guarda com que desenho e movimento saiu; mudou, o pedido é abandonado | infra |
| 2026-12-24 | motor: `refaz` sem cota mandava rodar `segue`, que aprovava o que a pessoa tinha reprovado | a mensagem repete o comando que falhou | infra |
| 2026-12-24 | motor: mudar o tempo de uma cena jogava fora o clipe pronto | o tempo só derruba o clipe se faltar mais de 0,6 s dele | infra |
| 2026-12-24 | motor: `refaz historia` apagava os ajustes das cenas, como o som desligado | cena que não mudou fica com os ajustes dela | infra |
| 2026-12-24 | motor: mudança feita à mão era ignorada quando a etapa tinha parado no meio | a conferência roda sempre antes de seguir | infra |
| 2026-12-24 | `kit/agnes.py`: com a chave errada, ficava horas tentando, calado | chave recusada sai na hora; serviço fora, desiste em 12 tentativas; diz quando espera | infra |
| 2026-12-24 | motor: `olha` dizia "tudo aprovado" sem ter nada para olhar | diz que não há o que olhar e qual é o próximo passo | infra |
| 2026-12-24 | motor: aceitar as sugestões do leitor deixou duas histórias piores (4 a 0 para a original), e não havia como voltar | comando `volta`; leitores cegos comparam antes e agora; a tela avisa que ele sempre acha alguma coisa | prompt |
| 2026-12-24 | motor: "aceito a sugestão da C13" não funcionava, porque quem reescreve não recebia o parecer do leitor | o parecer vai junto no `refaz historia`; um teste confere | prompt |
| 2026-12-24 | motor: desenho feito numa rodada interrompida podia passar por desenho de uma história reescrita depois | antes de mudar a história, o motor marca o que está pronto com o pedido de agora; um teste confere | infra |
| 2026-12-24 | motor: a cota do Claude acabou de verdade e ele disse "não respondeu", porque não conhecia a frase "5-hour limit" | o texto real entrou na conferência e nos testes; agora diz até que horas | infra |
| 2026-12-24 | motor: três votos entre três histórias davam quase empate, e a melhor ficava de fora | a plateia compara as histórias aos pares, nas duas ordens | prompt |
| 2026-12-24 | motor: a história emocionava, mas era de outro assunto. Pedimos um cachorro que envelhece e veio um pai que passava fome | a receita de ideias começa pela ferida do próprio assunto, e quem escolhe sabe o que foi pedido | prompt |
| 2026-12-24 | motor: a nota de leitor quase não separava história boa de história comum (8,0 a 8,8 em tudo, até sem a receita) | duelo às cegas: um leitor vê duas e diz qual ficou, nas duas ordens. A nota só mostra se há trava | prompt |
| 2026-12-24 | motor: cada volta de crítica deixava a história mais inteligente e menos emocionante | a receita conta as peças (no máximo três), a crítica só pode tirar, e a reescrita só fica se ganhar da versão antiga | prompt |
| 2026-12-24 | motor: o cartão final soava como propaganda ("ainda dá tempo", "vai sem avisar") | o cartão é uma frase que alguém da história diria em casa | prompt |
| 2026-12-24 | motor: história verdadeira, mas que só fazia sorrir | a ideia precisa de uma culpa miúda e do segundo em que a garganta fecha | prompt |
| 2026-12-24 | motor: os quatro votos entre a versão antiga e a nova saíam na mesma ordem | cada voto começa por outra opção; um teste confere | infra |
| 2026-12-24 | motor: o olho da IA reprovava desenho bom porque faltava o gesto que só acontece no clipe | o pedido diz o que só vai acontecer depois; 18 dos 19 bons passam | prompt |
| 2026-12-24 | `kit/imagem.py` insistia em todos os desenhos mesmo sem cota | para no primeiro aviso, diz até quando e sai com 3 | infra |
| 2026-12-24 | `kit/magnific.py lote` repetia até 4 vezes o pedido que voltava sem resposta, e um deles podia ter sido cobrado | `--uma-vez`, que o motor usa sempre: a cena sem confirmação para e pede o preço de novo | infra |
| 2026-12-24 | `kit/magnific.py custo` soma zero quando não entende o preço | o motor trata total zero como preço desconhecido e não gera | infra |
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
