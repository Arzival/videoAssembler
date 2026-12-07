"""Efectos de sonido «reales» para las animaciones: ruido filtrado, golpes con cuerpo y reverberación en vez de pitidos.

  python3 cli/efectos-reales.py <efectos.json> <duración s> <salida.mp4> [--wav efectos.wav] [--ancho 1080 --alto 1920]

Mismo contrato que `efectos-sonido.py` (ese suena a sintetizador de 8 bits; este es el que se usa en la serie Archivo desde
el #08): efectos.json = [{"t": segundos, "tipo": …, "dur": s, "g": ganancia}] y sale un clip negro a 60 cps con la pista.
Tipos (cada uno nombra lo que SE VE; los que llevan (dur) duran lo que dure la acción):
  movimiento  whoosh(dur) · viento(dur) · riser(dur, tensión que sube y se corta en el golpe) · rebobina(dur)
  golpes      golpe · bum (sub grave) · explosion · escombros(dur) · metal · vidrio · sello · pop
  máquinas    cohete(dur) · fuego(dur) · chispa(dur) · zumbido(dur) · apagon · enciende · alarma(dur) · clic · teclado · tic
  papel/tinta papel · hoja · billete · tinta · check · tachon
  agua        agua(dur) · gota
Todo se sintetiza aquí con numpy (sin archivos ajenos ni licencias) y es determinista: la misma lista da la misma pista.
"""
import argparse, json, os, subprocess, tempfile, wave
import numpy as np

SR = 44100
# el mismo sonido no se repite más seguido que su tope
TOPE = {'whoosh': .12, 'golpe': .12, 'bum': .3, 'explosion': .6, 'papel': .07, 'hoja': .15, 'sello': .1, 'tinta': .12, 'vidrio': .3, 'metal': .2,
        'clic': .05, 'teclado': .04, 'tic': .08, 'gota': .08, 'billete': .08, 'check': .1, 'tachon': .15, 'pop': .06, 'apagon': .4, 'enciende': .4}
DUR = {'whoosh': .45, 'viento': 2, 'riser': 1.5, 'rebobina': .6, 'escombros': 1.4, 'cohete': 3, 'fuego': 2, 'chispa': .4, 'zumbido': 1.5, 'alarma': 1.4, 'agua': 2}


def R(sem):
    return np.random.default_rng(sem)


def T(n):
    return np.arange(n) / SR


def banda(x, lo=0, hi=SR / 2, k=3):
    """Filtro pasa-banda con pendientes suaves (en frecuencia): de aquí sale el «cuerpo» de cada sonido."""
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if lo > 0:
        g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-6)) ** (2 * k))
    if hi < SR / 2:
        g *= 1 / np.sqrt(1 + (f / hi) ** (2 * k))
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))


def ruido(d, lo, hi, r, k=3):
    n = max(int(d * SR), 64)
    y = banda(r.standard_normal(n), lo, hi, k)
    return y / (np.abs(y).max() + 1e-9)


def cae(n, tau, ataque=.002):
    t = T(n)
    return np.minimum(t / ataque, 1) * np.exp(-t / tau)


def campana(n, pico=.5, filo=2.0):
    """Sube y baja (0→1→0) con el máximo en `pico`: para todo lo que pasa de largo."""
    x = np.linspace(0, 1, n)
    y = np.where(x < pico, x / pico, (1 - x) / (1 - pico))
    return np.clip(y, 0, 1) ** filo


def orillas(x, entra=.03, sale=.08):
    n = len(x)
    i = np.arange(n)
    return x * np.minimum(1, i / (entra * SR)) * np.minimum(1, (n - i) / (sale * SR))


def glis(f0, f1, d, curva=1.0):
    n = int(d * SR)
    f = f0 + (f1 - f0) * np.linspace(0, 1, n) ** curva
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def grano(n, r, hz=60):
    """Envolvente irregular (papel que cruje, fuego, agua): ruido lento rectificado."""
    g = np.abs(banda(r.standard_normal(n), 0, hz, 2))
    return g / (g.max() + 1e-9)


def une(*p):
    x = np.zeros(max(len(s) + int(o * SR) for s, o in p))
    for s, o in p:
        i = int(o * SR)
        x[i:i + len(s)] += s
    return x


def sala(x, t60=.5, mezcla=.2, sem=5, hi=5000):
    """Reverberación corta: cola de ruido que decae. Le quita lo «seco de sintetizador» a los golpes."""
    n = int(t60 * SR)
    ir = banda(R(sem).standard_normal(n), 150, hi, 2) * np.exp(-T(n) * 6.9 / t60)
    ir /= np.sqrt((ir ** 2).sum()) + 1e-9
    m = len(x) + n
    cola = np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)
    y = np.zeros(m)
    y[:len(x)] = x
    return y + mezcla * cola


def barrido(d, r, bandas, pico=.5, filo=2.0):
    """Ruido cuya banda se mueve en el tiempo: cada banda tiene su propia campana con el máximo en otro momento."""
    n = int(d * SR)
    base = r.standard_normal(n)
    y = np.zeros(n)
    for (lo, hi, pk, g) in bandas:
        b = banda(base, lo, hi, 2)
        y += g * b / (np.abs(b).max() + 1e-9) * campana(n, pk, filo)
    return y


def chasquidos(d, r, densidad, lo, hi, largo=.004):
    """Impulsos sueltos filtrados (chisporroteo, cascajo)."""
    n = int(d * SR)
    x = np.zeros(n)
    k = max(1, int(densidad * d))
    pos = r.integers(0, max(1, n - 1), k)
    x[pos] = r.uniform(.3, 1, k) * r.choice([-1, 1], k)
    m = int(largo * SR)
    x = np.convolve(x, r.standard_normal(m) * np.exp(-np.arange(m) / (m / 4)), 'same')
    y = banda(x, lo, hi, 2)
    return y / (np.abs(y).max() + 1e-9)


def efecto(tipo, dur, sem):
    r = R(sem)
    d = dur or DUR.get(tipo, 0)
    if tipo == 'whoosh':      # algo pasa rápido frente a la cámara: grave → agudo → grave
        y = barrido(d, r, [(120, 500, .35, .9), (400, 1600, .5, 1), (1400, 5200, .58, .7), (4000, 9000, .62, .25)], filo=2.4)
        return y * .5
    if tipo == 'viento':
        n = int(d * SR)
        return orillas(ruido(d, 180, 1100, r, 2) * (.45 + .55 * grano(n, r, 1.2)), .4, .6) * .35
    if tipo == 'riser':       # tensión: crece y se corta en seco (el golpe va justo al final)
        n = int(d * SR)
        x = np.linspace(0, 1, n)
        base = r.standard_normal(n)
        y = sum(g * banda(base, lo, hi, 2) / 3 * np.clip((x - a) / (1 - a), 0, 1) ** 2 for lo, hi, a, g in [(150, 700, 0, 1), (600, 2600, .25, 1), (2400, 9000, .5, .8)])
        y = y / (np.abs(y).max() + 1e-9) * x ** 1.5
        return (y + .12 * glis(90, 240, d, 2) * x ** 2) * .55
    if tipo == 'rebobina':    # cinta corriendo hacia atrás: roce que acelera, sin pitido
        n = int(d * SR)
        x = np.linspace(0, 1, n)
        aleteo = .55 + .45 * np.sin(2 * np.pi * np.cumsum(14 + 46 * x) / SR)
        y = barrido(d, r, [(300, 1200, .2, .8), (900, 3600, .6, 1), (3000, 8000, .9, .6)], filo=1.2) * aleteo
        return orillas(y, .01, .03) * .45
    if tipo == 'golpe':       # impacto seco con cuerpo
        n = int(.3 * SR)
        cuerpo = glis(105, 42, .3, .5) * cae(n, .07)
        piel = np.zeros(n)
        c = ruido(.05, 200, 2800, r) * cae(int(.05 * SR), .012)
        piel[:len(c)] = c
        return sala(np.tanh((cuerpo + .6 * piel) * 1.6) * .8, .35, .16, sem)
    if tipo == 'bum':         # sub grave que se siente más de lo que se oye
        n = int(1.3 * SR)
        y = glis(62, 28, 1.3, .4) * cae(n, .38, .004) + .35 * ruido(1.3, 25, 140, r) * cae(n, .3, .004)
        return np.tanh(y * 1.5) * .9
    if tipo == 'explosion':
        n = int(2.6 * SR)
        brillo = ruido(2.6, 300, 6500, r, 2) * cae(n, .16, .003)
        cuerpo = ruido(2.6, 60, 900, r, 2) * cae(n, .55, .004)
        sub = glis(75, 24, 2.6, .35) * cae(n, .6, .005)
        casc = chasquidos(2.6, r, 60, 500, 5000) * cae(n, .7, .15) * .35
        return sala(np.tanh((.8 * brillo + cuerpo + 1.1 * sub + casc) * 1.7), 1.2, .28, sem, 3500) * .95
    if tipo == 'escombros':
        n = int(d * SR)
        y = chasquidos(d, r, 38, 250, 3800, .012) * np.linspace(1, .15, n) ** 1.5
        return sala(y * .55, .4, .2, sem)
    if tipo == 'metal':
        n = int(.9 * SR)
        t = T(n)
        f0 = 380 * r.uniform(.9, 1.15)
        y = sum(a * np.sin(2 * np.pi * f0 * m * t + r.uniform(0, 6)) * np.exp(-t / tau) for m, a, tau in [(1, 1, .35), (2.76, .6, .22), (5.4, .35, .12), (8.93, .2, .07), (13.3, .1, .04)])
        c = ruido(.02, 1500, 9000, r) * cae(int(.02 * SR), .004)
        y[:len(c)] += c
        return sala(y * .32, .7, .25, sem, 8000)
    if tipo == 'vidrio':
        n = int(.9 * SR)
        y = np.zeros(n)
        c = ruido(.03, 1200, 12000, r) * cae(int(.03 * SR), .006)
        y[:len(c)] += c
        for _ in range(26):   # astillas: timbres agudos cortos que caen a destiempo
            o = int(r.uniform(0, .55) ** 1.6 * SR)
            m = int(r.uniform(.03, .14) * SR)
            f = r.uniform(2200, 9500)
            y[o:o + m] += r.uniform(.08, .3) * np.sin(2 * np.pi * f * T(m)) * np.exp(-T(m) / r.uniform(.01, .04))
        return sala(y * .5, .5, .2, sem, 10000)
    if tipo == 'sello':       # sello de goma contra papel sobre una mesa
        n = int(.2 * SR)
        y = glis(150, 70, .2, .5) * cae(n, .035)
        c = ruido(.06, 300, 2200, r) * cae(int(.06 * SR), .014)
        y[:len(c)] += .8 * c
        return sala(np.tanh(y * 1.4) * .7, .22, .12, sem)
    if tipo == 'pop':         # corcho suave
        n = int(.09 * SR)
        y = glis(420, 190, .09, .6) * cae(n, .018) + .4 * ruido(.09, 300, 1800, r) * cae(n, .01)
        return y * .5
    if tipo == 'cohete':      # rugido de motor: grave que tiembla + crepitar encima
        n = int(d * SR)
        grave = ruido(d, 28, 420, r, 2) * (.55 + .45 * grano(n, r, 9))
        medio = ruido(d, 350, 2200, r, 2) * (.4 + .6 * grano(n, r, 25)) * .45
        crep = chasquidos(d, r, 140, 900, 6000) * .22
        return orillas(np.tanh((grave + medio + crep) * 1.3), min(.35, d * .2), min(.6, d * .3)) * .8
    if tipo == 'fuego':
        n = int(d * SR)
        y = ruido(d, 60, 700, r, 2) * (.3 + .7 * grano(n, r, 6)) * .5 + chasquidos(d, r, 55, 700, 6500) * .5
        return orillas(y, .1, .4) * .5
    if tipo == 'chispa':      # arco eléctrico: ruido agudo troceado a 100 Hz, irregular
        n = int(d * SR)
        t = T(n)
        y = ruido(d, 1800, 11000, r, 2) * (np.sin(2 * np.pi * 100 * t) > .2) * (grano(n, r, 30) > .35)
        y += .25 * np.sin(2 * np.pi * 100 * t) * grano(n, r, 30)
        return orillas(y, .003, .02) * .4
    if tipo == 'zumbido':     # transformador / equipo encendido
        n = int(d * SR)
        t = T(n)
        y = sum(a * np.sin(2 * np.pi * 50 * m * t) for m, a in [(1, .5), (2, 1), (3, .35), (4, .3), (6, .12)]) / 2 + .06 * ruido(d, 800, 5000, r)
        return orillas(y, .08, .15) * .28
    if tipo in ('apagon', 'enciende'):   # máquina que pierde (o toma) corriente: el zumbido cae de tono
        dd = 1.0 if tipo == 'apagon' else .7
        n = int(dd * SR)
        x = np.linspace(0, 1, n)
        f = 110 * (1 - x) ** 1.6 + 22 if tipo == 'apagon' else 30 + 80 * x ** .6
        fase = 2 * np.pi * np.cumsum(f) / SR
        y = sum(a * np.sin(m * fase) for m, a in [(1, 1), (2, .5), (3, .3), (5, .12)]) / 1.6
        y = banda(y, 0, 1400, 2) * ((1 - x) ** .7 if tipo == 'apagon' else x ** .5 * (1 - x) ** .15)
        c = ruido(.03, 600, 4500, r) * cae(int(.03 * SR), .006)
        y[:len(c)] += .9 * c
        return sala(y * .55, .3, .12, sem)
    if tipo == 'alarma':      # sirena de sala de control: dos tonos graves y redondos con sala
        n = int(d * SR)
        t = T(n)
        f = np.where((t % .7) < .35, 466, 370)
        fase = 2 * np.pi * np.cumsum(f) / SR
        y = banda(sum(np.sin(m * fase) / m for m in range(1, 9)), 200, 2200, 2)
        y *= np.minimum(1, ((t % .35) / .02)) * np.minimum(1, ((.35 - t % .35) / .04))
        return sala(orillas(y, .01, .05) * .22, .6, .3, sem, 3000)
    if tipo == 'clic':        # interruptor mecánico: dos chasquidos y un «toc»
        n = int(.12 * SR)
        y = np.zeros(n)
        for o, g in ((0, 1), (.04, .7)):
            c = ruido(.012, 900, 6000, r) * cae(int(.012 * SR), .003) * g
            i = int(o * SR)
            y[i:i + len(c)] += c
        y += .6 * glis(210, 150, .12) * cae(n, .012)
        return y * .5
    if tipo == 'teclado':
        n = int(.07 * SR)
        y = glis(r.uniform(190, 260), 140, .07) * cae(n, .01) * .7
        c = ruido(.012, 1800, 7000, r) * cae(int(.012 * SR), .003)
        y[:len(c)] += c
        return y * .35
    if tipo == 'tic':         # segundero: toque de madera, no pitido
        n = int(.06 * SR)
        t = T(n)
        y = np.sin(2 * np.pi * 950 * t) * np.exp(-t / .004) + .5 * np.sin(2 * np.pi * 2300 * t) * np.exp(-t / .002)
        c = ruido(.008, 1500, 6000, r) * cae(int(.008 * SR), .002)
        y[:len(c)] += .8 * c
        return sala(y * .35, .12, .1, sem)
    if tipo in ('papel', 'hoja', 'billete'):
        dd, lo, hi, g = {'papel': (.11, 1400, 7500, .4), 'hoja': (.34, 700, 6500, .42), 'billete': (.16, 2200, 9500, .34)}[tipo]
        n = int(dd * SR)
        y = ruido(dd, lo, hi, r, 2) * (.25 + .75 * grano(n, r, 90)) * campana(n, .25 if tipo != 'hoja' else .45, 1.3)
        if tipo == 'billete':  # dos golpecitos de papel tieso
            y *= .35 + .65 * (np.sin(2 * np.pi * 11 * T(n)) > -.2)
        return y * g
    if tipo == 'tinta':       # mancha: golpe húmedo
        n = int(.22 * SR)
        y = ruido(.22, 250, 2600, r, 2) * (.3 + .7 * grano(n, r, 70)) * cae(n, .05, .004) + .6 * glis(130, 60, .22, .5) * cae(n, .04)
        return y * .55
    if tipo in ('check', 'tachon'):   # lápiz: trazo corto hacia abajo y largo hacia arriba
        dd = .2 if tipo == 'check' else .32
        n = int(dd * SR)
        x = np.linspace(0, 1, n)
        trazo = np.where(x < .3, campana(n, .15, 1), 0) + np.where(x >= .34, np.clip((x - .34) / .1, 0, 1) * np.clip((1 - x) / .12, 0, 1), 0) if tipo == 'check' \
            else np.abs(np.sin(np.pi * 3 * x)) ** .6 * np.clip((1 - x) / .1, 0, 1)
        return ruido(dd, 1700, 6000, r, 2) * (.4 + .6 * grano(n, r, 160)) * trazo * .32
    if tipo == 'agua':        # chorro: siseo irregular + burbujas
        n = int(d * SR)
        y = ruido(d, 500, 4200, r, 2) * (.35 + .65 * grano(n, r, 45)) * .5
        for _ in range(int(d * 22)):
            o = int(r.uniform(0, max(.01, d - .06)) * SR)
            m = int(r.uniform(.02, .05) * SR)
            f0 = r.uniform(350, 900)
            b = glis(f0, f0 * r.uniform(1.4, 2.1), m / SR)
            b = b * np.exp(-T(len(b)) / .012)
            y[o:o + len(b)] += r.uniform(.06, .2) * b[:n - o]
        return orillas(y, .08, .25) * .5
    if tipo == 'gota':
        n = int(.09 * SR)
        f0 = r.uniform(480, 700)
        y = glis(f0, f0 * 2, .09, .6) * cae(n, .016, .003) + .2 * ruido(.09, 1200, 5000, r) * cae(n, .006)
        return y * .32
    raise SystemExit(f'efecto desconocido: {tipo}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('efectos'); ap.add_argument('dur', type=float); ap.add_argument('salida')
    ap.add_argument('--wav'); ap.add_argument('--ancho', type=int, default=1080); ap.add_argument('--alto', type=int, default=1920)
    a = ap.parse_args()
    ev = sorted(json.load(open(a.efectos)), key=lambda e: e['t'])
    n = int(a.dur * SR)
    mix = np.zeros(n + 4 * SR)
    ultimo, usados = {}, 0
    for k, e in enumerate(ev):
        if e['t'] < 0 or e['t'] >= a.dur or e['t'] - ultimo.get(e['tipo'], -9) < TOPE.get(e['tipo'], 0):
            continue
        ultimo[e['tipo']] = e['t']
        s = efecto(e['tipo'], e.get('dur'), 100 + k) * e.get('g', 1)
        i = int(e['t'] * SR)
        s = s[:len(mix) - i]
        mix[i:i + len(s)] += s
        usados += 1
    mix = mix[:n]
    mix[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))
    mix = np.tanh(mix * 1.1) * .92    # limitador suave: lo fuerte se aprieta, lo suave queda igual (sin normalizar al pico)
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
