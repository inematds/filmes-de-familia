#!/usr/bin/env python3
"""Imagem pelo Codex image_gen (assinatura), sem dar escrita ao Codex.
uso: imagem.py <saida.png> <prompt.txt> [ref.png ...]   |   imagem.py lote <lista.json> [lista2.json ...] [paralelo]
lista.json = [{"saida": "...", "prompt": "...", "refs": ["..."]}], com caminhos a partir da pasta de saída; o que já existe é pulado.
Várias listas rodam na ordem: a segunda pode usar como referência o que a primeira desenhou.
Sem cota no Codex, para no primeiro aviso, diz até quando e sai com 3. Outra falha sai com 1.
FILMES_DESENHO=agnes desenha no Agnes (agnes-image-2.1-flash, usa AGNES_API_KEY) em vez do Codex."""
import base64, io, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
from comum import SAIDA, baixar, chave, cota, http

CASA = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
PEDIDO = ("Generate exactly ONE image with your built-in image generation tool, landscape 16:9 (the widest size available), "
          "high quality. Attached images, if any, are the visual reference: keep the same characters, clothes, faces and "
          "rendering style. Do not run shell commands, do not edit files, do not generate a second image. "
          "No text, letters, numbers, logos, flags or watermark anywhere in the picture.\n\nIMAGE:\n")


COM_TEXTO = PEDIDO.replace("No text, letters, numbers, logos, flags or watermark anywhere in the picture.",
                           "Write ONLY the exact text given below, in Brazilian Portuguese, letter by letter with its accents, and nothing else: no other words, logos, flags or watermark.")
SEM_COTA = []                                    # até quando; preenchido, ninguém mais pede nada


LINGUA = {"en": "in American English", "es": "in Latin American Spanish"}      # "texto": true é português; "en" ou "es", o outro idioma


def duas(refs):
    """O Agnes só segue bem duas referências: as pessoas viram uma folha só, e a outra é a cena anterior ou o lugar. [(imagem, o que é)]"""
    refs = [Path(r) for r in refs]; gente = [r for r in refs if re.match(r"c-.*\d$", r.stem)]; cena = [r for r in refs if re.match(r"C\d\d$", r.stem)]; outra = (cena or [r for r in refs if r not in gente])[:1]
    L = [(Image.open(r).convert("RGB"), "an earlier shot of this film: same place, same style" if cena else "the place") for r in outra]
    if gente:
        T = []
        for r in gente: im = Image.open(r).convert("RGB"); w = im.width; T.append(im.crop((w * 3 // 10, 0, w * 7 // 10, im.height)).resize((w * 4 // 10 * 1024 // im.height, 1024)) if len(gente) > 1 else im)
        folha = Image.new("RGB", (sum(t.width for t in T), T[0].height)); x = 0
        for t in T: folha.paste(t, (x, 0)); x += t.width
        L.insert(1 if outra and refs[0] in cena else 0, (folha, f"a model sheet with {len(T)} different characters side by side, for faces, hair and clothes only" if len(T) > 1 else "the character, for face, hair and clothes only"))
    return L


def agnes(saida, prompt, refs, edita=False):
    """Desenho no Agnes. Não escreve texto na imagem direito: peça com "texto" fica no Codex. edita: muda só o pedido na primeira imagem."""
    corpo = {"model": "agnes-image-2.1-flash", "size": "2624x1472", "extra_body": {"response_format": "url"}}; L = [(Image.open(refs[0]).convert("RGB"), "")] if edita else duas(refs); t0 = time.time(); guia = ""
    if L:
        corpo["extra_body"]["image"] = []
        for im, _ in L: b = io.BytesIO(); im.save(b, "JPEG", quality=93); corpo["extra_body"]["image"].append("data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode())
        guia = "".join(f"Reference image {n} is {q}. " for n, (_, q) in enumerate(L, 1)) + "Draw ONE single new full-frame picture, a film still, each character only once, never a sheet or a collage. The characters do not keep the pose of the references. Where the text below differs from a reference (other age, other clothes), follow the text." + (" Greasy hands are BARE hands, skin and fingernails visible between irregular black grease smears, never gloves." if "greas" in prompt.lower() else " Hands are clean.") + "\n\n"
    if edita: guia = "Edit the reference picture. Keep the same framing, characters, faces, clothes, place, light and style, and change ONLY this: "
    corpo["prompt"] = guia + prompt + "\n\nNo text, letters, numbers, logos, flags or watermark anywhere in the picture."
    import agnes as video; vivas = list(video.CHAVES); st, r = 0, {}
    for t in range(24):          # muitos pedidos: reveza as chaves e espera a vez
        k = vivas[(t + sum(map(ord, saida.stem))) % len(vivas)]; st, r = http("https://apihub.agnes-ai.com/v1/images/generations", corpo, {"Authorization": "Bearer " + chave(k)}, timeout=400)
        if st in (401, 403) and len(vivas) > 1: vivas.remove(k); continue
        if st not in (0, 429, 500, 502, 503, 504): break
        time.sleep(4 if t < len(vivas) - 1 else 15)
    if st != 200 or not r.get("data"): return saida, f"FALHOU Agnes {st}: {str(r)[:250]}"
    tmp = saida.with_suffix(".baixa"); baixar(r["data"][0]["url"], tmp); Image.open(tmp).convert("RGB").save(saida, "PNG"); tmp.unlink(); return saida, f"ok Agnes {time.time() - t0:.0f}s"


def gera(saida, prompt, refs=(), teto=600, texto=False):
    saida = Path(saida); saida.parent.mkdir(parents=True, exist_ok=True)
    if saida.exists():
        return saida, "ja existe"
    if os.environ.get("FILMES_DESENHO") == "agnes" and not texto:
        try: return agnes(saida, prompt, refs)
        except (OSError, KeyError) as x: return saida, f"FALHOU Agnes: {str(x)[:250]}"
    if SEM_COTA:
        return saida, "FALHOU nem pedi: sem cota"
    cmd = ["codex", "exec", "--json", "-s", "read-only", "--skip-git-repo-check"]
    for r in refs:
        cmd += ["-i", str(r)]
    t0 = time.time()
    try:
        r = subprocess.run(cmd + ["-"], input=(COM_TEXTO.replace("in Brazilian Portuguese", LINGUA.get(texto, "in Brazilian Portuguese")) if texto else PEDIDO) + prompt, capture_output=True, text=True, timeout=teto, cwd=saida.parent)
    except subprocess.TimeoutExpired:
        return saida, "FALHOU tempo"
    fio = next((json.loads(l).get("thread_id") for l in r.stdout.splitlines() if '"thread_id"' in l), None)
    achadas = sorted((CASA / "generated_images" / str(fio)).glob("*.png"), key=lambda p: p.stat().st_mtime) if fio else []
    if not achadas:
        if ate := cota(r.stdout):
            SEM_COTA.append(ate); return saida, f"FALHOU sem cota no Codex até {ate}"
        return saida, "FALHOU " + (r.stdout[-300:] + r.stderr[-200:]).replace("\n", " ")
    saida.write_bytes(achadas[-1].read_bytes())
    return saida, f"ok {time.time() - t0:.0f}s"


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["lote"]:
        n = int(a.pop()) if a[-1].isdigit() else 4; falhou = []
        for lista in a[1:]:
            with ThreadPoolExecutor(n) as ex:
                for s, st in ex.map(lambda x: gera(SAIDA / x["saida"], x["prompt"], [SAIDA / r for r in x.get("refs", [])], texto=x.get("texto", False)), json.loads(Path(lista).read_text())):
                    print(time.strftime("%H:%M:%S"), s.name, st, flush=True); falhou += [s.name] if st.startswith("FALHOU") else []
            if SEM_COTA: print(f"parei: o Codex está sem cota até {SEM_COTA[0]}. Rode de novo depois: o que ficou pronto é pulado."); sys.exit(3)
            if falhou: raise SystemExit(f"parei em {lista}: faltou {falhou}. Rode de novo: o que ficou pronto é pulado.")
    elif len(a) >= 2: print(*gera(a[0], Path(a[1]).read_text(), a[2:])); sys.exit(3 if SEM_COTA else 0)
    else: raise SystemExit(__doc__)
