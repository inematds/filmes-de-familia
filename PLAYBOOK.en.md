# PLAYBOOK: From an empty folder to your family film

**What it is:** A step-by-step guide to turning your story into an animated short. **Who it’s for:** Anyone who plans to use Claude Code or Codex and is comfortable pasting commands. If you just want to see how it works, read the [guide](https://inematds.github.io/filmes-de-familia/guia/en/).

## 1. What you’ll make

A film up to a minute and a half long, with visuals, sound, music, and a few lines of text on screen. No one speaks.

```text
 a sua lembrança
       │
 🧠 cenas, fichas e frases ──► roteiro/colo.py
       │
 ⚙️ gera.py ──► listas de trabalho
       │
 🤖 fichas ──► 🤖 desenho inicial de cada cena ──► 🧠 você confere
       │
 🧠 música e tempos ──► roteiro/corte-colo.json ──► ⚙️ ensaio com os desenhos parados
       │
 🤖 clipes: Agnes (US$ 0) ou Magnific (créditos) ──► 🧠 você olha e escuta
       │
 ⚙️ monta.py: frases, som, música ──► o filme ──► 🧠 alguém de fora assiste
```

🧠 you and your AI · ⚙️ program from the kit · 🤖 AI that draws or animates

## 2. Before you start

| What you need | How to check | Expected result |
|---|---|---|
| Python 3 | `python3 --version` | `Python 3.12.3` (our version) |
| ffmpeg | `ffmpeg -version` | `ffmpeg version 6.1.1` (our version) |
| A Codex subscription | `codex --version` | `codex-cli 0.179.0` (our version) |
| A video generator | An Agnes key or Claude Code with the Magnific connector | Step 2 |

**What it costs** (measured on Dec 22 and 23, 2026). The illustrations count toward your Codex usage limit. Agnes cost $0 per clip. Magnific charged 110 credits per second for MiniMax H3 and 280 for HappyWan. Check the cost before you approve.

We reran the steps marked with ✅ on a clean copy on Dec 23, 2026, at no cost. The results shown for the other steps come from our film production records.

## 3. The final folder structure

```text
filmes-de-familia/
  .env                      a sua chave do Agnes (nunca vai para o Git)
  roteiro/colo.py           a sua história: fichas, cenas e frases
  roteiro/corte-colo.json   ordem, tempo, som e música
  roteiro/listas/           feitas pelo gera.py
  kit/                      os programas
  output/musica/            a sua música
  output/quadros/           os desenhos; em ficha/, os retratos
  output/agnes/             os clipes do Agnes
  output/magnific/          os clipes do Magnific
  output/montagem/          o ensaio
  output/entrega/           o filme pronto
```

## 4. Steps

### Step 1. Download the kit and set up Python (⚙️) ✅

```bash
git clone https://github.com/inematds/filmes-de-familia
cd filmes-de-familia
python3 -m venv .venv && . .venv/bin/activate
pip install opencv-python-headless numpy pillow
python3 roteiro/gera.py
python3 kit/telas.py amostra output/amostra-telas
python3 kit/som.py amostra output/amostra-som
```

**It worked if** `gera.py` prints `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros` (fio has 18 scenes, 90 seconds of footage to generate, 3 character sheets, and 5 on-screen captions) followed by two more lines. The two sample folders should contain the captions as PNGs and seven sounds as WAVs.

### Step 2. Set up the video generator (🧠)

**Agnes:** Create a key at https://agnes-ai.com, run `cp .env.example .env`, and fill in `AGNES_API_KEY`. You only need one key.

**Magnific:** Add the `https://mcp.magnific.com` connector in Claude Code and sign in to your account. There’s no key to save.

**It worked if** `git status` doesn’t list `.env`.

### Step 3. Turn your memory into scenes (🧠)

The kit includes three films: `fio`, `colo`, and `ligo`. The quickest way to get started is to rewrite one of them. We’ll use `colo`. Paste this into your AI assistant:

```text
Read roteiro/colo.py and roteiro/gera.py. I'll tell you who took care of me, one thing they did for me,
and how I want my family to feel at the end. Ask for anything else you need, one question at a time.
Then rewrite roteiro/colo.py with MY story. Replace everything from the old story: the style,
character sheets, scenes, and on-screen captions.
Rules: No one speaks. Bring back the same brightly colored object throughout the story. Give each
scene just one movement and at most one short caption. The caption should never describe what viewers
can already see. Show me the script in Portuguese, scene by scene, before saving it. Don't draw anything yet.
```

The file always has these six parts. This three-scene example works:

```python
"""O Lenço Verde: a avó que esperava no portão."""
FILME = "colo"
ESTILO = ("STYLE: original theatrical 3D animated feature film, believable proportions, soft natural light. "
          "No text, no letters, no logos. Landscape 16:9.")
ROSA80 = "ROSA at 80: small woman, light brown skin, short white hair, round glasses, a small scar on her chin, plain grey dress"
NETO8 = "PEDRO at 8: thin boy, light brown skin, short black hair, white t-shirt, blue shorts"
LENCO = "the bright green cotton scarf"

FICHAS = {
    "c-rosa80": f"Character sheet, half body, plain grey background: {ROSA80}, smiling, holding {LENCO}.",
    "c-pedro8": f"Character sheet, full body, plain grey background: {NETO8}, happy.",
    "c-casa": "The place, no people: a small white house with a low wooden gate, a dirt road and one mango tree.",
}
DERIVA = {}                      # {"c-rosa30": ["c-rosa80"]}: base the new sheet on the existing one (same person at a different age)

C = [   # scene ID, seconds, references, what's visible, what moves
    ("C01", 5, ["c-rosa80", "c-casa"],
     f"Wide shot, late afternoon: {ROSA80}, stands at the gate and holds {LENCO}. The road is empty.",
     "She raises the scarf and waves it slowly. The leaves of the tree move a little."),
    ("C02", 5, ["c-pedro8", "c-casa"],
     f"Medium shot on the road: {NETO8}, runs towards the camera, laughing. The house is small behind him.",
     "He runs towards the camera and opens his arms."),
    ("C03", 5, ["c-rosa80", "c-pedro8", "C01"],
     f"Same place and light as the third reference picture: {ROSA80}, hugs {NETO8} at the gate. {LENCO} is around both.",
     "They hug and close their eyes. The scarf moves in the wind. Slow push-in."),
]
FRASES = [("C01", .7, "Todo dia ela me esperava no portão."), ("C03", .7, "Ainda procuro o verde na estrada.")]
```

- **Character sheet IDs have a hyphen** (`c-casa`). Scene IDs (`C01`) have no hyphen and never start with `U`.
- **A scene with no references** (`[]`) uses the sheet with an ID ending in `casa`. This sheet shows the film’s setting.
- **Write prompts in English.** We did this for all three films. Keep on-screen captions in your own language, like “Todo dia ela me esperava no portão.” (She waited for me at the gate every day.) and “Ainda procuro o verde na estrada.” (I still look for that bit of green on the road.)
- **Long caption:** Use `|` to split it into two lines. If the caption covers someone, add a fourth value to move it up or down: `("C01", .7, "Texto.", 330)`. If the scene is too bright, add a fifth value to darken the area behind the text: `("C01", .7, "Texto.", None, 2.6)`.

**It worked if** the script moves you before you’ve seen a single image.

### Step 4. Replace the end card and generate the lists (⚙️) ✅

The end card is the `UC` entry in `CARTAO` in `kit/telas.py`. Change the caption, title, color, and music credit. In the same file, replace the sign-off `um filme do inema.club` (a film by inema.club). **Otherwise, your film will end with our caption and sign-off.** Then run:

```bash
rm -f roteiro/listas/colo-*.json      # remove the old film's lists
python3 roteiro/gera.py
python3 kit/telas.py amostra output/amostra-telas
```

**It worked if** the `colo` line shows your numbers. In this example, it reads `colo 3 cenas, 15 s a gerar; 3 fichas; 2 letreiros` (colo has 3 scenes, 15 seconds of footage to generate, 3 character sheets, and 2 on-screen captions). Open `output/amostra-telas/UC.png` and check that it shows your caption, title, sign-off, and music credit. If a caption doesn’t fit on screen, the program stops and lets you know.

### Step 5. Draw the character sheets (🤖 draws, 🧠 checks)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4
```

The `4` sets how many images are generated at once. Half of ours were ready within 84 seconds. The slowest took 177 seconds.

**Check:** Does this look like the person you remember? Look at their hair, any marks on their face, and how old they look. To redo a sheet, change its prompt, run `gera.py`, delete its PNG from `output/quadros/ficha/`, and rerun the batch. The program skips images that already exist.

### Step 6. Draw the opening frame of each scene (🤖 draws, 🧠 checks)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4
python3 kit/grade.py output/colo.jpg 4 480 output/quadros/C*.png
```

Open `output/colo.jpg` and check each frame:

- Do the face and clothes match the character sheet?
- Do the room, street, and lighting stay consistent from scene to scene?
- Is each hand holding what it should?
- Does any frame give away the ending too soon?

**Do two scenes take place in the same spot?** Add the first scene’s ID to the second scene’s references, as with `C01` in `C03` in the example. **This is the cheapest time to fix mistakes.** After this step, each fix also means making a new clip.

### Step 7. Pick the music and adjust the timing (🧠 decides, ⚙️ assembles) ✅

Choose music you have permission to use and save it in `output/musica/`. We used music by Scott Buckley under a CC-BY 4.0 license, which lets you use it for free as long as you give credit.

Rewrite `roteiro/corte-colo.json`. Here’s what it looks like for the three-scene example:

```json
{
 "filme": "colo",
 "musica": "with-these-hands.mp3",
 "motor": "agnes",
 "alvo": -35,
 "musicas": [{"de": 0, "ini": 0, "dur": 18.5, "entra": 1.0, "sai": 3.0, "ganho": 1.0}],
 "itens": [
  {"id": "C01", "dur": 4.6, "de": 0.2, "entra_preto": 0.8, "amb": "vento"},
  {"id": "C02", "dur": 4.4, "de": 0.2, "amb": "vento"},
  {"id": "C03", "dur": 4.5, "de": 0.2, "amb": "vento"},
  {"id": "UC", "dur": 5.0, "funde": 0.8}
 ]
}
```

| Field | What it does |
|---|---|
| `dur`, `de` | How long the scene stays on screen and where it starts in the clip, both in seconds |
| `funde`, `entra_preto` | How many seconds to dissolve from the previous scene or fade in from black |
| `amb` | Background sound to use if the clip is almost silent. Options are `vento`, `mar`, `chuva`, and `tempestade` |
| `alvo` | Target average volume for the scene, in dB. Values closer to zero are louder |
| `"som": false` | Mutes the clip. `"som": ["magnific"]` keeps the clip’s sound only in that generator’s version |
| `"de@agnes"` | Overrides a field for a specific generator |
| `musicas` | Music settings include where to start in the track (`de`), when it starts in the film (`ini`), how long it plays (`dur`), and the fade-in and fade-out. Times are in seconds |

Preview the pacing with still images before spending anything on clips:

```bash
python3 kit/monta.py colo --animatico
```

The preview is saved to `output/montagem/colo-animatico.mp4`. **It worked if** viewers have time to read the captions and the turning point in the story lines up with the change in the music.

### Step 8a. Make clips with Agnes (🤖, US$0 per clip in December 2026)

```bash
python3 kit/agnes.py tudo colo
```

Our logs showed `C02 enviado 5s AGNES_API_KEY tentativa 1` (C02 submitted for 5 seconds using AGNES_API_KEY, attempt 1), followed by `L10 baixado em 8.8 min` (L10 downloaded in 8.8 minutes).

- **Always specify the film or scene.** Otherwise, the program submits every scene.
- After 16 clips in one day, Agnes accepted one request every 5 minutes. Add `--fila` at the end to submit one at a time.

### Step 8b. Or make clips with Magnific (🤖, uses credits)

First check `MOTOR` in `roteiro/gera.py`. It sets the model and size. If you change it, run `gera.py` again.

```bash
python3 kit/magnific.py custo roteiro/listas/colo-magnific.json    # get a price estimate
python3 kit/magnific.py sobe colo                                  # upload the images
python3 kit/magnific.py gera roteiro/listas/colo-magnific.json 1 --so C01   # generate ONE scene to preview
python3 kit/magnific.py baixa
python3 kit/magnific.py lote roteiro/listas/colo-magnific.json     # generate the remaining clips and pay for them
```

**It worked if** the last line reads `fim | sem clipe: []` (done, no missing clips). The program skips scenes that are already finished or submitted. To retry a failed scene, use `gera … --so C04 --de-novo`.

### Step 9. Watch and listen to each clip (🧠)

```bash
python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4
```

The contact sheet shows six moments from each clip. Then watch the clips one at a time **with the sound on**. Look for extra hands, objects that disappear, faces that change, or voices and doorbells that don’t belong in the story.

- **Does the problem happen at the end?** Shorten `dur` in the edit. This costs nothing.
- **Is the sound distracting?** Set `"som": false` for that scene.
- **Need to redo the clip?** Change the motion prompt and run `gera.py`. Then follow the table below.

| Generator | What to remove before requesting the clip again |
|---|---|
| Agnes | `output/agnes/C04.mp4` and `output/agnes/C04.task` |
| Magnific | `output/magnific/C04.mp4` and the `"C04"` entry in `output/magnific/geracoes.json` |
| Magnific, if the image also changed | Also remove the `"C04"` entry from `output/magnific/ids.json` and run `sobe C04`. Otherwise, Magnific will animate the old image |

Magnific charges for each new attempt.

### Step 10. Assemble the film (⚙️)

```bash
python3 kit/monta.py colo --motor agnes
bash kit/confere.sh output/entrega/colo-agnes.mp4
```

The program assembles the film in chunks of about 10 seconds, three at a time (`--juntos`). If you change a scene, run the command again to rebuild just its chunk. To update only the soundtrack, use `--so-som`.

**It worked if** `confere.sh` shows 1920×1080, a loudness of around −14 LUFS, and black screens only where you intended them.

### Step 11. Show it to someone who wasn’t involved (🧠)

Pick someone who hasn’t seen the script. Let them watch without an introduction. Ask what happened and who each person was. Did any image contradict an on-screen caption? In our case, someone who hadn’t worked on the film spotted the biggest mistake.

### Step 12. Compare the generators (⚙️, optional)

```bash
python3 kit/compara.py lado C04        # the same scene from both generators, side by side, in guia/assets/
python3 kit/compara.py mede C04        # show sharpness and motion measurements on screen
```

## 5. Scheduling and monitoring

There’s nothing to schedule. Work on one film at a time. For long batches, leave the terminal open and watch the output. If the process stops, run the same command again. It skips completed work and downloads anything already submitted.

## 6. Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| `faltam em …/output/agnes: C02 …` | The scene was skipped or failed to generate | Run `agnes.py tudo C02`, or assemble the edit with `--animatico` |
| `falta a música …` | The music file named in the edit is missing from the folder | Save the track in `output/musica/` with that filename |
| `não conheço ['X01']` | The scene code is missing from `cenas.json` | Run `gera.py` and check the scene code |
| `referência que ninguém desenha` | The scene refers to a character sheet that doesn’t exist | Fix the name in `FICHAS` or in the scene |
| An image from an earlier film appears | The kit skips files that already exist | Remove the old PNG files from `output/quadros/` |
| The film ends with our line | The `UC` card is still the original | See step 4 |
| I redid the scene, but the old clip came back | The kit still has a record of the previous generation | See the table in step 9 |
| The room changes color between scenes | The location sheet was the only reference | Include the image from the previous scene too |
| An image gives away the ending | The prompt only said what to show | Say what should stay out of the image too |
| Wet clothes become see-through | The scene shows light-colored fabric in the rain | Describe a fastened coat and specify the fabric |
| The image contradicts the line | The person who made it already knows the story | See step 11. In the prompt, say who makes the gesture and where they look |
| A voice or doorbell comes in at the wrong time | The sound came with the clip | Set `"som": false` in the scene |
| Codex says you’ve reached your usage limit | You’ve hit your plan’s limit | Wait for the limit to reset, then run the same command |

## 7. Next steps

- **Another film:** Rewrite `fio` or `ligo` the same way. Their cards are `UF` and `UL`.
- **Another language:** Translate the `FRASES` and the card, then run `gera.py` and put the film back together. Reuse the same clips.
- **Subtitles only:** Put the translations in `roteiro/legendas.json` and run `python3 kit/legenda.py colo en output/colo.en.srt`. YouTube accepts this file.
- **Publishing:** Credit the music in the description and read the terms of the generator you used.
