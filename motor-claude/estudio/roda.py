"""Desenha uma cena. Uso (quem chama é o filme.py):
  blender -b -P roda.py -- <cena.py> <saida> [--t 1.5,3.0] [--dur 5] [--largura 1280] [--amostras 32]
A cena é um arquivo Python com DUR (segundos) e monta(): cria tudo e devolve quadro(t), a função que posiciona tudo no segundo t."""
import argparse, runpy, sys, time
from pathlib import Path
AQUI = Path(__file__).resolve().parent; sys.path.insert(0, str(AQUI)); sys.dont_write_bytecode = True
import bpy, base

a = argparse.ArgumentParser(); a.add_argument("cena"); a.add_argument("saida"); a.add_argument("--t"); a.add_argument("--dur", type=float); a.add_argument("--largura", type=int, default=1280); a.add_argument("--amostras", type=int, default=32)
a = a.parse_args(sys.argv[sys.argv.index("--") + 1:]); s = base.limpa(); sys.path.insert(0, str(Path(a.cena).resolve().parent)); t0 = time.time()
C = runpy.run_path(a.cena); quadro = C["monta"](); s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = a.largura, a.largura * 9 // 16, 100; s.eevee.taa_render_samples = a.amostras
if a.largura < 1000: s.render.hair_subdiv = 0
ts = [float(x) for x in a.t.split(",")] if a.t else [k / base.QPS for k in range(round((a.dur or C["DUR"]) * base.QPS))]; P = Path(a.saida); P.mkdir(parents=True, exist_ok=True); print(f"montou em {time.time() - t0:.1f}s, {len(ts)} quadros", flush=True)
for k, t in enumerate(ts):
    f = P / (f"t{t:05.2f}.png" if a.t else f"{k:04d}.png")
    quadro(t); base.ossos(); s.render.filepath = str(f.with_suffix("")) + ".tmp.png"; bpy.ops.render.render(write_still=True); Path(s.render.filepath).rename(f)
print(f"PRONTO {len(ts)} quadros em {time.time() - t0:.1f}s", flush=True)
