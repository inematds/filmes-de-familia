#!/usr/bin/env python3
"""Monta um filme: clipes do gerador + letreiros + trilha, num comando. Lê roteiro/corte-<filme>.json.
uso: monta.py <fio|colo|ligo|filme do motor> [--motor agnes|magnific] [--animatico] [--juntos 3] [--idioma en|es] [--saida arq.mp4]
O filme é montado em pedaços de uns 10 s, alguns ao mesmo tempo. Mexeu numa cena? Rode de novo: só o pedaço dela é refeito.
--animatico usa os quadros parados, para acertar o ritmo antes de gastar. Sai em entrega/<filme>-<motor>.mp4.
--idioma troca as frases e o cartão pela tradução (roteiro/legendas.json e idiomas.json) e sai em entrega/<filme>-<motor>-<idioma>.mp4.
--so-som refaz a trilha e troca só o áudio do filme já montado."""
import hashlib, json, os, subprocess, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import cv2, numpy as np
import telas
from comum import ROTEIRO, SAIDA, cenas, corte
from som import trilha

L, A, QPS = telas.L, telas.A, telas.QPS
CURVA = np.interp(np.arange(256) / 255, [0, .06, .25, .5, .75, 1], [0, .042, .235, .505, .775, 1]).astype(np.float32)


def grade(q, n):
    """Mesmo acabamento em tudo: contraste de cinema, brilho nas luzes, grão fino, vinheta."""
    x = CURVA[q].astype(np.float32); lum = x.mean(2, keepdims=True); x = lum + (x - lum) * 1.06
    p = cv2.resize(np.clip(x - .70, 0, None), (L // 4, A // 4), interpolation=cv2.INTER_AREA); x += cv2.resize(cv2.GaussianBlur(p, (0, 0), 9), (L, A)) * .75
    v = _vinheta(); g = np.random.default_rng(n).normal(0, .010, (A // 2, L // 2)).astype(np.float32)
    return x * v + cv2.resize(g, (L, A))[..., None]


_v = None
def _vinheta():
    global _v
    if _v is None:
        y, x = np.mgrid[-1:1:A * 1j, -1:1:L * 1j]; _v = np.clip(1.03 - .20 * (x * x * .7 + y * y), 0, 1)[..., None].astype(np.float32)
    return _v


def quadros_clipe(arq, de, vel, n):
    """n quadros a partir de `de` segundos, na velocidade pedida; se o clipe acaba, segura o último."""
    passo = "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1" if vel < .97 else "fps=24"
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{de:.3f}", "-i", str(arq), "-vf", f"setpts=(PTS-STARTPTS)/{vel},{passo},scale={L}:{A}:force_original_aspect_ratio=increase:flags=lanczos,crop={L}:{A}",
           "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE); ult = None
    for _ in range(n):
        b = p.stdout.read(L * A * 3)
        if len(b) == L * A * 3: ult = np.frombuffer(b, np.uint8).reshape(A, L, 3)
        if ult is None: raise SystemExit(f"clipe sem quadro: {arq} em {de}s")
        yield ult
    p.stdout.close(); p.wait()


def quadros_foto(arq, n, dur):
    im = cv2.cvtColor(cv2.resize(cv2.imread(str(arq)), (L, A), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
    for k in range(n):
        z = 1 + .05 * k / max(1, dur * QPS); M = np.float32([[z, 0, (1 - z) * L / 2], [0, z, (1 - z) * A / 2]]); yield cv2.warpAffine(im, M, (L, A))


def fonte(it, motor, anim, extra, n0, falas):
    n = round(it["dur"] * QPS) + extra; i = it["id"]
    if i.startswith("U"):
        for k in range(n): yield telas.tela(i, k / QPS, it["dur"], n0 + k)
        return
    fr = quadros_foto(SAIDA / "quadros" / f"{i}.png", n, it["dur"]) if anim else quadros_clipe(SAIDA / motor / f"{i}.mp4", it.get("de", 0), it.get("vel", 1), n)
    for k, q in enumerate(fr): yield np.clip(telas.sobre(grade(q, n0 + k), falas.get(i), k / QPS, it["dur"]), 0, 1)


def divide(itens, alvo=9.0):
    """Pedaços de uns 9 s, só onde a cena entra em corte seco: a que entra fundida precisa da anterior."""
    P, ini, soma = [], 0, 0
    for j, it in enumerate(itens):
        if soma >= alvo and not it.get("funde"): P.append((ini, j)); ini, soma = j, 0
        soma += it["dur"]
    return P + [(ini, len(itens))]


def pedaco(itens, a, b, motor, anim, falas):
    """Monta as cenas a..b-1, sem som. O nome do arquivo é a soma do que entra nele: nada mudou, nada é refeito."""
    marca = lambda f: [f.name, f.stat().st_size, int(f.stat().st_mtime)] if f.exists() else [f.name]
    usa = [SAIDA / "quadros" / f"{i['id']}.png" if anim else SAIDA / motor / f"{i['id']}.mp4" for i in itens[a:b] if i["id"][0] != "U"]
    so_imagem = [{k: v for k, v in i.items() if k in ("id", "dur", "de", "vel", "funde", "entra_preto", "sai_preto")} for i in itens[a:b]]
    chave = hashlib.sha256(json.dumps([so_imagem, [falas.get(i["id"]) for i in itens[a:b]], [telas.cartao(i["id"]) for i in itens[a:b] if i["id"][0] == "U"], motor, anim, [marca(f) for f in usa], [Path(__file__).with_name(m).read_text() for m in ("telas.py", "monta.py")]]).encode()).hexdigest()[:16]
    arq = SAIDA / "montagem/partes" / f"{itens[a]['id']}-{chave}.mp4"
    if arq.exists(): return arq, "pronto"
    arq.parent.mkdir(parents=True, exist_ok=True); tmp = arq.with_suffix(f".{os.getpid()}.parte.mp4"); t0 = time.time()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L}x{A}", "-r", str(QPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast" if anim else "slow", "-crf", "23" if anim else "15",
                          "-threads", "4", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(tmp)], stdin=subprocess.PIPE)
    n0 = sum(round(i["dur"] * QPS) for i in itens[:a]); cauda = None
    for j in range(a, b):
        it = itens[j]; ex = round((itens[j + 1] if j + 1 < b else {}).get("funde", 0) * QPS); n = round(it["dur"] * QPS); nova = []
        for k, q in enumerate(fonte(it, motor, anim, ex, n0, falas)):
            if k >= n: nova.append(q.copy()); continue
            if cauda and k < len(cauda): v = telas.suave((k + 1) / (len(cauda) + 1)); q = cauda[k] * (1 - v) + q * v
            if (e := it.get("entra_preto")) and k < e * QPS: q = q * telas.suave(k / (e * QPS))
            if (s := it.get("sai_preto")) and k > n - s * QPS: q = q * telas.suave((n - k) / (s * QPS))
            p.stdin.write((np.clip(q, 0, 1) * 255 + .5).astype(np.uint8).tobytes())
        cauda = nova; n0 += n
    p.stdin.close()
    if p.wait(): raise SystemExit(f"o ffmpeg falhou em {itens[a]['id']}")
    tmp.rename(arq); return arq, f"{time.time() - t0:.0f}s"


def tempos(C):
    t = 0
    for it in C["itens"]: it["ini"] = t; t += it["dur"]
    return t


def fecha(video, wav, saida):
    novo = Path(saida).with_suffix(".novo.mp4"); subprocess.run(["ffmpeg", "-y", "-v", "error", *video, "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", str(novo)], check=True); novo.replace(saida)


def exige(C, motor, anim):
    """Diz o que falta antes de começar, em vez de parar no meio."""
    pasta, ext, dica = ("quadros", "png", "Desenhe os quadros antes, com kit/imagem.py.") if anim else (motor, "mp4", "Gere os clipes ou use --animatico, que monta com os quadros parados.")
    falta = [i["id"] for i in C["itens"] if i["id"][0] != "U" and not (SAIDA / pasta / f"{i['id']}.{ext}").exists()]
    if falta: raise SystemExit(f"faltam em {SAIDA / pasta}: {' '.join(falta)}. {dica}")
    if not (SAIDA / "musica" / C["musica"]).exists(): raise SystemExit(f"falta a música {SAIDA / 'musica' / C['musica']}. O README diz onde baixar.")


def monta(filme, saida, motor, anim=False, juntos=3):
    C = corte(filme, motor); itens = C["itens"]; t = tempos(C); falas = {c["id"]: telas.frase_traduzida(c["id"], c["frase"]) for c in cenas([filme]) if "frase" in c}; saida.parent.mkdir(parents=True, exist_ok=True)
    exige(C, motor, anim)
    P = divide(itens); wav = saida.with_suffix(".wav")
    with ProcessPoolExecutor(juntos) as ex:
        som = ex.submit(trilha, C, SAIDA / "musica" / C["musica"], t, wav, motor); R = []
        for (a, b), r in zip(P, [ex.submit(pedaco, itens, a, b, motor, anim, falas) for a, b in P]): R.append(r.result()); print(itens[a]["id"], "a", itens[b - 1]["id"], R[-1][1], flush=True)
        som.result()
    lista = saida.with_suffix(".lista.txt"); lista.write_text("".join(f"file '{arq}'\n" for arq, _ in R)); fecha(["-f", "concat", "-safe", "0", "-i", str(lista)], wav, saida); lista.unlink(); print(saida.name, f"{t:.1f} s pronto")


if __name__ == "__main__":
    a = sys.argv[1:]; tem = lambda k: a[a.index(k) + 1] if k in a else None
    if not a or a[0].startswith("-"): raise SystemExit(__doc__)
    an = "--animatico" in a; mo = tem("--motor") or json.loads((ROTEIRO / f"corte-{a[0]}.json").read_text())["motor"]
    if tem("--idioma"): os.environ["FILMES_IDIOMA"] = tem("--idioma")                          # os processos que montam os pedaços herdam
    i = os.environ.get("FILMES_IDIOMA", "pt"); telas.traducao()                                # sem tradução, para antes de começar
    s = Path(tem("--saida") or SAIDA / ("montagem" if an else "entrega") / f"{a[0]}-{'animatico' if an else mo}{'' if i == 'pt' else '-' + i}.mp4")
    if "--so-som" in a: C = corte(a[0], mo); trilha(C, SAIDA / "musica" / C["musica"], tempos(C), s.with_suffix(".wav"), mo); fecha(["-i", str(s)], s.with_suffix(".wav"), s); print(s.name, "trilha trocada")
    else: monta(a[0], s, mo, an, int(tem("--juntos") or 3))
