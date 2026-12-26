# Motor 100% Claude

Você dá um assunto e sai um curta de família, mudo, com bonecos de feltro. **Nenhum gerador de imagem nem de vídeo entra aqui.** A trilha também sai do código; quem quiser música de estúdio pode trocar pela do Kie (abaixo).
O Claude pesquisa, escreve a história, modela e anima cada cena em código, olha o resultado, conserta e compõe a trilha. O Blender, que é
grátis e roda no seu computador, só desenha o que o código manda.

```bash
python3 motor-claude/filme.py novo "a luta de um criador de ovinos"
```

## O processo, do início ao fim

| | Etapa | Comando | Quem faz | O que fica |
|---|---|---|---|---|
| 1 | Pesquisa em fontes brasileiras, com link | `novo "<assunto>"` | 🤖 `claude -p` | `filmes/<nome>/pesquisa.md` |
| 2 | História, com um leitor frio que aponta onde ela trava | o mesmo comando segue | 🤖 `claude -p` | `filme.json` |
| 3 | Elenco, lugares e cenas em código | `segue <nome> --ate cenas` | 🤖 `claude -p` | `cenas/set.py`, `cenas/C01.py`… |
| 4 | Três instantes de cada cena; o Claude olha e reescreve o que não passou, até duas vezes | `segue <nome> --ate olho` | ⚙️ Blender + 🤖 | `output/claude/<nome>/olho.json` |
| 5 | Trilha composta e tocada em código | `segue <nome> --ate musica` | 🤖 + ⚙️ | `musica.json` |
| 6 | Desenho final, 1920×1080, e montagem com frases, sons e cartão | `segue <nome>` | ⚙️ Blender + kit | `output/claude/<nome>/entrega/<nome>.mp4` |
| 7 | Entrega no v3 | `envia <nome>` | 🧠 você manda | mensagem no bot |

Parou no meio? `segue <nome>` continua: o que não mudou não é refeito. Não gostou de uma cena?
`refaz <nome> C04 "a mão não chega no lampião"` e depois `segue <nome>`.

## O que tem na pasta

- `estudio/`: a oficina. `base` (lã, luz, câmera), `mundo` (céu, campo, chuva), `gente`, `bichos`, `coisas` e `roda`, que desenha.
- `receitas/`: o que o Claude lê antes de escrever a história e as cenas, com o que já deu errado.
- `musica.py`: violão, gaita e cordas feitos por conta, sem nenhum som gravado. `monta.py`: soma fogo, grilos, motor, cincerro, teclado, carimbo e sino ao kit.
- `filmes/falta-uma/`: o primeiro filme, inteiro em código, com a pesquisa e as fontes.

## O que precisa

Claude Code na assinatura (o motor tira as chaves de API do ambiente), Blender 4.0, ffmpeg, Python com numpy, scipy, opencv e Pillow.
Uma placa de vídeo faz diferença: 0,75 s por quadro de teste contra 45 s sem ela.

## Música pronta (opcional)

`python3 kie.py filmes/<nome>/kie.json ../output/claude/<nome>/kie` pede a música ao Kie (Suno) e baixa as versões: 12 créditos por pedido, e o `pedido.txt` evita pagar duas vezes. Depois, no `filme.json`:

`"musica_pronta": {"arquivo": "kie/v0.mp3", "credito": "...", "trechos": [{"de": 0, "ini": 0, "dur": 72.9, "entra": 0.05, "sai": 3.0, "ganho": 1.0}]}`

`de` é o ponto da música, `ini` o ponto do filme. Dois trechos servem para emendar e fazer a música subir na cena certa. Sem esse campo, toca a trilha em código.

## O que já rodou

Filmes prontos até aqui:

- **Falta Uma** (1min53, 21 cenas), a luta de um criador de ovelhas. A história e as cenas foram escritas numa sessão de conversa com o Claude, que olhou as folhas de imagens e corrigiu; a etapa automática do olho não foi usada nele.
- **O Primeiro Pão** (1min13, 13 cenas). Começou como teste de 4 cenas do comando `novo` (`filmes/teste-pao`). A história completa foi escrita na conversa, e o motor escreveu, olhou e consertou sozinho as 9 cenas novas.

- **A escada AL1 a AL6**, cinco filmes de cerca de 1 minuto (24/12/2026): `seis-degraus`, `tela-preta`, `duas-janelas`, `janto-em-casa` e `a-chave`. História, cenas e trilhas escritas na conversa, sem a etapa automática do olho. A IA aparece como o cursor amarelo do terminal. Os cinco usam o mesmo cenário, `filmes/_escada/set.py`, por um atalho em `cenas/set.py`: escritório, tela com texto de verdade, pilha de papéis, escada, elenco. Mudar esse arquivo refaz o desenho dos cinco.

- **O futuro da IA**, cinco filmes de cerca de 1 minuto (24 e 25/12/2026): `futuro-2-de-dia` (2028), `futuro-5-duas-batidinhas` (2031), `futuro-10-ela-sabe` (2036), `futuro-15-pontinho-vermelho` (2041) e `futuro-20-ultimo-bolo` (2046). História, cenas e trilhas escritas na conversa, sem a etapa automática do olho. O cenário comum (robô, luz, cidade, foguete, Marte, casa e quarto) está em `filmes/futuro_set.py`, e cada filme leva a própria cópia em `cenas/set.py`: mudar o comum não redesenha os prontos. Os sons novos (máquinas, foguete, coração, tapinha, sopro) estão em `sons_futuro.py`.

**O que o olho automático não pega:** ele confere uma cena por vez, então não vê erro entre cenas. No pão, passaram prateleiras cheias antes da primeira fornada e uma noite no meio da manhã. Olhe a folha do filme inteiro antes do desenho final.

**O que ainda não rodou:** o comando `novo` do assunto até um filme inteiro, sem ninguém mexer na história.
Um filme de 20 cenas levou cerca de 25 minutos de desenho e montagem, com a placa de vídeo dividida com outros trabalhos.
