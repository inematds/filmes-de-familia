#!/usr/bin/env python3
"""folha.py <saida.jpg> <colunas> <largura> <imagem ...>: junta imagens numa folha, com o nome de cada uma."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
s, c, w, fs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
h = w * 9 // 16; F = Image.new("RGB", (c * w, -(-len(fs) // c) * h))
for k, f in enumerate(fs):
    im = Image.open(f).convert("RGB").resize((w, h)); ImageDraw.Draw(im).text((6, 4), f"{Path(f).parent.name} {Path(f).stem}", fill=(255, 220, 60)); F.paste(im, (k % c * w, k // c * h))
F.save(s, quality=90)
