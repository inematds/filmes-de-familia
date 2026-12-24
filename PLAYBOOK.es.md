# PLAYBOOK: de una carpeta vacía a la película de tu familia

**Qué es:** el paso a paso para hacer un corto animado con tu historia. **Para quién es:** para ti, si vas a usar Claude Code o Codex y te animas a pegar comandos. Si solo quieres entender cómo funciona, consulta la [guía](https://inematds.github.io/filmes-de-familia/guia/es/).

## 1. Lo que vas a construir

Una película de hasta un minuto y medio, con imagen, sonido, música y pocas frases en pantalla. Nadie habla.

```text
 tu recuerdo
       │
 🧠 escenas, fichas y frases ──► roteiro/colo.py
       │
 ⚙️ gera.py ──► listas de trabajo
       │
 🤖 fichas ──► 🤖 dibujo inicial de cada escena ──► 🧠 tú revisas
       │
 🧠 música y tiempos ──► roteiro/corte-colo.json ──► ⚙️ ensayo con los dibujos quietos
       │
 🤖 clips: Agnes (US$ 0) o Magnific (créditos) ──► 🧠 tú miras y escuchas
       │
 ⚙️ monta.py: frases, sonido, música ──► la película ──► 🧠 alguien de afuera la ve
```

🧠 tú, con tu IA · ⚙️ programa del kit · 🤖 IA que dibuja o anima

Hay dos caminos. **Con el motor**, le das un tema y él hace todo este esquema, deteniéndose en cada etapa: es el atajo, justo después del paso 2. **A mano**, pasos 3 a 10, tú decides cada palabra.

## 2. Antes de empezar

| Qué necesitas | Cómo verificarlo | Respuesta esperada |
|---|---|---|
| Python 3 | `python3 --version` | `Python 3.12.3` (nuestra versión) |
| ffmpeg | `ffmpeg -version` | `ffmpeg version 6.1.1` (nuestra versión) |
| Codex con suscripción | `codex --version` | `codex-cli 0.179.0` (nuestra versión) |
| Un generador de video | clave de Agnes o Claude Code con el conector de Magnific | paso 2 |

**Cuánto cuesta** (medido el 22 y el 23/12/2026): las ilustraciones consumen parte de tu cupo de Codex. Con Agnes, cada clip costó US$ 0. Magnific cobró 110 créditos por segundo con MiniMax H3 y 280 con HappyWan. Verifica el costo antes de autorizar.

Volvimos a hacer los pasos marcados con ✅ en una copia limpia el 23/12/2026, sin gastar nada. En los demás pasos, la respuesta que ves viene de los registros de producción de nuestras películas.

## 3. El árbol final

```text
filmes-de-familia/
  .env                      tu clave de Agnes (nunca va a Git)
  motor/                    del tema a la película: las recetas y el programa
  roteiro/colo.py           tu historia, a mano: fichas de personaje, escenas y frases
  roteiro/corte-colo.json   orden, tiempo, sonido y música
  roteiro/listas/           hechas por gera.py
  kit/                      los programas
  output/musica/            tu música
  output/quadros/           los dibujos; en ficha/, los retratos
  output/agnes/             los clips de Agnes
  output/magnific/          los clips de Magnific
  output/montagem/          el ensayo
  output/entrega/           la película lista
  output/<nome>/            una película del motor, con todo lo suyo adentro: HISTORIA.md, quadros/, ver/, entrega/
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

**Salió bien si** `gera.py` responde `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros` (fio 18 escenas, 90 s por generar; 3 fichas; 5 letreros) y dos líneas más, y si las dos carpetas de muestra tienen las frases en PNG y siete sonidos en WAV.

### Paso 2. Preparar el generador de video (🧠)

**Agnes:** crea la clave en https://agnes-ai.com, ejecuta `cp .env.example .env` y completa `AGNES_API_KEY`. Con una basta.

**Magnific:** en Claude Code, agrega el conector `https://mcp.magnific.com` y entra a tu cuenta. No hay clave que guardar.

**Salió bien si** `git status` no muestra el `.env`.

### Atajo: del tema a la película, con el motor (🤖 hace, 🧠 aprueba)

```bash
python3 motor/filme.py novo "la mamá que esperaba en el portón" --nome mae
```

Crea ocho ideas, descarta las que se salen del tema, escribe tres completas, elige una, la critica y la reescribe. En nuestras mediciones tardó de 8 a 12 minutos. Al final, muestra las frases de la pantalla y se detiene. Lee `output/mae/HISTORIA.md`: tiene la historia escena por escena, en portugués, y las otras ideas, por si prefieres alguna de ellas.

Cada `segue` es tu sí a lo que acabas de ver, y hace solo la etapa siguiente:

| Comando | Qué hace | Qué mirar antes del próximo `segue` |
|---|---|---|
| `python3 motor/filme.py segue mae` | las fichas de personaje | `ver/fichas.jpg`: ¿es esa persona? |
| el mismo | los dibujos | `ver/quadros.jpg`: manos, rostro, lugar, y nada que cuente el final |
| el mismo | la música y el ensayo | `montagem/mae-animatico.mp4`: ¿da tiempo de leer? ¿La música sube al mismo tiempo? |
| `… segue mae --gerador agnes` | los clips | los clips, uno por uno, con sonido |
| `… segue mae` | la película | `entrega/`: el mp4 y el `LEIA.md` |

- **Cambiar una cosa:** `python3 motor/filme.py refaz mae C04 "su mano está mal"`. Sirve para escena (`C04`), ficha (`c-ana`), `cartao`, `titulo`, `musica` o `historia`. ¿Quieres una sugerencia del lector? `refaz mae historia "acepto la sugerencia de la C13"`. Lo anterior se va a `antigo/`, y solo se rehace lo que depende de eso: un dibujo nuevo pide un clip nuevo; una frase nueva, solo el montaje.
- **Deshacer:** `python3 motor/filme.py volta mae` deshace el último cambio. Los dibujos y clips de antes vuelven desde `antigo/`, sin generar ni cobrar de nuevo. Después de cada `refaz` en la historia, cuatro lectores de la IA comparan la versión anterior con la nueva, sin saber cuál es cuál, y te muestra el resultado.
- **Cuidado con las sugerencias del lector.** Siempre encuentra algo. En nuestras pruebas, aceptarlas todas dejó la película más explicada y más débil. Cambia solo lo que te moleste a ti.
- **Segunda opinión:** `python3 motor/filme.py olha mae` le pide a la IA que compare cada dibujo con la ficha y el pedido.
- **Sin el nombre del generador, se detiene en el ensayo.** En Magnific, muestra el precio y solo genera con `--creditos` igual o mayor que el total. Rehacer una escena ahí pide el precio de nuevo.
- **Sin parar:** `--direto` hace todo de corrido, con la IA revisando en tu lugar. Las dos reglas de arriba siguen valiendo.
- **Tocar a mano:** la historia vive en `output/mae/filme.json`. ¿Cambiaste el archivo? Ejecuta `segue` o `refaz`: se da cuenta de lo que dejó de valer.
- **Película más corta o más larga:** `--segundos 60`. El valor normal es 90.
- **Otra película sale distinta:** quien crea las ideas recibe la lista de tus películas y de las tres de aquí. No repite objeto ni gesto, ni el color de las tres últimas.

**Salió bien si** `python3 motor/filme.py estado` dice en qué etapa está la película y cuál es el próximo comando. ✅ Historia, pausas, ensayo y montaje funcionaron el 24/12/2026. Dibujar y animar una película nueva por este camino, todavía no.

**Cambiar la receta:** la escritura está en `motor/ideias.md`, `fiel.md`, `historia.md`, `plateia.md` y `critica.md`, en portugués. ¿La cambiaste? Prueba con tres temas bien distintos. Pídele a alguien de afuera que elija entre la versión anterior y la nueva, sin decirle cuál es cuál, y pregúntale: "¿de qué trata la película?". La respuesta tiene que ser el tema que pediste.

### Paso 3. Convertir el recuerdo en escenas, a mano (🧠)

El kit conoce tres películas: `fio`, `colo` y `ligo`. El camino más corto es reescribir una de ellas. Aquí, `colo`. Pega esto en tu IA:

```text
Lee roteiro/colo.py y roteiro/gera.py. Te voy a contar quién me cuidó, un gesto de esa persona y lo que
la familia debe sentir al final. Pregunta lo que falte, una pregunta a la vez. Después reescribe
roteiro/colo.py con MI historia, sin dejar nada de la anterior: estilo, fichas, escenas y frases.
Reglas: nadie habla; un objeto de color vivo vuelve a lo largo de toda la historia; cada escena tiene un solo movimiento;
como máximo una frase corta por escena; la frase nunca describe lo que ya se ve. Muestra el guion en
español, escena por escena, antes de grabar. No dibujes nada todavía.
```

El archivo tiene siempre estas seis partes. Este ejemplo, con tres escenas, funciona:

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
DERIVA = {}                      # {"c-rosa30": ["c-rosa80"]}: esta ficha sale de aquella (la misma persona, a otra edad)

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

- **El código de ficha lleva guion** (`c-casa`); el código de escena no lleva (`C01`) y no empieza con `U`.
- **Una escena sin referencia** (`[]`) usa la ficha que termina en `casa`: es el lugar de la película.
- **Los pedidos van en inglés.** Así hicimos las tres. Las frases de la pantalla quedan en tu idioma.
- **Frase larga:** `|` la parte en dos líneas. Si tapa a alguien, un 4.º valor cambia la altura: `("C01", .7, "Texto.", 330)`. ¿Escena demasiado clara? Un 5.º valor oscurece detrás de la letra: `("C01", .7, "Texto.", None, 2.6)`.

**Salió bien si** te emocionas leyendo el guion, antes de que exista cualquier imagen.

### Paso 4. Cambiar la tarjeta final y generar las listas (⚙️) ✅

La tarjeta del final es el ítem `UC` de `CARTAO`, en `kit/telas.py`. Cambia la frase, el título, el color y el crédito de la música. Cambia también la firma `um filme do inema.club` (una película de inema.club), en el mismo archivo. **Sin eso, tu película termina con la frase y la firma de la nuestra.** Después:

```bash
rm -f roteiro/listas/colo-*.json      # sin esto, quedan listas de la película anterior
python3 roteiro/gera.py
python3 kit/telas.py amostra output/amostra-telas
```

**Salió bien si** la línea de `colo` tiene tus números. En el ejemplo: `colo 3 cenas, 15 s a gerar; 3 fichas; 2 letreiros` (colo 3 escenas, 15 s por generar; 3 fichas; 2 letreros). Abre `output/amostra-telas/UC.png`: la frase, el título, la firma y el crédito tienen que ser los tuyos. Si una frase no cabe en la pantalla, el programa se detiene y avisa.

### Paso 5. Dibujar las fichas (🤖 dibuja, 🧠 revisa)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4
```

El `4` es cuántas imágenes se hacen al mismo tiempo. La mitad de las nuestras salió en hasta 84 segundos; la más lenta tardó 177.

**Revisa:** ¿es esa persona? El pelo, la marca del rostro, la edad. Para rehacer, cambia el texto de la ficha, ejecuta `gera.py`, borra el PNG en `output/quadros/ficha/` y ejecuta el lote de nuevo. Lo que ya existe se salta.

### Paso 6. Dibujar el comienzo de cada escena (🤖 dibuja, 🧠 revisa)

```bash
python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4
python3 kit/grade.py output/colo.jpg 4 480 output/quadros/C*.png
```

Abre `output/colo.jpg` y mira una por una:

- ¿el rostro y la ropa son los mismos de la ficha?
- ¿la sala, la calle y la luz siguen iguales de una escena a la otra?
- ¿cada mano sostiene lo que debía sostener?
- ¿alguna imagen cuenta el final antes de tiempo?

**¿El mismo lugar en dos escenas?** Pon el código de la primera en las referencias de la segunda, como el `C01` dentro de la `C03` del ejemplo. **Este es el paso más barato para corregir.** Después de él, cada error cuesta también un clip.

### Paso 7. Elegir la música y ajustar los tiempos (🧠 decide, ⚙️ monta) ✅

Elige una música que puedas usar y guárdala en `output/musica/`. Las nuestras son de Scott Buckley, con licencia CC-BY 4.0: uso libre, con crédito.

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
| `dur`, `de` | cuántos segundos queda la escena en pantalla, y desde qué segundo del clip |
| `funde`, `entra_preto` | se mezcla con la escena anterior, o empieza en negro (segundos) |
| `amb` | sonido de reserva, si el clip viene casi mudo: `vento`, `mar`, `chuva` o `tempestade` |
| `alvo` | volumen medio del sonido de la escena, en dB. Más cerca de cero, más fuerte |
| `"som": false` | apaga el sonido del clip. `"som": ["magnific"]` deja el sonido solo en la versión de ese generador |
| `"de@agnes"` | cambia un campo solo para un generador |
| `musicas` | tramo de la música: `de` (segundo de la música), `ini` (segundo de la película), `dur`, entrada y salida |

Mira el ritmo con los dibujos quietos, sin gastar en clips:

```bash
python3 kit/monta.py colo --animatico
```

Sale en `output/montagem/colo-animatico.mp4`. **Salió bien si** las frases dan tiempo de leer y el giro de la historia cae junto con el giro de la música.

### Paso 8a. Hacer los clips en Agnes (🤖, US$ 0 por clip en diciembre de 2026)

```bash
python3 kit/agnes.py tudo colo
```

Respuesta, como en nuestros registros: `C02 enviado 5s AGNES_API_KEY tentativa 1` (C02 enviado 5 s AGNES_API_KEY intento 1), después `L10 baixado em 8.8 min` (L10 descargado en 8,8 min).

- **Di siempre la película o la escena.** Sin eso, las envía todas.
- Después de 16 clips en el día, Agnes aceptó un pedido cada 5 minutos. Ahí usa `--fila` al final: uno a la vez.

### Paso 8b. O hacer los clips en Magnific (🤖, gasta créditos)

Antes, revisa `MOTOR` en `roteiro/gera.py`: es el modelo y el tamaño. ¿Lo cambiaste? Ejecuta `gera.py` de nuevo.

```bash
python3 kit/magnific.py custo roteiro/listas/colo-magnific.json    # solo pregunta el precio
python3 kit/magnific.py sobe colo                                  # envía los dibujos
python3 kit/magnific.py gera roteiro/listas/colo-magnific.json 1 --so C01   # UNA escena, para ver antes
python3 kit/magnific.py baixa
python3 kit/magnific.py lote roteiro/listas/colo-magnific.json     # el resto: genera y cobra
```

**Salió bien si** la última línea es `fim | sem clipe: []` (fin | sin clip: []). Una escena lista o ya enviada no se pide de nuevo. Una escena que falló solo vuelve con `gera … --so C04 --de-novo`. Un pedido que vuelve sin respuesta se repite hasta 4 veces, y puede que uno de ellos se haya cobrado: para que nunca repita solo, agrega `--uma-vez`. El motor siempre lo usa así.

### Paso 9. Mirar y escuchar cada clip (🧠)

```bash
python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4
```

La hoja muestra seis momentos de cada clip. Después abre los clips, uno por uno, **con sonido**. Busca una mano de más, un objeto que desaparece, gente que cambia de rostro, una voz o un timbre que la historia no pide.

- **¿El defecto está al final?** Acorta `dur` en el montaje. Es gratis.
- **¿El sonido molesta?** `"som": false` en esa escena.
- **¿Hay que rehacer?** Cambia el texto del movimiento y ejecuta `gera.py`. Después:

| Generador | Qué quitar del camino antes de pedir de nuevo |
|---|---|
| Agnes | `output/agnes/C04.mp4` y `output/agnes/C04.task` |
| Magnific | `output/magnific/C04.mp4` y el ítem `"C04"` de `output/magnific/geracoes.json` |
| Magnific, si el dibujo también cambió | además, el ítem `"C04"` de `output/magnific/ids.json`, y ejecuta `sobe C04`. Sin esto, anima el dibujo anterior |

En Magnific, cada vez que rehaces es un cobro nuevo.

### Paso 10. Montar la película (⚙️)

```bash
python3 kit/monta.py colo --motor agnes
bash kit/confere.sh output/entrega/colo-agnes.mp4
```

La película se monta en pedazos de unos 10 segundos, tres al mismo tiempo (`--juntos`). ¿Tocaste una escena? Ejecuta de nuevo: solo se rehace su pedazo. Para cambiar solo la banda sonora, `--so-som`.

**Salió bien si** `confere.sh` muestra 1920×1080, volumen cerca de −14 LUFS y pantalla negra solo donde tú quisiste.

### Paso 11. Mostrársela a alguien que no participó (🧠)

Llama a una persona que no haya visto el guion. No expliques nada antes. Pregunta: ¿qué pasó? ¿Quién es quién? ¿Alguna imagen contradijo la frase de la pantalla? En nuestro caso, el error más serio lo vio alguien que no hizo la película.

### Paso 12. Comparar los generadores (⚙️, opcional)

```bash
python3 kit/compara.py lado C04        # la misma escena en los dos, lado a lado, en guia/assets/
python3 kit/compara.py mede C04        # nitidez y movimiento, solo en pantalla
```

## 5. Programación y seguimiento

No tienes que programar nada: se hace una película a la vez. Si un lote tarda mucho, deja la terminal abierta y sigue los mensajes que aparecen. Si se interrumpe, vuelve a ejecutar el mismo comando. El programa omite lo que ya está listo y solo descarga lo que ya se envió.

## 6. Cuando algo sale mal

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| `faltam em …/output/agnes: C02 …` (faltan en …/output/agnes: C02 …) | la escena no se generó, o falló | ejecuta `agnes.py tudo C02`, o arma el montaje con `--animatico` |
| `falta a música …` (falta la música …) | el archivo que menciona el corte no está en la carpeta | guarda la música en `output/musica/` con ese nombre |
| `não conheço ['X01']` (no conozco ['X01']) | un código que no está en `cenas.json` | ejecuta `gera.py` y revisa el código |
| `referência que ninguém desenha` (referencia que nadie dibuja) | la escena menciona una ficha que no existe | corrige el nombre en `FICHAS` o en la escena |
| Aparece un dibujo de la película anterior | el kit se salta lo que ya existe | saca los PNG viejos de `output/quadros/` |
| La película termina con nuestra frase | no se cambió la tarjeta `UC` | paso 4 |
| Rehíce la escena y volvió el clip viejo | quedó el registro de la generación | tabla del paso 9 |
| La sala cambió de color entre dos escenas | solo se envió la ficha del lugar como referencia | envía también el dibujo de la escena anterior |
| Un dibujo revela el final | el pedido solo decía qué mostrar | escribe también lo que no puede aparecer |
| La ropa mojada quedó transparente | tela clara en una escena de lluvia | describe un abrigo cerrado y la tela |
| La imagen contradice la frase | quien la hizo ya conoce la historia | paso 11, y di en el pedido quién hace el gesto y hacia dónde mira |
| Voz o timbre a destiempo | el sonido vino con el clip | `"som": false` en la escena |
| Codex avisa que se acabó el cupo | límite de tu plan | espera a que vuelva y ejecuta el mismo comando |
| `PAREI: … sem cota até …` (ME DETUVE: … sin cupo hasta …) | lo mismo, en el motor | ejecuta `segue <nome>` después de la hora indicada: continúa en la misma etapa |
| `PAREI, falta a sua autorização` (ME DETUVE, falta tu autorización) | falta indicar el generador o aprobar el precio | el mismo mensaje trae el comando |
| `falta a música … em …` (falta la música … en …) | la música elegida no está en la biblioteca | descárgala de la dirección indicada y guárdala en `output/musica/` con ese nombre |
| `já há uma etapa rodando` (ya hay una etapa en marcha) | otra terminal está trabajando en esta película | espera a que termine |
| `a resposta ainda veio com erro` (la respuesta volvió a llegar con error) | la IA de texto se equivocó de formato tres veces | ejecútalo de nuevo; la respuesta sin procesar queda en `cru/` |

## 7. Próximos pasos

- **Otra película:** `python3 motor/filme.py novo "outro assunto"`. A mano, reescribe `fio` o `ligo` de la misma forma: sus tarjetas son `UF` y `UL`.
- **Otro idioma:** pon las frases en `roteiro/legendas.json` y el título y los rótulos de la tarjeta en `roteiro/idiomas.json`, y ejecuta `python3 kit/monta.py colo --motor agnes --idioma es`. Los clips y la música son los mismos; una frase larga se parte sola en dos líneas. El inglés y el español de las tres películas ya vienen incluidos.
- **Solo los subtítulos:** pon las traducciones en `roteiro/legendas.json` y ejecuta `python3 kit/legenda.py colo en output/colo.en.srt`. YouTube acepta ese archivo.
- **Publicar:** pon el crédito de la música en la descripción y lee los términos del generador que usaste.
