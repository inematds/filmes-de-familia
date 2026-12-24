# PLAYBOOK: From an empty folder to your family film

**What it is:** A step-by-step guide to turning your story into an animated short. **Who it’s for:** Anyone who plans to use Claude Code or Codex and is comfortable pasting commands. If you just want to see how it works, read the [guide](https://inematds.github.io/filmes-de-familia/guia/en/).

## 1. What you'll build

A film up to a minute and a half long, with picture, sound, music, and a few lines on screen. Nobody speaks.

```text
 your memory
       │
 🧠 scenes, character sheets, and lines ──► roteiro/colo.py
       │
 ⚙️ gera.py ──► work lists
       │
 🤖 character sheets ──► 🤖 first drawing of each scene ──► 🧠 you check
       │
 🧠 music and timing ──► roteiro/corte-colo.json ──► ⚙️ rehearsal with the still drawings
       │
 🤖 clips: Agnes ($0) or Magnific (credits) ──► 🧠 you watch and listen
       │
 ⚙️ monta.py: lines, sound, music ──► the film ──► 🧠 someone from outside watches
```

🧠 you, with your AI · ⚙️ kit program · 🤖 AI that draws or animates

There are two paths. **With the engine**, you give it a subject and it runs this whole diagram, stopping at each stage: that's the shortcut, right after step 2. **By hand**, steps 3 to 10, you decide every word.

## 2. Before you start

| What you need | How to check | Expected result |
|---|---|---|
| Python 3 | `python3 --version` | `Python 3.12.3` (our version) |
| ffmpeg | `ffmpeg -version` | `ffmpeg version 6.1.1` (our version) |
| A Codex subscription | `codex --version` | `codex-cli 0.179.0` (our version) |
| A video generator | An Agnes key or Claude Code with the Magnific connector | Step 2 |

**What it costs** (measured on Dec 22 and 23, 2026). The illustrations count toward your Codex usage limit. Agnes cost $0 per clip. Magnific charged 110 credits per second for MiniMax H3 and 280 for HappyWan. Check the cost before you approve.

We reran the steps marked with ✅ on a clean copy on Dec 23, 2026, at no cost. The results shown for the other steps come from our film production records.

## 3. The final tree

```text
filmes-de-familia/
  .env                      your Agnes key (never goes to Git)
  motor/                    from topic to film: the recipes and the program
  roteiro/colo.py           your story, by hand: character sheets, scenes, and lines
  roteiro/corte-colo.json   order, timing, sound, and music
  roteiro/listas/           made by gera.py
  kit/                      the programs
  output/musica/            your music
  output/quadros/           the drawings; in ficha/, the portraits
  output/agnes/             the Agnes clips
  output/magnific/          the Magnific clips
  output/montagem/          the rehearsal
  output/entrega/           the finished film
  output/<nome>/            a film from the motor, with everything it needs inside: HISTORIA.md, quadros/, ver/, entrega/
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

**It worked if** `gera.py` answers `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros` (fio 18 scenes, 90 s to generate; 3 character sheets; 5 title cards) plus two more lines, and if the two sample folders hold the on-screen phrases as PNG files and seven sounds as WAV files.

### Step 2. Set up the video generator (🧠)

**Agnes:** create your key at https://agnes-ai.com, run `cp .env.example .env` and fill in `AGNES_API_KEY`. One is enough.

**Magnific:** in Claude Code, add the connector `https://mcp.magnific.com` and sign in to your account. There is no key to store.

**It worked if** `git status` doesn't show `.env`.

### Shortcut: from subject to film, with the engine (🤖 does it, 🧠 approves)

```bash
python3 motor/filme.py novo "a mãe que esperava no portão" --nome mae
```

It comes up with eight ideas, drops the ones that stray from the subject, writes three in full, picks one, critiques it and rewrites it. In our runs this took 8 to 12 minutes. At the end, it shows the on-screen phrases and stops. Read `output/mae/HISTORIA.md`: it has the story scene by scene, in Portuguese, and the other ideas, in case you like one of them better.

Each `segue` is your yes to what you just saw, and it runs only the next stage:

| Command | What it does | What to check before the next `segue` |
|---|---|---|
| `python3 motor/filme.py segue mae` | the character sheets | `ver/fichas.jpg`: is this the person? |
| same command | the drawings | `ver/quadros.jpg`: hands, face, place, and nothing that gives away the ending |
| same command | the music and the rehearsal | `montagem/mae-animatico.mp4`: is there time to read? Does the music rise with the story? |
| `… segue mae --gerador agnes` | the clips | the clips, one by one, with sound |
| `… segue mae` | the film | `entrega/`: the mp4 and `LEIA.md` |

- **Change one thing:** `python3 motor/filme.py refaz mae C04 "a mão dela está errada"` ("her hand is wrong"). This works for a scene (`C04`), a character sheet (`c-ana`), `cartao`, `titulo`, `musica` or `historia`. Want to take one of the reader's suggestions? `refaz mae historia "aceito a sugestão da C13"` ("I accept the suggestion for C13"). The old version goes to `antigo/`, and only what depends on it gets redone: a new drawing needs a new clip; a new phrase needs only a new edit.
- **Undo:** `python3 motor/filme.py volta mae` undoes the last change. The earlier drawings and clips come back from `antigo/`, with nothing generated or charged again. After each `refaz` on the story, four AI readers compare the earlier version with the new one, without knowing which is which, and it shows you the result.
- **Be careful with the reader's suggestions.** It always finds something. In our tests, accepting all of them made the film more explained and weaker. Change only what bothers you.
- **Second opinion:** `python3 motor/filme.py olha mae` has the AI compare each drawing with the character sheet and the prompt.
- **Without the generator's name, it stops at the rehearsal.** On Magnific, it shows the price and only generates when `--creditos` is equal to or higher than the total. Redoing a scene there asks for the price again.
- **No stops:** `--direto` runs everything in a row, with the AI checking in your place. The two rules above still apply.
- **Edit by hand:** the story lives in `output/mae/filme.json`. Changed the file? Run `segue` or `refaz`: it notices what is no longer valid.
- **Shorter or longer film:** `--segundos 60`. The default is 90.
- **Each new film comes out different:** the idea writer gets the list of your films and the three from here. It won't repeat an object or a gesture, or the color of the last three.

**It worked if** `python3 motor/filme.py estado` tells you which stage the film is at and what the next command is. ✅ Story, stops, rehearsal and edit ran on Dec 24, 2026. Drawing and animating a new film this way has not been run yet.

**Change the recipe:** the writing lives in `motor/ideias.md`, `fiel.md`, `historia.md`, `plateia.md` and `critica.md`, in Portuguese. Changed something? Test it with three very different subjects. Ask someone from outside to choose between the old version and the new one, without saying which is which, and ask: "what is this film about?". The answer has to be the subject you asked for.

### Step 3. Turn the memory into scenes, by hand (🧠)

The kit knows three films: `fio`, `colo` and `ligo`. The shortest path is to rewrite one of them. Here, `colo`. Paste this into your AI:

```text
Read roteiro/colo.py and roteiro/gera.py. I'm going to tell you who took care of me, one gesture of
theirs and what the family should feel at the end. Ask for whatever is missing, one question at a time. Then rewrite
roteiro/colo.py with MY story, leaving nothing from the old one: style, character sheets, scenes and phrases.
Rules: nobody speaks; one brightly colored object comes back throughout the whole story; each scene has only one movement;
at most one short phrase per scene; the phrase never describes what we can already see. Show me the script in
English, scene by scene, before saving. Don't draw anything yet.
```

The file always has these six parts. This example, with three scenes, works:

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
DERIVA = {}                      # {"c-rosa30": ["c-rosa80"]}: this character sheet is derived from that one (the same person, at another age)

C = [   # code, seconds, references, what you see, what moves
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

- **A character sheet code has a hyphen** (`c-casa`); a scene code doesn't (`C01`) and doesn't start with `U`.
- **A scene with no reference** (`[]`) uses the sheet whose code ends in `casa`: that's the film's place.
- **The prompts are in English.** That's how we made the three films. The on-screen phrases stay in your language.
- **Long phrase:** `|` breaks it into two lines. If it covers someone, a 4th value changes the height: `("C01", .7, "Texto.", 330)`. Scene too bright? A 5th value darkens the area behind the text: `("C01", .7, "Texto.", None, 2.6)`.

**It worked if** reading the script moves you, before a single image exists.

### Step 4. Change the end card and generate the lists (⚙️) ✅

The end card is the `UC` item of `CARTAO`, in `kit/telas.py`. Change the phrase, the title, the color and the music credit. Also change the signature `um filme do inema.club` (a film by inema.club), in the same file. **If you skip this, your film ends with our phrase and our signature.** Then:

```bash
rm -f roteiro/listas/colo-*.json      # without this, lists from the old film are left behind
python3 roteiro/gera.py
python3 kit/telas.py amostra output/amostra-telas
```

**It worked if** the `colo` line shows your numbers. In the example: `colo 3 cenas, 15 s a gerar; 3 fichas; 2 letreiros` (colo 3 scenes, 15 s to generate; 3 character sheets; 2 title cards). Open `output/amostra-telas/UC.png`: the phrase, the title, the signature and the credit have to be yours. If a phrase doesn't fit on the screen, the program stops and tells you.

### Step 5. Draw the character sheets (🤖 draws, 🧠 checks)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4
```

The `4` is how many images run at the same time. Half of ours were ready within 84 seconds; the slowest took 177.

**Check:** is this the person? The hair, the mark on the face, the age. To redo one, change the sheet's text, run `gera.py`, delete the PNG in `output/quadros/ficha/` and run the batch again. Whatever already exists is skipped.

### Step 6. Draw the start of each scene (🤖 draws, 🧠 checks)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4
python3 kit/grade.py output/colo.jpg 4 480 output/quadros/C*.png
```

Open `output/colo.jpg` and look at them one by one:

- are the face and the clothes the same as on the character sheet?
- do the room, the street and the light stay the same from one scene to the next?
- is each hand holding what it should?
- does any image give away the ending too soon?

**Same place in two scenes?** Put the first scene's code in the second one's references, like `C01` inside `C03` in the example. **This is the cheapest step to fix things in.** After it, every mistake also costs a clip.

### Step 7. Choose the music and set the timing (🧠 decides, ⚙️ assembles) ✅

Choose a piece of music you're allowed to use and save it in `output/musica/`. Ours are by Scott Buckley, under a CC-BY 4.0 license: free to use, with credit.

Rewrite `roteiro/corte-colo.json`. For the three-scene example:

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
| `dur`, `de` | how many seconds the scene stays on screen, and from which second of the clip |
| `funde`, `entra_preto` | blends with the previous scene, or starts from black (seconds) |
| `amb` | backup sound, if the clip comes out almost silent: `vento`, `mar`, `chuva` or `tempestade` |
| `alvo` | average volume of the scene's sound, in dB. The closer to zero, the louder |
| `"som": false` | turns off the clip's sound. `"som": ["magnific"]` keeps the sound only in that generator's version |
| `"de@agnes"` | changes a field for one generator only |
| `musicas` | section of the music: `de` (second of the music), `ini` (second of the film), `dur`, fade-in and fade-out |

See the rhythm with the still drawings, without spending on clips:

```bash
python3 kit/monta.py colo --animatico
```

It comes out at `output/montagem/colo-animatico.mp4`. **It worked if** there's time to read the phrases and the turn in the story lands together with the turn in the music.

### Step 8a. Make the clips on Agnes (🤖, $0 per clip as of December 2026)

```bash
python3 kit/agnes.py tudo colo
```

The reply, as in our logs: `C02 enviado 5s AGNES_API_KEY tentativa 1` (C02 sent, 5s, AGNES_API_KEY, attempt 1), then `L10 baixado em 8.8 min` (L10 downloaded in 8.8 min).

- **Always name the film or the scene.** Without that, it sends all of them.
- After 16 clips in one day, Agnes accepted one request every 5 minutes. When that happens, add `--fila` at the end: one at a time.

### Step 8b. Or make the clips on Magnific (🤖, uses credits)

First, check `MOTOR` in `roteiro/gera.py`: it's the model and the size. Changed it? Run `gera.py` again.

```bash
python3 kit/magnific.py custo roteiro/listas/colo-magnific.json    # only asks for the price
python3 kit/magnific.py sobe colo                                  # uploads the drawings
python3 kit/magnific.py gera roteiro/listas/colo-magnific.json 1 --so C01   # ONE scene, to check first
python3 kit/magnific.py baixa
python3 kit/magnific.py lote roteiro/listas/colo-magnific.json     # the rest: generates and charges
```

**It worked if** the last line is `fim | sem clipe: []` (done | no clip: []). A scene that's ready or already sent isn't requested again. A scene that failed only comes back with `gera … --so C04 --de-novo`. A request that comes back with no answer is retried up to 4 times, and one of those may have been charged: to never retry on its own, add `--uma-vez`. The engine always runs it this way.

### Step 9. Watch and listen to every clip (🧠)

```bash
python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4
```

The sheet shows six moments from each clip. Then open the clips, one by one, **with sound**. Look for an extra hand, an object that vanishes, people whose faces change, a voice or a doorbell the story doesn't call for.

- **Is the flaw at the end?** Shorten `dur` in the edit. It's free.
- **Is the sound getting in the way?** `"som": false` on that scene.
- **Need to redo it?** Change the movement text and run `gera.py`. Then:

| Generator | What to clear out before asking again |
|---|---|
| Agnes | `output/agnes/C04.mp4` and `output/agnes/C04.task` |
| Magnific | `output/magnific/C04.mp4` and the `"C04"` item in `output/magnific/geracoes.json` |
| Magnific, if the drawing also changed | in addition, the `"C04"` item in `output/magnific/ids.json`, and run `sobe C04`. Without this, it animates the old drawing |

On Magnific, every redo is a new charge.

### Step 10. Assemble the film (⚙️)

```bash
python3 kit/monta.py colo --motor agnes
bash kit/confere.sh output/entrega/colo-agnes.mp4
```

The film is assembled in chunks of about 10 seconds, three at a time (`--juntos`). Changed a scene? Run it again: only that scene's chunk is redone. To swap only the soundtrack, use `--so-som`.

**It worked if** `confere.sh` shows 1920×1080, volume close to −14 LUFS and a black screen only where you wanted one.

### Step 11. Show it to someone who wasn't involved (🧠)

Bring in a person who hasn't seen the script. Don't explain anything beforehand. Ask: what happened? Who is who? Did any image contradict the on-screen phrase? In our case, the most serious mistake was spotted by someone who didn't make the film.

### Step 12. Compare the generators (⚙️, optional)

```bash
python3 kit/compara.py lado C04        # the same scene in both, side by side, in guia/assets/
python3 kit/compara.py mede C04        # sharpness and motion, on screen only
```

## 5. Scheduling and monitoring

There’s nothing to schedule. Work on one film at a time. For long batches, leave the terminal open and watch the output. If the process stops, run the same command again. It skips completed work and downloads anything already submitted.

## 6. When something goes wrong

| Symptom | Likely cause | What to do |
|---|---|---|
| `faltam em …/output/agnes: C02 …` (missing in …/output/agnes: C02 …) | the scene wasn't generated, or it failed | run `agnes.py tudo C02`, or build with `--animatico` |
| `falta a música …` (the music is missing …) | the file named in the edit isn't in the folder | save the music in `output/musica/` under that name |
| `não conheço ['X01']` (I don't know ['X01']) | a code that isn't in `cenas.json` | run `gera.py` and check the code |
| `referência que ninguém desenha` (a reference nobody draws) | the scene mentions a character sheet that doesn't exist | fix the name in `FICHAS` or in the scene |
| A drawing from the old film shows up | the kit skips whatever already exists | remove the old PNGs from `output/quadros/` |
| The film ends with our line | the `UC` card wasn't replaced | step 4 |
| I redid the scene and the old clip came back | the generation record was left behind | table in step 9 |
| The room changed color between two scenes | only the sheet for the place was sent as a reference | send the drawing from the previous scene too |
| A drawing gives away the ending | the request only said what to show | also write what must not appear |
| Wet clothes turned see-through | light fabric in a rain scene | describe a closed coat and the fabric |
| The image contradicts the line | whoever made it already knows the story | step 11, and say in the request who makes the gesture and where they look |
| A voice or doorbell at the wrong time | the sound came with the clip | `"som": false` in the scene |
| Codex warns that the quota ran out | your plan's limit | wait for it to come back and run the same command |
| `PAREI: … sem cota até …` (STOPPED: … out of quota until …) | the same thing, in the engine | run `segue <nome>` after the time shown: it picks up at the same step |
| `PAREI, falta a sua autorização` (STOPPED, your authorization is missing) | you still need to name the generator or approve the price | the message itself gives you the command |
| `falta a música … em …` (the music … is missing in …) | the chosen music isn't in the library | download it from the address shown and save it in `output/musica/` under that name |
| `já há uma etapa rodando` (a step is already running) | another terminal is working on this film | wait for it to finish |
| `a resposta ainda veio com erro` (the response still came back with an error) | the text AI got the format wrong three times | run it again; the raw response is kept in `cru/` |

## 7. Next steps

- **Another film:** `python3 motor/filme.py novo "outro assunto"`. By hand, rewrite `fio` or `ligo` the same way: their cards are `UF` and `UL`.
- **Another language:** put the lines in `roteiro/legendas.json` and the card's title and labels in `roteiro/idiomas.json`, then run `python3 kit/monta.py colo --motor agnes --idioma en`. The clips and the music stay the same; a long line breaks into two on its own. English and Spanish for all three films are already included.
- **Subtitles only:** put the translations in `roteiro/legendas.json` and run `python3 kit/legenda.py colo en output/colo.en.srt`. YouTube accepts this file.
- **Publishing:** put the music credit in the description and read the terms of the generator you used.
