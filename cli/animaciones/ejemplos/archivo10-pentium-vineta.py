"""Archivo #10 · El error de división del Pentium (1994) — estilo «Viñeta» (cómic animado; vineta.py + vineta.js).
Escribe en archivo/10/animaciones/ con prefijo «av10-»: 11 páginas, la capa de subtítulos, overlays.json, lote.json y efectos.json.

    SOLO_HTML=1 python3 cli/animaciones/ejemplos/archivo10-pentium-vineta.py [ids…]     # p. ej. p03 p07
    nice node cli/animaciones/foto.ts ~/Documents/Videos/archivo/10/animaciones/av10-p01-gancho.html /tmp/x.png 1.6   (t LOCAL)

Guion visual (cada página es una hoja de cómic que la cámara recorre de plana en plana):
 p01 gancho      pantalla con la división mal + chip «PENTIUM» + «?!» → se rebobina → el profesor (de espaldas) teclea la división → ¡MAL!
 p02 procesador  no es del profesor (palomita) · el chip en la rueda de sospechosos «ES EL PROCESADOR» · tabla con 5 huecos «LE FALTAN 5»
 p03 tabla       «PARA DIVIDIR ¡RÁPIDO!» · el chip abre la tapa y saca su tabla 3D · el cuaderno con la tabla del 7
 p04 casillas    «PERO…» tabla de 30 casillas: en 5 donde va un 2 se voltean a 0 · recibos de divisiones ✓ ✓ ✗ «¡MAL!»
 p05 pentium     el chip gigante «PENTIUM» · «DE INTEL» · «1994» con computadora y disquetes de la época
 p06 junio       el profesor manda el aviso a la torre de Intel en OCTUBRE · el calendario se regresa hasta JUNIO · «¡SHHH!»
 p07 9 mil       la revista · 1 de cada 9 MIL MILLONES (campo de puntos con uno rojo) · «CASI NUNCA.» · «PUES NO.»
 p08 letra       la torre «NO ES GRAVE» · la garantía con asterisco y la lupa que agranda la letra chiquita
 p09 polémica    periódicos que se apilan «¡CRECE!» · IBM: cajas de computadoras con sello «NO SE VENDE»
 p10 475         DICIEMBRE: llueven chips 3D «TODOS» · ENERO: 475 MILLONES DE DÓLARES con billetes · chip = billetes
 p11 lección     la lupa encuentra la casilla roja · megáfono «¡DILO TÚ PRIMERO!» · CASI NUNCA ≠ NUNCA · vuelve al gancho (bucle)

Mejoras sobre #08: la franja de subtítulos es una viñeta propia (tinta + semitono + signos ÷ que corren), nunca papel vacío;
y `revisa()` simula la cámara de cada página (punches + deriva) y avisa si un texto cae bajo el sello o en el 12 % de arriba.
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import vineta as V
from vineta import el, en, pon, vineta, cam, W, INK, HUESO, PAPEL, ROJO, ROJO2, CIAN, CIAN2, AMA, GRIS

V.configura(10, sub='animaciones', pre='av10-')
FIN = 90.0
T = dict(profesor=W('profesor'), matematicas=W('matematicas'), pide=W('pide'), division=W('division'), computadora=W('computadora'),
         contesta=W('contesta'), mal=W('mal'), error=W('error'), no=W('no', 7.3), profesor2=W('profesor', 7.5), es2=W('es', 8.4),
         procesador=W('procesador'), faltan=W('faltan'), cinco=W('5'), numeros=W('numeros'),
         dividir=W('dividir'), rapido=W('rapido'), procesador2=W('procesador', 14), consulta=W('consulta'), tabla=W('tabla'), trae=W('trae'),
         dentro=W('dentro'), como=W('como'), tabla2=W('tabla', 18), siete=W('7'),
         pero=W('pero'), cinco2=W('5', 20), casillas=W('casillas'), va=W('va'), dos=W('2'), hay=W('hay'), cero=W('0'),
         asi=W('asi'), ciertas=W('ciertas'), divisiones=W('divisiones'), salen=W('salen'), mal2=W('mal', 26),
         ese=W('ese'), pentium=W('pentium'), intel=W('intel'), estamos=W('estamos'), y1994=W('1994'),
         profesor3=W('profesor', 34), avisa=W('avisa'), intel2=W('intel', 35.5), octubre=W('octubre'), pero2=W('pero', 37), sabia=W('sabia'),
         error2=W('error', 38.5), desde=W('desde'), junio=W('junio'), no2=W('no', 41), dijo=W('dijo'), nada=W('nada'),
         segun=W('segun'), revista=W('revista'), solo=W('solo'), falla=W('falla'), una=W('una', 45.5), cada=W('cada'), nueve=W('9'),
         mil=W('mil'), millones=W('millones'), divisiones2=W('divisiones', 49), casi=W('casi'), nunca=W('nunca'), pues=W('pues'), no3=W('no', 52.3),
         intel4=W('intel', 53), grave=W('grave'), solo2=W('solo', 55), cambia=W('cambia'), si=W('si', 56.5), demuestras=W('demuestras'),
         error3=W('error', 58), afecta=W('afecta'),
         polemica=W('polemica'), crece=W('crece'), ibm=W('ibm'), deja=W('deja'), vender=W('vender'), computadoras=W('computadoras'),
         diciembre=W('diciembre'), acepta=W('acepta'), todos=W('todos'), procesadores=W('procesadores'), error4=W('error', 69.5),
         enero=W('enero'), cargo=W('cargo'), n475=W('475'), millones2=W('millones', 73), dolares=W('dolares'), esos=W('esos'), cambios=W('cambios'),
         asi2=W('asi', 78), encuentras=W('encuentras'), error5=W('error', 79.5), casi2=W('casi', 80), pasa=W('pasa'), dilo=W('dilo'),
         primero=W('primero'), casi3=W('casi', 84), no4=W('no', 84.5), mismo=W('mismo'), nunca4=W('nunca', 86.5),
         VOZ=W('nunca', 86.5, fin=True), FIN=FIN)
P = [0.0, 6.7, 12.9, 19.7, 27.6, 34.35, 43.3, 53.05, 59.6, 65.7, 78.2, FIN]     # cortes entre páginas
BU = 88.9                                                                          # el bucle: la cámara salta al gancho
DER = .01                                                                          # deriva de zoom (un poco menos que #08)
SFX, REG = [], []


def S(t, tipo, g=1, dur=None):
    """Un efecto de cli/efectos-reales.py en el segundo t: el tipo nombra lo que SE VE en ese instante."""
    SFX.append({'t': round(t, 3), 'tipo': tipo, 'g': g, **({'dur': round(dur, 3)} if dur else {})})


# ───────────────────────────────────────────────────────────── textos registrados (para revisar el sello)
def _reg(t, x, y, size, i, o, ancho):
    limpio = re.sub(r'<[^>]+>', ' ', t)
    REG.append(dict(x=V._E['X'] + x, y=V._E['Y'] + y, w=max(len(l) for l in limpio.split('  ') or ['']) * size * ancho,
                    i=i, o=1e9 if o is None else o, t=limpio.strip()))


def tit(t, x, y, size, i, o=None, **k):
    _reg(t, x, y, size, i, o, .5)
    return V.tit(t, x, y, size, i, o, **k)


def ono(t, x, y, size, i, o=None, **k):
    _reg(t, x, y, size, i, o, .5)
    return V.ono(t, x, y, size, i, o, **k)


def cart(t, x, y, i, o=None, size=44, **k):
    _reg(t, x, y, size, i, o, .6)
    return V.cart(t, x, y, i, o, size=size, **k)


def globo(t, x, y, i, o=None, size=56, **k):
    _reg(t, x, y, size, i, o, .6)
    return V.globo(t, x, y, i, o, size=size, **k)


# ───────────────────────────────────────────────────────────── cámara: punch seguro y revisión del sello
def pu(t, c, r, z=1.1, d=.18, dx=None, dy=None, rot=0.0):
    """Zoom-punch que no sube los titulares de y≈300 bajo el sello: baja el centro lo necesario (dy ≤ 700/z − 660), y corre
    el centro a la izquierda (dx = −450·(z−1)) para que los titulares de x≈70 no se corten contra el borde."""
    tope = 700 / (z * 1.04) - 660
    return cam(t, c, r, z, rot, d=d, ease='back', dx=-450 * (z - 1) if dx is None else dx, dy=min(tope, 0 if dy is None else dy))


def _ease(n, p):
    if n == 'lin':
        return p
    if n == 'out':
        return 1 - (1 - p) ** 3
    if n == 'io':
        return 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
    if n == 'back':
        return 1 + 3.4 * (p - 1) ** 3 + 2.4 * (p - 1) ** 2
    return 16 * p ** 5 if p < .5 else 1 - (-2 * p + 2) ** 5 / 2


def _cam(K, t, der):
    """Copia en Python de camAt() de vineta.py (sin sacudidas)."""
    c, fin = K[0][1:5], K[0][0]
    dz = lambda k, hasta: k[3] * (1 + min(.09, der * max(0, hasta - (k[0] + (k[5] or 0)))))
    for j in range(1, len(K)):
        k = K[j]
        if t < k[0]:
            break
        a = K[j - 1]
        e = _ease(k[6], min(1, max(0, (t - k[0]) / k[5])))
        za = dz(a, k[0])
        c = [a[1] + (k[1] - a[1]) * e, a[2] + (k[2] - a[2]) * e, za + (k[3] - za) * e, a[4] + (k[4] - a[4]) * e]
        fin = k[0] + k[5]
    return c[0], c[1], c[2] * (1 + min(.09, der * max(0, t - fin)))


def revisa(n, K, S0, S1):
    """Simula la cámara a 30 cps y avisa de cada texto que entre al 12 % de arriba (y < 232) o bajo el sello (x < 360)."""
    K = [list(k) for k in K]
    K[0][0], K[0][5] = S0, 0
    viajes = [(k[0], k[0] + k[5]) for a, k in zip(K, K[1:]) if k[6] == 'whip' and abs(k[1] - a[1]) + abs(k[2] - a[2]) > 700]
    malos, t = {}, S0
    while t < S1:
        t += 1 / 30
        if any(a <= t < b for a, b in viajes):        # en pleno latigazo todo pasa volando: no cuenta
            continue
        x, y, z = _cam(K, t, DER)
        for e in REG:
            if e['i'] <= t < e['o']:
                sx, sy = 540 + (e['x'] - x) * z, 960 + (e['y'] - y) * z
                if -300 < sy < 232 and sx + e['w'] * z > 0 and sx < 1080:
                    malos.setdefault(e['t'][:34], (round(t, 2), round(sy), 'BAJO EL SELLO' if sx < 360 else 'zona alta'))
                elif -40 < sx < 12 and 232 <= sy < 1600:
                    malos.setdefault(e['t'][:34], (round(t, 2), round(sx), 'cortado a la izquierda'))
    for k, v in malos.items():
        print(f'  ⚠ p{n:02d} «{k}» t={v[0]} ({v[1]} px) {v[2]}')
    REG.clear()


def pag(n, hoja, sobre='', fijo='', camara=None, golpes=(), impactos=(), mundo=None, js=''):
    """Página n (1…11). El sonido NO sale de aquí: va todo junto en sonido(), al final del guion."""
    revisa(n, camara, P[n - 1], P[n])
    return V.pagina(P[n - 1], P[n], hoja, sobre, fijo, cam=camara, golpes=golpes, impactos=impactos, mundo=mundo, T=T, js=js, deriva=DER)


# ───────────────────────────────────────────────────────────── piezas de la plana
def pie(i, cont='', fondo=PAPEL, fx='corte', x=40, y=1570, w=1000, h=340, r=0, **k):
    """Viñeta de pie de plana (debajo de los subtítulos): solo dibujo, nunca texto importante."""
    return vineta(x, y, w, h, i, cont=cont, fondo=fondo, fx=fx, r=r, **k)


def divsig(w=90, color=CIAN):
    return V.svg(w, w, (f'<g fill="{color}" stroke="{INK}" stroke-width="7"><circle cx="50" cy="20" r="12"/><rect x="8" y="43" width="84" height="15" rx="3"/>'
                        f'<circle cx="50" cy="81" r="12"/></g>'), vb='0 0 100 100')


def franja(i, fondo=INK, motivo=CIAN, trama=GRIS, r=0.0, o=None):
    """Franja de los subtítulos (y 1322–1558): viñeta propia de tinta con semitono y una fila de «÷» que corre a 12 cps.
    Así nunca queda papel vacío cuando no hay subtítulo, y la cartela blanca se lee encima como cartela de narrador."""
    S0 = V._E['S0']
    fila = ''.join(f'<div style="position:absolute;left:{j * 170}px;top:{(j % 2) * 34}px;transform:rotate({(j % 3 - 1) * 8}deg)">{divsig(96, motivo)}</div>' for j in range(26))
    return vineta(40, 1322, 1000, 236, i, o, fondo=fondo, fx='corte', r=r, borde=10, sombra=12,
                  cont=pon(V.semitono(trama, 18, 'der', 7, 1000, 236), 0, 0) + pon(V.veloces(1000, 236, 14, 9, trama, 0, 8), 0, 0)
                  + en(f'<div style="position:relative;width:4400px;height:160px">{fila}</div>', -200, 50, -1, fx='corte',
                       tr={'x': [[S0, 0], [S0 + 15, -1020, 'lin']]}))


def caja(w, h, color=HUESO, borde=10, extra='', inner=''):
    return f'<div style="width:{w}px;height:{h}px;background:{color};border:{borde}px solid {INK};box-shadow:10px 10px 0 {INK};{extra}">{inner}</div>'


def letra(s, size, color=INK, fam='Anton', extra=''):
    f = f'400 {size}px/1.05 Anton,sans-serif' if fam == 'Anton' else f"700 {size}px/1.1 'Comic Neue',sans-serif"
    return f'<div style="font:{f};color:{color};white-space:nowrap;{extra}">{s}</div>'


def crt(w=470, color=HUESO):
    """Monitor CRT beige de 1994 (viewBox 400×380). La pantalla es el rectángulo scr()."""
    return V.svg(w, round(w * .95), (
        f'<g stroke="{INK}" stroke-width="9"><path d="M140 300 L118 348 H282 L260 300Z" fill="{GRIS}"/><rect x="80" y="344" width="240" height="28" rx="8" fill="{color}"/>'
        f'<rect x="10" y="8" width="380" height="298" rx="30" fill="{color}"/><rect x="14" y="266" width="372" height="36" rx="12" fill="url(#vp-k)" stroke="none"/>'
        f'<rect x="40" y="36" width="320" height="226" rx="22" fill="{INK}"/><rect x="40" y="36" width="320" height="226" rx="22" fill="url(#vp-c2)" stroke="none"/>'
        f'<circle cx="352" cy="284" r="9" fill="{AMA}"/><path d="M58 284 H130" stroke-width="7"/></g>'
        f'<path d="M64 72 Q68 56 90 52" stroke="#fff" stroke-width="9" fill="none"/>'), vb='0 0 400 380')


def scr(x, y, w):
    """Rectángulo de la pantalla de crt(w) puesto en (x, y): (x, y, ancho, alto)."""
    s = w / 400
    return x + 40 * s, y + 36 * s, 320 * s, 226 * s


def profe(w=380, sueter=ROJO):
    """El profesor de matemáticas, de espaldas: calvo con mechones blancos, patas de lentes, suéter, respaldo de la silla."""
    return V.svg(w, round(w * 1.3), (
        f'<g stroke="{INK}" stroke-width="9">'
        f'<path d="M50 520 Q48 384 106 334 Q150 302 200 300 Q250 302 294 334 Q352 384 350 520Z" fill="{sueter}"/>'
        f'<path d="M200 300 Q250 302 294 334 Q352 384 350 520 H230Z" fill="url(#vp-k)" stroke="none"/>'
        f'<rect x="170" y="246" width="60" height="66" fill="{HUESO}"/><path d="M156 304 Q200 334 244 304" fill="none"/>'
        f'<path d="M124 96 L92 104 L106 122 L76 134 L100 150 L72 170 L102 180 L82 204 L118 200 L128 150Z" fill="#fff"/>'
        f'<path d="M276 96 L308 104 L294 122 L324 134 L300 150 L328 170 L298 180 L318 204 L282 200 L272 150Z" fill="#fff"/>'
        f'<ellipse cx="200" cy="178" rx="92" ry="104" fill="{HUESO}"/><path d="M200 74 Q292 80 292 178 Q290 262 200 282Z" fill="url(#vp-k)" stroke="none"/>'
        f'<ellipse cx="110" cy="212" rx="16" ry="26" fill="{HUESO}"/><ellipse cx="290" cy="212" rx="16" ry="26" fill="{HUESO}"/>'
        f'<path d="M114 128 Q100 150 112 170 M286 128 Q300 150 288 170" fill="none" stroke="#fff" stroke-width="16"/>'
        f'<rect x="84" y="420" width="232" height="120" rx="24" fill="{GRIS}"/><path d="M110 452 H290" stroke="{HUESO}" stroke-width="6"/></g>'
        f'<path d="M150 112 Q180 94 216 98" stroke="#fff" stroke-width="11" fill="none"/>'), vb='0 0 400 520')


def pizarron(w=380):
    """Pizarrón con fórmulas de gis (viewBox 380×250)."""
    gis = 'font-family="Comic Neue" font-weight="700" fill="#fff" stroke="none"'
    return V.svg(w, round(w * 250 / 380), (
        f'<rect x="8" y="8" width="364" height="234" rx="8" fill="{INK}" stroke="{GRIS}" stroke-width="14"/><rect x="8" y="8" width="364" height="234" rx="8" fill="none" stroke="{INK}" stroke-width="5"/>'
        f'<text x="34" y="78" font-size="48" {gis}>a ÷ b = ?</text><text x="200" y="150" font-size="44" {gis}>π ≈ 3.14</text>'
        f'<text x="40" y="200" font-size="40" {gis}>x² + y²</text><path d="M240 70 Q280 40 330 80" stroke="#fff" stroke-width="5" fill="none"/>'), vb='0 0 380 250')


def calendario(mes, w=380, color=ROJO, marca=None):
    """Hoja de calendario (viewBox 380×420); mes='' deja el encabezado vacío para poner los meses encima."""
    fs = 64 if len(mes) <= 7 else (54 if len(mes) <= 9 else 46)
    dias = ''.join(f'<rect x="{24 + (j % 7) * 48}" y="{150 + (j // 7) * 50}" width="40" height="42" fill="{PAPEL if j != marca else AMA}" stroke="{INK}" stroke-width="4"/>' for j in range(35))
    return V.svg(w, round(w * 420 / 380), (
        f'<rect x="8" y="30" width="364" height="384" rx="10" fill="{HUESO}" stroke="{INK}" stroke-width="9"/><rect x="8" y="30" width="364" height="100" fill="{color}" stroke="{INK}" stroke-width="9"/>'
        f'<text x="190" y="{80 + fs * .36:.0f}" text-anchor="middle" font-family="Anton" font-size="{fs}" fill="#fff" stroke="{INK}" stroke-width="4" paint-order="stroke">{mes}</text>'
        + ''.join(f'<rect x="{62 + j * 80}" y="8" width="18" height="46" rx="9" fill="{GRIS}" stroke="{INK}" stroke-width="6"/>' for j in range(4)) + dias), vb='0 0 380 420')


def torre(w=360, ojos=None, lentes=False):
    """La torre de oficinas de Intel (viewBox 360×860). ojos = None | 'lado' | 'abajo' | 'tranqui'."""
    ven = ''
    for f_ in range(9):
        for c_ in range(4):
            if ojos and f_ in (2, 3) and c_ in (1, 2):
                continue
            ven += f'<rect x="{42 + c_ * 74}" y="{190 + f_ * 64}" width="50" height="42" fill="{AMA if (f_ * 7 + c_ * 3) % 5 == 0 else CIAN}" stroke="{INK}" stroke-width="6"/>'
    cara = ''
    if ojos:
        px = {'lado': 14, 'abajo': 0, 'tranqui': 0}[ojos]
        py = {'lado': 0, 'abajo': 12, 'tranqui': 6}[ojos]
        for cx in (138, 222):
            cara += f'<ellipse cx="{cx}" cy="338" rx="36" ry="32" fill="#fff" stroke="{INK}" stroke-width="7"/><circle cx="{cx + px}" cy="{338 + py}" r="13" fill="{INK}"/>'
            if ojos == 'tranqui':
                cara += f'<path d="M{cx - 38} 334 Q{cx} 300 {cx + 38} 334 V306 H{cx - 38}Z" fill="{PAPEL}" stroke="{INK}" stroke-width="7"/>'
        cara += f'<path d="M146 412 Q180 432 214 412" fill="none" stroke="{INK}" stroke-width="9"/>'
        if lentes:
            cara += f'<path d="M92 318 H268 V336 Q262 372 226 372 Q192 370 186 340 H174 Q168 370 134 372 Q98 372 92 336Z" fill="{INK}"/><path d="M110 330 L130 330" stroke="#fff" stroke-width="6"/>'
    return V.svg(w, round(w * 860 / 360), (
        f'<path d="M180 4 V40" stroke="{INK}" stroke-width="9"/><circle cx="180" cy="8" r="9" fill="{ROJO}" stroke="{INK}" stroke-width="5"/>'
        f'<rect x="20" y="130" width="320" height="722" fill="{PAPEL}" stroke="{INK}" stroke-width="10"/><rect x="250" y="135" width="85" height="712" fill="url(#vp-k)"/>'
        f'<rect x="56" y="40" width="248" height="86" fill="{CIAN2}" stroke="{INK}" stroke-width="9"/>'
        f'<text x="180" y="108" text-anchor="middle" font-family="Anton" font-size="66" fill="#fff" stroke="{INK}" stroke-width="4" paint-order="stroke">INTEL</text>'
        f'{ven}<rect x="138" y="770" width="84" height="82" fill="{GRIS}" stroke="{INK}" stroke-width="8"/>{cara}'), vb='0 0 360 860')


def mano(w=200):
    """Mano con el índice arriba («¡shhh!»), viewBox 200×320."""
    return V.svg(w, round(w * 1.6), (
        f'<g stroke="{INK}" stroke-width="9" fill="{HUESO}"><rect x="78" y="8" width="46" height="180" rx="23"/>'
        f'<rect x="26" y="150" width="150" height="160" rx="44"/><path d="M60 196 Q70 186 82 196 M60 236 Q70 226 82 236 M60 272 Q70 262 82 272" fill="none" stroke-width="6"/>'
        f'<path d="M124 150 Q150 150 152 178" fill="none" stroke-width="6"/></g><path d="M92 30 V120" stroke="#fff" stroke-width="8"/>'), vb='0 0 200 320')


def sobre_carta(w=200):
    return V.svg(w, round(w * .66), (f'<g stroke="{INK}" stroke-width="8"><rect x="6" y="6" width="188" height="120" fill="{PAPEL}"/><path d="M6 6 L100 76 L194 6" fill="none"/>'
                                      f'<rect x="146" y="16" width="34" height="38" fill="{ROJO}" stroke-width="5"/></g>'), vb='0 0 200 132')


def lupa(w=300):
    return V.svg(w, w, (f'<path d="M190 190 L280 280" stroke="{INK}" stroke-width="46"/><path d="M196 196 L276 276" stroke="{ROJO}" stroke-width="24"/>'
                        f'<circle cx="120" cy="120" r="100" fill="#bfeef4" fill-opacity=".35" stroke="{INK}" stroke-width="20"/><path d="M60 110 Q70 62 116 54" fill="none" stroke="#fff" stroke-width="12"/>'), vb='0 0 300 300')


def estrella(w=160, color=AMA):
    import math
    pts = ' '.join(f'{100 + math.cos(-1.5708 + j * .6283) * (92 if j % 2 == 0 else 40):.0f},{100 + math.sin(-1.5708 + j * .6283) * (92 if j % 2 == 0 else 40):.0f}' for j in range(10))
    return V.svg(w, w, f'<polygon points="{pts}" fill="{color}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>', vb='0 0 200 200')


def disquete(w=130, color=CIAN2):
    return V.svg(w, w, (f'<g stroke="{INK}" stroke-width="7"><path d="M6 6 H110 L124 20 V124 H6Z" fill="{color}"/><rect x="34" y="6" width="56" height="40" fill="{GRIS}"/>'
                        f'<rect x="64" y="12" width="14" height="28" fill="{HUESO}" stroke-width="4"/><rect x="22" y="66" width="86" height="58" fill="{PAPEL}"/></g>'
                        f'<path d="M32 84 H96 M32 102 H80" stroke="{INK}" stroke-width="5"/>'), vb='0 0 130 130')


def gabinete(w=440):
    """Gabinete de escritorio beige (va debajo del monitor), viewBox 440×120."""
    return V.svg(w, round(w * 120 / 440), (f'<g stroke="{INK}" stroke-width="8"><rect x="6" y="6" width="428" height="108" rx="10" fill="{HUESO}"/>'
                                            f'<rect x="250" y="34" width="150" height="16" fill="{INK}"/><rect x="250" y="66" width="150" height="16" fill="{INK}"/>'
                                            f'<circle cx="54" cy="60" r="16" fill="{ROJO}"/><path d="M96 40 H200 M96 60 H200 M96 80 H200" stroke-width="5"/></g>'), vb='0 0 440 120')


def periodico(titular, w=620, seed=1, foto=CIAN):
    """Primera plana de periódico de cómic (viewBox 620×470)."""
    import random
    rnd = random.Random(seed)
    lin = ''.join(f'<rect x="{30 + (j // 7) * 190}" y="{300 + (j % 7) * 22}" width="{rnd.randint(110, 170)}" height="9" fill="{INK}"/>' for j in range(14))
    lin += ''.join(f'<rect x="410" y="{300 + j * 22}" width="{rnd.randint(110, 170)}" height="9" fill="{INK}"/>' for j in range(7))
    fs = 72 if len(titular) <= 14 else 58
    return V.svg(w, round(w * 470 / 620), (
        f'<rect x="6" y="6" width="608" height="458" fill="{PAPEL}" stroke="{INK}" stroke-width="9"/>'
        f'<text x="310" y="74" text-anchor="middle" font-family="Anton" font-size="62" fill="{INK}">EL DIARIO</text>'
        f'<path d="M24 92 H596 M24 118 H596" stroke="{INK}" stroke-width="5"/><text x="310" y="112" text-anchor="middle" font-family="Comic Neue" font-weight="700" font-size="18" fill="{INK}">EDICIÓN ESPECIAL · 1994</text>'
        f'<text x="310" y="{150 + fs * .55:.0f}" text-anchor="middle" font-family="Anton" font-size="{fs}" fill="{ROJO}" stroke="{INK}" stroke-width="3" paint-order="stroke">{titular}</text>'
        f'<rect x="30" y="236" width="170" height="54" fill="{foto}" stroke="{INK}" stroke-width="6"/><rect x="92" y="248" width="46" height="30" fill="{GRIS}" stroke="{INK}" stroke-width="5"/>{lin}'), vb='0 0 620 470')


def caja_pc(w=270, sello=False):
    """Caja de cartón de computadora (viewBox 270×250): «IBM PC» y la pegatina «CON INTEL»."""
    st = (f'<g transform="translate(40 150) rotate(-14)"><rect width="200" height="58" fill="none" stroke="{ROJO}" stroke-width="8"/>'
          f'<text x="100" y="44" text-anchor="middle" font-family="Anton" font-size="38" fill="{ROJO}">NO SE VENDE</text></g>') if sello else ''
    return V.svg(w, round(w * 250 / 270), (
        f'<g stroke="{INK}" stroke-width="8"><polygon points="10,70 60,20 260,20 210,70" fill="{PAPEL}"/><polygon points="210,70 260,20 260,190 210,240" fill="{GRIS}"/>'
        f'<rect x="10" y="70" width="200" height="170" fill="{HUESO}"/><rect x="96" y="70" width="28" height="170" fill="{AMA}" stroke-width="5"/>'
        f'<polygon points="96,70 146,20 174,20 124,70" fill="{AMA}" stroke-width="5"/>'
        f'<rect x="26" y="88" width="62" height="40" fill="{CIAN2}" stroke-width="5"/><rect x="138" y="196" width="60" height="30" fill="{PAPEL}" stroke-width="4"/></g>'
        f'<text x="57" y="118" text-anchor="middle" font-family="Anton" font-size="24" fill="#fff">IBM PC</text>'
        f'<text x="168" y="218" text-anchor="middle" font-family="Anton" font-size="13" fill="{INK}">CON INTEL</text>{st}'), vb='0 0 270 250')


def documento(w=620):
    """La garantía con asterisco y la letra chiquita (viewBox 600×860)."""
    import random
    rnd = random.Random(5)
    ren = ''.join(f'<rect x="44" y="{372 + j * 34}" width="{rnd.randint(300, 500)}" height="12" fill="{GRIS}"/>' for j in range(9))
    return V.svg(w, round(w * 860 / 600), (
        f'<rect x="8" y="8" width="584" height="844" fill="{PAPEL}" stroke="{INK}" stroke-width="10"/><rect x="8" y="8" width="584" height="112" fill="{CIAN2}" stroke="{INK}" stroke-width="10"/>'
        f'<text x="300" y="94" text-anchor="middle" font-family="Anton" font-size="76" fill="#fff" stroke="{INK}" stroke-width="4" paint-order="stroke">GARANTÍA</text>'
        f'<text x="44" y="214" font-family="Anton" font-size="70" fill="{INK}">TE CAMBIAMOS</text><text x="44" y="300" font-family="Anton" font-size="70" fill="{INK}">EL PROCESADOR<tspan fill="{ROJO}">*</tspan></text>'
        f'{ren}<path d="M330 740 Q370 700 400 744 T470 730 T540 740" fill="none" stroke="{INK}" stroke-width="6"/><path d="M320 760 H560" stroke="{INK}" stroke-width="4"/>'
        f'<text x="44" y="810" font-family="Comic Neue" font-weight="700" font-size="15" fill="{INK}">*SOLO SI DEMUESTRAS QUE EL ERROR TE AFECTA</text>'), vb='0 0 600 860')


def megafono(w=520):
    return V.svg(w, round(w * 300 / 420), (
        f'<g stroke="{INK}" stroke-width="10"><path d="M60 120 H130 L330 30 V270 L130 180 H60Z" fill="{ROJO}"/><path d="M130 120 L330 30 V150 H130Z" fill="url(#vp-w)" stroke="none"/>'
        f'<ellipse cx="330" cy="150" rx="34" ry="120" fill="{HUESO}"/><rect x="24" y="112" width="44" height="76" rx="12" fill="{GRIS}"/>'
        f'<path d="M150 180 L130 256 H178 L196 196" fill="{GRIS}"/></g>'
        f'<g fill="none" stroke="{INK}" stroke-width="12"><path d="M376 90 Q402 150 376 210"/><path d="M398 60 Q440 150 398 240"/></g>'), vb='0 0 420 300')


def neq(w=300, color=ROJO):
    """Signo «≠» dibujado (Bangers no lo trae)."""
    return V.svg(w, w, (f'<g stroke="{INK}" stroke-width="12" fill="{color}"><rect x="30" y="92" width="240" height="46" rx="6"/><rect x="30" y="170" width="240" height="46" rx="6"/>'
                        f'<path d="M188 30 L222 46 L120 280 L86 264Z" fill="#fff"/></g>'), vb='0 0 300 300')


def celda(txt, w=132, fondo=PAPEL, color=INK, borde=8):
    return (f'<div style="width:{w}px;height:{w}px;background:{fondo};border:{borde}px solid {INK};box-shadow:8px 8px 0 {INK};'
            f'font:400 {round(w * .62)}px/{w - 2 * borde}px Anton,sans-serif;text-align:center;color:{color}">{txt}</div>')


def recibo(l1, l2='', w=440):
    l2 = f'<br><span style="color:{ROJO}">{l2}</span>' if l2 else ''
    return (f'<div style="width:{w}px;height:{140 if l2 else 96}px;background:{PAPEL};border:8px solid {INK};box-shadow:10px 10px 0 {INK};'
            f'padding:10px 22px;font:400 44px/1.12 Anton,sans-serif;color:{INK};white-space:nowrap">{l1}{l2}</div>')


def rebobina(w=300):
    return V.svg(w, round(w * .5), f'<g fill="#fff" stroke="{INK}" stroke-width="10"><polygon points="140,10 140,140 10,75"/><polygon points="290,10 290,140 160,75"/></g>', vb='0 0 300 150')


# ───────────────────────────────────────────────────────────── 3D: el chip de tinta
MUNDO0 = r"""
const {THREE,scene,tinta,pon,q12,h,c01,T,C}=V3,K=window.__tk,E=window.__E;
const GC=new Map(),MT=new Map(),NEG=new THREE.MeshBasicMaterial({color:C.INK,side:THREE.BackSide});
const bx=(w,a,d)=>{const k=w+'|'+a+'|'+d;if(!GC.has(k))GC.set(k,new THREE.BoxGeometry(w,a,d));return GC.get(k)};
const mt=(c,o)=>{const k=c+JSON.stringify(o);if(!MT.has(k))MT.set(k,tinta(c,o));return MT.get(k)};
/* caja de tinta con contorno = copia más grande por dentro (las aristas no se abren como con el contorno por normales) */
function caja(w,a,d,c,o={}){const m=new THREE.Mesh(bx(w,a,d),mt(c,o));const g=o.g??6;if(g)m.add(new THREE.Mesh(bx(w+2*g,a+2*g,d+2*g),NEG));return m}
const ETQ=[];
function etiqueta(txt,w,a){const cv=document.createElement('canvas');cv.width=512;cv.height=Math.round(512*a/w);const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;
 const m=new THREE.Mesh(new THREE.PlaneGeometry(w,a),new THREE.MeshBasicMaterial({map:tx}));m.rotation.x=-Math.PI/2;ETQ.push({cv,tx,txt,ok:0});return m}
function pinta(){for(const e of ETQ){if(e.ok)continue;const x=e.cv.getContext('2d'),W=e.cv.width,H=e.cv.height;
 x.fillStyle='#fffaf0';x.fillRect(0,0,W,H);x.fillStyle='#ff3d1f';x.fillRect(0,H*.74,W,H*.12);x.fillStyle='#0d0d12';x.fillRect(0,0,W,12);x.fillRect(0,H-12,W,12);x.fillRect(0,0,12,H);x.fillRect(W-12,0,12,H);
 x.font=`400 ${Math.round(H*.5)}px Anton`;x.textAlign='center';x.textBaseline='middle';x.fillText(e.txt,W/2,H*.42);e.tx.needsUpdate=true;e.ok=1}}
const MALAS=[3,15,24,33,45];
/** Chip de tinta (320 px de lado a escala 1, centrado): cuerpo, patas, tapa con bisagra atrás (userData.tapa) y, con o.tabla,
 *  la tabla interior de 7×7 celdas (userData.cel; las 5 MALAS en rojo si o.malas). Inclínalo con rotation.set(.95, giro, 0). */
function chip(etq,o={}){const g=new THREE.Group(),n=o.patas??10;
 g.add(caja(320,34,320,C.GRIS,{sombra:C.INK}));
 for(let j=0;j<n;j++){const u=-135+270*j/(n-1);
  for(const [x,z,w,d] of [[u,176,12,30],[u,-176,12,30],[176,u,30,12],[-176,u,30,12]]){const p=caja(w,8,d,C.PAPEL,{g:3,sombra:C.GRIS});p.position.set(x,-8,z);g.add(p)}}
 const tapa=new THREE.Group();tapa.position.set(0,17,-130);g.add(tapa);
 const pl=caja(262,12,262,C.HUESO,{sombra:C.GRIS});pl.position.set(0,6,130);tapa.add(pl);
 if(etq){const e=etiqueta(etq,206,82);e.position.set(0,12.6,150);tapa.add(e)}
 const dd=caja(70,4,26,C.GRIS,{g:3});dd.position.set(0,13,48);tapa.add(dd);
 const cel=[];
 if(o.tabla)for(let i=0;i<7;i++)for(let k=0;k<7;k++){const id=i*7+k,m=o.malas&&MALAS.includes(id);
  const c=caja(26,16,26,m?C.ROJO:(h(id*3.3)<.3?C.CIAN:C.PAPEL),{g:3,sombra:m?C.ROJO2:C.CIAN2,brillo:false});c.position.set(-102+k*34,17,-102+i*34);c.visible=false;g.add(c);cel.push(c)}
 g.userData={tapa,cel};return g}
/** Abre la tapa (0→1) y levanta la tabla (0→1, en ola desde el centro). */
function abre(g,p,lev,q){g.userData.tapa.rotation.x=-1.8*c01(p);
 g.userData.cel.forEach((c,i)=>{const k=c01(lev*1.6-Math.hypot(i%7-3,Math.floor(i/7)-3)*.12);c.visible=k>0;c.position.y=17+k*(26+54*h(i*1.7))+(k>=1?Math.sin(q*6+i)*4:0)})}
"""


# ───────────────────────────────────────────────────────────── el gancho (cuadro 0; se repite al final para el bucle)
MON = (150, 330, 780)        # monitor del gancho: x, y, ancho


def gancho(i, o, rebobina_=True, tq=None):
    """Plana completa: fondo rojo con líneas de foco, estallido, el monitor con la división mal y «?!». El chip va en 3D.
    rebobina_=False: se queda fijo (final); tq = cuándo cae el «?!»."""
    tq = i if tq is None else tq
    enc = {'s': [[i + .42, 1], [i + .75, 0, 'in']]} if rebobina_ else None
    x, y, w = MON
    sx, sy, sw, sh = scr(x, y, w)
    pant = (pon(letra('4195835', 112, CIAN), sx - x + 34, sy - y + 22) + pon(letra('÷ 3145727', 112, CIAN), sx - x + 34, sy - y + 142)
            + pon(letra('= 1.333739', 112, '#fff', extra=f'background:{ROJO};padding:0 16px;border:7px solid {INK}'), sx - x + 22, sy - y + 268))
    hoja = (vineta(-60, -60, 1200, 2040, i, o, cont=pon(V.rayos(1200, 2040, cy=.36, n=110, seed=5, r0=.4, var=.35), 0, 0)
                   + pon(V.semitono(INK, 22, 'abajo', 6, 1200, 640), 0, 1400), fondo=ROJO, fx='corte', borde=0, sombra=0)
            + el(V.estallido(1080, 980, 18, 2), 0, 230, i, o, fx='corte', tr=enc)
            + el(V.manchas(900, 500, 22, 8), 90, 220, i, o, fx='corte')
            + el(crt(w) + pant, x, y, i, o, fx='corte', r=-3, tr=enc))
    sobre = (ono('?!', 70, 1010, 400, tq, i + .56 if rebobina_ else o, color='#fff', reg=AMA, fx='corte' if rebobina_ else 'golpe', d=.16, r=-8,
                 ox='encoge' if rebobina_ else 'corte', od=.14, vivo=None))
    return hoja, sobre


# ───────────────────────────────────────────────────────────── p01 · 0 – 6.7
def p1():
    V.nueva(P[0]); V.plana(0, 0)
    t = T
    h0, s0 = gancho(0, .75)
    mx, my, mw = 330, 540, 470
    sx, sy, sw, sh = scr(mx, my, mw)
    cuarto = (pon(V.semitono(INK, 22, 'abajo', 6, 1000, 420), 0, 360)
              + pon(f'<div style="width:1000px;height:310px;background:{HUESO};border-top:12px solid {INK}"></div>', 0, 750)
              + pon(V.semitono(GRIS, 18, 'abajo', 6, 1000, 300), 0, 762))
    hoja = (h0 + vineta(40, 250, 1000, 1060, .75, cont=cuarto, fondo=CIAN2, fx='corte')
            + el(pizarron(380), 610, 300, .75, fx='corte', r=2)
            + el(crt(mw), mx, my, .75, fx='corte')
            + el(f'<div style="width:420px;height:70px;background:{GRIS};border:8px solid {INK};box-shadow:8px 8px 0 {INK}"></div>', 400, 1040, .75, fx='corte', r=-2)
            + el(letra('4195835', 64, CIAN), sx + 26, sy + 18, t['division'], fx='barrido', d=.35)
            + el(letra('÷ 3145727', 64, CIAN), sx + 26, sy + 92, t['division'] + .45, fx='barrido', d=.35)
            + el(letra('= ?', 64, AMA), sx + 26, sy + 166, t['computadora'], t['contesta'], fx='corte', vivo='late')
            + el(letra('= 1.333739', 64, AMA), sx + 26, sy + 166, t['contesta'], t['mal'], fx='barrido', d=.4)
            + el(letra('= 1.333739', 64, '#fff', extra=f'background:{ROJO};padding:0 10px'), sx + 16, sy + 166, t['mal'], fx='corte')
            + el(V.tache(120), sx + sw - 70, sy + 150, t['mal'] + .08, fx='golpe', d=.15)
            + el(profe(380), 30, 700, .75, fx='corte', tr={'r': [[t['pide'], 0], [t['pide'] + .2, 2, 'out'], [t['mal'], 2], [t['mal'] + .15, -4, 'back']]}, org='50% 100%')
            + pie(.75, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(
                en(celda(k, 104, HUESO), 40 + j * 118, 110, .75, fx='corte', tr={'y': [[t['pide'] + .1 + j * .17, 0], [t['pide'] + .16 + j * .17, 18, 'out'], [t['pide'] + .28 + j * .17, 0, 'out']]})
                for j, k in enumerate('41958÷35')))
            + franja(.75))
    sobre = (s0 + tit('UN PROFESOR', 70, 300, 86, .78, t['contesta'], fondo=AMA, fx='izq', r=-3)
             + cart('DE MATEMÁTICAS', 74, 418, t['matematicas'], t['contesta'], size=48, fondo=PAPEL, r=2)
             + globo('A VER…', 70, 530, t['pide'], t['computadora'] + .4, size=58, r=-3)
             + ono('TAC TAC', 470, 1120, 90, t['pide'] + .2, t['computadora'], color=AMA, reg=ROJO, r=-6, vivo='vibra', amp=.4)
             + ono('?!', 260, 440, 200, t['mal'] + .1, None, color=ROJO, reg=AMA, r=-8)
             + ono('¡MAL!', 380, 930, 190, t['mal'], None, color='#fff', reg=ROJO, r=-6))
    mundo = MUNDO0 + r"""
const c=chip('PENTIUM');scene.add(c);
return t=>{pinta();const q=q12(t);c.visible=t<.75;if(!c.visible)return;
 pon(c,780,1250,0);c.scale.setScalar(Math.max(.001,K([[0,1.05],[.42,1.05],[.75,0,'in']],q)));c.rotation.set(.95,.55+q*.8,.14);
}"""
    zc = (sx + sw / 2, sy + sh / 2)
    return pag(1, hoja, sobre, camara=[cam(0, 0, 0, 1.0), cam(.75, 0, 0, 1.0, d=.01, ease='lin'), cam(t['pide'], 0, 0, 1.06, d=1.2, ease='io', dy=-60),
                                       cam(t['contesta'], 0, 0, 1.32, d=.3, ease='back', dx=zc[0] - 540, dy=zc[1] - 960),
                                       cam(t['mal'], 0, 0, 1.4, -3, d=.18, ease='back', dx=zc[0] - 540, dy=zc[1] - 960)],
               golpes=[(0, 22, .45), (t['contesta'], 10, .3), (t['mal'], 34, .6)], impactos=[(.75, '#fff'), (t['mal'], ROJO)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p02 · 6.7 – 12.9
def p2():
    V.nueva(P[1]); V.plana(0, 0)
    t = T
    cuarto = (pon(V.rayos(1000, 1060, cx=.32, cy=.62, n=60, seed=12, color=CIAN, r0=.42), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 6, 1000, 420), 0, 640))
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN2, fx='corte', r=-1, cont=cuarto)
            + el(f'<div style="width:520px;height:520px;border-radius:50%;background:{AMA};border:12px solid {INK}"></div>', 120, 560, t['error'] - .1, fx='pop', d=.2)
            + el(profe(460), 150, 520, 0, fx='corte')
            + el(V.palomita(300, CIAN), 560, 620, t['profesor2'], fx='golpe', d=.18, r=-6)
            + pie(0, fondo=AMA, cont=pon(V.semitono(ROJO, 20, 'abajo', 6, 1000, 340), 0, 0) + ''.join(pon(divsig(120, PAPEL), 60 + j * 190, 110 + (j % 2) * 40, r=(j % 3 - 1) * 10) for j in range(5)))
            + franja(0, motivo=AMA))
    sobre = (tit('Y EL ERROR…', 70, 300, 96, t['error'], None, color='#fff', fondo=INK, fx='golpe', r=-3)
             + tit('NO ES DEL PROFESOR', 70, 1150, 84, t['no'], None, fondo=CIAN, fx='izq', r=-2))
    # la rueda de sospechosos: es el procesador
    V.plana(1, 0)
    linea = ''.join(pon(f'<div style="width:1000px;border-top:{8 if j % 2 == 0 else 4}px solid {INK}"></div>', 0, 60 + j * 90)
                    + (pon(letra(f'{200 - j * 10}', 30, INK), 18, 66 + j * 90) if j % 2 == 0 else '') for j in range(12))
    pr = t['procesador']
    hoja += (vineta(50, 250, 990, 1060, t['es2'] - .3, fondo=PAPEL, fx='corte', r=1, cont=pon(V.semitono(GRIS, 22, 'abajo', 6, 990, 400), 0, 660) + linea)
             + el(V.estallido(860, 640, 16, 7, ((1, AMA), (.6, '#fff'))), 70, 470, pr, fx='pop', d=.2)
             + pie(t['es2'] - .3, fondo=ROJO, cont=pon(V.semitono(INK, 20, 'izq', 6, 1000, 340), 0, 0) + pon(V.veloces(1000, 340, 26, 12, '#fff', 0, 14), 0, 0))
             + franja(t['es2'] - .3, motivo=ROJO, r=.6))
    sobre += (cart('ES…', 74, 300, t['es2'], pr, size=56, fondo=PAPEL)
              + tit('ES EL PROCESADOR', 70, 300, 92, pr, None, color='#fff', fondo=ROJO, fx='golpe', r=-3)
              + tit('CULPABLE', 520, 1130, 96, pr + .55, None, color=ROJO, fondo=PAPEL, fx='golpe', r=-9))
    # la tabla con 5 huecos
    V.plana(1, 1)
    huecos = {2, 8, 11, 15, 18}
    dig = '21012102120121021021'
    tab = ''
    for j in range(20):
        x_, y_ = 100 + (j % 5) * 152, 600 + (j // 5) * 152
        if j in huecos:
            k = sorted(huecos).index(j)
            tab += el(celda('?', 140, INK, ROJO), x_, y_, t['numeros'] + k * .1, fx='pop', d=.15, vivo='vibra', amp=.3)
            tab += el(celda(dig[j], 140), x_, y_, t['faltan'] - .3, t['numeros'] + k * .1, fx='corte')
        else:
            tab += el(celda(dig[j], 140), x_, y_, t['faltan'] - .3 + (j % 5) * .05, fx='cae', d=.25)
    hoja += (vineta(50, 250, 990, 1060, t['faltan'] - .3, fondo=CIAN, fx='corte', r=-1, cont=pon(V.semitono(CIAN2, 22, 'abajo', 6, 990, 500), 0, 560))
             + tab
             + pie(t['faltan'] - .3, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(pon(celda('?', 120, GRIS, ROJO), 60 + j * 190, 100, r=(j % 3 - 1) * 6) for j in range(5)))
             + franja(t['faltan'] - .3, fondo=CIAN2, motivo=PAPEL, trama=INK))
    sobre += (tit('LE FALTAN', 70, 300, 104, t['faltan'], None, color='#fff', fondo=INK, fx='izq', r=-3)
              + ono('5', 640, 270, 330, t['cinco'], None, color=AMA, reg=ROJO, r=6)
              + tit('NÚMEROS', 70, 440, 96, t['numeros'], None, fondo=AMA, fx='golpe', r=-2))
    mundo = MUNDO0 + r"""
const c=chip('CPU');scene.add(c);const X=1300;
return t=>{pinta();const q=q12(t);c.visible=t>=T.procesador-.15;
 pon(c,X+560,K([[T.procesador-.15,-700],[T.procesador+.25,780,'bote']],q),0);c.scale.setScalar(1.3);c.rotation.set(.92,.3+q*.7,(h(q*5)-.5)*.04);
}"""
    return pag(2, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['error'], 0, 0, 1.08), cam(t['no'] + .3, 0, 0, 1.0, d=.4, ease='io'),
                                       cam(t['es2'] - .32, 1, 0, 1.0, d=.38), pu(pr + .1, 1, 0, 1.12), cam(pr + .7, 1, 0, 1.0, d=.5, ease='io'),
                                       cam(t['faltan'] - .32, 1, 1, 1.0, d=.38), pu(t['cinco'], 1, 1, 1.1)],
               golpes=[(t['error'], 16, .4), (t['profesor2'], 14, .3), (pr + .2, 34, .7), (pr + .55, 16, .3), (t['cinco'], 26, .5), (t['numeros'], 18, .4)],
               impactos=[(pr + .2, AMA), (t['cinco'], ROJO)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p03 · 12.9 – 19.7
def p3():
    V.nueva(P[2]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN, fx='corte', r=-1, cont=pon(V.veloces(1000, 1060, 50, 5, '#fff', 0, 16), 0, 0) + pon(V.semitono(CIAN2, 22, 'abajo', 7, 1000, 520), 0, 540))
            + el(V.estallido(900, 760, 16, 23, ((1, AMA), (.6, '#fff'))), 90, 400, t['tabla'] - .05, fx='pop', d=.2, vivo='tiembla')
            + pie(0, fondo=INK, cont=pon(V.semitono(CIAN2, 20, 'izq', 6, 1000, 340), 0, 0) + ''.join(
                en(celda(k, 110, PAPEL if j % 3 else CIAN), 50 + j * 136, 100 + (j % 2) * 30, t['tabla'] + .1 + j * .08, fx='pop', d=.15, r=(j % 3 - 1) * 5) for j, k in enumerate('2101212')))
            + franja(0, motivo=AMA))
    sobre = (tit('PARA DIVIDIR', 70, 300, 92, t['dividir'], None, color='#fff', fondo=INK, fx='izq', r=-3)
             + ono('¡RÁPIDO!', 90, 1100, 170, t['rapido'], t['consulta'], color=AMA, reg=ROJO, r=-6, ox='izq', od=.15)
             + cart('EL PROCESADOR CONSULTA…', 74, 418, t['procesador2'], None, size=46, fondo=PAPEL, r=2)
             + tit('UNA TABLA', 560, 1070, 92, t['tabla'], None, fondo=AMA, fx='golpe', r=-4)
             + tit('QUE TRAE POR DENTRO', 70, 1190, 76, t['trae'], None, color='#fff', fondo=ROJO, fx='izq', r=-2))
    # la tabla del 7 en el cuaderno
    V.plana(1, 0)
    ren = ''.join(pon(f'<div style="width:1000px;border-top:4px solid {CIAN}"></div>', 0, 120 + j * 86) for j in range(11))
    t7 = t['tabla2'] - .45
    filas = ''.join(el(letra(f'7 × {j + 1} = {7 * (j + 1)}', 66, INK, 'Comic'), 200, 450 + j * 86, t7 + j * .15, fx='barrido', d=.14) for j in range(7))
    hoja += (vineta(50, 250, 990, 1060, t['como'] - .35, fondo=PAPEL, fx='corte', r=1.2, cont=ren + pon(f'<div style="width:0;height:1060px;border-left:6px solid {ROJO}"></div>', 140, 0))
             + filas
             + el(estrella(260), 700, 430, t['siete'] + .15, fx='gira', d=.3, vivo='late', amp=.6)
             + pie(t['como'] - .35, fondo=AMA, cont=pon(V.semitono(ROJO, 20, 'abajo', 5, 1000, 340), 0, 0)
                   + pon(f'<div style="width:620px;height:70px;background:{AMA};border:9px solid {INK};box-shadow:8px 8px 0 {INK}"></div>', 160, 140, r=-8)
                   + pon(f'<div style="width:80px;height:70px;background:{ROJO};border:9px solid {INK}"></div>', 760, 98, r=-8)
                   + pon(V.svg(130, 90, f'<polygon points="0,8 120,45 0,82" fill="{HUESO}" stroke="{INK}" stroke-width="9"/>'), 50, 186, r=172))
             + franja(t['como'] - .35, fondo=CIAN2, motivo=AMA, trama=INK, r=-.6))
    sobre += (cart('ES COMO TÚ…', 74, 300, t['como'], None, size=56, fondo=AMA, r=-2)
              + tit('CON LA TABLA DEL 7', 70, 1180, 84, t['tabla2'], None, color='#fff', fondo=CIAN2, fx='izq', r=-2)
              + ono('7', 720, 520, 300, t['siete'], None, color=ROJO, reg=AMA, r=8))
    mundo = MUNDO0 + r"""
const c=chip('CPU',{tabla:1});scene.add(c);
return t=>{pinta();const q=q12(t);
 pon(c,540,K([[12.9,780],[T.consulta,760],[T.consulta+.5,820,'out']],q),0);c.scale.setScalar(K([[12.9,1.5],[T.consulta+.5,1.75,'out']],q));
 const giro=K([[12.9,0],[T.rapido,.6],[T.consulta,6.5,'out'],[19.7,7.1,'lin']],q);c.rotation.set(K([[12.9,.95],[T.consulta+.4,.78,'out']],q),giro+(t<T.consulta&&t>T.rapido?(h(q*9)-.5)*.1:0),0);
 abre(c,K([[T.consulta,0],[T.consulta+.45,1,'back']],q),K([[T.tabla-.1,0],[T.tabla+.6,1,'out']],q),q);
}"""
    return pag(3, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['rapido'], 0, 0, 1.08), cam(t['consulta'], 0, 0, 1.12, d=.7, ease='io', dy=-120),
                                       pu(t['tabla'], 0, 0, 1.2, dy=-150), cam(t['trae'] + .3, 0, 0, 1.0, d=.4, ease='io'),
                                       cam(t['como'] - .37, 1, 0, 1.0, d=.38), pu(t['siete'], 1, 0, 1.1)],
               golpes=[(t['rapido'], 18, .4), (t['tabla'], 26, .5), (t['trae'], 12, .3), (t['tabla2'], 12, .3), (t['siete'], 28, .55)],
               impactos=[(t['tabla'], AMA), (t['siete'], CIAN)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p04 · 19.7 – 27.6
def p4():
    V.nueva(P[3]); V.plana(0, 0)
    t = T
    dig = '210121012012102120121012101212'
    malas = [4, 8, 17, 19, 27]                          # las 5 casillas donde va un 2
    giro = t['hay'] + .05
    cel = ''
    for j in range(30):
        x_, y_ = 90 + (j % 6) * 140, 430 + (j // 6) * 140
        if j in malas:
            k = malas.index(j)
            tf = giro + k * .17
            cel += el(celda('2', 128, CIAN), x_, y_, t['pero'] - .2, tf + .12, fx='corte', org='50% 50%', tr={'sy': [[tf, 1], [tf + .12, .02, 'in']]})
            cel += el(celda('0', 128, ROJO, '#fff'), x_, y_, tf + .12, fx='corte', org='50% 50%', tr={'sy': [[tf + .12, .02], [tf + .26, 1, 'out']]}, vivo='tiembla', amp=.6)
            cel += el(f'<div style="width:148px;height:148px;border:12px solid {ROJO};box-shadow:0 0 0 6px {INK}"></div>', x_ - 10, y_ - 10, t['casillas'] + k * .12, tf + .12, fx='pop', d=.15, vivo='late', amp=.6)
        else:
            cel += el(celda(dig[j], 128), x_, y_, t['pero'] - .2, fx='corte')
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=AMA, fx='corte', r=-1, cont=pon(V.semitono(ROJO, 22, 'abajo', 7, 1000, 600), 0, 460))
            + cel
            + pie(0, fondo=INK, cont=pon(V.semitono(ROJO2, 20, 'der', 6, 1000, 340), 0, 0) + ''.join(
                en(celda('0', 110, ROJO, '#fff'), 60 + j * 190, 110 + (j % 2) * 26, t['cero'] + j * .08, fx='golpe', d=.15, r=(j % 3 - 1) * 6) for j in range(5)))
            + franja(0, motivo=ROJO))
    sobre = (tit('PERO…', 70, 300, 104, t['pero'], t['cinco2'], color='#fff', fondo=INK, fx='golpe', r=-4)
             + tit('EN 5 CASILLAS', 70, 300, 92, t['cinco2'], None, fondo=PAPEL, fx='izq', r=-3)
             + cart('DONDE VA UN 2', 74, 1150, t['va'], t['hay'], size=56, fondo=CIAN, r=-2)
             + tit('HAY UN 0', 70, 1150, 100, t['hay'], None, color='#fff', fondo=ROJO, fx='golpe', r=-3)
             + ono('¡CERO!', 560, 1150, 120, t['cero'], None, color=ROJO, reg=AMA, r=-4))
    # ciertas divisiones salen mal
    V.plana(1, 0)
    rec = [('12 ÷ 4 = 3', ''), ('4195835 ÷ 3145727', '= 1.333739'), ('81 ÷ 9 = 9', ''), ('5505001 ÷ 294911', '= 18.66600'), ('100 ÷ 8 = 12.5', '')]
    t0 = t['ciertas'] + .05
    ys, y_ = [], 420
    for a, b in rec:
        ys.append(y_)
        y_ += (150 if b else 106) + 20
    recs = ''
    for j, (a, b) in enumerate(rec):
        ti = t0 + j * .3
        recs += el(recibo(a, b), 470, ys[j], ti, fx='izq', d=.25, r=(j % 2) * 2 - 1)
        tm = (t['salen'] if j == 1 else t['mal2']) if b else ti + .2
        recs += el(V.tache(110) if b else V.palomita(96, CIAN), 830, ys[j] + (14 if b else 0), tm, fx='golpe', d=.15)
    hoja += (vineta(40, 250, 1000, 1060, t['asi'] - .3, fondo=PAPEL, fx='corte', r=1, cont=pon(V.semitono(CIAN, 22, 'abajo', 7, 1000, 520), 0, 540)
                    + pon(V.veloces(1000, 1060, 30, 31, HUESO, 0, 14), 0, 0))
             + recs
             + pie(t['asi'] - .3, fondo=ROJO, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(V.tache(130, PAPEL), 80 + j * 230, 100, r=(j % 2) * 10 - 5) for j in range(4)))
             + franja(t['asi'] - .3, motivo=PAPEL, r=.6))
    sobre += (tit('ASÍ QUE…', 70, 300, 100, t['asi'], t['ciertas'], fondo=AMA, fx='golpe', r=-3)
              + tit('CIERTAS DIVISIONES', 70, 300, 84, t['ciertas'], None, color='#fff', fondo=INK, fx='izq', r=-2)
              + ono('¡SALEN MAL!', 70, 1110, 150, t['mal2'], None, color=ROJO, reg=AMA, r=-5))
    mundo = MUNDO0 + r"""
const c=chip('CPU');scene.add(c);const X=1300;
return t=>{pinta();const q=q12(t);c.visible=t>=T.asi-.3;
 pon(c,X+250,720+Math.sin(q*3)*8,0);c.scale.setScalar(.82);c.rotation.set(.9,q*1.4,(h(q*7)-.5)*.05);
}"""
    return pag(4, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['pero'], 0, 0, 1.06), cam(t['casillas'], 0, 0, 1.0, d=.4, ease='io'),
                                       pu(t['hay'], 0, 0, 1.08), pu(t['cero'], 0, 0, 1.14), cam(t['asi'] - .32, 1, 0, 1.0, d=.38),
                                       pu(t['salen'], 1, 0, 1.06), pu(t['mal2'], 1, 0, 1.12)],
               golpes=[(t['pero'], 18, .4), (t['casillas'], 10, .3), (t['hay'], 14, .3), (t['cero'], 34, .7), (t['salen'], 18, .4), (t['mal2'], 26, .5)],
               impactos=[(t['pero'], ROJO), (t['cero'], INK), (t['mal2'], ROJO)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p05 · 27.6 – 34.35
def p5():
    V.nueva(P[4]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=ROJO, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cy=.5, n=90, seed=41, r0=.42, var=.35), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 7, 1000, 520), 0, 540))
            + el(V.estallido(980, 900, 20, 43, ((1, AMA), (.66, '#fff'))), 50, 330, t['pentium'] - .03, fx='pop', d=.2, vivo='tiembla', amp=1.5)
            + pie(0, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(
                pon(f'<div style="width:120px;height:120px;background:{GRIS};border:8px solid {HUESO}"></div>', 60 + j * 190, 100 + (j % 2) * 30, r=(j % 3 - 1) * 8) for j in range(5)))
            + franja(0, motivo=AMA))
    sobre = (tit('ESE PROCESADOR…', 70, 300, 92, t['ese'], None, color='#fff', fondo=INK, fx='izq', r=-3)
             + ono('PENTIUM', 60, 980, 210, t['pentium'], None, color=AMA, reg=CIAN, r=-6)
             + tit('DE INTEL', 560, 1180, 84, t['intel'], None, color='#fff', fondo=CIAN2, fx='golpe', r=3))
    # 1994
    V.plana(0, 1)
    flop = ''.join(el(disquete(140, (CIAN2, ROJO, GRIS, AMA)[j % 4]), 90 + (j % 2) * 180, 790 + (j // 2) * 190, t['y1994'] + .2 + j * .1, fx='cae', d=.3, r=(j % 3 - 1) * 12) for j in range(4))
    sx, sy, sw, sh = scr(500, 700, 420)
    hoja += (vineta(40, 250, 1000, 1060, t['estamos'] - .35, fondo=CIAN, fx='corte', r=1, cont=pon(V.semitono(CIAN2, 22, 'abajo', 7, 1000, 520), 0, 540)
                    + pon(V.rayos(1000, 1060, cx=.3, cy=.3, n=50, seed=44, color='#fff', r0=.5), 0, 0))
             + el(crt(420), 500, 700, t['estamos'] - .1, fx='cae', d=.3)
             + el(gabinete(440), 490, 1090, t['estamos'] - .1, fx='cae', d=.3)
             + el(letra('C:\\&gt;_', 56, CIAN), sx + 24, sy + 24, t['estamos'] + .4, fx='barrido', d=.2, vivo='late')
             + flop
             + pie(t['estamos'] - .35, fondo=ROJO, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(disquete(140, (CIAN2, GRIS, AMA)[j % 3]), 70 + j * 190, 90 + (j % 2) * 30, r=(j % 3 - 1) * 10) for j in range(5)))
             + franja(t['estamos'] - .35, fondo=CIAN2, motivo=PAPEL, trama=INK, r=-.6))
    sobre += (cart('Y ESTAMOS EN…', 74, 300, t['estamos'], None, size=56, fondo=PAPEL, r=-2)
              + ono('1994', 60, 400, 330, t['y1994'], None, color='#fff', reg=ROJO, r=-5))
    mundo = MUNDO0 + r"""
const a=chip('CPU');scene.add(a);const b=chip('PENTIUM');scene.add(b);
return t=>{pinta();const q=q12(t),pt=t>=T.pentium-.05,g=pt?b:a;a.visible=!pt;b.visible=pt;
 const s=K([[27.6,1.5],[T.ese,1.5],[T.ese+.3,1.9,'back'],[T.pentium-.05,1.9],[T.pentium+.15,2.25,'back']],q);
 pon(g,540,780+Math.sin(q*2)*8,0);g.scale.setScalar(s);g.rotation.set(.98,K([[27.6,-.6],[T.pentium-.05,1.1],[T.pentium+.25,1.1+6.28,'out'],[34.4,1.1+6.28+.9,'lin']],q),.1);
}"""
    return pag(5, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['ese'], 0, 0, 1.06), pu(t['pentium'], 0, 0, 1.14), cam(t['intel'] - .2, 0, 0, 1.0, d=.4, ease='io'),
                                       cam(t['estamos'] - .37, 0, 1, 1.0, d=.38), pu(t['y1994'], 0, 1, 1.12)],
               golpes=[(t['ese'], 14, .3), (t['pentium'], 36, .7), (t['intel'], 18, .4), (t['y1994'], 34, .7)],
               impactos=[(t['pentium'], AMA), (t['y1994'], INK)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p06 · 34.35 – 43.3
def p6():
    V.nueva(P[5]); V.plana(0, 0)
    t = T
    av, oc = t['avisa'], t['octubre']
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=CIAN, fx='corte', r=1, cont=pon(V.semitono(CIAN2, 22, 'abajo', 7, 1000, 520), 0, 540)
                   + pon(V.nube(300, 110, 5, 3), 300, 160, vivo='flota') + pon(f'<div style="width:1000px;height:70px;background:{GRIS};border-top:10px solid {INK}"></div>', 0, 990))
            + el(torre(330), 640, 470, 0, fx='abajo', d=.35)
            + el(profe(330, CIAN2), 60, 820, 0, fx='corte')
            + el(sobre_carta(170), 250, 820, av, t['intel2'] + .45, fx='pop', d=.15,
                 tr={'x': [[av + .1, 0], [t['intel2'] + .3, 480, 'io']], 'y': [[av + .1, 0], [av + .4, -260, 'out'], [t['intel2'] + .3, -170, 'in']], 'r': [[av + .1, 0], [t['intel2'] + .3, 20, 'lin']]})
            + el(calendario('OCTUBRE', 330, marca=17), 80, 430, oc, fx='cae', d=.3, r=-4)
            + pie(0, fondo=INK, cont=pon(V.semitono(CIAN2, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(pon(sobre_carta(150), 70 + j * 190, 110 + (j % 2) * 30, r=(j % 3 - 1) * 8) for j in range(5)))
            + franja(0, motivo=PAPEL))
    sobre = (tit('EL PROFESOR LE AVISA', 70, 300, 80, t['profesor3'], None, color='#fff', fondo=INK, fx='izq', r=-2)
             + ono('¡TOC TOC!', 470, 1040, 120, t['intel2'] + .3, t['pero2'], color=AMA, reg=ROJO, r=-5)
             + tit('PERO…', 70, 1170, 100, t['pero2'], None, color='#fff', fondo=ROJO, fx='golpe', r=-4))
    # el calendario se regresa hasta junio
    V.plana(1, 0)
    cx, cy, cw = 190, 470, 700
    meses = [('OCTUBRE', t['sabia'] - .25), ('SEPTIEMBRE', 38.75), ('AGOSTO', 39.0), ('JULIO', 39.25), ('JUNIO', 39.5)]
    mm = ''
    for j, (m, ti) in enumerate(meses):
        tf = meses[j + 1][1] if j + 1 < len(meses) else None
        mm += el(f'<div class="tit" style="width:{cw - 40}px;text-align:center;font-size:{120 if len(m) < 9 else 100}px;color:#fff;-webkit-text-stroke:7px {INK};paint-order:stroke fill">{m}</div>',
                 cx + 20, cy + 58 * cw / 380 + (8 if len(m) < 9 else 18), ti, tf, fx='barridov', d=.1)
    hoja += (vineta(40, 250, 1000, 1060, t['sabia'] - .35, fondo=AMA, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cy=.5, n=70, seed=61, color=ROJO, r0=.5), 0, 0))
             + el(calendario('', cw, marca=4), cx, cy, t['sabia'] - .35, fx='corte', r=1.5, tr={'y': [[38.6, 0], [38.66, 14, 'out'], [38.75, 0], [38.91, 14, 'out'], [39.0, 0], [39.16, 14, 'out'], [39.25, 0], [39.41, 14, 'out'], [39.5, 0]]})
             + mm
             + el(rebobina(220), 760, 380, 38.6, t['junio'], fx='pop', d=.12, vivo='vibra', amp=.4)
             + pie(t['sabia'] - .35, fondo=ROJO, cont=pon(V.semitono(INK, 20, 'der', 6, 1000, 340), 0, 0) + ''.join(pon(calendario('', 150), 60 + j * 190, 60 + (j % 2) * 24, r=(j % 3 - 1) * 8) for j in range(5)))
             + franja(t['sabia'] - .35, motivo=AMA, r=.6))
    sobre += (tit('INTEL YA SABÍA', 70, 300, 96, t['sabia'] - .05, None, color='#fff', fondo=INK, fx='golpe', r=-3)
              + cart('DEL ERROR', 74, 420, t['error2'], None, size=52, fondo=PAPEL, r=2)
              + ono('¡DESDE JUNIO!', 60, 1130, 140, t['junio'], None, color=ROJO, reg=AMA, r=-5))
    # y no dijo nada
    V.plana(1, 1)
    hoja += (vineta(40, 250, 1000, 1060, t['no2'] - .3, fondo=INK, fx='corte', r=1, cont=pon(V.rayos(1000, 1060, cx=.55, cy=.55, n=60, seed=62, color=GRIS, r0=.5), 0, 0)
                    + pon(V.semitono(CIAN2, 22, 'abajo', 6, 1000, 400), 0, 660))
             + el(torre(400, ojos='lado'), 520, 380, t['no2'] - .3, fx='corte', r=-2)
             + el(mano(220), 609, 790, t['dijo'], fx='abajo', d=.3, r=4)
             + pie(t['no2'] - .3, fondo=GRIS, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0)
                   + pon(caja(380, 230, AMA, 10, 'position:relative', letra('CONFIDENCIAL', 52, ROJO, extra='position:absolute;left:30px;top:70px;transform:rotate(-8deg)')), 300, 50))
             + franja(t['no2'] - .3, fondo=GRIS, motivo=INK, trama=INK))
    sobre += (tit('Y NO DIJO NADA', 70, 300, 96, t['no2'], None, fondo=PAPEL, fx='izq', r=-2)
              + ono('¡SHHH!', 70, 640, 200, t['nada'] - .1, None, color=CIAN, reg=ROJO, r=-8))
    return pag(6, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['intel2'] + .3, 0, 0, 1.06), pu(t['octubre'], 0, 0, 1.1), cam(t['octubre'] + .4, 0, 0, 1.0, d=.4, ease='io'),
                                       pu(t['pero2'], 0, 0, 1.08), cam(t['sabia'] - .37, 1, 0, 1.0, d=.38), pu(t['junio'], 1, 0, 1.14),
                                       cam(t['no2'] - .32, 1, 1, 1.0, d=.38), pu(t['nada'] - .1, 1, 1, 1.1)],
               golpes=[(t['octubre'], 22, .45), (t['pero2'], 18, .4), (t['junio'], 34, .7), (t['dijo'] + .2, 14, .3), (t['nada'] - .1, 22, .5)],
               impactos=[(t['pero2'], ROJO), (t['junio'], INK)])


# ───────────────────────────────────────────────────────────── p07 · 43.3 – 53.05
def p7():
    V.nueva(P[6]); V.plana(0, 0)
    t = T
    portada = (f'<div style="position:relative;width:600px;height:800px;background:{PAPEL};border:12px solid {INK};box-shadow:16px 16px 0 {INK};overflow:hidden">'
               f'<div style="position:absolute;left:0;top:0;width:600px;height:150px;background:{ROJO};border-bottom:10px solid {INK}"></div>'
               f'<div class="tit" style="position:absolute;left:30px;top:6px;font-size:120px;color:#fff;-webkit-text-stroke:6px {INK};paint-order:stroke fill">REVISTA</div>'
               f'<div style="position:absolute;left:0;top:160px">{V.semitono(CIAN, 18, "abajo", 6, 600, 640)}</div>'
               f'<div class="tit" style="position:absolute;left:30px;top:190px;font-size:76px;color:{INK}">¿QUÉ TAN<br>SEGUIDO FALLA?</div>'
               f'<div style="position:absolute;left:150px;top:420px;width:300px;height:300px;background:{GRIS};border:10px solid {INK};box-shadow:12px 12px 0 {INK}"></div>'
               f'<div style="position:absolute;left:210px;top:480px;width:180px;height:180px;background:{HUESO};border:8px solid {INK}"></div></div>')
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=AMA, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cy=.5, n=70, seed=71, color='#fff', r0=.5), 0, 0) + pon(V.semitono(ROJO, 22, 'abajo', 7, 1000, 500), 0, 560))
            + el(portada, 200, 400, t['revista'] - .1, fx='cae', d=.35, r=-4, vivo='flota', amp=.4)
            + pie(0, fondo=INK, cont=pon(V.semitono(ROJO2, 20, 'izq', 6, 1000, 340), 0, 0) + ''.join(pon(f'<div style="width:130px;height:170px;background:{(PAPEL, CIAN, AMA)[j % 3]};border:8px solid {HUESO}"></div>', 70 + j * 190, 80 + (j % 2) * 30, r=(j % 3 - 1) * 9) for j in range(5)))
            + franja(0, motivo=AMA))
    sobre = (cart('SEGÚN UNA REVISTA…', 74, 300, t['segun'], None, size=56, fondo=PAPEL, r=-2)
             + tit('SOLO FALLA EN…', 70, 1180, 92, t['solo'], None, color='#fff', fondo=ROJO, fx='izq', r=-2))
    # 1 de cada 9 mil millones
    V.plana(0, 1)
    campo = (f'<div style="position:absolute;left:0;top:0;width:1000px;height:1060px;background:radial-gradient(circle,{CIAN} 0 5px,transparent 6px) 0 0/22px 22px,'
             f'radial-gradient(circle,{CIAN2} 0 4px,transparent 5px) 11px 11px/22px 22px"></div>')
    hoja += (vineta(40, 250, 1000, 1060, t['una'] - .3, fondo=INK, fx='corte', r=1, cont=pon(campo, 0, 0) + pon(V.semitono(INK, 22, 'arriba', 5, 1000, 300), 0, 0))
             + el(f'<div style="width:70px;height:70px;border-radius:50%;background:{ROJO};border:8px solid {INK};box-shadow:0 0 0 10px #fff,0 0 0 18px {INK}"></div>', 760, 360, t['una'], fx='pop', d=.2, vivo='late', amp=2)
             + el(V.flecha(100, 34, '#fff'), 300, 400, t['una'] + .1, fx='corte', w=100, h=0, tr={'w': [[t['una'] + .1, 40], [t['una'] + .4, 420, 'out']]})
             + pie(t['una'] - .3, fondo=CIAN, cont=pon(V.semitono(CIAN2, 20, 'abajo', 6, 1000, 340), 0, 0) + ''.join(pon(divsig(110, PAPEL), 60 + j * 150, 100 + (j % 2) * 40) for j in range(6))
                   + en(divsig(110, ROJO), 960, 100, t['nueve'], fx='golpe', d=.15))
             + franja(t['una'] - .3, fondo=CIAN2, motivo=PAPEL, trama=INK, r=-.6))
    sobre += (ono('1', 110, 300, 260, t['una'], None, color=ROJO, reg='#fff', r=-6)
              + cart('DE CADA', 300, 520, t['cada'], None, size=56, fondo=PAPEL, r=-3)
              + ono('9', 70, 650, 380, t['nueve'], None, color=AMA, reg=ROJO, r=-5)
              + ono('MIL', 330, 740, 230, t['mil'], None, color='#fff', reg=ROJO, r=-3)
              + ono('MILLONES', 70, 1000, 190, t['millones'], None, color=AMA, reg=CIAN, r=-4)
              + tit('DE DIVISIONES', 360, 1210, 70, t['divisiones2'], None, color='#fff', fondo=ROJO, fx='izq', r=-2))
    # casi nunca
    V.plana(1, 1)
    hoja += (vineta(40, 250, 1000, 1060, t['casi'] - .3, fondo=CIAN, fx='corte', r=-1, cont=pon(V.semitono('#fff', 22, 'arriba', 6, 1000, 400), 0, 0) + pon(V.nube(360, 130, 6, 9), 60, 600, vivo='flota')
                    + pon(f'<div style="width:1000px;height:140px;background:{AMA};border-top:10px solid {INK}"></div>', 0, 920))
             + el(torre(380, ojos='tranqui', lentes=True), 560, 330, t['casi'] - .3, fx='corte', r=3, vivo='flota', amp=.5)
             + pie(t['casi'] - .3, fondo=AMA, cont=pon(V.semitono(ROJO, 20, 'abajo', 5, 1000, 340), 0, 0) + pon(V.nube(520, 180, 7, 15), 260, 120))
             + franja(t['casi'] - .3, motivo=CIAN))
    sobre += (globo('CASI NUNCA.', 70, 430, t['casi'], None, size=96, cola='der', r=-3))
    V.plana(0, 0)                       # «PUES NO.» va pegado a la pantalla: coordenadas de pantalla, no de la plana (1, 1)
    fijo = (el(f'<div style="position:absolute;inset:0;background:{INK}"></div>{V.rayos(1080, 1920, cy=.42, n=120, seed=21, color=ROJO, r0=.5, var=.4)}', 0, 0, t['pues'] - .03, None, fx='corte', w=1080, h=1920)
            + V.ono('PUES', 110, 500, 330, t['pues'], None, color='#fff', reg=CIAN, r=-6, d=.14)
            + V.ono('NO.', 90, 800, 560, t['no3'], None, color=ROJO, reg=AMA, r=-4, d=.14, vivo='vibra', amp=.4))
    return pag(7, hoja, sobre, fijo, camara=[cam(0, 0, 0, 1.0), pu(t['revista'] + .2, 0, 0, 1.08), cam(t['solo'], 0, 0, 1.0, d=.4, ease='io'),
                                             cam(t['una'] - .32, 0, 1, 1.0, d=.38), pu(t['nueve'], 0, 1, 1.1), pu(t['millones'], 0, 1, 1.16), cam(t['divisiones2'], 0, 1, 1.0, d=.5, ease='io'),
                                             cam(t['casi'] - .32, 1, 1, 1.0, d=.38)],
               golpes=[(t['revista'] + .2, 18, .4), (t['una'], 18, .4), (t['nueve'], 26, .5), (t['mil'], 18, .4), (t['millones'], 30, .6), (t['pues'], 20, .3), (t['no3'], 40, .5)],
               impactos=[(t['nueve'], AMA), (t['pues'] - .03, '#fff')])


# ───────────────────────────────────────────────────────────── p08 · 53.05 – 59.6
def p8():
    V.nueva(P[7]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=PAPEL, fx='corte', r=1, cont=pon(V.rayos(1000, 1060, cx=.75, cy=.4, n=60, seed=81, color=HUESO, r0=.45), 0, 0) + pon(V.semitono(CIAN, 22, 'abajo', 7, 1000, 480), 0, 580))
            + el(torre(400, ojos='tranqui'), 560, 300, 0, fx='corte', r=-2, tr={'r': [[t['grave'], -2], [t['grave'] + .2, 3, 'back']]})
            + pie(0, fondo=CIAN2, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + pon(V.nube(400, 150, 6, 4), 80, 150) + pon(V.nube(360, 130, 6, 8), 560, 170))
            + franja(0, motivo=CIAN))
    sobre = (tit('INTEL DICE…', 70, 300, 100, t['intel4'], None, color='#fff', fondo=CIAN2, fx='izq', r=-3)
             + globo('NO ES<br>GRAVE.', 70, 560, t['grave'] - .3, None, size=104, cola='der', r=-4))
    # la garantía y la letra chiquita
    V.plana(1, 0)
    dx_, dy_ = 90, 320
    hoja += (vineta(40, 250, 1000, 1060, t['solo2'] - .3, fondo=AMA, fx='corte', r=-1, cont=pon(V.semitono(ROJO, 22, 'abajo', 6, 1000, 460), 0, 600))
             + el(documento(600), dx_, dy_, t['solo2'] - .2, fx='cae', d=.3, r=-2)
             + el(lupa(380), 420, 1000, t['si'] - .3, fx='der', d=.3, tr={'x': [[t['si'], 0], [t['demuestras'], -230, 'io'], [t['error3'], -60, 'io']], 'y': [[t['si'], 0], [t['demuestras'], -30, 'io']]}, vivo='flota')
             + pie(t['solo2'] - .3, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0)
                   + ''.join(pon(f'<div style="width:{130 - j * 18}px;height:{130 - j * 18}px;background:{GRIS};border:8px solid {HUESO}"></div>', 60 + j * 180, 100 + j * 12) for j in range(6)))
             + franja(t['solo2'] - .3, fondo=CIAN2, motivo=AMA, trama=INK, r=.6))
    sobre += (ono('*', 560, 470, 300, t['si'] - .2, None, color=ROJO, reg=AMA, r=0, vivo='late')
              + cart('*SOLO SI DEMUESTRAS', 74, 1100, t['demuestras'], None, size=50, fondo='#fff', fx='pop', r=-2)
              + cart('QUE EL ERROR TE AFECTA', 74, 1190, t['error3'], None, size=50, fondo='#fff', fx='pop', r=1.5)
              + ono('¡¿QUÉ?!', 330, 860, 150, t['afecta'], None, color=AMA, reg=ROJO, r=8))
    mundo = MUNDO0 + r"""
const c=chip('PENTIUM');scene.add(c);const X=1300;
return t=>{pinta();const q=q12(t);c.visible=t>=T.solo2-.3;
 pon(c,X+800,K([[T.cambia-.1,1600],[T.cambia+.25,700,'bote']],q),0);c.scale.setScalar(.72);
 c.rotation.set(.9,K([[T.cambia,0],[T.cambia+.5,6.28,'out'],[59.7,6.28+2,'lin']],q),.12);
}"""
    return pag(8, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['grave'], 0, 0, 1.1), cam(t['solo2'] - .32, 1, 0, 1.0, d=.38),
                                       cam(t['si'], 1, 0, 1.12, d=.55, ease='io', dx=-80, dy=-20), pu(t['afecta'], 1, 0, 1.18, dx=-80)],
               golpes=[(t['grave'], 22, .45), (t['cambia'] + .25, 16, .35), (t['si'] - .2, 14, .3), (t['afecta'], 28, .55)],
               impactos=[(t['afecta'], AMA)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p09 · 59.6 – 65.7
def p9():
    V.nueva(P[8]); V.plana(0, 0)
    t = T
    tits = ['¡FALLA EL PENTIUM!', 'INTEL LO SABÍA', '¿Y MIS DIVISIONES?', '¡ESCÁNDALO!']
    pila = ''.join(el(periodico(tt, 540, j + 3, (CIAN, AMA, ROJO, CIAN2)[j]), 150 + (j % 2) * 90, 390 + j * 190, t['polemica'] + j * .38, fx='cae', d=.3, r=(4, -5, 3, -3)[j]) for j, tt in enumerate(tits))
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=ROJO, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cy=.6, n=80, seed=91, r0=.45), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 7, 1000, 520), 0, 540))
            + pila
            + pie(0, fondo=PAPEL, cont=pon(V.semitono(GRIS, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(periodico('¡PENTIUM!', 260, 9 + j), 20 + j * 250, 80 + (j % 2) * 30, r=(j % 3 - 1) * 7) for j in range(4)))
            + franja(0, motivo=PAPEL))
    sobre = (tit('LA POLÉMICA…', 70, 300, 100, t['polemica'], None, color='#fff', fondo=INK, fx='izq', r=-3)
             + ono('¡CRECE!', 520, 1150, 140, t['crece'], None, color=AMA, reg=CIAN, r=-6))
    # IBM deja de vender
    V.plana(1, 0)
    pos = [(110, 930), (390, 930), (670, 930), (250, 690), (530, 690), (390, 450)]
    cajas = ''.join(el(caja_pc(270), x, y, t['ibm'] + j * .08, fx='cae', d=.3) for j, (x, y) in enumerate(pos))
    sellos = ''.join(el(f'<div style="width:210px;height:62px;border:8px solid {ROJO};font:400 40px/46px Anton;color:{ROJO};text-align:center">NO SE VENDE</div>', x + 30, y + 150,
                        t['computadoras'] + j * .14, fx='golpe', d=.12, r=-14) for j, (x, y) in enumerate(pos[:5]))
    hoja += (vineta(40, 250, 1000, 1060, t['ibm'] - .3, fondo=CIAN, fx='corte', r=1, cont=pon(V.semitono(CIAN2, 22, 'abajo', 7, 1000, 520), 0, 540)
                    + pon(f'<div style="width:1000px;height:90px;background:{GRIS};border-top:10px solid {INK}"></div>', 0, 970))
             + cajas + sellos
             + pie(t['ibm'] - .3, fondo=INK, cont=pon(V.semitono(ROJO2, 20, 'der', 6, 1000, 340), 0, 0) + ''.join(pon(caja_pc(180, True), 40 + j * 240, 60, r=(j % 3 - 1) * 5) for j in range(4)))
             + franja(t['ibm'] - .3, fondo=ROJO2, motivo=PAPEL, trama=INK, r=-.6))
    sobre += (tit('IBM', 70, 300, 150, t['ibm'], None, color='#fff', fondo=CIAN2, fx='golpe', r=-4)
              + tit('DEJA DE VENDER', 370, 316, 80, t['deja'], None, color='#fff', fondo=ROJO, fx='der', r=3)
              + el(f'<div style="width:760px;height:180px;border:16px solid {ROJO};background:rgba(255,250,240,.0);font:400 120px/150px Anton;color:{ROJO};text-align:center;'
                   f'-webkit-text-stroke:3px {INK}">NO SE VENDE</div>', 150, 600, t['vender'] + .1, fx='golpe', d=.18, r=-12)
              + cart('COMPUTADORAS CON INTEL', 74, 1200, t['computadoras'], None, size=48, fondo=AMA, r=-2))
    return pag(9, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['crece'], 0, 0, 1.1), cam(t['crece'] + .5, 0, 0, 1.0, d=.6, ease='io'),
                                       cam(t['ibm'] - .32, 1, 0, 1.0, d=.38), pu(t['vender'] + .1, 1, 0, 1.12), cam(t['computadoras'], 1, 0, 1.0, d=.4, ease='io')],
               golpes=[(t['polemica'] + .3, 12, .3), (t['crece'], 26, .5), (61.0, 14, .3), (t['ibm'] + .25, 18, .4), (t['vender'] + .1, 36, .7)],
               impactos=[(t['crece'], AMA), (t['vender'] + .1, ROJO)])


# ───────────────────────────────────────────────────────────── p10 · 65.7 – 78.2
def p10():
    V.nueva(P[9]); V.plana(0, 0)
    t = T
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=PAPEL, fx='corte', r=-1, cont=pon(V.semitono(CIAN, 22, 'abajo', 7, 1000, 560), 0, 500) + pon(V.rayos(1000, 1060, cy=.75, n=60, seed=101, color=HUESO, r0=.45), 0, 0))
            + el(calendario('DICIEMBRE', 330, color=CIAN2, marca=20), 620, 300, t['diciembre'], fx='cae', d=.3, r=4)
            + pie(0, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(
                pon(f'<div style="width:110px;height:110px;background:{GRIS};border:8px solid {HUESO}"></div>', 50 + j * 160, 100 + (j % 2) * 30, r=(j % 3 - 1) * 8) for j in range(6)))
            + franja(0, motivo=CIAN))
    sobre = (tit('EN DICIEMBRE', 70, 300, 92, t['diciembre'], None, color='#fff', fondo=INK, fx='izq', r=-3)
             + tit('INTEL ACEPTA CAMBIAR', 70, 420, 70, t['acepta'], None, fondo=AMA, fx='izq', r=-2)
             + el(V.palomita(280, CIAN), 380, 600, t['acepta'] + .1, t['todos'], fx='golpe', d=.18)
             + ono('¡TODOS!', 70, 1000, 210, t['todos'], None, color=CIAN, reg=ROJO, r=-6)
             + cart('LOS PROCESADORES CON EL ERROR', 74, 1210, t['procesadores'], None, size=40, fondo=PAPEL, r=1.5))
    # enero: 475 millones
    V.plana(0, 1)
    bil = ''
    for j in range(12):
        t0 = t['n475'] - .2 + j * .3
        bil += en(V.billete(220) + (f'<div style="position:absolute;left:60px;top:-70px">{V.estallido(130, 150, 7, 40 + j, ((1, ROJO), (.6, AMA)), 6)}</div>' if j % 3 == 0 else ''),
                  40 + (j * 337) % 740, -150, t0, t0 + 2.8, fx='corte', r=(j * 47) % 60 - 30,
                  tr={'y': [[t0, 0], [t0 + 2.8, 1400, 'lin']], 'r': [[t0, 0], [t0 + 2.8, (-1) ** j * 70, 'lin']], 'x': [[t0, 0], [t0 + 1.4, (-1) ** j * 60, 'io'], [t0 + 2.8, 0, 'io']]})
    hoja += (vineta(40, 250, 1000, 1060, t['enero'] - .3, fondo=INK, fx='corte', r=1, cont=pon(V.semitono(ROJO2, 22, 'abajo', 7, 1000, 600), 0, 460) + bil)
             + el(calendario('ENERO', 300, marca=17), 660, 300, t['enero'], fx='cae', d=.3, r=-4)
             + pie(t['enero'] - .3, fondo=ROJO, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(V.billete(180), 60 + j * 230, 90 + (j % 2) * 40, r=(j * 53) % 50 - 25) for j in range(4)))
             + franja(t['enero'] - .3, fondo=ROJO2, motivo=AMA, trama=INK, r=.6))
    sobre += (tit('EN ENERO', 70, 300, 92, t['enero'], None, color='#fff', fondo=ROJO, fx='izq', r=-3)
              + tit('UN CARGO DE', 70, 420, 80, t['cargo'], None, fondo=AMA, fx='izq', r=-2)
              + V.cuenta([[0, 0], [t['n475'], 475, .55]], 60, 530, 400, t['n475'], None, color=AMA, reg=ROJO, r=-4)
              + ono('MILLONES', 64, 910, 170, t['millones2'], None, color='#fff', reg=ROJO, r=-4)
              + tit('DE DÓLARES', 70, 1140, 100, t['dolares'], None, fondo=AMA, fx='golpe', r=-3))
    _reg('475', 60, 530, 400, t['n475'], None, .5)
    # por esos cambios: chip = billetes
    V.plana(1, 1)
    hoja += (vineta(40, 250, 1000, 1060, t['esos'] - .3, fondo=AMA, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cy=.55, n=70, seed=103, color='#fff', r0=.5), 0, 0) + pon(V.semitono(ROJO, 22, 'abajo', 6, 1000, 460), 0, 600))
             + el(neq(260, PAPEL).replace('<path d="M188 30 L222 46 L120 280 L86 264Z" fill="#fff"/>', ''), 400, 600, t['esos'], fx='pop', d=.2)
             + ''.join(el(V.billete(260), 640 + (j % 2) * 20, 860 - j * 62, t['esos'] + .1 + j * .08, fx='cae', d=.25, r=(j % 3 - 1) * 6) for j in range(7))
             + pie(t['esos'] - .3, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'der', 6, 1000, 340), 0, 0) + ''.join(pon(V.billete(170), 50 + j * 240, 100 + (j % 2) * 30, r=(j % 3 - 1) * 12) for j in range(4)))
             + franja(t['esos'] - .3, motivo=AMA))
    sobre += (tit('POR ESOS CAMBIOS', 70, 300, 96, t['esos'], None, color='#fff', fondo=INK, fx='golpe', r=-3)
              + ono('¡AUCH!', 70, 1080, 170, t['cambios'] + .2, None, color=ROJO, reg=AMA, r=-6))
    mundo = MUNDO0 + r"""
const L=[];for(let i=0;i<26;i++){const c=chip(null,{patas:4});c.visible=false;scene.add(c);L.push(c)}
const big=chip('PENTIUM');scene.add(big);const X=1300,Y=2200;
return t=>{pinta();const q=q12(t);
 L.forEach((c,i)=>{const t0=T.todos-.15+i*.075,p=c01((q-t0)/.55);c.visible=q>=t0&&t<T.enero;if(!c.visible)return;
  const x=200+((i*137)%620),yf=900-Math.floor(i/6)*70-h(i)*30;
  pon(c,x,-200+(yf+200)*E.bote(p),40*i);c.scale.setScalar(.46);c.rotation.set(.9+(h(i*3)-.5)*.6,i+q*(p<1?3:0),(h(i*5)-.5)*.8)});
 big.visible=t>=T.esos-.3;pon(big,X+250,Y+K([[T.esos-.3,-900],[T.esos+.05,760,'bote']],q),0);big.scale.setScalar(.95);big.rotation.set(.92,q*1.3,.1);
}"""
    return pag(10, hoja, sobre, camara=[cam(0, 0, 0, 1.0), pu(t['diciembre'], 0, 0, 1.06), cam(t['acepta'], 0, 0, 1.0, d=.4, ease='io'), pu(t['todos'], 0, 0, 1.1),
                                        cam(t['procesadores'] + .3, 0, 0, 1.0, d=.5, ease='io'),
                                        cam(t['enero'] - .32, 0, 1, 1.0, d=.38), pu(t['n475'], 0, 1, 1.14), pu(t['millones2'], 0, 1, 1.08), cam(t['dolares'] + .4, 0, 1, 1.0, d=.6, ease='io'),
                                        cam(t['esos'] - .32, 1, 1, 1.0, d=.38), pu(t['cambios'] + .2, 1, 1, 1.1)],
               golpes=[(t['diciembre'], 14, .3), (t['todos'], 30, .6), (t['procesadores'], 18, .9), (t['enero'], 14, .3), (t['n475'], 36, .7), (t['millones2'], 24, .5), (t['dolares'], 16, .4),
                       (t['esos'] + .05, 22, .45), (t['cambios'] + .2, 24, .5)],
               impactos=[(t['todos'], CIAN), (t['n475'], ROJO), (t['cambios'] + .2, INK)], mundo=mundo)


# ───────────────────────────────────────────────────────────── p11 · 78.2 – 90.0
def p11():
    V.nueva(P[10]); V.plana(0, 0)
    t = T
    roja = (7, 5)
    g = ''
    for f_ in range(9):
        for c_ in range(11):
            g += pon(f'<div style="width:70px;height:70px;background:{PAPEL if (f_ + c_) % 5 else CIAN};border:6px solid {INK}"></div>', 60 + c_ * 80, 120 + f_ * 80)
    hoja = (vineta(40, 250, 1000, 1060, 0, fondo=AMA, fx='corte', r=1, cont=pon(V.semitono(ROJO, 22, 'abajo', 6, 1000, 400), 0, 660) + g)
            + el(f'<div style="width:70px;height:70px;background:{ROJO};border:6px solid {INK}"></div>', 40 + 60 + roja[0] * 80, 250 + 120 + roja[1] * 80, t['error5'] - .1, fx='pop', d=.15, vivo='late', amp=1.5)
            + el(lupa(340), 120, 700, t['asi2'], fx='der', d=.3, vivo='flota',
                 tr={'x': [[t['asi2'] + .3, 0], [t['encuentras'], 360, 'io'], [t['encuentras'] + .5, 120, 'io'], [t['error5'] - .15, 430, 'io']],
                     'y': [[t['asi2'] + .3, 0], [t['encuentras'], -280, 'io'], [t['encuentras'] + .5, -80, 'io'], [t['error5'] - .15, -200, 'io']]})
            + pie(0, fondo=INK, cont=pon(V.semitono(GRIS, 20, 'arriba', 5, 1000, 340), 0, 0) + ''.join(pon(celda('?' if j != 3 else '0', 110, PAPEL if j != 3 else ROJO), 60 + j * 160, 100 + (j % 2) * 30, r=(j % 3 - 1) * 6) for j in range(6)))
            + franja(0, motivo=ROJO))
    sobre = (tit('ASÍ QUE…', 70, 300, 100, t['asi2'], t['encuentras'], fondo=PAPEL, fx='golpe', r=-3)
             + tit('SI ENCUENTRAS UN ERROR', 70, 300, 80, t['encuentras'], None, color='#fff', fondo=INK, fx='izq', r=-2)
             + tit('QUE CASI NUNCA PASA…', 70, 1170, 80, t['casi2'], None, fondo=PAPEL, fx='izq', r=-2))
    # dilo tú primero
    V.plana(1, 0)
    hoja += (vineta(40, 250, 1000, 1060, t['dilo'] - .3, fondo=ROJO, fx='corte', r=-1, cont=pon(V.rayos(1000, 1060, cx=.7, cy=.6, n=90, seed=111, color=AMA, r0=.4), 0, 0) + pon(V.semitono(INK, 22, 'abajo', 6, 1000, 400), 0, 660))
             + el(megafono(600), 60, 640, t['dilo'] - .2, fx='izq', d=.3, r=-8, vivo='vibra', amp=.3)
             + el(profe(300, CIAN2), 640, 760, t['dilo'] - .3, fx='corte', r=4)
             + pie(t['dilo'] - .3, fondo=AMA, cont=pon(V.semitono(ROJO, 20, 'izq', 6, 1000, 340), 0, 0) + ''.join(en(megafono(200), 40 + j * 240, 70, t['primero'] + j * .08, fx='pop', d=.15, r=(j % 2) * 12 - 6) for j in range(4)))
             + franja(t['dilo'] - .3, motivo=AMA, r=.6))
    sobre += (globo('¡DILO TÚ<br>PRIMERO!', 70, 330, t['dilo'], None, size=104, cola='izq', r=-3))
    # casi nunca ≠ nunca
    V.plana(1, 1)
    hoja += (vineta(40, 250, 1000, 1060, t['casi3'] - .3, fondo=PAPEL, fx='corte', r=1, cont=pon(V.semitono(CIAN, 22, 'abajo', 7, 1000, 500), 0, 560) + pon(V.rayos(1000, 1060, cy=.5, n=60, seed=112, color=HUESO, r0=.5), 0, 0))
             + el(neq(330), 560, 560, t['no4'], 87.6, fx='golpe', d=.18, ox='arriba', od=.2)
             + pie(t['casi3'] - .3, fondo=CIAN2, cont=pon(V.semitono(INK, 20, 'abajo', 5, 1000, 340), 0, 0) + ''.join(pon(neq(130, PAPEL), 60 + j * 190, 100 + (j % 2) * 30, r=(j % 3 - 1) * 8) for j in range(5)))
             + franja(t['casi3'] - .3, fondo=CIAN2, motivo=PAPEL, trama=INK))
    sobre += (tit('CASI NUNCA', 70, 400, 140, t['casi3'], 87.6, fondo=AMA, fx='golpe', r=-3, ox='izq')
              + cart('NO ES LO MISMO', 80, 640, t['mismo'] - .2, 87.6, size=52, fondo=PAPEL, r=3, ox='der')
              + ono('NUNCA.', 70, 960, 260, t['nunca4'], 87.6, color=ROJO, reg=AMA, r=-5, ox='encoge')
              + tit('SÍGUEME', 70, 400, 170, 87.6, BU + .2, fondo=AMA, fx='golpe', r=-3)
              + cart('MÁS HISTORIAS EN ARCHIVO', 74, 640, 87.85, BU + .2, size=50, fondo=PAPEL, r=2))
    V.plana(2, 0)
    h2, s2 = gancho(BU, None, rebobina_=False, tq=BU + .42)
    mundo = MUNDO0 + r"""
const c=chip('PENTIUM');scene.add(c);const BU=88.9;
return t=>{pinta();const q=q12(t);c.visible=t>=BU;
 pon(c,2600+780,1250,0);c.scale.setScalar(1.05);c.rotation.set(.95,.55+(t>=89.9?0:q*.8),.14);
}"""
    return pag(11, hoja + h2, sobre + s2, camara=[cam(0, 0, 0, 1.0), pu(t['encuentras'], 0, 0, 1.06), pu(t['error5'], 0, 0, 1.12), cam(t['casi2'], 0, 0, 1.0, d=.4, ease='io'),
                                                  cam(t['dilo'] - .32, 1, 0, 1.0, d=.38), pu(t['dilo'] + .2, 1, 0, 1.1), cam(t['primero'] + .2, 1, 0, 1.0, d=.4, ease='io'),
                                                  cam(t['casi3'] - .32, 1, 1, 1.0, d=.38), pu(t['no4'], 1, 1, 1.08), pu(t['nunca4'], 1, 1, 1.14), cam(87.5, 1, 1, 1.0, d=.4, ease='io'),
                                                  cam(BU, 2, 0, 1.0, d=.4)],
               golpes=[(t['asi2'], 16, .4), (t['error5'], 22, .45), (t['dilo'], 30, .6), (t['casi3'], 16, .4), (t['no4'], 24, .5), (t['nunca4'], 36, .7), (87.6, 18, .4), (BU + .42, 22, .45)],
               impactos=[(t['dilo'], AMA), (t['nunca4'], INK), (BU + .4, '#fff')], mundo=mundo)


PAGINAS = [('p01-gancho', P[0], P[1], p1), ('p02-procesador', P[1], P[2], p2), ('p03-tabla', P[2], P[3], p3), ('p04-casillas', P[3], P[4], p4),
           ('p05-pentium', P[4], P[5], p5), ('p06-junio', P[5], P[6], p6), ('p07-9-mil-millones', P[6], P[7], p7), ('p08-letra-chiquita', P[7], P[8], p8),
           ('p09-polemica', P[8], P[9], p9), ('p10-475', P[9], P[10], p10), ('p11-leccion', P[10], P[11], p11)]


def sonido():
    """Efectos para cli/efectos-reales.py (solo su vocabulario). Pocos y con peso: cada uno es algo que se ve; antes de cada
    golpe grande, un riser corto; latigazo de cámara = whoosh; nada de ráfagas ni fondos continuos."""
    t = T
    # p01: gancho → rebobina → el profesor teclea → ¡MAL!
    S(0, 'bum', .9); S(0, 'vidrio', .5); S(.42, 'rebobina', .7, .33)
    S(t['pide'] + .1, 'teclado', .7); S(t['division'] + .45, 'teclado', .6)
    S(t['computadora'], 'clic', .7); S(t['contesta'] - .05, 'whoosh', .6, .3); S(t['contesta'] + .05, 'zumbido', .4, .9)
    S(t['mal'] - .35, 'riser', .7, .35); S(t['mal'], 'alarma', .5, .5); S(t['mal'] + .08, 'tachon', .9)
    # p02: no es del profesor · es el procesador · le faltan 5
    S(t['error'], 'golpe', .8); S(t['profesor2'], 'check', .8); S(t['es2'] - .32, 'whoosh', .8, .38)
    S(t['procesador'] - .3, 'riser', .7, .3); S(t['procesador'] + .2, 'metal', 1); S(t['procesador'] + .55, 'sello', .9)
    S(t['faltan'] - .32, 'whoosh', .8, .38); S(t['cinco'], 'bum', .8); S(t['numeros'], 'sello', .8)
    # p03: rápido, la tapa se abre, la tabla sube; la tabla del 7
    S(t['rapido'], 'whoosh', .9, .5); S(t['consulta'], 'metal', .7); S(t['consulta'] + .1, 'zumbido', .4, .8)
    S(t['tabla'] - .3, 'riser', .6, .3); S(t['tabla'], 'enciende', .8); S(t['tabla'] + .2, 'chispa', .5, .5); S(t['trae'], 'sello', .6)
    S(t['como'] - .37, 'whoosh', .8, .38); S(t['tabla2'] - .45, 'tinta', .6); S(t['siete'], 'sello', .9)
    # p04: PERO, las 5 casillas, se voltean a 0; divisiones que salen mal
    S(t['pero'], 'golpe', .8)
    S(t['hay'], 'clic', .7); S(t['hay'] + .35, 'clic', .7); S(t['hay'] + .7, 'clic', .7); S(t['cero'] - .3, 'riser', .7, .3); S(t['cero'], 'bum', .9)
    S(t['asi'] - .32, 'whoosh', .8, .38); S(t['ciertas'] + .05, 'papel', .7)
    S(t['ciertas'] + .3, 'check', .6); S(t['salen'], 'tachon', .9); S(t['mal2'] - .3, 'riser', .6, .3); S(t['mal2'], 'tachon', 1)
    # p05: PENTIUM, de Intel, 1994
    S(t['pentium'] - .4, 'riser', .8, .4); S(t['pentium'], 'bum', 1); S(t['pentium'] + .1, 'whoosh', .7, .5); S(t['intel'], 'sello', .9)
    S(t['estamos'] - .37, 'whoosh', .8, .38); S(t['estamos'] - .05, 'golpe', .7); S(t['estamos'] + .4, 'enciende', .6); S(t['y1994'] - .35, 'riser', .7, .35); S(t['y1994'], 'bum', .9)
    # p06: el aviso a Intel en octubre; el calendario se regresa hasta junio; ¡shhh!
    S(t['avisa'], 'papel', .7); S(t['octubre'], 'hoja', .8); S(t['pero2'], 'golpe', .8)
    S(t['sabia'] - .37, 'whoosh', .8, .38); S(38.6, 'rebobina', .8, .9); S(t['junio'] - .05, 'sello', 1)
    S(t['no2'] - .32, 'whoosh', .7, .38); S(t['nada'] - .1, 'viento', .6, .8)
    # p07: la revista, 1 de cada 9 mil millones, casi nunca, PUES NO.
    S(t['revista'], 'hoja', .7); S(t['una'] - .32, 'whoosh', .8, .38); S(t['una'], 'pop', .8)
    S(t['nueve'], 'sello', .9); S(t['mil'], 'sello', .8); S(t['millones'] - .3, 'riser', .7, .3); S(t['millones'], 'bum', 1)
    S(t['casi'] - .32, 'whoosh', .7, .38); S(t['pues'] - .35, 'riser', .8, .35); S(t['pues'], 'golpe', .9); S(t['no3'], 'bum', 1)
    # p08: «no es grave», la garantía, la lupa y la letra chiquita
    S(t['grave'] - .3, 'pop', .7); S(t['solo2'] - .32, 'whoosh', .8, .38); S(t['solo2'] - .1, 'hoja', .8)
    S(t['cambia'] - .1, 'whoosh', .6, .35); S(t['cambia'] + .25, 'metal', .8); S(t['si'] - .2, 'sello', .7)
    S(t['afecta'] - .3, 'riser', .6, .3); S(t['afecta'], 'golpe', .9)
    # p09: periódicos que se apilan; IBM y el sello
    for j in range(4):
        S(t['polemica'] + .28 + j * .38, 'hoja' if j % 2 == 0 else 'papel', .7)
    S(t['crece'], 'sello', .8); S(t['ibm'] - .32, 'whoosh', .8, .38); S(t['ibm'] + .2, 'golpe', .7)
    S(t['vender'] - .3, 'riser', .7, .3); S(t['vender'] + .1, 'sello', 1)
    # p10: diciembre y la lluvia de chips; enero, 475 millones; chip = billetes
    S(t['diciembre'], 'hoja', .8); S(t['todos'] - .3, 'riser', .7, .3); S(t['todos'], 'bum', .8)
    S(t['procesadores'] + .2, 'escombros', .4, 1.2)
    S(t['enero'] - .32, 'whoosh', .8, .38); S(t['enero'], 'hoja', .8); S(t['n475'] - .4, 'riser', .8, .4); S(t['n475'], 'bum', 1); S(t['n475'] + .55, 'sello', .9)
    S(t['n475'] - .2, 'fuego', .5, 3.5); S(t['n475'] + .3, 'billete', .7); S(t['millones2'], 'sello', .8); S(t['dolares'], 'sello', .8)
    S(t['esos'] - .32, 'whoosh', .8, .38); S(t['esos'] + .05, 'metal', .8); S(t['esos'] + .2, 'billete', .7); S(t['cambios'] + .2, 'golpe', .9)
    # p11: la lupa encuentra la casilla roja; megáfono; casi nunca ≠ nunca; bucle
    S(t['asi2'], 'sello', .8); S(t['error5'] - .1, 'pop', .8); S(t['error5'], 'alarma', .4, .5)
    S(t['dilo'] - .32, 'whoosh', .8, .38); S(t['dilo'], 'bum', .9); S(t['primero'], 'pop', .6)
    S(t['casi3'] - .32, 'whoosh', .8, .38); S(t['casi3'], 'sello', .8); S(t['no4'], 'golpe', .8)
    S(t['nunca4'] - .3, 'riser', .8, .3); S(t['nunca4'], 'bum', 1); S(87.4, 'whoosh', .6, .3); S(87.6, 'sello', .9)
    S(BU, 'whoosh', .8, .4); S(BU + .4, 'bum', .9); S(BU + .42, 'vidrio', .5)


if __name__ == '__main__':
    sonido()
    ovs = V.escribe(PAGINAS, FIN, ocultar=[(T['pues'] - .05, P[7]), (T['VOZ'] + .05, FIN + 1)])
    if len(sys.argv) < 2:
        json.dump(sorted(SFX, key=lambda s: s['t']), open(os.path.join(V.C['OUT'], 'efectos.json'), 'w'), indent=0)
    print(f'FIN {FIN} · {len(SFX)} efectos')
