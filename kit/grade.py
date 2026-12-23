#!/usr/bin/env python3
"""Folha com várias imagens e o nome de cada uma.  uso: grade.py saida.jpg colunas largura img1.png img2.png ..."""
import sys
from pathlib import Path
import cv2, numpy as np
s, col, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); h = w * 9 // 16; o = []
for f in sys.argv[4:]:
    im = cv2.imread(f); im = np.zeros((h, w, 3), np.uint8) if im is None else cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
    cv2.putText(im, Path(f).stem, (9, 25), 0, .8, (0, 0, 0), 4); cv2.putText(im, Path(f).stem, (9, 25), 0, .8, (0, 255, 255), 2); o.append(im)
o += [np.zeros((h, w, 3), np.uint8)] * (-len(o) % col); cv2.imwrite(s, np.vstack([np.hstack(o[k:k + col]) for k in range(0, len(o), col)]), [1, 88])
