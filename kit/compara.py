#!/usr/bin/env python3
"""Compara os dois geradores na mesma cena: mesmo quadro inicial, mesmo pedido de movimento.
uso: compara.py lado C04 C09 ...   → guia/assets/cmp-C04.mp4 (Agnes à esquerda, Magnific à direita, sem áudio) e a capa cmp-C04.jpg
     compara.py mede C04 C09 ...   → nitidez, movimento e respeito ao quadro inicial de cada clipe, na tela
Lê agnes/C04.mp4 e magnific/C04.mp4 na pasta de saída. Não gera clipe e não gasta nada."""
import subprocess, sys, tempfile
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from comum import RAIZ, SAIDA, cenas

AS = RAIZ / "guia/assets"; TETO = 1_500_000                       # bytes por vídeo: a página abre rápido no celular
MOTORES = {"agnes": "AGNES", "magnific": "MAGNIFIC · MiniMax H3"}
FONTE = Path(__file__).parent / "fontes/Sora.ttf"
L, A = 640, 360                                                   # tamanho de cada lado


def clipes(sid):
    P = [SAIDA / m / f"{sid}.mp4" for m in MOTORES]; falta = [f"{p.parent.name}/{p.name}" for p in P if not p.exists()]
    if falta: raise SystemExit(f"falta {' e '.join(falta)} em {SAIDA}: gere o clipe antes de comparar")
    return P


def etiqueta(txt, destino):
    im = Image.new("RGBA", (L, A), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(str(FONTE), 22); f.set_variation_by_axes([700])
    w = d.textlength(txt, font=f); d.rounded_rectangle((12, A - 48, 36 + w, A - 12), 8, fill=(8, 10, 18, 215)); d.text((24, A - 30), txt, font=f, fill=(255, 255, 255, 255), anchor="lm"); im.save(destino)


def lado(sid):
    P = clipes(sid); AS.mkdir(parents=True, exist_ok=True); s = AS / f"cmp-{sid}.mp4"
    with tempfile.TemporaryDirectory() as T:
        E = [Path(T) / f"{m}.png" for m in MOTORES]
        for e, txt in zip(E, MOTORES.values()): etiqueta(txt, e)
        fc = "".join(f"[{k}:v]setpts=PTS-STARTPTS,fps=24,scale={L}:{A}:force_original_aspect_ratio=increase:flags=lanczos,crop={L}:{A}[v{k}];[v{k}][{k + 2}:v]overlay=0:0[o{k}];" for k in (0, 1)) + "[o0][o1]hstack=shortest=1"
        for crf in (23, 25, 27, 29, 31, 33):                      # chuva e grama pesam: aperta até caber no teto
            subprocess.run(["ffmpeg", "-y", "-v", "error", *(x for f in P + E for x in ("-i", str(f))), "-filter_complex", fc, "-an", "-c:v", "libx264", "-crf", str(crf),
                            "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(s)], check=True)
            if s.stat().st_size <= TETO: break
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "2.2", "-i", str(s), "-frames:v", "1", "-q:v", "3", str(s.with_suffix(".jpg"))], check=True)
    print(s.name, f"{s.stat().st_size / 1e6:.2f} MB", f"crf {crf}")


def mede(sid):
    ini = cv2.cvtColor(cv2.resize(cv2.imread(str(SAIDA / "quadros" / f"{sid}.png")), (1280, 720), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(float)
    for f in clipes(sid):
        c = cv2.VideoCapture(str(f)); q = []; n = 0
        while (r := c.read())[0]:
            if n % 4 == 0: q.append(cv2.cvtColor(cv2.resize(r[1], (1280, 720), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY))
            n += 1
        p = [cv2.resize(i, (320, 180), interpolation=cv2.INTER_AREA) for i in q]
        anda = np.mean([np.linalg.norm(cv2.calcOpticalFlowFarneback(a, b, None, .5, 3, 15, 3, 5, 1.2, 0), axis=2).mean() for a, b in zip(p, p[1:])])
        psnr = 10 * np.log10(65025 / max(((q[0] - ini) ** 2).mean(), 1e-6))
        print(f"{sid} {f.parent.name:9} {int(c.get(3))}x{int(c.get(4))} {n / c.get(5):.1f}s | nitidez {np.mean([cv2.Laplacian(i, cv2.CV_64F).var() for i in q]):.0f} | movimento {anda:.2f} px por quadro | primeiro quadro {psnr:.1f} dB")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("lado", "mede"): raise SystemExit(__doc__)
    for c in cenas(a[1:]): {"lado": lado, "mede": mede}[a[0]](c["id"])
