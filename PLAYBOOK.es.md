# PLAYBOOK: de una carpeta vacía a la película de tu familia

**Qué es:** el paso a paso para hacer un corto animado con tu historia. **Para quién es:** para ti, si vas a usar Claude Code o Codex y te animas a pegar comandos. Si solo quieres entender cómo funciona, consulta la [guía](https://inematds.github.io/filmes-de-familia/guia/es/).

## 1. Lo que vas a crear

Una película de hasta un minuto y medio, con imágenes, sonido, música y unas pocas frases en pantalla. Nadie habla.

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

🧠 tú, con tu IA · ⚙️ programa del kit · 🤖 IA que dibuja o anima

## 2. Antes de empezar

| Qué necesitas | Cómo verificarlo | Respuesta esperada |
|---|---|---|
| Python 3 | `python3 --version` | `Python 3.12.3` (nuestra versión) |
| ffmpeg | `ffmpeg -version` | `ffmpeg version 6.1.1` (nuestra versión) |
| Codex con suscripción | `codex --version` | `codex-cli 0.179.0` (nuestra versión) |
| Un generador de video | clave de Agnes o Claude Code con el conector de Magnific | paso 2 |

**Cuánto cuesta** (medido el 22 y el 23/12/2026): las ilustraciones consumen parte de tu cuota de Codex. Con Agnes, cada clip costó US$ 0. Magnific cobró 110 créditos por segundo con MiniMax H3 y 280 con HappyWan. Verifica el costo antes de autorizar.

Volvimos a hacer los pasos marcados con ✅ en una copia limpia el 23/12/2026, sin gastar nada. En los demás pasos, la respuesta que ves viene de los registros de producción de nuestras películas.

## 3. La estructura final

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

## 4. Pasos

### Paso 1. Descargar el kit y preparar Python (⚙️) ✅

```bash
git clone https://github.com/inematds/filmes-de-familia
cd filmes-de-familia
python3 -m venv .venv && . .venv/bin/activate
pip install opencv-python-headless numpy pillow
python3 roteiro/gera.py
python3 kit/telas.py amostra output/amostra-telas
python3 kit/som.py amostra output/amostra-som
```

**Funcionó si** `gera.py` muestra `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros` (fio: 18 escenas, 90 s por generar, 3 fichas de personaje y 5 textos en pantalla) y dos líneas más, y si en las carpetas de muestra encuentras las frases en PNG y siete sonidos en WAV.

### Paso 2. Preparar el generador de video (🧠)

**Agnes:** crea la clave en https://agnes-ai.com, ejecuta `cp .env.example .env` y completa `AGNES_API_KEY`. Con una clave basta.

**Magnific:** en Claude Code, agrega el conector `https://mcp.magnific.com` e inicia sesión en tu cuenta. No hay ninguna clave que guardar.

**Funcionó si** `git status` no muestra el archivo `.env`.

### Paso 3. Convertir el recuerdo en escenas (🧠)

El kit trae tres películas: `fio`, `colo` y `ligo`. Lo más rápido es reescribir una de ellas. Aquí usamos `colo`. Pega esto en tu IA:

```text
Lee roteiro/colo.py y roteiro/gera.py. Voy a contarte quién me cuidó, un gesto de esa persona y qué
quiero que sienta mi familia al final. Pregúntame lo que falte, una cosa a la vez. Luego reescribe
roteiro/colo.py con MI historia y reemplaza todo lo anterior: estilo, fichas de personaje, escenas y frases.
Reglas: nadie habla; un objeto de color vivo reaparece a lo largo de toda la historia; cada escena tiene un solo movimiento;
usa como máximo una frase corta por escena; la frase nunca describe lo que ya se ve. Muéstrame el guion en
portugués, escena por escena, antes de grabar. Todavía no dibujes nada.
```

El archivo siempre tiene estas seis partes. Este ejemplo funciona con tres escenas:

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
DERIVA = {}                      # {"c-rosa30": ["c-rosa80"]}: esta ficha se basa en la otra (la misma persona a otra edad)

C = [   # código, segundos, referencias, lo que se ve, lo que se mueve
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

- **El código de la ficha lleva guion** (`c-casa`). El de la escena (`C01`) va sin guion y nunca empieza con `U`.
- **Una escena sin referencias** (`[]`) usa la ficha que termina en `casa`. Esa ficha muestra el lugar de la película.
- **Las instrucciones para el generador van en inglés.** Así hicimos las tres películas. Las frases en pantalla van en tu idioma.
- **Si la frase es larga,** `|` la divide en dos líneas. Si tapa a alguien, un cuarto valor cambia su altura: `("C01", .7, "Texto.", 330)`. ¿La escena tiene demasiada luz? Un quinto valor oscurece el fondo del texto: `("C01", .7, "Texto.", None, 2.6)`.

**Funcionó si** el guion te emociona al leerlo, antes de tener una sola imagen.

### Paso 4. Cambiar la tarjeta final y generar las listas (⚙️) ✅

La tarjeta final es el elemento `UC` de `CARTAO`, en `kit/telas.py`. Cambia la frase, el título, el color y el crédito de la música. En ese mismo archivo, cambia también la firma `um filme do inema.club` (una película de inema.club). **Si te saltas este paso, tu película termina con nuestra frase y nuestra firma.** Luego ejecuta:

```bash
rm -f roteiro/listas/colo-*.json      # sin esto, quedan listas de la película anterior
python3 roteiro/gera.py
python3 kit/telas.py amostra output/amostra-telas
```

**Funcionó si** la línea de `colo` muestra tus números. En el ejemplo aparece `colo 3 cenas, 15 s a gerar; 3 fichas; 2 letreiros` (colo: 3 escenas, 15 s por generar, 3 fichas de personaje y 2 textos en pantalla). Abre `output/amostra-telas/UC.png` y comprueba que aparezcan la frase, el título, la firma y el crédito que elegiste. Si una frase no cabe en la pantalla, el programa se detiene y te avisa.

### Paso 5. Dibujar las fichas de personaje (🤖 dibuja, 🧠 revisa)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4
```

El `4` indica cuántas imágenes se generan al mismo tiempo. La mitad de las nuestras tardó 84 segundos o menos. La más lenta tardó 177.

**Revisa:** ¿se parece a la persona? Fíjate en el pelo, la marca en la cara y la edad. Para rehacer la ficha, cambia su texto, ejecuta `gera.py`, borra el PNG en `output/quadros/ficha/` y vuelve a ejecutar el lote. El programa se salta las imágenes que ya existen.

### Paso 6. Dibujar el inicio de cada escena (🤖 dibuja, 🧠 revisa)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4
python3 kit/grade.py output/colo.jpg 4 480 output/quadros/C*.png
```

Abre `output/colo.jpg` y revisa las imágenes una por una:

- ¿La cara y la ropa coinciden con las de la ficha?
- ¿La sala, la calle y la luz se mantienen iguales de una escena a otra?
- ¿Cada mano sostiene lo que debe?
- ¿Alguna imagen revela el final antes de tiempo?

**¿Dos escenas en el mismo lugar?** Agrega el código de la primera a las referencias de la segunda, como aparece `C01` dentro de `C03` en el ejemplo. **Este es el momento más barato para corregir errores.** Después, cada error también te cuesta un clip.

### Paso 7. Elegir la música y ajustar los tiempos (🧠 decide, ⚙️ monta) ✅

Elige música que tengas permiso de usar y guárdala en `output/musica/`. Usamos música de Scott Buckley con licencia CC-BY 4.0. Puedes usarla libremente si le das crédito.

Reescribe `roteiro/corte-colo.json`. Para el ejemplo de tres escenas:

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

| Campo | Qué hace |
|---|---|
| `dur`, `de` | cuántos segundos dura la escena en pantalla y desde qué segundo del clip empieza |
| `funde`, `entra_preto` | duración del fundido con la escena anterior o de la entrada desde negro, en segundos |
| `amb` | sonido de respaldo si el clip llega casi mudo: `vento`, `mar`, `chuva` o `tempestade` |
| `alvo` | volumen promedio del sonido de la escena, en dB. Cuanto más cerca de cero, más alto |
| `"som": false` | silencia el clip. `"som": ["magnific"]` conserva el sonido solo en la versión de ese generador |
| `"de@agnes"` | cambia un campo solo para un generador |
| `musicas` | fragmento de la música: `de` indica el segundo de la canción, `ini` el segundo de la película, `dur` la duración, y también puedes ajustar la entrada y la salida |

Prueba el ritmo con las imágenes fijas, sin gastar en clips:

```bash
python3 kit/monta.py colo --animatico
```

El video se guarda en `output/montagem/colo-animatico.mp4`. **Funcionó si** tienes tiempo de leer las frases y el giro de la historia coincide con el cambio en la música.

### Paso 8a. Generar los clips en Agnes (🤖, US$ 0 por clip en diciembre de 2026)

```bash
python3 kit/agnes.py tudo colo
```

En nuestros registros apareció `C02 enviado 5s AGNES_API_KEY tentativa 1` (C02 enviado, 5 s, AGNES_API_KEY, intento 1) y luego `L10 baixado em 8.8 min` (L10 descargado en 8,8 min).

- **Indica siempre la película o la escena.** Si no lo haces, el programa las envía todas.
- Después de 16 clips en un día, Agnes aceptó un pedido cada 5 minutos. En ese caso, agrega `--fila` al final para enviarlos de uno en uno.

### Paso 8b. O generar los clips en Magnific (🤖, consume créditos)

Primero revisa `MOTOR` en `roteiro/gera.py`. Ahí se definen el modelo y el tamaño. Si cambiaste algo, vuelve a ejecutar `gera.py`.

```bash
python3 kit/magnific.py custo roteiro/listas/colo-magnific.json    # solo consulta el precio
python3 kit/magnific.py sobe colo                                  # sube las imágenes
python3 kit/magnific.py gera roteiro/listas/colo-magnific.json 1 --so C01   # UNA escena para revisarla primero
python3 kit/magnific.py baixa
python3 kit/magnific.py lote roteiro/listas/colo-magnific.json     # genera las demás escenas y cobra
```

**Funcionó si** la última línea es `fim | sem clipe: []` (fin | sin clip: []). El programa se salta las escenas que ya están listas o que ya enviaste. Para volver a pedir una escena que falló, usa `gera … --so C04 --de-novo`.

### Paso 9. Ver y escuchar cada clip (🧠)

```bash
python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4
```

La hoja muestra seis momentos de cada clip. Luego abre los clips uno por uno **con sonido**. Fíjate si aparece una mano de más, si desaparece un objeto, si a alguien le cambia la cara o si se oye una voz o un timbre que la historia no necesita.

- **¿El defecto aparece al final?** Reduce `dur` en el montaje. Es gratis.
- **¿El sonido estorba?** Usa `"som": false` en esa escena.
- **¿Tienes que rehacer el clip?** Cambia el texto que describe el movimiento y ejecuta `gera.py`. Luego:

| Generador | Qué quitar antes de volver a pedir el clip |
|---|---|
| Agnes | `output/agnes/C04.mp4` y `output/agnes/C04.task` |
| Magnific | `output/magnific/C04.mp4` y el elemento `"C04"` de `output/magnific/geracoes.json` |
| Magnific, si también cambiaste la imagen | quita además el elemento `"C04"` de `output/magnific/ids.json` y ejecuta `sobe C04`. Si te saltas este paso, el generador anima la imagen anterior |

Magnific cobra cada vez que vuelves a generar un clip.

### Paso 10. Montar la película (⚙️)

```bash
python3 kit/monta.py colo --motor agnes
bash kit/confere.sh output/entrega/colo-agnes.mp4
```

El programa monta la película en tramos de unos 10 segundos y procesa tres a la vez (`--juntos`). ¿Cambiaste una escena? Vuelve a ejecutarlo y solo se rehace el tramo de esa escena. Para cambiar únicamente la pista de audio, usa `--so-som`.

**Funcionó si** `confere.sh` muestra 1920×1080, un volumen cercano a −14 LUFS y pantalla negra solo donde tú querías.

### Paso 11. Mostrársela a alguien que no participó (🧠)

Invita a alguien que no haya visto el guion. Deja que vea la película sin explicarle nada de antemano. Luego pregúntale qué pasó, quién es quién y si alguna imagen contradijo la frase en pantalla. En nuestro caso, alguien que no participó en la película detectó el error más grave.

### Paso 12. Comparar los generadores (⚙️, opcional)

```bash
python3 kit/compara.py lado C04        # la misma escena de ambos generadores, lado a lado, en guia/assets/
python3 kit/compara.py mede C04        # nitidez y movimiento, solo en pantalla
```

## 5. Programación y seguimiento

No tienes que programar nada: se hace una película a la vez. Si un lote tarda mucho, deja la terminal abierta y sigue los mensajes que aparecen. Si se interrumpe, vuelve a ejecutar el mismo comando. El programa omite lo que ya está listo y solo descarga lo que ya se envió.

## 6. Si algo sale mal

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| `faltam em …/output/agnes: C02 …` | la escena no se generó o hubo un error | ejecuta `agnes.py tudo C02` o arma el montaje con `--animatico` |
| `falta a música …` | el archivo que se indica en el montaje no está en la carpeta | guarda la música en `output/musica/` con ese nombre |
| `não conheço ['X01']` | el código no aparece en `cenas.json` | ejecuta `gera.py` y revisa el código |
| `referência que ninguém desenha` | la escena hace referencia a una ficha que no existe | corrige el nombre en `FICHAS` o en la escena |
| Aparece un dibujo de la película anterior | el kit salta los archivos que ya existen | saca los PNG antiguos de `output/quadros/` |
| La película termina con nuestra frase | falta cambiar la tarjeta `UC` | ve al paso 4 |
| Volví a hacer la escena y reapareció el clip anterior | quedó guardado el registro de la generación anterior | consulta la tabla del paso 9 |
| La sala cambió de color entre dos escenas | solo se usó la ficha del lugar como referencia | envía también el dibujo de la escena anterior |
| Un dibujo revela el final | el pedido solo indicaba qué mostrar | indica también qué debe quedar fuera |
| La ropa mojada se volvió transparente | se usó una tela clara en una escena de lluvia | describe el abrigo abrochado y el tipo de tela |
| La imagen contradice la frase | quien hizo la escena ya conoce la historia | ve al paso 11 e indica en el pedido quién hace el gesto y hacia dónde mira |
| Se oye una voz o un timbre a destiempo | el sonido venía con el clip | pon `"som": false` en la escena |
| Codex avisa que se agotó la cuota | alcanzaste el límite de tu plan | espera a que se renueve la cuota y ejecuta el mismo comando |

## 7. Próximos pasos

- **Otra película:** reescribe `fio` o `ligo` de la misma manera. Sus tarjetas son `UF` y `UL`.
- **Otro idioma:** traduce las `FRASES` y la tarjeta, ejecuta `gera.py` y vuelve a hacer el montaje. Los clips son los mismos.
- **Solo los subtítulos:** pon las traducciones en `roteiro/legendas.json` y ejecuta `python3 kit/legenda.py colo en output/colo.en.srt`. YouTube acepta ese archivo.
- **Publicar:** incluye el crédito de la música en la descripción y lee los términos del generador que usaste.
