# Filmes de Família

[![Filmes de Família: cuenta la historia de quien te cuidó](guia/assets/banner-es.jpg)](https://inematds.github.io/filmes-de-familia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**Filmes de Família son tres cortos animados hechos con IA y el kit que se usó para crearlos.** Es para ti si guardas
la historia de alguien que cuidó de la familia y nunca has editado un video. Tú cuentas la historia y apruebas cada etapa.
La IA escribe las escenas, dibuja y anima. Los programas de este repositorio agregan las frases, los sonidos y la música,
y montan la película. Aquí encuentras las instrucciones para generar cada escena, el montaje, cuánto costó y qué salió mal.
Necesitas una suscripción a Codex y un generador de video.

## 📖 Guía de uso

Guía completa con las tres películas, imágenes de cada etapa y una comparación de los generadores: **https://inematds.github.io/filmes-de-familia/guia/es/**

- Crea tu película desde cero, empezando con una carpeta vacía: [PLAYBOOK.md](PLAYBOOK.es.md)
- Las escenas de nuestras películas: [roteiro/](roteiro/) (revela el final de las tres)
- Todas las mediciones: [docs/DADOS.md](docs/DADOS.md) (en portugués; también revela el final)

## Para empezar sin programar

En la [aplicación de ChatGPT](https://developers.openai.com/codex/app) (página en inglés) para computadora, abre una carpeta vacía y elige **Codex** en la barra lateral. Si usas la [aplicación de Claude](https://code.claude.com/docs/en/desktop-quickstart) (página en inglés), abre la pestaña **Code** y elige la carpeta. Completa las tres líneas y pega este texto:

```text
Lee el repositorio https://github.com/inematds/filmes-de-familia: el README, el PLAYBOOK y la carpeta roteiro. Explícame en palabras simples qué hace el kit, qué necesito y cuánto cuesta. No instales nada, no crees ninguna cuenta y no gastes nada hasta que te dé permiso.

Quién me cuidó: (escribe aquí)
Un gesto que esa persona hacía siempre: (escribe aquí)
Lo que quiero que sienta mi familia al final: (escribe aquí)

Si te falta algo para contar la historia, hazme una pregunta a la vez.

Haz una etapa a la vez y espera mi aprobación en cada una:
1. La historia en escenas, con las frases que aparecen en pantalla y sin diálogos.
2. La ficha de cada personaje y de cada lugar, a partir de mi descripción.
3. El dibujo inicial de cada escena.
4. La música, con licencia de uso, y una versión de prueba de la película con los dibujos fijos.
5. Los clips, empezando por el generador de US$ 0.
6. Las frases y los sonidos que falten.
7. El montaje.

Antes de gastar, dime qué servicio vas a usar, en qué cantidad y cuál es el precio total. Espera mi aprobación. Esto también vale si vas a intentarlo de nuevo.

Revisa cada dibujo y cada clip antes de mostrármelos. Al final, entrégame la película, el crédito de la música y la lista de lo que salió mal.
```

La IA lee este repositorio, te explica cómo funciona el kit y te pide permiso antes de instalar algo o gastar dinero. Tú respondes y das tu aprobación.

## Las tres películas

| | O Fio Vermelho (El hilo rojo) | No Colo (En brazos) | Depois Eu Ligo (Después lo llamo) |
|---|---|---|---|
| De quién trata | una nieta cuenta la historia de su abuela | un hijo cuenta la historia de su mamá | una hija cuenta la historia de su papá |
| Cómo empieza | "Hoje a vovó esqueceu o meu nome." (Hoy mi abuela olvidó mi nombre.) | "Minha mãe queria ver o mar mais uma vez." (Mi mamá quería ver el mar una vez más.) | "Todo domingo meu pai espera o telefone tocar." (Todos los domingos mi papá espera que suene el teléfono.) |
| El color que cuenta la historia | rojo, el de la lana | amarillo, el de la mantita | azul, el del teléfono |
| Duración | 84 s, 18 escenas | 93 s, 19 escenas | 96 s, 21 escenas |
| Versiones | una en Magnific | dos, en Agnes y Magnific | dos, en Agnes y Magnific |

En las películas nadie habla. Las imágenes, unas pocas frases en pantalla y la música lo cuentan todo.

## Cuánto costó

Medición del 22 y el 23/12/2026. Los precios de los servicios cambian. Revísalos antes de autorizar.

| Concepto | Costo |
|---|---|
| Historia, escenas y montaje | Cuota de uso de la suscripción de Claude o Codex |
| Dibujos: 12 fichas de personaje y 40 cuadros en las dos últimas películas, más 7 dibujos que se volvieron a hacer | Cuota de uso de la suscripción de Codex. La mitad estuvo lista en 84 s o menos |
| Clips en Agnes, 1280×720 | US$ 0 por clip. Después de 16 clips en el día, acepta un pedido cada 5 minutos |
| Clips en Magnific, MiniMax H3, 2560×1440 | 110 créditos por segundo. No Colo (En brazos) costó 11 990 créditos, incluida una escena que se volvió a hacer. Depois Eu Ligo (Después lo llamo) costó 12 320 créditos |
| Clips en Magnific, HappyWan, 1080p | 280 créditos por segundo. Para O Fio Vermelho (El hilo rojo) se generaron 90 s por 25 200 créditos |
| Música | US$ 0. Es obligatorio dar crédito al autor |

El cálculo no incluye el precio de las suscripciones.

## Lo que no hace

- **No sale bien al primer intento.** Tuvimos que rehacer dibujos y clips. Reserva tiempo para revisar todo.
- **No copia la cara de nadie.** El personaje se crea a partir de una descripción. No hicimos pruebas con fotos de personas reales.
- **No garantiza precios ni plazos.** Cada generador tiene su propia fila de espera, límites de uso y tarifas.
- **No se encarga de los derechos.** Lee los términos de cada generador antes de publicar o vender tu película.

## Qué incluye el kit

Este kit te ayuda a convertir la historia de quien te cuidó en un corto animado. La IA dibuja y anima, y tú das el visto bueno en cada etapa. Para eso, recibes lo siguiente:

**Las piezas para armar la película**

- **[Guiones de las tres películas](roteiro)**: incluye fichas, escenas y frases para que las cambies por las tuyas, y un programa que las convierte en listas de trabajo. Revela el final de las películas.
- **[Dibujante](kit/imagem.py)**: le pide a Codex las fichas de las personas y los lugares, y el dibujo inicial de cada escena. Se salta lo que ya está listo.
- **[Clips en Agnes](kit/agnes.py)**: envía cada dibujo con las instrucciones de movimiento y descarga el clip. El 22/12/2026 costó US$ 0 por clip.
- **[Clips en Magnific](kit/magnific.py)**: consulta el precio en créditos y, cuando le das el visto bueno, usa Claude Code para solicitar y descargar los clips de pago.
- **[Frases en pantalla y tarjeta final](kit/telas.py)**: pone las frases en pantalla y crea la tarjeta final. Si una frase no cabe, se detiene y te avisa.
- **[Pista de audio](kit/som.py)**: combina la música que elegiste con el sonido de las escenas, ajusta los volúmenes y crea sonidos como los de la lluvia, el mar y el viento.
- **[Programa de montaje](kit/monta.py)**: junta los clips, las frases y el audio para armar la película. También prepara una vista previa con los dibujos fijos antes de que se animen.

**Qué más incluye**

- **[Revisión](kit/folha.py)**: reúne varios momentos de cada clip en una sola imagen para que los revises. Otras piezas reúnen los dibujos y toman medidas de la película terminada.
- **[Subtítulos en otro idioma](kit/legenda.py)**: crea el archivo de subtítulos y sincroniza cada frase con el momento en que aparece en pantalla. Ya incluye las traducciones al inglés y al español de las tres películas.
- **[Comparador de generadores](kit/compara.py)**: pone lado a lado las versiones de la misma escena hechas en Agnes y Magnific y mide la nitidez y el movimiento. Necesita que los dos clips estén listos.
- **[Playbook](PLAYBOOK.es.md)**: te guía desde una carpeta vacía hasta la película terminada, con un ejemplo de tres escenas y una tabla que te dice qué hacer si algo sale mal.
- **[Registro de costos, tiempos y errores (en portugués)](docs/DADOS.md)**: muestra cuánto costó, cuánto tardó y qué salió mal, con datos del 22 y 23 de diciembre de 2026. Revela el final de las películas.

---

## Instalación técnica

### Requisitos previos

| Qué necesitas | Para qué sirve | Dónde lo probamos |
|---|---|---|
| Python con OpenCV, NumPy y Pillow | textos en pantalla, sonido y montaje | Python 3.12, OpenCV 5.0, NumPy 2.4, Pillow 10.2, en Linux |
| ffmpeg | leer los clips y guardar la película | 6.1 |
| Codex con suscripción (el plan gratuito de ChatGPT no incluye la generación de imágenes en Codex) | dibujar fichas de personaje y fotogramas | codex-cli 0.179 |
| Clave de Agnes **o** Claude Code con el conector de Magnific | generar los clips | diciembre de 2026 |

El montaje no requiere una tarjeta gráfica.

### Descargar y preparar

```bash
git clone https://github.com/inematds/filmes-de-familia
cd filmes-de-familia
python3 -m venv .venv && . .venv/bin/activate
pip install opencv-python-headless numpy pillow
cp .env.example .env                 # solo para Agnes: completa AGNES_API_KEY
mkdir -p output/musica
```

- **Agnes:** crea una clave en https://agnes-ai.com y ponla en `.env`. Con una basta. El archivo `.env` nunca se sube a Git.
- **Magnific:** no requiere clave. En Claude Code, agrega el conector `https://mcp.magnific.com` e inicia sesión en tu cuenta.
- **Música:** descarga las pistas de https://www.scottbuckley.com.au y guárdalas en `output/musica/` con estos nombres:
  `within-our-nature.mp3` (O Fio Vermelho (El hilo rojo)), `with-these-hands.mp3` (No Colo (En brazos)) y `chasing-daylight.mp3` (Depois Eu Ligo (Después lo llamo)).

Todo lo que genera el kit se guarda en `output/`. Para usar otra carpeta, ejecuta `export FILMES_SAIDA=/caminho/da/pasta`.

### Comprobar la instalación sin gastar nada

```bash
python3 roteiro/gera.py                              # guarda las escenas y las listas de dibujos
python3 kit/telas.py amostra output/amostra-telas    # todas las frases y las tarjetas finales, en PNG
python3 kit/som.py amostra output/amostra-som        # siete sonidos generados por código, en WAV
```

El primer comando muestra `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros` (fio: 18 escenas, 90 s por generar, 3 fichas de personaje y 5 textos en pantalla). Luego muestra los mismos datos para `colo` y `ligo`.

### Dónde cambiar el modelo

| Etapa | Dónde |
|---|---|
| Dibujos | `model`, en la configuración de tu Codex |
| Clips en Agnes | `kit/agnes.py`, en el código |
| Clips en Magnific | `MOTOR`, en `roteiro/gera.py` (modelo y tamaño de cada película) |
| Archivo que llama a Magnific | `kit/magnific.py`, en el código. Usa la cuota de tu Claude Code |

### Archivos

```text
roteiro/            fio.py, colo.py, ligo.py: una película por archivo
  gera.py           convierte los tres archivos en escenas guardadas en cenas.json y listas guardadas en listas/
  corte-*.json      orden, duración, sonido y música de cada película
  legendas.json     las frases de las tres películas, en inglés y español
kit/imagem.py       genera los dibujos con Codex
kit/agnes.py        clips a US$ 0
kit/magnific.py     clips que se pagan con créditos
kit/telas.py        frases y tarjetas finales
kit/som.py          música, sonido de las escenas y sonidos generados por código
kit/monta.py        arma el montaje de la película
kit/grade.py, folha.py, tira.py    hojas para revisar dibujos y clips
kit/confere.sh      duración, tamaño, volumen y pantalla negra en la película terminada
kit/legenda.py      subtítulos en otro idioma para YouTube (.srt) o para un sitio web (.vtt)
kit/compara.py      la misma escena en los dos generadores, lado a lado
docs/DADOS.md       costos, tiempos y errores registrados
FALHAS.md           qué falló y cuál fue la corrección más pequeña
output/             lo que genera el kit (fuera de Git)
```

## El proceso, de principio a fin

🧠 tú, con la IA · ⚙️ programa · 🤖 IA generativa. El ejemplo usa No Colo (En brazos) (`colo`).

| # | Quién | Qué pasa | Comando |
|---|---|---|---|
| 1 | 🧠 | La historia se convierte en escenas, fichas de personaje y frases | edita `roteiro/colo.py` |
| 2 | ⚙️ | Las escenas se convierten en listas de trabajo | `python3 roteiro/gera.py` |
| 3 | 🤖 | Se crea una imagen de cada persona y lugar | `python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4` |
| 4 | 🤖 | Se crea el dibujo inicial de cada escena | `python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4` |
| 5 | 🧠 | Revisa todo y vuelve a hacer lo que salió mal | `python3 kit/grade.py output/colo.jpg 5 480 output/quadros/C*.png` |
| 6 | 🧠 ⚙️ | Ajusta el ritmo a la música con los dibujos estáticos | edita `roteiro/corte-colo.json` y ejecuta `python3 kit/monta.py colo --animatico` |
| 7a | 🤖 | Genera los clips en Agnes | `python3 kit/agnes.py tudo colo` |
| 7b | 🤖 | O usa Magnific: consulta el precio, envía los dibujos y genera los clips | `python3 kit/magnific.py custo roteiro/listas/colo-magnific.json`, luego `sobe colo` y `lote roteiro/listas/colo-magnific.json` |
| 8 | 🧠 | Mira y escucha cada clip | `python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4` |
| 9 | ⚙️ | Haz el montaje | `python3 kit/monta.py colo --motor agnes` |
| 10 | ⚙️ 🧠 | Revisa los números y muéstrale el video a alguien que no participó | `bash kit/confere.sh output/entrega/colo-agnes.mp4` |

- **El paso 7b consume créditos.** El comando `custo` solo consulta el precio. El comando `lote` genera los clips y cobra.
- **El programa se salta lo que ya está listo o ya se envió.** Para rehacer una escena, también tienes que borrar su registro. La tabla está en el
  [paso 9 del PLAYBOOK](PLAYBOOK.es.md). En Magnific, para volver a generar una escena que falló, usa `--de-novo`. Cada intento se cobra.
- **En Agnes, indica siempre la película o la escena.** Si no lo haces, se envían todas las escenas.
- **Cuando llegues al límite diario de Agnes,** usa `python3 kit/agnes.py tudo colo --fila` para enviar un pedido a la vez.
- **¿Cambiaste una escena?** Ejecuta `monta.py` otra vez. Solo se vuelve a montar el fragmento de esa escena. Para cambiar solo la música, usa `--so-som`.

## Cómo cambiar la historia por la tuya

El kit incluye tres películas: `fio`, `colo` y `ligo`. Lo más rápido es reescribir una de ellas. El
[PLAYBOOK](PLAYBOOK.es.md) explica cada paso. Resumen para `colo`:

1. Reescribe `roteiro/colo.py` con tu estilo, tus fichas de personaje, tus escenas y tus frases.
2. Borra las listas anteriores de `colo` (`roteiro/listas/colo-*`) y ejecuta `python3 roteiro/gera.py`.
3. Reescribe `roteiro/corte-colo.json` con tus escenas y tu música.
4. Cambia la tarjeta final en `kit/telas.py`. Edita la frase, el título y el crédito de la música en el elemento `UC` de `CARTAO`. Cambia también la firma
   `um filme do inema.club` (una película de inema.club).
5. Empieza con la carpeta `output/` vacía. El kit se salta los archivos que ya existen, así que una ilustración antigua podría aparecer en tu película.

## Licencia y créditos

- **Código:** MIT. **Películas e imágenes:** INEMA.CLUB. Consulta [LICENSE](LICENSE).
- **Fuente Sora:** SIL Open Font License.
- **Música** (si la usas, debes dar crédito):
  - 'Within Our Nature' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'With These Hands' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'Chasing Daylight' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
