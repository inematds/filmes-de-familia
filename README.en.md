# Filmes de Família

[![Filmes de Família: Tell the story of someone who took care of you](guia/assets/banner-en.jpg)](https://inematds.github.io/filmes-de-familia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

**Filmes de Família is sixteen short animated films made with AI, the kit that made the first three, and an engine that makes the next one: you
give it a subject and it takes it all the way to the film.** It is for anyone who holds on to the story of someone who cared for the family and has never edited
a video. You give the subject, or tell the memory, and approve each step. The AI writes the scenes, draws, and animates; the
programs in this repository add the captions, the sounds, and the music and put the film together. Here you will find the request for each scene, the
assembly, how much it cost, and what went wrong. You need Claude Code and Codex, by subscription, and a video generator.

**The engine is new.** It has already written stories, and it has already drawn, animated, and assembled films from stories that were already written. The two halves
have not yet run together, from the subject to the finished film.

## 📖 User guide

Full guide, with all sixteen films, the five formats, images of each step, and the comparison of the generators: **https://inematds.github.io/filmes-de-familia/guia/en/**

🎬 On YouTube: [O Fio Vermelho (The Red Thread)](https://www.youtube.com/watch?v=yhN4EbDR9iw) · [No Colo (In Her Arms), Magnific version](https://www.youtube.com/watch?v=ZdA-KUqr7Uw) · [No Colo (In Her Arms), Agnes version](https://www.youtube.com/watch?v=vg4dvNGSsZA) · [Depois Eu Ligo (I’ll Call Later), Magnific version](https://www.youtube.com/watch?v=SxAhT1k1Brc) · [Depois Eu Ligo (I’ll Call Later), Agnes version](https://www.youtube.com/watch?v=RpqixZU6Yhk) · [Falta Uma (One Is Missing), puppets version](https://www.youtube.com/watch?v=9jri_jlFlUI) (in Portuguese) · [Falta Uma (One Is Missing), Agnes version](https://www.youtube.com/watch?v=qyLG3DtuBek) (in Portuguese) · [O Primeiro Pão (The First Loaf), puppets version](https://www.youtube.com/watch?v=Z8rY-KsYOQw) (in Portuguese) · [O Primeiro Pão (The First Loaf), Agnes version](https://www.youtube.com/watch?v=DNSHClh6MFo) (in Portuguese) · [O Coração do Alemão (The German’s Heart)](https://www.youtube.com/watch?v=8LL7Mdb39b0) (in Portuguese) · [O Coração do Alemão, versão longa (The German’s Heart, long version)](https://www.youtube.com/watch?v=gXxPiOOX9QU) (in Portuguese) · [Seis Degraus (Six Steps)](https://www.youtube.com/watch?v=G9wJgdTo0lo) (in Portuguese) · [A Tela Preta (The Black Screen)](https://www.youtube.com/watch?v=Lw_j9W8bCAk) (in Portuguese) · [Duas Janelas (Two Windows)](https://www.youtube.com/watch?v=MVwIloxinYM) (in Portuguese) · [Hoje Eu Janto em Casa (Tonight I’m Having Dinner at Home)](https://www.youtube.com/watch?v=KEGDN9bJg6Q) (in Portuguese) · [A Chave (The Key)](https://www.youtube.com/watch?v=hu_U1kWYY4E) (in Portuguese) · [De Dia (By Day)](https://www.youtube.com/watch?v=LgsWcUKHH_Q) (in Portuguese) · [Duas Batidinhas (Two Little Pats)](https://www.youtube.com/watch?v=S27DlLHsCYM) (in Portuguese) · [Ela Sabe (She Knows)](https://www.youtube.com/watch?v=2BwUdKmakKE) (in Portuguese) · [O Pontinho Vermelho (The Little Red Dot)](https://www.youtube.com/watch?v=vRaMkJtJGc8) (in Portuguese) · [O Último Bolo (The Last Cake)](https://www.youtube.com/watch?v=AIu7OTpzgBQ) (in Portuguese)

- Build from scratch, from an empty folder to a finished film: [PLAYBOOK.md](PLAYBOOK.en.md)
- The scenes of the first three films: [roteiro/](roteiro/) (gives away the ending of all three)
- All the numbers we measured: [docs/DADOS.md](docs/DADOS.md) (in Portuguese; also contains spoilers)

## Getting started without coding

In the [Claude app](https://claude.com/download) for desktop, open the **Code** tab and pick an empty folder. The drawings
come from Codex, through your ChatGPT account: the AI helps connect the two. Only have ChatGPT? In
[its app](https://chatgpt.com/download/), open the folder and pick **Codex** in the sidebar; writing the
story hasn't been tested yet on that path. Fill in the subject line and paste:

```text
Read the repository https://github.com/inematds/filmes-de-familia: the README and the file skills/filme-de-familia/SKILL.md. Explain in plain language what the engine does, what I need to have, and how much it costs. Do not install anything, create any account, or spend anything before I say yes.

The subject of my film, or the memory I want to tell: (write here)

After I say yes, follow SKILL.md. Do one step at a time, show me the result, and wait for my yes on each one: the story, the profile sheets for the people and places, the drawings, the rehearsal with the music, the clips, and the film.

Before spending anything, tell me the service, the quantity, and the total price, and wait for my yes. This also applies to retries.

At the end, give me the film, the music credit, and the list of what went wrong.
```

The AI reads this repository, explains it, and asks before installing or spending anything. You answer and approve.

## No generator at all: the 100% Claude engine

There's a second engine in this repository that uses no image, video, or music generator. Claude writes the story, the felt puppets, the animation, and the soundtrack in code, and Blender, which is free, draws it: [motor-claude/](motor-claude/README.md) (in Portuguese).

## From subject to film, with the engine

```bash
python3 motor/filme.py novo "o avô que consertava tudo"
```

In 8 to 12 minutes it comes up with eight ideas, drops the ones that stray from the subject, writes three in full, picks one, critiques it, and rewrites it. It shows you the story, in
Portuguese, and stops. An example from Dec 24, 2026: we gave it "the dog who grew old alongside the boy" and it came back with
"A Lanterna do Faísca (Faísca's Lantern)", which starts like this on screen: *O nosso banheiro era no quintal. / Eu tinha medo de ir sozinho. / O Faísca só
saía dali comigo.* (Our bathroom was out in the yard. / I was scared to go alone. / Faísca would only leave when I did.) From there on, it's one step at a time, and nothing moves without you:

| You type | It makes and shows you |
|---|---|
| `segue <nome>` | the portrait of each person and each place |
| `segue <nome>` | the first drawing of each scene |
| `segue <nome>` | the rehearsal: still drawings, lines, and music, with the music rising at the right moment |
| `segue <nome> --gerador agnes` | the clips, in the generator **you** name |
| `segue <nome>` | the finished film, the music credit, and the list of what went wrong |

Every command starts with `python3 motor/filme.py`. Don't like something? `refaz <nome> C04 "a mão está errada"`,
`refaz <nome> cartao "a frase que eu quero"` or `refaz <nome> historia "quero esta: O portão"` (the other ideas are listed at the end of the story): only what changed gets redone. Changed your mind? `volta <nome>` undoes the last change and
brings back the earlier drawings and clips, without generating or charging again. `estado` tells you where each film stopped.

- **Without the generator's name, it stops at the rehearsal.** It doesn't choose for you and doesn't switch services on its own.
- **On Magnific, it shows the price and stops.** It only generates with `--creditos` equal to or greater than the total.
- **Out of Codex quota?** It tells you until when and, afterward, picks up where it left off.
- **Want to go straight through?** `--direto` doesn't stop between steps: the AI checks in your place. The three rules above still apply.
- **It writes in Brazilian Portuguese.** For another language, translate the lines in `filme.json` before the rehearsal.
- **It never publishes.**

**What has already run, as of December 24, 2026:** the story, the checkpoints, the rehearsal, and the assembly. With stories already written, also the drawing and the
clips for three films: O Coração do Alemão (The German’s Heart), Falta Uma (One Is Missing), and O Primeiro Pão (The First Loaf). **What has not run yet:** everything at once, from the subject to the film.

## The first three films

| | O Fio Vermelho (The Red Thread) | No Colo (In Her Arms) | Depois Eu Ligo (I'll Call Later) |
|---|---|---|---|
| Who it’s about | a grandmother, through her granddaughter’s eyes | a mother, through her son’s eyes | a father, through his daughter’s eyes |
| How it starts | "Hoje a vovó esqueceu o meu nome." (Today Grandma forgot my name.) | "Minha mãe queria ver o mar mais uma vez." (My mom wanted to see the ocean one more time.) | "Todo domingo meu pai espera o telefone tocar." (Every Sunday my dad waits for the phone to ring.) |
| The color that tells the story | red: the yarn | yellow: the little blanket | blue: the phone |
| Runtime | 84 s, 18 scenes | 93 s, 19 scenes | 96 s, 21 scenes |
| Versions | one, made with Magnific | two: Agnes and Magnific | two: Agnes and Magnific |

No one speaks in these films. The visuals, a few lines of text on screen, and the music tell the whole story.

## The other films and the five formats

There are sixteen stories, in twenty-one versions. All of them are in the [guide](https://inematds.github.io/filmes-de-familia/guia/en/#filmes). The ones already out on YouTube have the link.

| Group | Films |
|---|---|
| Family | O Fio Vermelho (The Red Thread) · No Colo (In Her Arms) · Depois Eu Ligo (I’ll Call Later) · Falta Uma (One Is Missing) · O Primeiro Pão (The First Loaf) · O Coração do Alemão (The German’s Heart) (90 s version and long version) |
| The AI ladder, from AL1 to AL6 | Seis Degraus (Six Steps) · A Tela Preta (The Black Screen) · Duas Janelas (Two Windows) · Hoje Eu Janto em Casa (Tonight I’m Having Dinner at Home) · A Chave (The Key) |
| The future of AI | De Dia (By Day) (2028) · Duas Batidinhas (Two Little Pats) (2031) · Ela Sabe (She Knows) (2036) · O Pontinho Vermelho (The Little Red Dot) (2041) · O Último Bolo (The Last Cake) (2046) |

| Format | Who draws | Who animates | Cost, beyond the subscriptions | Where we used it |
|---|---|---|---|---|
| 1 | Codex | Magnific | 110 or 280 credits per second of clip | O Fio Vermelho, No Colo, Depois Eu Ligo |
| 2 | Codex | Agnes | US$0 per clip, with a daily limit | No Colo and Depois Eu Ligo, second version |
| 3 | Agnes | Magnific | 11,330 credits for the film | O Coração do Alemão, 90 s version |
| 4 | Agnes | Agnes | US$0 per drawing and per clip; 12 Kie credits for the music | Falta Uma and O Primeiro Pão, second version |
| 5 | Claude, in code, with Blender | the same code | nothing; 12 Kie credits when the music comes from Suno | O Coração do Alemão, long version; the five ladder films; the five future films; Falta Uma and O Primeiro Pão, first version |

The code for format 5 is in [motor-claude/](motor-claude/README.md), with the films' stories and scenes.

## How much it costs

The kit is free. To make your film, you need to already have a paid ChatGPT plan, which includes Codex, the AI that draws.
On the path we tested, you also need a paid Claude plan. Claude writes the story, and it is required for Magnific.
The story and the drawings use up the quota of those subscriptions, with no per-use charge. The clips cost US$ 0 on Agnes; on Magnific,
they use credits. Today's prices: [ChatGPT](https://chatgpt.com/pricing/), [Claude](https://claude.com/pricing) and
[Magnific](https://www.magnific.com/pricing).

**What the first three cost,** measured on December 22 and 23, 2026:

| What | Cost |
|---|---|
| Story, scenes and edit | Claude or Codex subscription quota |
| Drawings: 12 character sheets and 40 frames in the last two films, plus 7 redone | Codex subscription quota. Half of them were ready in 84 s or less |
| Clips on Agnes, 1280×720 | US$ 0 per clip. After 16 in a day, it accepts one request every 5 minutes |
| Clips on Magnific, MiniMax H3, 2560×1440 | 110 credits per second. No Colo (In Her Arms): 11,990 credits, with one scene redone. Depois Eu Ligo (I'll Call Later): 12,320 |
| Clips on Magnific, HappyWan, 1080p | 280 credits per second. O Fio Vermelho (The Red Thread) generated 90 s: 25,200 credits |
| Music | US$ 0, with required credit to the author |

The subscriptions are not counted in these totals.

## What it doesn't do

- **It doesn't get it right the first time.** We redid drawings and clips. Set aside time to look over everything.
- **It doesn't copy anyone's face.** The character comes from a description. We didn't test it with a photo of a real person.
- **It doesn't guarantee price or timing.** The generators have their own queues, quotas, and pricing.
- **It doesn't handle rights.** Read each generator's terms before you publish or sell your film.

## What's in the kit

This kit helps you turn a topic, or the story of someone who took care of you, into a short animated film. The AI writes, draws, and animates, and you approve each step. Here's what you get:

**The parts that make the film**

- **[Engine](motor/filme.py)**: takes a topic, writes the story, and carries it all the way to the film, using the parts below. It stops at each step and only moves on when you say yes.
- **[Scripts for the three films](roteiro)**: includes character sheets, scenes, and lines for you to swap for your own, plus a program that turns them into work lists. Contains spoilers for the endings.
- **[Illustrator](kit/imagem.py)**: asks Codex for a portrait of each person and place, and for the opening drawing of each scene. It skips whatever is already done.
- **[Clips on Agnes](kit/agnes.py)**: sends each drawing with the motion request and downloads the clip. It came out to US$ 0 per clip on Dec 22, 2026.
- **[Clips on Magnific](kit/magnific.py)**: checks the price in credits and, when you tell it to generate, requests and downloads the paid clips, using Claude Code.
- **[Lines and end card](kit/telas.py)**: writes the lines over the scenes and creates the card at the end. If a line doesn't fit on the screen, it stops and tells you.
- **[Soundtrack](kit/som.py)**: mixes the music you picked with the sound of the scenes, balances the volumes, and creates sounds like rain, sea, and wind.
- **[Assembler](kit/monta.py)**: puts clips, lines, and soundtrack together into the finished film. It also does a rehearsal with the still drawings, before the clips.
- **[Puppet engine](motor-claude/README.md)**: makes films with no video generator: Claude codes puppets, scenes, animation and music, and free Blender renders them. Includes scenes from thirteen films.

**What comes with it**

- **[Skill](skills/filme-de-familia/SKILL.md)**: teaches Claude Code or Codex to use the engine with you, showing each step in the conversation.
- **[Review](kit/folha.py)**: gathers moments from each clip into a single image for you to look at. Other parts put the drawings together and measure the finished film.
- **[Subtitles in another language](kit/legenda.py)**: creates the subtitle file, timed to each line. The translations of the three films, in English and Spanish, are already included.
- **[Generator comparison](kit/compara.py)**: puts the same scene from Agnes and Magnific side by side and measures sharpness and motion. It needs both clips ready.
- **[Playbook](PLAYBOOK.en.md)**: teaches the path from an empty folder to the film, with a three-scene example and a table of what to do when things go wrong.
- **[Measured costs and errors](docs/DADOS.md)**: shows how much it cost, how long it took, and what went wrong, with data from Dec 22 to 24, 2026. Contains spoilers for the films' endings.

---

## Technical setup

### Requirements

| What | What for | What we tested with |
|---|---|---|
| Python with OpenCV, NumPy and Pillow | title cards, sound and assembly | Python 3.12, OpenCV 5.0, NumPy 2.4, Pillow 10.2, on Linux |
| ffmpeg | reading the clips and saving the film | 6.1 |
| Claude Code **or** Codex, with a subscription | writing, critiquing and checking the story, in the engine | Claude Code 2.1. The Codex path hasn't had a real run yet |
| Codex, with a subscription (the free ChatGPT plan doesn't include images in Codex) | drawing character sheets and frames | codex-cli 0.179 |
| An Agnes key **or** Claude Code with the Magnific connector | generating the clips | December 2026 |

Assembly doesn't need a graphics card.

### Download and set up

```bash
git clone https://github.com/inematds/filmes-de-familia
cd filmes-de-familia
python3 -m venv .venv && . .venv/bin/activate
pip install opencv-python-headless numpy pillow
cp .env.example .env                 # only for Agnes: fill in AGNES_API_KEY
mkdir -p output/musica
```

- **Agnes:** create your key at https://agnes-ai.com and put it in `.env`. One is enough. The `.env` file never goes to Git.
- **Magnific:** no key needed. In Claude Code, add the connector `https://mcp.magnific.com` and sign in to your account.
- **Music:** download the tracks from https://www.scottbuckley.com.au and save them in `output/musica/` with these names:
  `within-our-nature.mp3` (O Fio Vermelho (The Red Thread)), `with-these-hands.mp3` (No Colo (In Her Arms)) and `chasing-daylight.mp3` (Depois Eu Ligo (I'll Call Later)).
  The engine knows four more by the same composer (`motor/musicas.json`). When the time comes, it tells you which one is missing and where to download it.

Everything the kit generates goes in `output/`. To use a different folder: `export FILMES_SAIDA=/caminho/da/pasta`.

### Check your setup, without spending anything

```bash
python3 roteiro/gera.py                              # writes the scenes and the drawing lists
python3 kit/telas.py amostra output/amostra-telas    # all the on-screen lines and end cards, as PNG
python3 kit/som.py amostra output/amostra-som        # seven sounds made in code, as WAV
python3 -m unittest discover -s tests                # the tests for the kit and the engine
```

The first line prints `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros` (fio: 18 scenes, 90 s to generate; 3 character sheets; 5 title cards), and then the same for `colo` and `ligo`.

### Turn on the skill, to ask for a film just by chatting

The skill teaches Claude Code or Codex how to use the engine. In the repository folder:

```bash
ln -s "$PWD/skills/filme-de-familia" ~/.claude/skills/filme-de-familia     # Claude Code
ln -s "$PWD/skills/filme-de-familia" ~/.agents/skills/filme-de-familia     # Codex
```

Open a new conversation and ask: "make a film about the grandfather who fixed everything".

### Where to change the model

| Step | Where |
|---|---|
| Story, critique and checking, in the engine | `FILMES_IA` (`claude` or `codex`), `FILMES_IA_MODELO` and `FILMES_IA_ESFORCO`. Empty = your account's default |
| Drawings | `model`, in your Codex settings |
| Who draws | `FILMES_DESENHO=agnes` in `.env` (uses your `AGNES_API_KEY`); without it, Codex |
| Clips on Agnes | `kit/agnes.py`, in the code |
| Clips on Magnific, through the engine | `FILMES_MAGNIFIC="minimax-video-3_0,2k"` (model and size) |
| Clips on Magnific, in the three films | `MOTOR`, in `roteiro/gera.py` |
| Who calls Magnific | `kit/magnific.py`, in the code. It uses your Claude Code quota |

### Files

```text
motor/filme.py      from the topic to the film: novo, segue, refaz, volta, olha, estado
  ideias.md         the recipe for finding a story inside a topic
  historia.md       the recipe for writing the scenes, the on-screen lines and the drawing requests
  fiel.md           checks that the story really is about the topic you asked for
  plateia.md, critica.md    who chooses and who critiques: never the one who wrote it
  muda.md, detalhe.md       how to change a scene, a character sheet, the end card, the title or the music
  olho.md           how the AI checks drawings and clips
  exemplo.json      No Colo, in the engine's format
  musicas.json      the seven tracks the engine knows
  escrita.py, contrato.py, ia.py, olho.py    the program that follows the recipes, checks the format and calls the AI
skills/filme-de-familia/    lets Claude Code or Codex use the engine for you
tests/              the tests: no network, no cost
roteiro/            fio.py, colo.py, ligo.py: one film in each file
  gera.py           turns the three into cenas.json and listas/
  corte-*.json      order, timing, sound and music for each film
  legendas.json     the on-screen lines of the three films, in English and Spanish
kit/imagem.py       draws, through Codex
kit/agnes.py        clips at $0
kit/magnific.py     clips paid for in credits
kit/telas.py        on-screen lines and end cards
kit/som.py          music, scene sound and sounds made in code
kit/musica.py       finds the part where the music swells at the high point
kit/listas.py       turns a film into work lists
kit/monta.py        assembles the film
kit/grade.py, folha.py, tira.py    sheets for checking drawings and clips
kit/confere.sh      length, size, volume and black screens in the finished film
kit/legenda.py      subtitles in another language, for YouTube (.srt) or for a website (.vtt)
kit/compara.py      the same scene, in both generators, side by side
docs/DADOS.md       measured costs, times and errors
FALHAS.md           what broke and the smallest fix
output/             what the kit generates (kept out of Git). Each film from the engine has its own folder in here
```

Other engine options: `FILMES_MUSICA` (where the music is; the default is `output/musica`) and `FILMES_ASSINATURA` (the line
below the title, on the end card; the default is `um filme do inema.club` (a film by inema.club)).

To avoid repeating an option in every command, write the line in the `.env` file, like `FILMES_ASSINATURA=um filme da família Silva` (a film by the Silva family).
This works for every option that starts with `FILMES_`. Whatever you put in the command wins.

## The process, from start to finish

🧠 you, with the AI · ⚙️ program · 🤖 generative AI.

**With the engine.** `mae` is the film's name, which it tells you in the first step.

| # | Who | What happens | Command |
|---|---|---|---|
| 1 | 🧠 | You give the subject | `python3 motor/filme.py novo "the mother who waited at the gate" --nome mae` |
| 2 | 🤖 | Eight ideas, three stories, one chosen, critiqued and rewritten | in the same command |
| 3 | 🧠 | Read `output/mae/HISTORIA.md`. Change it if you want | `python3 motor/filme.py refaz mae historia "what to change"` |
| 4 | 🤖 🧠 | Character sheets: a portrait of each one. Look at `ver/fichas.jpg` | `python3 motor/filme.py segue mae` |
| 5 | 🤖 🧠 | The drawing for each scene. Look at `ver/quadros.jpg` | `python3 motor/filme.py segue mae` |
| 6 | ⚙️ 🧠 | Music and rehearsal. Watch it | `python3 motor/filme.py segue mae` |
| 7 | 🤖 🧠 | Clips, in the generator you name. Watch and listen | `python3 motor/filme.py segue mae --gerador agnes` |
| 8 | ⚙️ | The film, in `output/mae/entrega/` | `python3 motor/filme.py segue mae` |

**By hand, piece by piece,** the way we made all three. The example uses No Colo (In Her Arms) (`colo`).

| # | Who | What happens | Command |
|---|---|---|---|
| 1 | 🧠 | The story becomes scenes, character sheets and lines | edit `roteiro/colo.py` |
| 2 | ⚙️ | The scenes become work lists | `python3 roteiro/gera.py` |
| 3 | 🤖 | The portrait of each person and place | `python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4` |
| 4 | 🤖 | The opening drawing for each scene | `python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4` |
| 5 | 🧠 | Look at everything and redo what came out wrong | `python3 kit/grade.py output/colo.jpg 5 480 output/quadros/C*.png` |
| 6 | 🧠 ⚙️ | Get the pacing right against the music, with still drawings | edit `roteiro/corte-colo.json` and `python3 kit/monta.py colo --animatico` |
| 7a | 🤖 | Clips in Agnes | `python3 kit/agnes.py tudo colo` |
| 7b | 🤖 | Or in Magnific: check the price, upload the drawings, generate | `python3 kit/magnific.py custo roteiro/listas/colo-magnific.json`, then `sobe colo` and `lote roteiro/listas/colo-magnific.json` |
| 8 | 🧠 | Watch and listen to each clip | `python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4` |
| 9 | ⚙️ | Assemble | `python3 kit/monta.py colo --motor agnes` |
| 10 | ⚙️ 🧠 | Check the numbers and show it to someone who wasn't involved | `bash kit/confere.sh output/entrega/colo-agnes.mp4` |
| 11 | ⚙️ | The same film in another language, without redoing clips or music | `python3 kit/monta.py colo --motor agnes --idioma en` (or `es`) |

- **Step 7b uses credits.** `custo` only asks the price. `lote` generates and charges.
- **Anything already done or already sent is skipped.** To redo a scene, you also have to delete its record: the table is in
  [step 9 of the PLAYBOOK](PLAYBOOK.en.md). In Magnific, a scene that failed only comes back with `--de-novo`, and every redo is charged.
- **In Agnes, always name the film or the scene.** Without that, it sends all of them.
- **Once you hit the daily quota in Agnes,** use `python3 kit/agnes.py tudo colo --fila`: one request at a time.
- **Changed a scene?** Run `monta.py` again: only that scene's piece is redone. To swap just the soundtrack, use `--so-som`.

## How to swap the story for your own

The shortest path is the engine: it creates your film's folder and doesn't touch ours. To decide every word by hand,
rewrite one of the kit's three films. The [PLAYBOOK](PLAYBOOK.en.md) shows each step. Summary, for `colo`:

1. Rewrite `roteiro/colo.py`: style, character sheets, scenes, and lines.
2. Delete its old lists (`roteiro/listas/colo-*`) and run `python3 roteiro/gera.py`.
3. Rewrite `roteiro/corte-colo.json` with your scenes and your music.
4. Change the final card in `kit/telas.py`: line, title, and music credit, in the `UC` item of `CARTAO`, and the signature
   `um filme do inema.club` (a film by inema.club).
5. Start with `output/` empty. The kit skips whatever already exists, and an old drawing would end up in your film.

## License and credits

- **Code:** MIT. **Films and images:** INEMA.CLUB. See [LICENSE](LICENSE).
- **Sora font:** SIL Open Font License.
- **Music** (credit required if you use these tracks):
  - 'Within Our Nature' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'With These Hands' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'Chasing Daylight' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
