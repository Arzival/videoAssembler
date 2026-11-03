"""Efectos de sonido sintetizados para las animaciones: lee los eventos del guion y arma el clip base con esa pista de audio.

  python3 cli/efectos-sonido.py <efectos.json> <duración s> <salida.mp4> [--wav efectos.wav] [--ancho 1080 --alto 1920]

efectos.json = [{"t": segundos, "tipo": "abre|cierra|clic|teclas|pop|blip|palomita|aviso|error|golpe|sube|hoja|papel|sello|marca|lapiz|palabra|silbato|aficion|balon|obturador|chicharra|tic|cae|encima|rew|clunk|moneda|carta|persiana|timbre|aplauso|cuarto|ciudad|pad|tecla_suave|tic_suave|sub|cinta|dron|gente|pc|teletipo|maquina|modem|linea|motor|toque|llave|cofre|placa", "dur": s, "g": ganancia, "f": Hz}]
El clip sale negro a 60 cps con los efectos en su audio. En el manifest va con keepAudio: true y audioVolume: 0.3,
así el volumen de los efectos se cambia sin regenerar nada. Sin archivos ajenos ni licencias: todo se sintetiza aquí.
"""
import argparse, json, os, subprocess, tempfile, wave
import numpy as np

SR = 44100
rng = np.random.default_rng(12)
TOPE = {'clic': .03, 'blip': .04, 'pop': .05, 'palomita': .1, 'teclas': .02, 'abre': .05, 'cierra': .05, 'aviso': .2, 'error': .2, 'golpe': .2, 'sube': .1, 'hoja': .2, 'papel': .08, 'sello': .1, 'marca': .1, 'lapiz': .1, 'palabra': .05,
        'silbato': .3, 'aficion': 1.0, 'balon': .2, 'obturador': .3, 'chicharra': .5, 'tic': .3, 'cae': .1, 'encima': .1, 'rew': .3, 'clunk': .2, 'moneda': .06, 'carta': .05, 'persiana': .4, 'timbre': .8, 'aplauso': 1.0,
        'cuarto': 0, 'ciudad': 0, 'pad': 0, 'tecla_suave': .2, 'tic_suave': .05, 'sub': .2, 'cinta': 0, 'dron': 0, 'gente': 0, 'pc': 0, 'teletipo': .1, 'maquina': .1, 'modem': .5, 'linea': 0, 'motor': .5, 'toque': .5, 'llave': .3, 'cofre': .3, 'placa': .15}


def env(n, ataque=.002, caida=8.0):
    t = np.arange(n) / SR
    return np.minimum(t / ataque, 1) * np.exp(-t * caida)


def tono(f, d, g=1.0, caida=8.0, forma='seno'):
    n = int(d * SR)
    t = np.arange(n) / SR
    fase = 2 * np.pi * np.cumsum(np.full(n, f) if np.isscalar(f) else f) / SR
    s = np.sin(fase) if forma == 'seno' else np.sign(np.sin(fase))
    return g * s * env(n, caida=caida) * (.55 if forma == 'cuadrada' else 1)


def ruido(d, g=1.0, caida=30.0, suave=1):
    n = int(d * SR)
    s = rng.standard_normal(n)
    if suave > 1:
        s = np.convolve(s, np.ones(suave) / suave, 'same') * np.sqrt(suave)
    return g * s * env(n, caida=caida) * .3


def une(*p):
    x = np.zeros(max(len(s) + int(o * SR) for s, o in p))
    for s, o in p:
        i = int(o * SR)
        x[i:i + len(s)] += s
    return x


def cama(x, entra=.5, sale=.8):
    """Sonido de fondo: entra y sale despacio para que no se note el corte."""
    n = len(x)
    return x * np.minimum(1, np.arange(n) / (entra * SR)) * np.minimum(1, (n - np.arange(n)) / (sale * SR))


def suave(x, k):
    return np.convolve(x, np.ones(k) / k, 'same')


def efecto(tipo, dur=None, f=None):
    if tipo == 'clic':
        return une((ruido(.02, 1.2, 280), 0), (tono(1900, .02, .4, 260), 0), (ruido(.02, .9, 280), .055))
    if tipo == 'blip':
        return tono(rng.choice([1320, 1480, 1760]), .05, .45, 60, 'cuadrada')
    if tipo == 'pop':
        d = .09
        return tono(np.linspace(520, 980, int(d * SR)), d, .8, 36)
    if tipo == 'palomita':
        return une((tono(880, .1, .6, 24), 0), (tono(1320, .18, .7, 17), .08))
    if tipo == 'abre':
        d = .2
        return tono(np.linspace(240, 780, int(d * SR)), d, .55, 8, 'cuadrada') * .6 + ruido(d, .25, 10, 12)
    if tipo == 'cierra':
        d = .17
        return tono(np.linspace(660, 190, int(d * SR)), d, .55, 10, 'cuadrada') * .6
    if tipo == 'aviso':
        return une((tono(740, .16, .7, 15, 'cuadrada'), 0), (tono(988, .26, .7, 11, 'cuadrada'), .12))
    if tipo == 'error':
        return une((tono(196, .2, .9, 7, 'cuadrada'), 0), (tono(147, .36, .9, 6, 'cuadrada'), .18))
    if tipo == 'golpe':
        d = .4
        return une((tono(np.linspace(150, 48, int(d * SR)), d, 1.2, 9), 0), (ruido(.05, .8, 90), 0))
    if tipo == 'sube':
        d = max(.15, dur or .5)
        n = int(d * SR)
        f = np.linspace(280, 840, n)
        s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .24
        return s * np.minimum(1, (n - np.arange(n)) / (.02 * SR)) * np.minimum(1, np.arange(n) / (.01 * SR))
    if tipo == 'teclas':
        d = dur or .4
        p = []
        t = 0.0
        while t < d:
            f = tono(rng.uniform(1700, 2600), .025, .35, 170)
            p.append((ruido(.025, rng.uniform(.8, 1.1), 200) + f, t))
            t += rng.uniform(.055, .1)
        return une(*p)
    if tipo == 'hoja':  # rasgar papel: ruido áspero que barre
        d = .55
        n = int(d * SR)
        s = rng.standard_normal(n) * (rng.random(n) > .55)
        return s * np.minimum(1, np.arange(n) / (.04 * SR)) * np.exp(-np.arange(n) / SR * 5) * .55
    if tipo == 'papel':  # recorte que se pega
        return une((ruido(.09, 1.0, 45, 3), 0), (tono(170, .07, .7, 55), .01))
    if tipo == 'sello':  # golpe seco de sello
        return une((tono(np.linspace(190, 75, int(.13 * SR)), .13, 1.1, 30), 0), (ruido(.03, 1.1, 170), 0))
    if tipo == 'marca':  # marcatextos
        d = .32
        return ruido(d, .75, 4, 7) * np.linspace(.6, 1, int(d * SR))
    if tipo == 'lapiz':  # trazo a mano
        d = max(.2, dur or .3)
        n = int(d * SR)
        t = np.arange(n) / SR
        return rng.standard_normal(n) * (.55 + .45 * np.sin(2 * np.pi * 11 * t)) * np.minimum(1, (n - np.arange(n)) / (.03 * SR)) * .12
    if tipo == 'palabra':  # titular que golpea, muy discreto
        return une((tono(rng.uniform(190, 250), .04, .55, 110), 0), (ruido(.012, .5, 400), 0))
    if tipo == 'silbato':  # árbitro
        d = .55
        n = int(d * SR)
        f = 2150 + 130 * np.sin(2 * np.pi * 38 * np.arange(n) / SR)
        return tono(f, d, .6, 1.5) * np.minimum(1, (n - np.arange(n)) / (.04 * SR))
    if tipo == 'aficion':  # tribuna que se levanta y baja
        d = max(.8, dur or 1.5)
        n = int(d * SR)
        s = np.convolve(rng.standard_normal(n), np.ones(9) / 9, 'same') * 3
        return s * np.sin(np.pi * np.arange(n) / n) ** 1.5 * (.75 + .25 * np.sin(2 * np.pi * 3.1 * np.arange(n) / SR)) * .3
    if tipo == 'balon':  # patada
        d = .16
        return une((tono(np.linspace(190, 85, int(d * SR)), d, 1.0, 26), 0), (ruido(.02, 1.0, 260), 0))
    if tipo == 'obturador':  # cámara: dos clics y el flash que carga
        d = .3
        return une((ruido(.018, 1.3, 320), 0), (ruido(.022, 1.1, 280), .085), (tono(np.linspace(1800, 3400, int(d * SR)), d, .1, 7), .11))
    if tipo == 'chicharra':  # marcador: acceso negado
        return une((tono(118, .55, .8, 2.5, 'cuadrada'), 0), (tono(177, .55, .55, 2.5, 'cuadrada'), 0))
    if tipo == 'tic':  # reloj
        return une((tono(1250, .018, .55, 280), 0), (ruido(.008, .7, 700), 0))
    if tipo == 'cae':  # ventana que se cae de la mesa y pega en el piso
        d = max(.25, dur or .5)
        return une((tono(np.linspace(980, 210, int(d * SR)), d, .34, .6, 'cuadrada'), 0), (tono(np.linspace(120, 50, int(.2 * SR)), .2, 1.1, 18), d), (ruido(.03, .8, 130), d))
    if tipo == 'encima':  # ventana que aterriza sobre otras
        return une((tono(np.linspace(150, 90, int(.09 * SR)), .09, .85, 40), 0), (ruido(.03, .45, 130, 3), 0))
    if tipo == 'rew':  # videocasetera rebobinando
        d = max(.3, dur or .8)
        n = int(d * SR)
        t = np.arange(n) / SR
        f = 900 + 1500 * np.minimum(1, t / d) + 90 * np.sin(2 * np.pi * 23 * t)
        return (tono(f, d, .4, .3) + rng.standard_normal(n) * .05) * np.minimum(1, np.arange(n) / (.03 * SR)) * np.minimum(1, (n - np.arange(n)) / (.03 * SR))
    if tipo == 'clunk':  # botón mecánico de la casetera
        return une((tono(np.linspace(170, 70, int(.1 * SR)), .1, 1.0, 34), 0), (ruido(.015, 1.1, 340), 0), (ruido(.015, .7, 340), .06))
    if tipo == 'moneda':  # moneda que cae
        return une((tono(3100, .28, .32, 13), 0), (tono(4700, .2, .18, 20), 0), (ruido(.006, .6, 900), 0))
    if tipo == 'carta':  # carta que se reparte
        return ruido(.07, 1.0, 55, 2)
    if tipo == 'persiana':  # cortina metálica que baja y pega
        d = max(.3, dur or .7)
        p = [(ruido(.02, .8, 170) + tono(rng.uniform(320, 460), .02, .2, 170), x) for x in np.arange(0, d, .05)]
        return une(*p, (tono(np.linspace(130, 55, int(.22 * SR)), .22, 1.2, 16), d))
    if tipo == 'timbre':  # teléfono viejo
        d = .6
        n = int(d * SR)
        return tono(1100 + 60 * np.sign(np.sin(2 * np.pi * 20 * np.arange(n) / SR)), d, .34, 1.5, 'cuadrada')
    if tipo == 'aplauso':  # unas cuantas palmas de oficina, no un estadio
        d = max(.5, dur or 1.0)
        return une(*[(ruido(.04, rng.uniform(.5, 1), 90, 2), rng.uniform(0, d)) for _ in range(int(d * 26))])
    d = max(.3, dur or 1.0)
    n = int(d * SR)
    t = np.arange(n) / SR
    if tipo == 'cuarto':  # tono de cuarto: aire y un zumbido eléctrico lejano
        return cama(suave(rng.standard_normal(n), 90) * 2.2 + np.sin(2 * np.pi * 60 * t) * .02)
    if tipo == 'ciudad':  # ciudad de noche a lo lejos
        r = suave(rng.standard_normal(n), 240) * 5
        return cama(r * (.7 + .3 * np.sin(2 * np.pi * .13 * t + 1)) + suave(rng.standard_normal(n), 30) * .25, 1.2, 1.5)
    if tipo == 'pad':  # nota grave sostenida
        b = f or 110
        x = sum(a * np.sin(2 * np.pi * b * m * t + m) for m, a in ((1, .5), (1.005, .4), (1.5, .16), (2, .1)))
        return cama(x * (.85 + .15 * np.sin(2 * np.pi * .4 * t)), min(1.4, d * .4), min(1.8, d * .5)) * .5
    if tipo == 'tecla_suave':  # tecleo ahogado, sin clics
        p, x = [], 0.0
        while x < d:
            p.append((suave(ruido(.05, rng.uniform(.6, 1), 80), 26) * 2 + tono(rng.uniform(170, 260), .05, .35, 70), x))
            x += rng.uniform(.11, .24)
        return une(*p)
    if tipo == 'tic_suave':  # reloj de pared en otro cuarto
        return suave(tono(900, .03, .6, 200), 14)
    if tipo == 'placa':  # placa de texto que entra: roce suave y un golpecito apagado, para temas serios
        return une((suave(ruido(.16, .8, 18), 10), 0), (tono(np.linspace(190, 130, int(.12 * SR)), .12, .55, 26), .03))
    if tipo == 'sub':  # golpe grave, se siente más que se oye
        return cama(tono(np.linspace(62, 42, int(.9 * SR)), .9, 1.0, 3.5) + tono(np.linspace(186, 126, int(.9 * SR)), .9, .45, 5), .02, .3)   # el armónico es lo que se oye en un teléfono
    if tipo == 'cinta':  # siseo de la cinta
        x = rng.standard_normal(n)
        return cama((x - suave(x, 12)) * .1 * (.9 + .1 * np.sin(2 * np.pi * .9 * t)))
    if tipo == 'dron':  # tensión baja
        b = f or 55
        x = np.sin(2 * np.pi * b * t) + .7 * np.sin(2 * np.pi * b * 1.04 * t) + .2 * np.sign(np.sin(2 * np.pi * b * 2 * t)) * .3
        return cama(suave(x, 12) * .5 + suave(rng.standard_normal(n), 120) * 1.4, min(1.5, d * .4), min(1.5, d * .4))
    if tipo == 'gente':  # fila de gente que murmura y se inquieta
        x = rng.standard_normal(n)
        band = suave(x, 18) - suave(x, 90)
        mod = suave(rng.standard_normal(n), 3000) * 40
        return cama(band * 1.2 * (.7 + np.clip(mod, -.5, .5)), .4, .6)
    if tipo == 'pc':  # computadora vieja: ventilador y zumbido
        x = rng.standard_normal(n)
        return cama((suave(x, 8) - suave(x, 60)) * .5 + np.sin(2 * np.pi * 120 * t) * .05 + np.sin(2 * np.pi * 240 * t) * .025)
    if tipo == 'teletipo':  # impresora de matriz / terminal de los 80
        return une(*[(ruido(.012, rng.uniform(.5, .9), 300) + tono(1450, .012, .12, 300), x + (x // .45) * .1) for x in np.arange(0, d, 1 / 24)])
    if tipo == 'maquina':  # máquina de escribir
        p, x = [], 0.0
        while x < d:
            p.append((suave(ruido(.04, rng.uniform(.8, 1.2), 120), 4) + tono(rng.uniform(140, 220), .04, .9, 60), x))
            x += rng.uniform(.09, .2)
        return une(*p)
    if tipo == 'modem':  # marcado y saludo de módem
        p = [(tono(fq, .07, .35, 3), i * .1) for i, fq in enumerate([1209, 697, 1336, 770, 1477, 852, 1336, 941])]
        return une(*p, (tono(2100, .4, .22, .5), .9), (ruido(.5, .3, 2), 1.3), (tono(1200 + 600 * np.sign(np.sin(2 * np.pi * 7 * np.arange(int(.5 * SR)) / SR)), .5, .2, .5), 1.4))
    if tipo == 'linea':  # línea de larga distancia con estática
        return cama(np.sin(2 * np.pi * 400 * t) * .05 + rng.standard_normal(n) * .03 * (rng.random(n) > .985) * 8 + suave(rng.standard_normal(n), 6) * .1)
    if tipo == 'motor':  # camioneta que llega y se apaga
        fq = 58 + 14 * np.sin(np.pi * t / d)
        return cama((np.sign(np.sin(2 * np.pi * np.cumsum(fq) / SR)) * .3 + suave(rng.standard_normal(n), 25)) * .55, .5, .7)
    if tipo == 'toque':  # tres toquidos en una puerta
        return une(*[(une((tono(np.linspace(190, 110, int(.1 * SR)), .1, 1.0, 30), 0), (suave(ruido(.02, .8, 200), 6), 0)), x) for x in (0, .26, .5)])
    if tipo == 'llave':  # llavero
        return une(*[(tono(rng.uniform(3000, 6200), .18, .22, 22), x) for x in rng.uniform(0, .3, 7)])
    if tipo == 'cofre':  # bisagra vieja
        d2 = .8
        fq = np.linspace(170, 340, int(d2 * SR)) + 70 * np.sign(np.sin(2 * np.pi * 26 * np.arange(int(d2 * SR)) / SR))
        return tono(fq, d2, .4, 2.5) * .7
    raise SystemExit(f'efecto desconocido: {tipo}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('efectos'); ap.add_argument('dur', type=float); ap.add_argument('salida')
    ap.add_argument('--wav'); ap.add_argument('--ancho', type=int, default=1080); ap.add_argument('--alto', type=int, default=1920)
    a = ap.parse_args()
    ev = sorted(json.load(open(a.efectos)), key=lambda e: e['t'])
    n = int(a.dur * SR)
    mix = np.zeros(n + SR)
    ultimo = {}
    usados = 0
    for e in ev:
        # el mismo sonido no se repite más seguido que su tope: no se vuelve metralleta
        if e['t'] - ultimo.get(e['tipo'], -9) < TOPE[e['tipo']] or e['t'] < 0:
            continue
        ultimo[e['tipo']] = e['t']
        s = efecto(e['tipo'], e.get('dur'), e.get('f')) * e.get('g', 1)
        i = int(e['t'] * SR)
        mix[i:i + len(s)] += s[:max(0, len(mix) - i)]
        usados += 1
    mix = mix[:n]
    pico = float(np.abs(mix).max()) or 1.0
    mix = np.tanh(mix / max(pico * .5, 1e-6)) * .89  # sin saturar: junta los encimados
    wav = a.wav or tempfile.mktemp(suffix='.wav')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=black:s={a.ancho}x{a.alto}:r=60:d={a.dur}', '-i', wav,
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-shortest', a.salida], check=True)
    if not a.wav:
        os.unlink(wav)
    print(f'{usados}/{len(ev)} efectos · {a.salida}')


if __name__ == '__main__':
    main()
