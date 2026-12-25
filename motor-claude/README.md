# Motor 100% Claude

Você dá um assunto e sai um curta de família, mudo, com bonecos de feltro. **Nenhum gerador de imagem, de vídeo ou de música entra aqui.**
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
- `musica.py`: violão, gaita e cordas feitos por conta, sem nenhum som gravado. `monta.py`: soma fogo, grilos, motor e cincerro ao kit.
- `filmes/falta-uma/`: o primeiro filme, inteiro em código, com a pesquisa e as fontes.

## O que precisa

Claude Code na assinatura (o motor tira as chaves de API do ambiente), Blender 4.0, ffmpeg, Python com numpy, scipy, opencv e Pillow.
Uma placa de vídeo faz diferença: 0,75 s por quadro de teste contra 45 s sem ela.

## O que já rodou

Em 24/12/2026, dois filmes:

- **Falta Uma** (1min49, 20 cenas), a luta de um criador de ovelhas. A história e as cenas foram escritas numa sessão de conversa com o Claude, que olhou as folhas de imagens e corrigiu; a etapa automática do olho não foi usada nele. O motor desenhou, tocou a música e montou.
- **O Primeiro Pão** (27 s, 4 cenas), feito pelo comando `novo` a partir de uma frase, sem ninguém mexer na história nem nas cenas. As 4 passaram na primeira olhada. A capa foi escrita à parte.

**O que ainda não rodou:** o comando `novo` num filme inteiro, de 90 segundos ou mais, e o conserto automático de uma cena reprovada, porque nenhuma foi.
Um filme de 20 cenas levou cerca de 25 minutos de desenho e montagem, com a placa de vídeo dividida com outros trabalhos.
