# Filmes de Família

[![Filmes de Família: Tell the story of someone who took care of you](guia/assets/banner-en.jpg)](https://inematds.github.io/filmes-de-familia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

**Filmes de Família includes three animated shorts made with AI and the kit used to make them.** It’s for anyone who has a story about someone who took care of their family and has never edited a video. You tell the story and approve each step. AI writes, illustrates, and animates the scenes. The tools in this repository add the on-screen text, sound effects, and music, then put the film together. Here you’ll find the prompt for each scene, how the films were edited, what they cost, and what went wrong. You’ll need a Codex subscription and a video generator.

## 📖 User guide

The full guide includes all three films, images from each step, and a comparison of the generators: **https://inematds.github.io/filmes-de-familia/guia/en/**

- Build from scratch, from an empty folder to a finished film: [PLAYBOOK.md](PLAYBOOK.en.md)
- Scenes from our films: [roteiro/](roteiro/) (spoils all three endings)
- All the numbers we measured: [docs/DADOS.md](docs/DADOS.md) (in Portuguese; also contains spoilers)

## Get started without coding

In the [ChatGPT desktop app](https://developers.openai.com/codex/app), open an empty folder and choose **Codex** in the sidebar.
Or, in the [Claude app](https://code.claude.com/docs/en/desktop-quickstart), open the **Code** tab and choose the folder.
Fill in the three lines and paste this:

```text
Read the repository at https://github.com/inematds/filmes-de-familia. Read the README, the PLAYBOOK, and the roteiro folder. Explain in plain language what the kit does, what I need, and how much it costs. Ask for my approval before installing anything, creating an account, or spending money.

Who took care of me: (write here)
One thing they always did: (write here)
How I want my family to feel at the end: (write here)

If you need anything else to tell the story, ask me one question at a time.

Do one step at a time and wait for my approval at each step:
1. Break the story into scenes with on-screen text and no dialogue.
2. Make a character sheet for each person and a reference sheet for each location based on my description.
3. Draw the first image for each scene.
4. Choose music with a license that lets me use it, and make a rough cut with the still drawings.
5. Make the clips, starting with the free generator.
6. Add any missing on-screen text and sounds.
7. Put together the final edit.

Before spending anything, tell me the service, the quantity, and the total cost. Wait for my approval. Do the same before any retry that costs money.

Check every drawing and clip before showing it to me. When you're done, give me the film, the music credit, and a list of anything that went wrong.
```

The AI reads this repository, explains how the kit works, and asks before installing anything or spending money. You answer its questions and approve each step.

## The three films

| | O Fio Vermelho (The Red Thread) | No Colo (In Her Arms) | Depois Eu Ligo (I'll Call Later) |
|---|---|---|---|
| Who it’s about | a grandmother, through her granddaughter’s eyes | a mother, through her son’s eyes | a father, through his daughter’s eyes |
| How it starts | "Hoje a vovó esqueceu o meu nome." (Today Grandma forgot my name.) | "Minha mãe queria ver o mar mais uma vez." (My mom wanted to see the ocean one more time.) | "Todo domingo meu pai espera o telefone tocar." (Every Sunday my dad waits for the phone to ring.) |
| The color that tells the story | red: the yarn | yellow: the little blanket | blue: the phone |
| Runtime | 84 s, 18 scenes | 93 s, 19 scenes | 96 s, 21 scenes |
| Versions | one, made with Magnific | two: Agnes and Magnific | two: Agnes and Magnific |

No one speaks in these films. The visuals, a few lines of text on screen, and the music tell the whole story.

## What it cost

Measured on Dec 22 and 23, 2026. Service prices can change. Check before approving any charges.

| What | Cost |
|---|---|
| Story, scenes, and editing | Covered by the Claude or Codex subscription allowance |
| Artwork for the last two films (12 character sheets and 40 frames, plus 7 redos) | Covered by the Codex subscription allowance. Half were ready in 84 seconds or less. |
| Clips in Agnes, 1280×720 | $0 per clip. After 16 clips in a day, Agnes accepts one request every 5 minutes. |
| Clips in Magnific, MiniMax H3, 2560×1440 | 110 credits per second. No Colo (In Her Arms) used 11,990 credits, including one scene redo. Depois Eu Ligo (I'll Call Later) used 12,320 credits. |
| Clips in Magnific, HappyWan, 1080p | 280 credits per second. Generating 90 seconds for O Fio Vermelho (The Red Thread) cost 25,200 credits. |
| Music | $0. The creator must be credited. |

Subscription fees are excluded from these costs.

## What it doesn’t do

- **It doesn’t get everything right on the first try.** We redid some drawings and clips. Set aside time to review everything.
- **It doesn’t copy anyone’s face.** Each character starts with a description. We didn’t test it with a photo of a real person.
- **It doesn’t guarantee a price or turnaround time.** Each generator has its own queue, usage limits, and pricing.
- **It doesn’t handle usage rights.** Read each generator’s terms before publishing or selling your film.

## What’s in the kit

This kit helps you turn the story of someone who cared for you into an animated short, with the AI drawing and animating and you approving each step. Here’s what you get:

**What you use to make the film**

- **[Scripts for the three films](roteiro)**: includes profiles, scenes, and lines of text you can replace with your own, plus a program that turns them into task lists. Reveals the endings.
- **[Illustrator](kit/imagem.py)**: asks Codex to draw reference portraits for each person, reference drawings for each place, and the first image of each scene. Skips anything that's already done.
- **[Clips in Agnes](kit/agnes.py)**: sends each drawing with a prompt describing what should move, then downloads the clip. Each clip cost $0 on December 22, 2026.
- **[Clips in Magnific](kit/magnific.py)**: checks the price in credits and uses Claude Code to request and download the paid clips when you tell it to generate them.
- **[On-screen text and end card](kit/telas.py)**: adds the lines of text to the scenes and creates the end card. If a line won't fit on screen, it stops and lets you know.
- **[Soundtrack](kit/som.py)**: mixes the music you chose with the sounds in each scene, balances the levels, and creates sounds like rain, ocean waves, and wind.
- **[Film editor](kit/monta.py)**: puts the clips, on-screen text, and soundtrack together into the finished film. It also makes a preview with still drawings before you generate the clips.

**What else is included**

- **[Review tools](kit/folha.py)**: puts several frames from each clip into one image so you can review them. Other tools compile the drawings and measure the finished film.
- **[Subtitles in another language](kit/legenda.py)**: creates a subtitle file timed to each line of on-screen text. English and Spanish translations of all three films are included.
- **[Clip generator comparison](kit/compara.py)**: puts the Agnes and Magnific versions of the same scene side by side and measures sharpness and motion. Requires both finished clips.
- **[Playbook](PLAYBOOK.en.md)**: walks you through making a film from an empty folder, with a three-scene example and a troubleshooting table.
- **[Costs, timing, and errors (in Portuguese)](docs/DADOS.md)**: shows how much it cost, how long it took, and what went wrong, using data from December 22 and 23, 2026. Reveals the films' endings.

---

## Technical setup

### Prerequisites

| What you need | What it does | What we tested |
|---|---|---|
| Python with OpenCV, NumPy, and Pillow | Creates on-screen text and sound, and assembles the film | Python 3.12, OpenCV 5.0, NumPy 2.4, and Pillow 10.2 on Linux |
| ffmpeg | Reads the clips and exports the film | 6.1 |
| Codex with a subscription (the free ChatGPT plan doesn’t include image generation in Codex) | Draws character sheets and frames | codex-cli 0.179 |
| An Agnes API key **or** Claude Code with the Magnific connector | Generates the clips | December 2026 |

You don’t need a graphics card to assemble the film.

### Download and set up

```bash
git clone https://github.com/inematds/filmes-de-familia
cd filmes-de-familia
python3 -m venv .venv && . .venv/bin/activate
pip install opencv-python-headless numpy pillow
cp .env.example .env                 # Agnes only: fill in AGNES_API_KEY
mkdir -p output/musica
```

- **Agnes:** Create an API key at https://agnes-ai.com and add it to `.env`. You only need one key. Never commit `.env` to Git.
- **Magnific:** No API key needed. In Claude Code, add the `https://mcp.magnific.com` connector and sign in to your account.
- **Music:** Download the tracks from https://www.scottbuckley.com.au and save them in `output/musica/` with these names:
  `within-our-nature.mp3` (O Fio Vermelho (The Red Thread)), `with-these-hands.mp3` (No Colo (In Her Arms)), and `chasing-daylight.mp3` (Depois Eu Ligo (I'll Call Later)).

The kit saves everything it generates in `output/`. To use another folder, run `export FILMES_SAIDA=/caminho/da/pasta`.

### Check the installation for free

```bash
python3 roteiro/gera.py                              # saves the scenes and drawing lists
python3 kit/telas.py amostra output/amostra-telas    # all on-screen text and end cards, as PNGs
python3 kit/som.py amostra output/amostra-som        # seven sounds generated in code, as WAV files
```

The first command prints `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros` (fio: 18 scenes, 90 seconds to generate, 3 character sheets, 5 on-screen titles), then prints similar summaries for `colo` and `ligo`.

### Where to change the model

| Step | Where |
|---|---|
| Drawings | `model` in your Codex settings |
| Agnes clips | In the code in `kit/agnes.py` |
| Magnific clips | `MOTOR` in `roteiro/gera.py` (the model and size for each film) |
| What calls Magnific | In the code in `kit/magnific.py`. It uses your Claude Code quota |

### Files

```text
roteiro/            fio.py, colo.py, ligo.py: one film per file
  gera.py           turns the three scripts into cenas.json and listas/
  corte-*.json      scene order, timing, sound, and music for each film’s edit
  legendas.json     on-screen text for all three films in English and Spanish
kit/imagem.py       draws images with Codex
kit/agnes.py        generates clips for $0
kit/magnific.py     generates clips using paid credits
kit/telas.py        creates on-screen text and end cards
kit/som.py          handles music, scene audio, and sounds generated in code
kit/monta.py        assembles the film
kit/grade.py, folha.py, tira.py    contact sheets for reviewing drawings and clips
kit/confere.sh      checks the finished film’s duration, dimensions, volume, and black screens
kit/legenda.py      creates subtitles in another language for YouTube (.srt) or a website (.vtt)
kit/compara.py      shows the same scene from both generators side by side
docs/DADOS.md       recorded costs, times, and errors
FALHAS.md           what broke and the smallest fix
output/             files the kit generates (outside Git)
```

## The process, from start to finish

🧠 you, with AI · ⚙️ software · 🤖 generative AI. The example uses No Colo (In Her Arms) (`colo`).

| # | Who | What happens | Command |
|---|---|---|---|
| 1 | 🧠 | Turn the story into scenes, character sheets, and on-screen text | edit `roteiro/colo.py` |
| 2 | ⚙️ | Turn the scenes into task lists | `python3 roteiro/gera.py` |
| 3 | 🤖 | Create a reference image for each character and location | `python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4` |
| 4 | 🤖 | Create the first frame for each scene | `python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4` |
| 5 | 🧠 | Review everything and redo anything that came out wrong | `python3 kit/grade.py output/colo.jpg 5 480 output/quadros/C*.png` |
| 6 | 🧠 ⚙️ | Time the still images to the music | edit `roteiro/corte-colo.json` and run `python3 kit/monta.py colo --animatico` |
| 7a | 🤖 | Generate clips in Agnes | `python3 kit/agnes.py tudo colo` |
| 7b | 🤖 | Or use Magnific to check the price, upload the images, and generate clips | `python3 kit/magnific.py custo roteiro/listas/colo-magnific.json`, then `sobe colo` and `lote roteiro/listas/colo-magnific.json` |
| 8 | 🧠 | Watch and listen to each clip | `python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4` |
| 9 | ⚙️ | Assemble the edit | `python3 kit/monta.py colo --motor agnes` |
| 10 | ⚙️ 🧠 | Check the numbers and show the film to someone who didn’t work on it | `bash kit/confere.sh output/entrega/colo-agnes.mp4` |

- **Step 7b uses credits.** The `custo` command only checks the price. The `lote` command generates clips and charges credits.
- **The software skips anything it has already finished or submitted.** To redo a scene, delete its record too. See the table in
  [step 9 of the PLAYBOOK](PLAYBOOK.en.md). In Magnific, use `--de-novo` to retry a failed scene. Each retry costs credits.
- **In Agnes, always specify the film or scene.** Otherwise, it submits all scenes.
- **Once you hit the Agnes daily limit,** use `python3 kit/agnes.py tudo colo --fila` to submit one request at a time.
- **Changed a scene?** Run `monta.py` again to rebuild just that part. Use `--so-som` to replace only the soundtrack.

## How to use your own story

The kit comes with three films: `fio`, `colo`, and `ligo`. The quickest way to use your own story is to rewrite one of them. The
[PLAYBOOK](PLAYBOOK.en.md) walks you through each step. Here’s a quick rundown for `colo`:

1. Rewrite `roteiro/colo.py` with your own style, character sheets, scenes, and on-screen text.
2. Delete its old lists (`roteiro/listas/colo-*`) and run `python3 roteiro/gera.py`.
3. Rewrite `roteiro/corte-colo.json` with your own scenes and music.
4. Update the end card in `kit/telas.py`. Change the line of text, title, and music credit in the `UC` entry in `CARTAO`, and update the sign-off
   `um filme do inema.club` (a film by inema.club).
5. Start with an empty `output/` folder. The kit skips files that already exist, so an old illustration could end up in your film.

## License and credits

- **Code:** MIT. **Films and images:** INEMA.CLUB. See [LICENSE](LICENSE).
- **Sora font:** SIL Open Font License.
- **Music** (credit required if you use these tracks):
  - 'Within Our Nature' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'With These Hands' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'Chasing Daylight' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
