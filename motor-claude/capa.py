#!/usr/bin/env python3
"""Capa do vídeo: um quadro desenhado pelo estúdio, com o título em cima.
uso: capa.py <quadro.png> <saida.jpg> "LINHA BRANCA" "LINHA AMARELA" [x y largura]   (x, y = canto do título; medidas numa tela de 1280×720)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
if len(sys.argv) < 5: raise SystemExit(__doc__)
FONTE = Path(__file__).resolve().parent.parent / "kit/fontes/Sora.ttf"
quadro, saida, *linhas = sys.argv[1:5]; x, y, larg = map(int, sys.argv[5:8]) if len(sys.argv) > 7 else (690, 50, 540)


def fonte(t): f = ImageFont.truetype(str(FONTE), t); f.set_variation_by_axes([800]); return f


im = ImageEnhance.Contrast(ImageEnhance.Color(Image.open(quadro).convert("RGB").resize((1280, 720), Image.LANCZOS)).enhance(1.12)).enhance(1.08); sombra = Image.new("L", im.size, 0); letras = []
for s, cor in zip(linhas, ("#FFFFFF", "#FACC15")):
    t = next(t for t in range(190, 30, -2) if fonte(t).getlength(s) <= larg); f = fonte(t); a, b = f.getbbox(s)[1], f.getbbox(s)[3]; letras.append((s, f, y - a, cor)); ImageDraw.Draw(sombra).text((x, y - a), s, font=f, fill=255, stroke_width=10); y += b - a + 26
im.paste((6, 8, 16), mask=sombra.filter(ImageFilter.GaussianBlur(16)).point(lambda v: min(255, int(v * 1.1)))); d = ImageDraw.Draw(im)
for s, f, yy, cor in letras: d.text((x, yy), s, font=f, fill=cor, stroke_width=3, stroke_fill="#0c0c10")
f = fonte(24); d.text((1256 - f.getlength("INEMA.CLUB"), 676), "INEMA.CLUB", font=f, fill="#FFFFFF", stroke_width=2, stroke_fill="#0c0c10"); im.save(saida, quality=93); print(saida)
