"""Edita una voz larga (serie Archivo, El Log…): quita tomas malas, aprieta las pausas y saca los tiempos por palabra.

  python3 cli/editar-voz.py ~/Documents/Videos/archivo/2 [--quitar 0-6.15,64.9-73.3] [--cortes-seccion 21.4,40.2]

Entrada: <carpeta>/voz.wav (mono + speechnorm: `ffmpeg -i untitled.wav -ac 1 -af speechnorm=e=6.25:r=0.00001:l=1 voz.wav`).
--quitar: tramos del voz.wav (segundos) que se borran — arranques fallidos y tomas repetidas que marcó
          `cli/revisar-voz.py` (se deja la ÚLTIMA toma completa). También el silencio/ruido del principio.
--cortes-seccion: segundos del voz.wav donde cambia de tema; ahí la pausa queda en 0.5 s en vez de 0.3 s.
--sin-palabras: solo corta (no corre Whisper).

Salida en <carpeta>/voz/:
  voz-editada.wav   la voz que va en el manifest (trimOut = su duración, cuts: [])
  mapa-tiempos.json [[inicio en voz.wav, inicio en voz-editada, duración], …] por tramo
  palabras.json     {words:[{word,start,end}]} sobre voz-editada (Whisper + diccionario de subtitulos.corrige)
  grupos.json       las frases para los subtítulos
Después revisa palabras.json: los nombres propios que Whisper escribe mal van a cli/subtitulos-diccionario.json.
"""
import argparse, importlib.util, json, os, subprocess
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
SR, VENTANA, UMBRAL_DB = 48000, 0.025, -40.0
UNE, MINIMO = 0.25, 0.08              # tramos de habla a menos de 0.25 s se juntan; ruidos < 0.08 s se tiran
PAD_ANTES, PAD_DESPUES = 0.12, 0.15   # aire alrededor de cada tramo para no comerse consonantes
PAUSA, PAUSA_SECCION = 0.3, 0.5       # tope de silencio entre tramos


def rangos(txt):
    return [[float(x) for x in r.split('-')] for r in txt.split(',') if r] if txt else []


def tramos_de_habla(a):
    w = int(VENTANA * SR)
    n = len(a) // w
    db = 20 * np.log10(np.sqrt((a[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    on, sp, i = db > UMBRAL_DB, [], 0
    while i < n:
        if not on[i]:
            i += 1
            continue
        j = i
        while j < n and on[j]:
            j += 1
        s, e = i * VENTANA, j * VENTANA
        if sp and s - sp[-1][1] < UNE:
            sp[-1][1] = e
        else:
            sp.append([s, e])
        i = j
    return [x for x in sp if x[1] - x[0] > MINIMO]


def editar(carpeta, quitar, secciones):
    V = os.path.join(carpeta, 'voz')
    os.makedirs(V, exist_ok=True)
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(carpeta, 'voz.wav'), '-ac', '1', '-ar', str(SR),
                                      '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    dur = len(a) / SR
    keep = []
    for s, e in tramos_de_habla(a):
        for cs, ce in quitar:
            if s < ce and e > cs:
                if s < cs:
                    keep.append([s, cs])
                s = max(s, ce)
        if e > s:
            keep.append([s, e])
    keep = [[max(0, s - PAD_ANTES), min(dur, e + PAD_DESPUES)] for s, e in keep if e - s > MINIMO]
    m = []
    for s, e in keep:
        if m and s <= m[-1][1]:
            m[-1][1] = max(m[-1][1], e)
        else:
            m.append([s, e])
    out, t, mapa, f = [], 0.0, [], int(.005 * SR)
    for k, (s, e) in enumerate(m):
        if k:
            gap = s - m[k - 1][1]
            tope = PAUSA_SECCION if any(abs(s - b) < 0.8 for b in secciones) else PAUSA
            pad = min(gap, tope) if gap > 0 else 0
            out.append(np.zeros(int(pad * SR), np.float32))
            t += pad
        seg = a[int(s * SR):int(e * SR)].copy()
        seg[:f] *= np.linspace(0, 1, f)     # 5 ms para que el empalme no truene
        seg[-f:] *= np.linspace(1, 0, f)
        out.append(seg)
        mapa.append([round(s, 3), round(t, 3), round(e - s, 3)])
        t += len(seg) / SR
    y = np.concatenate(out)
    json.dump(mapa, open(os.path.join(V, 'mapa-tiempos.json'), 'w'))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le',
                    os.path.join(V, 'voz-editada.wav')], input=y.tobytes(), check=True)
    print(f'{len(mapa)} tramos · {dur:.2f}s → {len(y) / SR:.2f}s · pico {20 * np.log10(np.abs(y).max()):.1f} dB')


def palabras(carpeta):
    sp = importlib.util.spec_from_file_location('subtitulos', os.path.join(AQUI, 'subtitulos.py'))
    S = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(S)
    V = os.path.join(carpeta, 'voz')
    audio = os.path.join(V, 'voz-editada.wav')
    ws = S.corrige(S.palabras_finales(audio))
    json.dump(dict(audio=audio, language='es', text=' '.join(w for w, _, _ in ws),
                   words=[dict(word=w, start=round(a, 3), end=round(b, 3)) for w, a, b in ws]),
              open(os.path.join(V, 'palabras.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(S.grupos(ws), open(os.path.join(V, 'grupos.json'), 'w'), ensure_ascii=False, indent=1)
    print(' '.join(f'{w}@{a:.2f}' for w, a, _ in ws))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('carpeta')
    ap.add_argument('--quitar', default='')
    ap.add_argument('--cortes-seccion', default='')
    ap.add_argument('--sin-palabras', action='store_true')
    o = ap.parse_args()
    carpeta = os.path.expanduser(o.carpeta)
    editar(carpeta, rangos(o.quitar), [float(x) for x in o.cortes_seccion.split(',') if x])
    if not o.sin_palabras:
        palabras(carpeta)


if __name__ == '__main__':
    main()
