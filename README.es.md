# Filmes de Família

[![Filmes de Família: cuenta la historia de quien te cuidó](guia/assets/banner-es.jpg)](https://inematds.github.io/filmes-de-familia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**Filmes de Família son dieciséis cortos de animación hechos con IA, el kit que hizo los tres primeros y un motor que hace el siguiente: tú
le das un tema y él lo lleva hasta la película.** Sirve para quien guarda la historia de alguien que cuidó de la familia y nunca editó
un video. Tú das el tema, o cuentas el recuerdo, y apruebas cada etapa. La IA escribe las escenas, dibuja y anima; los
programas de este repositorio ponen las frases, los sonidos y la música y arman la película. Aquí están la instrucción de cada escena, el
montaje, cuánto costó y lo que salió mal. Necesitas Claude Code y Codex, con suscripción, y un generador de video.

**El motor es nuevo.** Ya escribió historias y ya dibujó, animó y armó películas con historias que estaban escritas. Las dos mitades
todavía no han funcionado juntas, desde el tema hasta la película terminada.

## 📖 Guía de uso

Guía completa, con las dieciséis películas, los cinco formatos, imágenes de cada etapa y la comparación de los generadores: **https://inematds.github.io/filmes-de-familia/guia/es/**

🎬 En YouTube: [O Fio Vermelho (El hilo rojo)](https://www.youtube.com/watch?v=_GUpmGKIqK4) · [No Colo (En brazos), versión Magnific](https://www.youtube.com/watch?v=lvQNP7lmEl8) · [No Colo (En brazos), versión Agnes](https://www.youtube.com/watch?v=QHbw5YI_qMA) · [Depois Eu Ligo (Después lo llamo), versión Magnific](https://www.youtube.com/watch?v=k2jby5s4S34) · [Depois Eu Ligo (Después lo llamo), versión Agnes](https://www.youtube.com/watch?v=PwbOUBr_giU) · [Falta Uma (Falta una), versión muñecos](https://www.youtube.com/watch?v=9jri_jlFlUI) (en portugués) · [Falta Uma (Falta una), versión Agnes](https://www.youtube.com/watch?v=qyLG3DtuBek) (en portugués) · [O Primeiro Pão (El primer pan), versión muñecos](https://www.youtube.com/watch?v=Z8rY-KsYOQw) (en portugués) · [O Primeiro Pão (El primer pan), versión Agnes](https://www.youtube.com/watch?v=DNSHClh6MFo) (en portugués) · [O Coração do Alemão (El corazón del Alemán)](https://www.youtube.com/watch?v=8LL7Mdb39b0) (en portugués) · [O Coração do Alemão, versão longa (El corazón del Alemán, versión larga)](https://www.youtube.com/watch?v=gXxPiOOX9QU) (en portugués) · [Seis Degraus (Seis escalones)](https://www.youtube.com/watch?v=G9wJgdTo0lo) (en portugués) · [A Tela Preta (La pantalla negra)](https://www.youtube.com/watch?v=Lw_j9W8bCAk) (en portugués) · [Duas Janelas (Dos ventanas)](https://www.youtube.com/watch?v=MVwIloxinYM) (en portugués) · [Hoje Eu Janto em Casa (Hoy ceno en casa)](https://www.youtube.com/watch?v=KEGDN9bJg6Q) (en portugués) · [A Chave (La llave)](https://www.youtube.com/watch?v=hu_U1kWYY4E) (en portugués) · [De Dia (De día)](https://www.youtube.com/watch?v=LgsWcUKHH_Q) (en portugués) · [Duas Batidinhas (Dos palmaditas)](https://www.youtube.com/watch?v=S27DlLHsCYM) (en portugués) · [Ela Sabe (Ella sabe)](https://www.youtube.com/watch?v=2BwUdKmakKE) (en portugués) · [O Pontinho Vermelho (El puntito rojo)](https://www.youtube.com/watch?v=vRaMkJtJGc8) (en portugués) · [O Último Bolo (El último pastel)](https://www.youtube.com/watch?v=AIu7OTpzgBQ) (en portugués)

- Crea tu película desde cero, empezando con una carpeta vacía: [PLAYBOOK.md](PLAYBOOK.es.md)
- Las escenas de las tres primeras películas: [roteiro/](roteiro/) (cuenta el final de las tres)
- Todas las mediciones: [docs/DADOS.md](docs/DADOS.md) (en portugués; también revela el final)

## Para empezar sin programar

En la [aplicación de Claude](https://claude.com/download) para computadora, abre la pestaña **Code** y elige una carpeta vacía. Los dibujos
salen de Codex, de tu cuenta de ChatGPT: la IA te ayuda a conectar uno con el otro. ¿Solo tienes ChatGPT? En
[su aplicación](https://chatgpt.com/download/), abre la carpeta y elige **Codex** en la barra lateral; por ese camino, escribir la
historia todavía no se ha probado. Completa la línea del tema y pega:

```text
Lee el repositorio https://github.com/inematds/filmes-de-familia: el README y el archivo skills/filme-de-familia/SKILL.md. Explica en lenguaje sencillo qué hace el motor, qué necesito tener y cuánto cuesta. No instales, no crees cuentas y no gastes nada antes de mi sí.

El tema de mi película, o el recuerdo que quiero contar: (escribe aquí)

Después de mi sí, sigue el SKILL.md. Haz una etapa a la vez, muéstrame el resultado y espera mi sí en cada una: la historia, las fichas de las personas y de los lugares, los dibujos, el ensayo con la música, los clips y la película.

Antes de cualquier gasto, dime el servicio, la cantidad y el precio total, y espera mi sí. También vale para los nuevos intentos.

Al final, entrégame la película, el crédito de la música y la lista de lo que salió mal.
```

La IA lee este repositorio, te lo explica y pregunta antes de instalar o gastar. Tú respondes y apruebas.

## Sin ningún generador: el motor 100% Claude

Hay un segundo motor en este repositorio, que no usa generador de imagen, de video ni de música. Claude escribe la historia, los muñecos de fieltro, la animación y la banda sonora en código, y Blender, gratis, dibuja: [motor-claude/](motor-claude/README.md) (en portugués).

## Del tema a la película, con el motor

```bash
python3 motor/filme.py novo "el abuelo que lo arreglaba todo"
```

En 8 a 12 minutos crea ocho ideas, descarta las que se salen del tema, escribe tres completas, elige una, la critica y la reescribe. Te muestra la historia, en
portugués, y se detiene. Un ejemplo del 24/12/2026: le dimos "el perro que envejeció junto con el niño" y nos devolvió
"A Lanterna do Faísca (La linterna de Faísca)", que empieza así en la pantalla: *O nosso banheiro era no quintal. / Eu tinha medo de ir sozinho. / O Faísca só
saía dali comigo.* (*Nuestro baño estaba en el patio. / Me daba miedo ir solo. / Faísca solo se iba de ahí conmigo.*) De ahí en adelante es una etapa a la vez, y nada avanza sin ti:

| Tú escribes | Él hace y te muestra |
|---|---|
| `segue <nome>` | el retrato de cada persona y de cada lugar |
| `segue <nome>` | el dibujo inicial de cada escena |
| `segue <nome>` | el ensayo: dibujos fijos, frases y música, con la música subiendo en el momento justo |
| `segue <nome> --gerador agnes` | los clips, en el generador que **tú** digas |
| `segue <nome>` | la película montada, el crédito de la música y la lista de lo que salió mal |

Todos los comandos empiezan con `python3 motor/filme.py`. ¿Algo no te gustó? `refaz <nome> C04 "la mano está mal"`,
`refaz <nome> cartao "la frase que yo quiero"` o `refaz <nome> historia "quiero esta: O portão"` (las otras ideas vienen al final de la historia): solo se vuelve a hacer lo que cambió. ¿Te arrepentiste? `volta <nome>` deshace el último cambio y
trae de vuelta los dibujos y clips de antes, sin generar ni cobrar de nuevo. `estado` te dice dónde quedó cada película.

- **Sin el nombre del generador, se detiene en el ensayo.** No elige por ti y no cambia de servicio por su cuenta.
- **En Magnific, te muestra el precio y se detiene.** Solo genera con `--creditos` igual o mayor que el total.
- **¿Se acabó el cupo de Codex?** Te dice hasta cuándo y, después, sigue desde donde quedó.
- **¿Quieres ir directo?** `--direto` no se detiene entre las etapas: la IA revisa en tu lugar. Las tres reglas de arriba siguen valiendo.
- **Escribe en portugués de Brasil.** Para otro idioma, traduce las frases en `filme.json` antes del ensayo.
- **Nunca publica.**

**Lo que ya funcionó, al 24 de diciembre de 2026:** la historia, las paradas, el ensayo y el montaje. Con historias ya escritas, también el dibujo y los
clips de tres películas: O Coração do Alemão (El corazón del Alemán), Falta Uma (Falta una) y O Primeiro Pão (El primer pan). **Lo que todavía no ha funcionado:** todo de una vez, desde el tema hasta la película.

## Las tres primeras películas

| | O Fio Vermelho (El hilo rojo) | No Colo (En brazos) | Depois Eu Ligo (Después lo llamo) |
|---|---|---|---|
| De quién trata | una nieta cuenta la historia de su abuela | un hijo cuenta la historia de su mamá | una hija cuenta la historia de su papá |
| Cómo empieza | "Hoje a vovó esqueceu o meu nome." (Hoy mi abuela olvidó mi nombre.) | "Minha mãe queria ver o mar mais uma vez." (Mi mamá quería ver el mar una vez más.) | "Todo domingo meu pai espera o telefone tocar." (Todos los domingos mi papá espera que suene el teléfono.) |
| El color que cuenta la historia | rojo, el de la lana | amarillo, el de la mantita | azul, el del teléfono |
| Duración | 84 s, 18 escenas | 93 s, 19 escenas | 96 s, 21 escenas |
| Versiones | una en Magnific | dos, en Agnes y Magnific | dos, en Agnes y Magnific |

En las películas nadie habla. Las imágenes, unas pocas frases en pantalla y la música lo cuentan todo.

## Las otras películas y los cinco formatos

Son dieciséis historias, en veintiuna versiones. Todas están en la [guía](https://inematds.github.io/filmes-de-familia/guia/es/#filmes). Las que ya se estrenaron en YouTube tienen el enlace.

| Grupo | Películas |
|---|---|
| Familia | O Fio Vermelho (El hilo rojo) · No Colo (En brazos) · Depois Eu Ligo (Después lo llamo) · Falta Uma (Falta una) · O Primeiro Pão (El primer pan) · O Coração do Alemão (El corazón del Alemán) (90 s y versión larga) |
| La escalera de la IA, del AL1 al AL6 | Seis Degraus (Seis escalones) · A Tela Preta (La pantalla negra) · Duas Janelas (Dos ventanas) · Hoje Eu Janto em Casa (Hoy ceno en casa) · A Chave (La llave) |
| El futuro de la IA | De Dia (De día) (2028) · Duas Batidinhas (Dos palmaditas) (2031) · Ela Sabe (Ella sabe) (2036) · O Pontinho Vermelho (El puntito rojo) (2041) · O Último Bolo (El último pastel) (2046) |

| Formato | Quién dibuja | Quién anima | Gasto, además de las suscripciones | Dónde lo usamos |
|---|---|---|---|---|
| 1 | Codex | Magnific | 110 o 280 créditos por segundo de clip | O Fio Vermelho, No Colo, Depois Eu Ligo |
| 2 | Codex | Agnes | US$ 0 por clip, con límite diario | No Colo y Depois Eu Ligo, segunda versión |
| 3 | Agnes | Magnific | 11.330 créditos en la película | O Coração do Alemão, 90 s |
| 4 | Agnes | Agnes | US$ 0 por dibujo y por clip; 12 créditos de Kie en la música | Falta Uma y O Primeiro Pão, segunda versión |
| 5 | Claude, en código, con Blender | el mismo código | nada; 12 créditos de Kie cuando la música es de Suno | O Coração do Alemão, versión larga; las cinco de la escalera; las cinco del futuro; Falta Uma y O Primeiro Pão, primera versión |

El código del formato 5 está en [motor-claude/](motor-claude/README.md), con las historias y las escenas de las películas.

## Cuánto cuesta

El kit es gratis. Para hacer tu película, necesitas tener ya un plan de pago de ChatGPT, que incluye Codex, la IA que dibuja.
En el camino que probamos, también necesitas un plan de pago de Claude, que escribe la historia y es obligatorio para Magnific.
La historia y los dibujos gastan el cupo de esas suscripciones, sin cobro por uso. Los clips salieron a US$ 0 en Agnes; en Magnific,
gastan créditos. Los precios de hoy: [ChatGPT](https://chatgpt.com/pricing/), [Claude](https://claude.com/pricing) y
[Magnific](https://www.magnific.com/pricing).

**Cuánto costaron las tres primeras,** medido el 22 y 23/12/2026:

| Qué | Costo |
|---|---|
| Historia, escenas y corte | cupo de la suscripción de Claude o de Codex |
| Dibujos: 12 fichas de personaje y 40 cuadros en las dos últimas películas, más 7 rehechos | cupo de la suscripción de Codex. La mitad salió en 84 s o menos |
| Clips en Agnes, 1280×720 | US$ 0 por clip. Después de 16 en el día, acepta un pedido cada 5 minutos |
| Clips en Magnific, MiniMax H3, 2560×1440 | 110 créditos por segundo. No Colo (En brazos): 11 990 créditos, con una escena rehecha. Depois Eu Ligo (Después lo llamo): 12 320 |
| Clips en Magnific, HappyWan, 1080p | 280 créditos por segundo. O Fio Vermelho (El hilo rojo) generó 90 s: 25 200 créditos |
| Música | US$ 0, con crédito obligatorio al autor |

Las suscripciones quedan fuera de la cuenta.

## Lo que no hace

- **No acierta a la primera.** Tuvimos que rehacer dibujos y clips. Reserva tiempo para revisarlo todo.
- **No copia el rostro de nadie.** El personaje nace de una descripción. No lo probamos con fotos de personas reales.
- **No garantiza precio ni plazo.** Los generadores tienen fila de espera, cupo y tarifas propias.
- **No se ocupa de los derechos.** Lee los términos de cada generador antes de publicar o vender tu película.

## Qué incluye el kit

Este kit sirve para convertir un tema, o la historia de quien te cuidó, en un corto de animación. La IA escribe, dibuja y anima, y tú apruebas cada etapa. Para eso, recibes:

**Las piezas que hacen la película**

- **[Motor](motor/filme.py)**: recibe un tema, escribe la historia y la lleva hasta la película, usando las piezas de abajo. Se detiene en cada etapa y solo avanza con tu sí.
- **[Guiones de las tres películas](roteiro)**: trae fichas de personaje, escenas y frases para que las cambies por las tuyas, y un programa que las convierte en listas de trabajo. Cuenta el final.
- **[Dibujante](kit/imagem.py)**: le pide a Codex el retrato de cada persona y lugar y el dibujo inicial de cada escena. Se salta lo que ya está listo.
- **[Clips en Agnes](kit/agnes.py)**: envía cada dibujo con el pedido de movimiento y descarga el clip. Salió a US$ 0 por clip el 22/12/2026.
- **[Clips en Magnific](kit/magnific.py)**: consulta el precio en créditos y, cuando le dices que genere, pide y descarga los clips pagos, usando Claude Code.
- **[Frases y tarjeta final](kit/telas.py)**: escribe las frases sobre las escenas y crea la tarjeta del final. Si una frase no cabe en la pantalla, se detiene y te avisa.
- **[Banda sonora](kit/som.py)**: une la música que elegiste con el sonido de las escenas, ajusta los volúmenes y crea sonidos como lluvia, mar y viento.
- **[Montador](kit/monta.py)**: une clips, frases y banda sonora en la película lista. También hace un ensayo con los dibujos quietos, antes de los clips.
- **[Motor de muñecos](motor-claude/README.md)**: hace la película sin generador de video: Claude programa muñecos, escenas, animación y música, y Blender, gratis, dibuja. Incluye las escenas de trece películas.

**Lo que viene además**

- **[Skill](skills/filme-de-familia/SKILL.md)**: le enseña a Claude Code o a Codex a usar el motor contigo, mostrando cada etapa en la conversación.
- **[Revisión](kit/folha.py)**: reúne momentos de cada clip en una sola imagen, para que los mires. Otras piezas juntan los dibujos y miden la película lista.
- **[Subtítulos en otro idioma](kit/legenda.py)**: crea el archivo de subtítulos con el tiempo de cada frase. Las traducciones de las tres películas, en inglés y español, ya vienen incluidas.
- **[Comparador de generadores](kit/compara.py)**: pone la misma escena de Agnes y de Magnific lado a lado y mide nitidez y movimiento. Necesita los dos clips listos.
- **[Playbook](PLAYBOOK.es.md)**: enseña el camino de la carpeta vacía a la película, con un ejemplo de tres escenas y una tabla de qué hacer cuando algo sale mal.
- **[Costos y errores medidos](docs/DADOS.md)**: muestra cuánto costó, cuánto tardó y qué salió mal, con datos del 22 al 24/12/2026. Cuenta el final de las películas.

---

## Instalación técnica

### Requisitos previos

| Qué | Para qué | Dónde lo probamos |
|---|---|---|
| Python con OpenCV, NumPy y Pillow | carteles, sonido y montaje | Python 3.12, OpenCV 5.0, NumPy 2.4, Pillow 10.2, en Linux |
| ffmpeg | leer los clips y grabar la película | 6.1 |
| Claude Code **o** Codex, con suscripción | escribir, criticar y revisar la historia, en el motor | Claude Code 2.1. El camino por Codex todavía no se ha probado de verdad |
| Codex, con suscripción (el plan gratis de ChatGPT no incluye imagen en Codex) | dibujar fichas de personaje y cuadros | codex-cli 0.179 |
| Clave de Agnes **o** Claude Code con el conector de Magnific | generar los clips | diciembre de 2026 |

El montaje no usa tarjeta gráfica.

### Descargar y preparar

```bash
git clone https://github.com/inematds/filmes-de-familia
cd filmes-de-familia
python3 -m venv .venv && . .venv/bin/activate
pip install opencv-python-headless numpy pillow
cp .env.example .env                 # solo para Agnes: completa AGNES_API_KEY
mkdir -p output/musica
```

- **Agnes:** crea la clave en https://agnes-ai.com y ponla en el `.env`. Con una basta. El `.env` nunca va a Git.
- **Magnific:** no usa clave. En Claude Code, agrega el conector `https://mcp.magnific.com` y entra a tu cuenta.
- **Músicas:** descárgalas en https://www.scottbuckley.com.au y guárdalas en `output/musica/` con estos nombres:
  `within-our-nature.mp3` para O Fio Vermelho (El hilo rojo), `with-these-hands.mp3` para No Colo (En brazos) y `chasing-daylight.mp3` para Depois Eu Ligo (Después lo llamo).
  El motor conoce otras cuatro del mismo autor (`motor/musicas.json`) y, cuando llega el momento, te dice cuál falta y dónde descargarla.

Todo lo que el kit genera queda en `output/`. Para usar otra carpeta: `export FILMES_SAIDA=/caminho/da/pasta`.

### Revisar la instalación, sin gastar nada

```bash
python3 roteiro/gera.py                              # graba las escenas y las listas de dibujo
python3 kit/telas.py amostra output/amostra-telas    # todas las frases y las tarjetas finales, en PNG
python3 kit/som.py amostra output/amostra-som        # siete sonidos hechos en código, en WAV
python3 -m unittest discover -s tests                # las pruebas del kit y del motor
```

La primera línea responde `fio 18 cenas, 90 s a gerar; 3 fichas; 5 letreiros` (hilo 18 escenas, 90 s por generar; 3 fichas de personaje; 5 carteles), y después lo mismo para `colo` y `ligo`.

### Activar la skill, para pedir la película conversando

La skill le enseña a Claude Code o a Codex a usar el motor. En la carpeta del repositorio:

```bash
ln -s "$PWD/skills/filme-de-familia" ~/.claude/skills/filme-de-familia     # Claude Code
ln -s "$PWD/skills/filme-de-familia" ~/.agents/skills/filme-de-familia     # Codex
```

Abre una conversación nueva y pide: "crea una película sobre el abuelo que arreglaba todo".

### Dónde se cambia el modelo

| Etapa | Dónde |
|---|---|
| Historia, crítica y revisión, en el motor | `FILMES_IA` (`claude` o `codex`), `FILMES_IA_MODELO` y `FILMES_IA_ESFORCO`. Vacío = el predeterminado de tu cuenta |
| Dibujos | `model`, en la configuración de tu Codex |
| Quién dibuja | `FILMES_DESENHO=agnes` en el `.env` (usa tu `AGNES_API_KEY`); sin eso, Codex |
| Clips en Agnes | `kit/agnes.py`, en el código |
| Clips en Magnific, por el motor | `FILMES_MAGNIFIC="minimax-video-3_0,2k"` (modelo y tamaño) |
| Clips en Magnific, en las tres películas | `MOTOR`, en `roteiro/gera.py` |
| Quién llama a Magnific | `kit/magnific.py`, en el código. Usa el cupo de tu Claude Code |

### Archivos

```text
motor/filme.py      del tema a la película: novo, segue, refaz, volta, olha, estado
  ideias.md         la receta para encontrar una historia dentro de un tema
  historia.md       la receta para escribir las escenas, las frases y los pedidos de dibujo
  fiel.md           revisa si la historia trata de verdad sobre el tema pedido
  plateia.md, critica.md    quién elige y quién critica: nunca quien escribió
  muda.md, detalhe.md       cómo cambiar una escena, una ficha de personaje, la tarjeta, el título o la música
  olho.md           cómo la IA revisa el dibujo y el clip
  exemplo.json      No Colo, en el formato del motor
  musicas.json      las siete músicas que el motor conoce
  escrita.py, contrato.py, ia.py, olho.py    el programa que sigue las recetas, revisa el formato y llama a la IA
skills/filme-de-familia/    para que Claude Code o Codex usen el motor por ti
tests/              las pruebas: sin red, sin gasto
roteiro/            fio.py, colo.py, ligo.py: una película en cada archivo
  gera.py           convierte las tres en cenas.json y listas/
  corte-*.json      orden, tiempo, sonido y música de cada película
  legendas.json     las frases de las tres películas, en inglés y español
kit/imagem.py       dibuja, por medio de Codex
kit/agnes.py        clips a US$ 0
kit/magnific.py     clips pagados con créditos
kit/telas.py        frases y tarjetas finales
kit/som.py          música, sonido de las escenas y sonidos en código
kit/musica.py       encuentra el tramo en que la música sube en el clímax
kit/listas.py       convierte una película en listas de trabajo
kit/monta.py        monta la película
kit/grade.py, folha.py, tira.py    hojas para revisar dibujos y clips
kit/confere.sh      duración, tamaño, volumen y pantalla negra de la película terminada
kit/legenda.py      subtítulos en otro idioma, para YouTube (.srt) o para un sitio web (.vtt)
kit/compara.py      la misma escena, en los dos generadores, lado a lado
docs/DADOS.md       costos, tiempos y errores medidos
FALHAS.md           lo que se rompió y la corrección más pequeña
output/             lo que el kit genera (fuera de Git). Cada película del motor tiene su carpeta aquí dentro
```

Otras opciones del motor: `FILMES_MUSICA` (dónde están las músicas; el valor predeterminado es `output/musica`) y `FILMES_ASSINATURA` (la línea
debajo del título, en la tarjeta final; el valor predeterminado es `um filme do inema.club`, "una película de inema.club").

Para no repetir una opción en cada comando, escribe la línea en el archivo `.env`, como `FILMES_ASSINATURA=um filme da família Silva`.
Vale para toda opción que empieza con `FILMES_`. Lo que digas en el comando gana.

## El proceso, de principio a fin

🧠 tú, con la IA · ⚙️ programa · 🤖 IA generadora.

**Con el motor.** `mae` es el nombre de la película, que se dice en el primer paso.

| # | Quién | Qué pasa | Comando |
|---|---|---|---|
| 1 | 🧠 | Tú das el tema | `python3 motor/filme.py novo "la madre que esperaba en el portón" --nome mae` |
| 2 | 🤖 | Ocho ideas, tres historias, una elegida, criticada y reescrita | en el mismo comando |
| 3 | 🧠 | Leer `output/mae/HISTORIA.md`. Si quieres, cambiarla | `python3 motor/filme.py refaz mae historia "qué cambiar"` |
| 4 | 🤖 🧠 | Fichas de personaje: el retrato de cada uno. Mirar `ver/fichas.jpg` | `python3 motor/filme.py segue mae` |
| 5 | 🤖 🧠 | El dibujo de cada escena. Mirar `ver/quadros.jpg` | `python3 motor/filme.py segue mae` |
| 6 | ⚙️ 🧠 | Música y ensayo. Verlo | `python3 motor/filme.py segue mae` |
| 7 | 🤖 🧠 | Clips, en el generador que tú nombres. Mirar y escuchar | `python3 motor/filme.py segue mae --gerador agnes` |
| 8 | ⚙️ | La película, en `output/mae/entrega/` | `python3 motor/filme.py segue mae` |

**A mano, pieza por pieza,** como hicimos las tres. El ejemplo usa No Colo (En brazos) (`colo`).

| # | Quién | Qué pasa | Comando |
|---|---|---|---|
| 1 | 🧠 | La historia se convierte en escenas, fichas de personaje y frases | editar `roteiro/colo.py` |
| 2 | ⚙️ | Las escenas se convierten en listas de trabajo | `python3 roteiro/gera.py` |
| 3 | 🤖 | El retrato de cada persona y lugar | `python3 kit/imagem.py lote roteiro/listas/colo-fichas-*.json 4` |
| 4 | 🤖 | El dibujo inicial de cada escena | `python3 kit/imagem.py lote roteiro/listas/colo-quadros-*.json 4` |
| 5 | 🧠 | Mirar todo y rehacer lo que salió mal | `python3 kit/grade.py output/colo.jpg 5 480 output/quadros/C*.png` |
| 6 | 🧠 ⚙️ | Ajustar el ritmo con la música, con los dibujos quietos | editar `roteiro/corte-colo.json` y `python3 kit/monta.py colo --animatico` |
| 7a | 🤖 | Clips en Agnes | `python3 kit/agnes.py tudo colo` |
| 7b | 🤖 | O en Magnific: ver el precio, enviar los dibujos, generar | `python3 kit/magnific.py custo roteiro/listas/colo-magnific.json`, después `sobe colo` y `lote roteiro/listas/colo-magnific.json` |
| 8 | 🧠 | Mirar y escuchar cada clip | `python3 kit/folha.py output/clipes.jpg 6 output/agnes/C*.mp4` |
| 9 | ⚙️ | Montar | `python3 kit/monta.py colo --motor agnes` |
| 10 | ⚙️ 🧠 | Revisar los números y mostrárselo a alguien que no participó | `bash kit/confere.sh output/entrega/colo-agnes.mp4` |
| 11 | ⚙️ | La misma película en otro idioma, sin rehacer clips ni música | `python3 kit/monta.py colo --motor agnes --idioma es` (o `en`) |

- **El paso 7b gasta créditos.** `custo` solo pregunta el precio. `lote` genera y cobra.
- **Lo que ya está listo o ya se envió se salta.** Para rehacer una escena también hay que borrar su registro: la tabla está en el
  [paso 9 del PLAYBOOK](PLAYBOOK.es.md). En Magnific, una escena que falló solo vuelve con `--de-novo`, y cada vez que la rehaces se cobra.
- **En Agnes, di siempre la película o la escena.** Si no lo haces, envía todas.
- **Cuando se acabe el cupo del día en Agnes,** usa `python3 kit/agnes.py tudo colo --fila`: un pedido a la vez.
- **¿Cambiaste una escena?** Ejecuta `monta.py` otra vez: solo se rehace el pedazo de esa escena. Para cambiar solo la música, `--so-som`.

## Cómo cambiar la historia por la tuya

El camino más corto es el motor: crea la carpeta de tu película y no toca las nuestras. Si quieres decidir cada palabra a mano,
reescribe una de las tres películas del kit. El [PLAYBOOK](PLAYBOOK.es.md) muestra cada paso. Resumen, para `colo`:

1. Reescribe `roteiro/colo.py`: estilo, fichas de personaje, escenas y frases.
2. Borra sus listas viejas (`roteiro/listas/colo-*`) y ejecuta `python3 roteiro/gera.py`.
3. Reescribe `roteiro/corte-colo.json` con tus escenas y tu música.
4. Cambia la tarjeta final en `kit/telas.py`: frase, título y crédito de la música, en el ítem `UC` de `CARTAO`, y la firma
   `um filme do inema.club` (una película de inema.club).
5. Empieza con `output/` vacía. El kit se salta lo que ya existe, y un dibujo viejo terminaría en tu película.

## Licencia y créditos

- **Código:** MIT. **Películas e imágenes:** INEMA.CLUB. Consulta [LICENSE](LICENSE).
- **Fuente Sora:** SIL Open Font License.
- **Música** (si la usas, debes dar crédito):
  - 'Within Our Nature' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'With These Hands' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
  - 'Chasing Daylight' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au
