#!/usr/bin/env python3
"""Imagem pelo Codex image_gen (assinatura), sem dar escrita ao Codex.
uso: imagem.py <saida.png> <prompt.txt> [ref.png ...]   |   imagem.py lote <lista.json> [lista2.json ...] [paralelo]
lista.json = [{"saida": "...", "prompt": "...", "refs": ["..."]}], com caminhos a partir da pasta de saída; o que já existe é pulado.
Várias listas rodam na ordem: a segunda pode usar como referência o que a primeira desenhou.
Sem cota no Codex, para no primeiro aviso, diz até quando e sai com 3. Outra falha sai com 1."""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from comum import SAIDA, cota

CASA = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
PEDIDO = ("Generate exactly ONE image with your built-in image generation tool, landscape 16:9 (the widest size available), "
          "high quality. Attached images, if any, are the visual reference: keep the same characters, clothes, faces and "
          "rendering style. Do not run shell commands, do not edit files, do not generate a second image. "
          "No text, letters, numbers, logos, flags or watermark anywhere in the picture.\n\nIMAGE:\n")


COM_TEXTO = PEDIDO.replace("No text, letters, numbers, logos, flags or watermark anywhere in the picture.",
                           "Write ONLY the exact text given below, in Brazilian Portuguese, letter by letter with its accents, and nothing else: no other words, logos, flags or watermark.")
SEM_COTA = []                                    # até quando; preenchido, ninguém mais pede nada


LINGUA = {"en": "in American English", "es": "in Latin American Spanish"}      # "texto": true é português; "en" ou "es", o outro idioma


def gera(saida, prompt, refs=(), teto=600, texto=False):
    saida = Path(saida); saida.parent.mkdir(parents=True, exist_ok=True)
    if saida.exists():
        return saida, "ja existe"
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
