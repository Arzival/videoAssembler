"""El Log N.º 18 (carpeta el log/20) · Laravel ahora existe en Go y en Rust — propuesta «Mosaico» (retícula viva de losetas).
Mismos datos, textos y tiempos que ellog-20-recorte3d-v2.py: voz el log/20/voz/voz-editada.wav (98.28 s), FIN 99.1.
Cada corte de sección cae justo antes de la primera palabra de la frase siguiente (la zambullida aterriza con la voz).
Uso: python3 cli/animaciones/ejemplos/ellog-20-mosaico.py   → el log/20/mosaico/_html/*.html + lista.json + overlays.json + efectos.json
"""
import html as H
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import mosaico as M
from mosaico import *

OUT = os.path.expanduser('~/Documents/Videos/el log/20/mosaico')
REL = 'el log/20/mosaico'
FIN = 99.1
V = M.Video(OUT, REL, 'ell20m-', FIN, 18, ['Laravel ahora existe en Go y en Rust', 'Laravel Rust: beta desde el 1 de diciembre', 'Laravel Go: beta desde el 2 de diciembre',
                                          'Los dos son gratis y de código abierto', 'Ojo: siguen en beta y todavía pueden cambiar'])
BL, GOSC = '#ffffff', '#0a5d74'
DIM = 'rgba(255,255,255,.2)'


def cen(*h, **k):
    return col(*h, jc='center', ai='center', **k)


def bicho(px, color=TINTA, st=''):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 100 100" style="display:block;flex:none;{st}"><g stroke="{color}" stroke-width="8" stroke-linecap="round">'
            f'<path d="M30 34L10 22M30 54H8M30 72L12 86M70 34L90 22M70 54H92M70 72L88 86M42 22L34 8M58 22L66 8"/></g><ellipse cx="50" cy="54" rx="24" ry="32" fill="{color}"/></svg>')


def flecha(a, color=TINTA, w=150, h=110, st=''):
    return trazo('M10 50 H86 M58 20 L88 50 L58 80', a, .35, color, 14, w, h, '0 0 100 100', st)


def chispa(a, dur, color, pts, w=1044, h=243, grosor=10):
    """Línea de gráfica que se dibuja a lo ancho de la loseta de abajo."""
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
    return f'<div style="position:absolute;inset:0">{trazo(d, a, dur, color, grosor, w, h, f"0 0 {w} {h}", e="io")}</div>'


# ───────── 0:00 · Laravel ahora existe en Go y en Rust; en las mismas pruebas aguantaron 13 y 18 veces más tráfico que el de PHP
s = V.seccion('e00-gancho', 0.0, 8.5, 'Go y Rust')
h, go, ru, m, ph, bb = s.loseta('h', LA, BL), s.loseta('go', CARBON), s.loseta('ru', CARBON), s.loseta('m', GRAFITO), s.loseta('ph', CARBON), s.loseta('bb', CARBON)
s.estado(0, h=(0, 0, 12, 8), go=(0, 8, 6, 6), ru=(6, 8, 6, 6), m=(0, 14, 12, 3), bb=(0, 17, 12, 3))
h.cara(.05, col(fila(el(logo('laravel', 120, BL), .1, fx='gira', d=.5), etq('beta · dic 2026', a=.3)),
                pal([('Laravel', .15), '/', ('ahora', .58, TINTA), ('existe', .96, TINTA)], 196)))
go.cara(.05, cen(etq('en', DIM, a=1.44)))
ru.cara(.05, cen(etq('y en', DIM, a=1.81)))
go.cara(1.59, cen(el(logo('go', 190, TINTA), 1.6, fx='pop', d=.4), etq('Laravel Go', a=1.75, st='margin-top:30px'), gap=0), GO, TINTA, voltea=True)
ru.cara(1.96, cen(el(logo('rust', 250), 1.97, fx='gira', d=.5), etq('Laravel Rust', a=2.12, st='margin-top:30px')), RU, HUESO, voltea=True)
m.cara(.05, col(pal([('y en las', 2.42), ('mismas', 2.71, AMA), ('pruebas…', 3.11, AMA)], 100), jc='center'))
bb.cara(.05, chispa(.3, 2.8, LA, [(20, 200), (150, 180), (260, 196), (380, 150), (500, 170), (620, 110), (740, 130), (860, 60), (1024, 36)]))
S(.15, 'golpe', g=.8); S(1.59, 'pop'); S(1.96, 'pop')

s.estado(3.6, h=(0, 0, 12, 4), m=None, bb=None, ph=(0, 4, 4, 16), go=(4, 4, 4, 16), ru=(8, 4, 4, 16))
h.cara(3.6, col(pal([('aguantaron', 3.72)], 150), pal([('más', 5.68, TINTA), ('tráfico', 6.01, TINTA)], 150), jc='center'))


def carrera(n_t, n, req, pct, tinta, lg, barra_c):
    return col(el(lg, n_t - .25, fx='pop', d=.3),
               f'<div>{num([(0, 0), (n_t, n, .5)], 210, suf="×", a=n_t)}'
               f'{num([(0, 0), (n_t, req, .7)], 46, f="m", fmt="c", a=n_t, st="margin-top:14px")}{etq("req/s", a=n_t)}</div>',
               columna([(0, 0), (n_t, pct, .8, 'o')], barra_c, w=280, h=700, fondo='rgba(0,0,0,.18)'), pad=30)


go.cara(3.6, carrera(4.32, 13, 1294, 73, TINTA, logo('go', 80, TINTA), TINTA), GO, TINTA)
ru.cara(3.6, carrera(4.84, 18, 1774, 100, HUESO, logo('rust', 110), HUESO), RU, HUESO)
ph.cara(3.62, cen(el(logo('php', 120, GRAFITO, CARBON), 3.8, fx='pop', d=.35)))
ph.cara(6.78, col(el(logo('php', 84, TINTA, PH), 6.85, fx='pop', d=.3) + etq('que el de', a=6.78, st='margin-top:18px'),
                  f'<div>{num([(0, 0), (7.54, 1, .2)], 210, suf="×", a=7.54)}{num([(0, 0), (7.54, 97, .4)], 46, f="m", a=7.54, st="margin-top:14px")}{etq("req/s", a=7.54)}</div>',
                  columna([(0, 0), (7.54, 5.5, .4, 'o')], TINTA, w=280, h=700, fondo='rgba(0,0,0,.18)'), pad=30), PH, TINTA, voltea=True)
S(4.32, 'golpe'); S(4.84, 'golpe', g=1.1); S(7.54, 'golpe', g=.7)
for i in range(4):
    S(4.4 + i * .1, 'tic', g=.6); S(4.92 + i * .1, 'tic', g=.6)
s.portal('h')

# ───────── 0:08 · Si programas en Laravel, tu código en PHP no cambia. Y hoy mismo puedes probar cualquiera de los dos en un proyecto pequeño
s = V.seccion('e01-codigo', 8.5, 16.2, 'Tu código')
k, cod, tu, nc, bb = s.loseta('k', LA, BL), s.loseta('cod', CARBON), s.loseta('tu', PH, TINTA), s.loseta('nc', VERDE, TINTA), s.loseta('bb', GRAFITO)
hoy, pr, g2, r2, pq = s.loseta('hoy', AMA, TINTA), s.loseta('pr', HUESO, TINTA), s.loseta('g2', GO, TINTA), s.loseta('r2', RU), s.loseta('pq', GRAFITO)
s.estado(8.5, k=(0, 0, 12, 3), cod=(0, 3, 12, 5), tu=(0, 8, 12, 6), bb=(0, 14, 12, 6))
k.cara(8.53, col(pal([('Si', 8.82), ('programas', 8.92), ('en', 9.39), ('Laravel…', 9.49, TINTA)], 116), jc='center'))
cod.cara(8.53, col(etq('tu código', GO, a=8.9), f'<div>{t(H.escape("Route::get(" + chr(39) + "/" + chr(39) + ", fn () =>", quote=False), 52, 9.0, "m", fx="barre", d=.5)}'
                   + t(H.escape("    view('inicio'));", quote=False).replace(' ', '&nbsp;'), 52, 9.6, 'm', AMA, fx='barre', d=.45, st='margin-top:14px') + '</div>',
                   barra([(0, 0), (9.0, 46, .5, 'l'), (9.6, 78, .45, 'l')], GO, h=16), pad=36))
tu.cara(8.53, col(pal([('Tu', 10.04), ('código', 10.17), '/', ('en', 10.63), ('PHP', 10.76, BL)], 220), jc='center'))
MINI = ''.join(el('', 9.0 + i * .12, fx='crece', d=.3, st=f'height:34px;width:{w}px;border-radius:10px;background:{c};transform-origin:0 50%;margin-left:{ml}px')
               for i, (w, c, ml) in enumerate([(520, DIM, 0), (760, DIM, 60), (420, GO, 60), (640, DIM, 120), (300, AMA, 120), (560, DIM, 60), (380, DIM, 0)]))
bb.cara(8.53, col(MINI, pad=44, jc='flex-start', gap=26))
for i in range(5):
    S(9.0 + i * .22, 'teclado', g=.7)
s.estado(10.9, tu=(0, 8, 7, 6), nc=(7, 8, 5, 6))
nc.cara(10.92, col(check(190, 11.15, TINTA, 18), f'<div>{t("No", 126, 10.95)}{t("cambia", 126, 11.08)}</div>'))
S(11.15, 'check')

s.estado(12.0, k=None, cod=None, tu=None, nc=None, hoy=(0, 0, 12, 6), pr=(0, 6, 12, 3), g2=(0, 9, 6, 5), r2=(6, 9, 6, 5), pq=(0, 14, 12, 3), bb=(0, 17, 12, 3))
hoy.cara(12.0, col(pal([('Hoy', 12.03), '/', ('mismo', 12.11)], 250), jc='center'))
pr.cara(12.02, col(pal([('puedes', 12.26), ('probar', 12.65, LA)], 160), jc='center'))
pr.cara(13.04, col(pal([('cualquiera', 13.04), ('de los', 13.71), ('dos', 14.01, LA)], 116), jc='center'), voltea=True)
g2.cara(12.05, cen(el(logo('go', 180, TINTA), 13.1, fx='pop', d=.35)))
r2.cara(12.05, cen(el(logo('rust', 230), 13.45, fx='gira', d=.45)))
pq.cara(12.05, col(pal([('en un', 14.2), ('proyecto', 14.46), ('pequeño', 14.98, AMA)], 112), jc='center'))
bb.cara(12.05, cen(puntos(13, AMA, px=46, sep=28, a=14.4, paso=.05, on=1)))
S(12.03, 'golpe', g=.8); S(13.1, 'pop'); S(13.45, 'pop'); S(14.98, 'clic')
s.portal('r2')

# ───────── 0:16 · Laravel Rust salió en beta el 1 de diciembre y un día después, el 2, salió Laravel Go. Los dos son gratis y de código abierto
s = V.seccion('e02-beta', 16.2, 25.4, 'Beta')
r, c1, c2, d, bb = s.loseta('r', RU), s.loseta('c1', HUESO, TINTA), s.loseta('c2', CARBON), s.loseta('d', GRAFITO), s.loseta('bb', CARBON)
g, gr, oa = s.loseta('g', GO, TINTA), s.loseta('gr', VERDE, TINTA), s.loseta('oa', HUESO, TINTA)
s.estado(16.2, r=(0, 0, 12, 7), c1=(0, 7, 6, 6), c2=(6, 7, 6, 6), d=(0, 13, 12, 4), bb=(0, 17, 12, 3))
r.cara(16.22, col(el(logo('rust', 110), 16.24, fx='gira', d=.45), pal([('Laravel', 16.27), '/', ('Rust', 16.71, TINTA)], 176),
                  fila(pal([('salió', 17.03), ('en', 17.49)], 96), chip('beta', AMA, TINTA, 96, a=17.61))))
CAL = lambda n, a_n, a_m: col(etq('dic 2026', a=a_m), t(n, 400, a_n, st='line-height:.8;align-self:center'), etq('de diciembre', a=a_m, st='align-self:center'), pad=28)
c1.cara(16.22, CAL('1', 18.06, 18.44))
c2.cara(16.22, cen(t('2', 400, color=GRAFITO, st='line-height:.8')))
c2.cara(20.24, CAL('2', 20.26, 20.48), HUESO, TINTA, voltea=True)
d.cara(16.22, col(fila(pal([('un día', 19.24), ('después', 19.57, AMA)], 150), flecha(19.9, AMA, 170, 120)), jc='center'))
bb.cara(16.22, '<div style="position:absolute;inset:0">' + trazo('M90 122 H954', 18.0, 2.3, DIM, 10, 1044, 243, '0 0 1044 243', e='l')
        + el('', 18.06, fx='pop', d=.3, st=f'position:absolute;left:60px;top:92px;width:60px;height:60px;border-radius:50%;background:{RU}')
        + el('', 20.24, fx='pop', d=.3, st=f'position:absolute;left:924px;top:92px;width:60px;height:60px;border-radius:50%;background:{GO}') + '</div>')
S(17.61, 'sello'); S(18.06, 'golpe', g=.8); S(20.26, 'golpe', g=.8)
s.estado(21.0, r=(0, 0, 6, 7), g=(6, 0, 6, 7))
r.cara(21.0, col(logo('rust', 130), f'<div>{t("Laravel", 130)}{t("Rust", 130, color=TINTA)}</div>', chip('beta', AMA, TINTA, 80)))
g.cara(21.02, col(el(logo('go', 110, TINTA), 21.3, fx='pop', d=.3), pal([('Laravel', 21.51), '/', ('Go', 21.96, BL)], 130), chip('beta', AMA, TINTA, 80, a=22.15)))
S(21.96, 'pop'); S(22.15, 'sello', g=.8)
s.estado(22.6, c1=(0, 7, 6, 3), c2=(6, 7, 6, 3), d=None, gr=(0, 10, 12, 4), oa=(0, 14, 12, 3))
c1.cara(22.6, cen(fila(t('1', 230, st='line-height:.8'), etq('dic'), gap=24)))
c2.cara(22.6, cen(fila(t('2', 230, st='line-height:.8'), etq('dic'), gap=24)), HUESO, TINTA)
gr.cara(22.62, col(etq('los dos son', a=22.69), t('Gratis', 250, a=22.88), pad=26))
oa.cara(22.62, col(fila(trazo('M34 22 L8 50 L34 78 M66 22 L92 50 L66 78', 23.4, .35, LA, 14, 130, 130, '0 0 100 100'),
                        pal([('código', 23.51), ('abierto', 23.97, LA)], 124), gap=36), jc='center'))
S(22.88, 'golpe'); S(23.97, 'check')
s.portal('bb')

# ───────── 0:25 · En la prueba de Laravel, con tráfico normal, los tres respondieron casi igual de rápido. La diferencia es en cuánto servidor gastan
s = V.seccion('e03-prueba', 25.4, 33.8, 'La prueba')
p, tn, ig, bb = s.loseta('p', LA, BL), s.loseta('tn', HUESO, TINTA), s.loseta('ig', AMA, TINTA), s.loseta('bb', CARBON)
l1, l2, l3 = s.loseta('l1', PH, TINTA), s.loseta('l2', GO, TINTA), s.loseta('l3', RU)
dif, sv = s.loseta('dif', HUESO, TINTA), s.loseta('sv', CARBON)
s.estado(25.4, p=(0, 0, 12, 3), tn=(0, 3, 12, 4), l1=(0, 7, 4, 7), l2=(4, 7, 4, 7), l3=(8, 7, 4, 7), ig=(0, 14, 12, 3), bb=(0, 17, 12, 3))
p.cara(25.43, col(pal([('En la', 25.49), ('prueba', 25.64, TINTA), ('de', 26.0), ('Laravel', 26.12)], 112), jc='center'))
tn.cara(25.43, col(pal([('con', 26.66), ('tráfico', 26.84), ('normal', 27.32, LA)], 136), chip('50 req/s', TINTA, HUESO, 44, a=27.6, f='m'), jc='center', gap=20))
for i, (L, lg, c, w) in enumerate([(l1, logo('php', 84, TINTA, PH), TINTA, 88), (l2, logo('go', 84, TINTA), TINTA, 90), (l3, logo('rust', 110), HUESO, 91)]):
    L.cara(25.43, col(el(lg, 28.05 + i * .1, fx='pop', d=.3),
                      el(t('≈', 260, st='line-height:.7'), 29.0 + i * .08, fx='pop', d=.3, st='align-self:center'),
                      barra([(0, 0), (28.25, w, .75, 'o')], c, h=40, fondo='rgba(0,0,0,.18)'), pad=28))
ig.cara(25.43, col(pal([('casi', 29.0), ('igual', 29.25), ('de', 29.56), ('rápido', 29.68)], 122), jc='center'))
bb.cara(25.43, '<div style="position:absolute;inset:0">' + ''.join(
    trazo(f'M20 {y} L200 {y} L260 {y - 60} L330 {y + 30} L400 {y} L1024 {y}', 28.25 + i * .08, .9, c, 9, 1044, 243, '0 0 1044 243', 'position:absolute;left:0;top:0', e='l')
    for i, (y, c) in enumerate([(92, PH), (126, GO), (160, RU)])) + '</div>')
for i in range(3):
    S(28.05 + i * .1, 'pop', g=.7)
S(29.68, 'check')
s.estado(30.5, p=None, tn=None, ig=None, dif=(0, 0, 12, 5), l1=(0, 5, 4, 3), l2=(4, 5, 4, 3), l3=(8, 5, 4, 3), sv=(0, 8, 12, 9))
l1.cara(30.5, cen(logo('php', 110, TINTA, PH))); l2.cara(30.5, cen(logo('go', 110, TINTA))); l3.cara(30.5, cen(logo('rust', 150)))
dif.cara(30.52, col(pal([('La', 30.6), '/', ('diferencia', 30.7, LA)], 200), jc='center'))
RACK = ''.join(f'<div style="height:64px;border-radius:14px;background:{GRAFITO};display:flex;align-items:center;gap:14px;padding:0 20px">'
               + el('', 32.0 + i * .12, fx='pop', d=.25, st=f'width:24px;height:24px;border-radius:50%;background:{c}') +
               f'<div style="flex:1;height:12px;border-radius:6px;background:rgba(255,255,255,.14)"></div></div>' for i, c in enumerate([VERDE, AMA, LA]))
sv.cara(30.52, col(pal([('cuánto', 31.44), '/', ('servidor', 32.0, AMA), '/', ('gastan', 32.64)], 180),
                   f'<div style="align-self:stretch;display:flex;flex-direction:column;gap:14px">{RACK}</div>', pad=36))
S(30.7, 'golpe', g=.8); S(32.0, 'clic'); S(32.12, 'clic'); S(32.24, 'clic')
s.portal('sv')

# ───────── 0:34 · PHP usó casi la mitad del procesador, Go el 7 % y Rust solamente el 4 %
s = V.seccion('e04-cpu', 33.8, 40.8, 'Procesador')
tt, ph, go, ru = s.loseta('tt', GRAFITO), s.loseta('ph', PH, TINTA), s.loseta('go', GO, TINTA), s.loseta('ru', RU)
s.estado(33.8, tt=(0, 0, 12, 3), ph=(0, 3, 12, 17))
tt.cara(33.83, col(fila(pal([('del', 35.22), ('procesador', 35.46, AMA)], 130), chip('a 50 req/s', TINTA, HUESO, 40, a=35.9, f='m'), gap=26), jc='center'))
ph.cara(33.83, col(f'<div>{el(logo("php", 120, TINTA, PH), 33.89, fx="pop", d=.3)}'
                   + pal([('usó', 34.06), ('casi la', 34.35), '/', ('mitad', 34.83, BL)], 200, st='margin-top:26px') + '</div>',
                   num([(0, 0), (34.6, 52, .9)], 380, suf=' %', a=34.6, st='line-height:.8'),
                   waffle([(0, 0), (34.6, 52, .9)], TINTA, lado=520, apagado='rgba(0,0,0,.16)', st='align-self:center'), pad=36))
S(34.6, 'golpe')
for i in range(5):
    S(34.7 + i * .16, 'tic', g=.6)


def cpu(lg, n_keys, a_n, wkeys, tinta, extra=''):
    return col(f'<div>{lg}{extra}</div>', num(n_keys, 150, suf=' %', a=a_n, st='line-height:.8'),
               waffle(wkeys, tinta, lado=280, apagado='rgba(0,0,0,.18)' if tinta == TINTA else 'rgba(255,255,255,.2)'), pad=30)


s.estado(36.5, ph=(0, 3, 4, 17), go=(4, 3, 8, 17))
ph.cara(36.5, cpu(logo('php', 84, TINTA, PH), [(0, 52)], None, [(0, 52)], TINTA))
go.cara(36.52, col(el(logo('go', 120, TINTA), 36.69, fx='pop', d=.3), num([(0, 0), (37.0, 7, .4)], 420, suf=' %', a=37.0, st='line-height:.8'),
                   waffle([(0, 0), (37.0, 7, .4)], TINTA, lado=520, apagado='rgba(0,0,0,.16)', st='align-self:center'), pad=36))
S(37.0, 'golpe')
s.estado(37.45, go=(4, 3, 4, 17), ru=(8, 3, 4, 17), dur=.5)
go.cara(37.45, cpu(logo('go', 84, TINTA), [(0, 7)], None, [(0, 7)], TINTA))
ru.cara(37.47, cpu(el(logo('rust', 110), 37.54, fx='gira', d=.4), [(0, 0), (39.29, 4, .3)], 39.29, [(0, 0), (39.29, 4, .3)], HUESO,
                   extra=t('solamente', 64, 38.16, color=AMA, st='margin-top:22px')))
S(39.29, 'golpe', g=1.1); S(39.6, 'check')
s.portal('go')

# ───────── 0:41 · Go tiene tres ventajas: simple y fácil de aprender, compila muy rápido y es muy bueno cuando tu app espera muchas llamadas a otras APIs o a la IA
s = V.seccion('e05-go', 40.8, 53.1, 'Go')
h, n1, n2, n3, bb = s.loseta('h', GO, TINTA), s.loseta('n1', CARBON), s.loseta('n2', CARBON), s.loseta('n3', CARBON), s.loseta('bb', GRAFITO)
s.estado(40.8, h=(0, 0, 12, 6), n1=(0, 6, 4, 11), n2=(4, 6, 4, 11), n3=(8, 6, 4, 11), bb=(0, 17, 12, 3))
h.cara(40.83, col(el(logo('go', 110, TINTA), 40.86, fx='pop', d=.3), pal([('tiene', 40.93), ('tres', 41.35, BL), '/', ('ventajas', 41.68)], 180)))
for i, L in enumerate((n1, n2, n3)):
    L.cara(40.83, cen(t(str(i + 1), 420, 41.35 + i * .13, color=GO, st='line-height:.8')))
    S(41.35 + i * .13, 'pop', g=.7)
s.estado(42.6, h=(0, 0, 12, 3), n1=(0, 3, 12, 6), n2=(0, 9, 6, 8), n3=(6, 9, 6, 8))
h.cara(42.6, col(fila(logo('go', 110, TINTA), t('tres ventajas', 136), gap=30), jc='center'))
VENT = lambda n, eti, a_e, cuerpo, a_c, ctinta, extra='': col(
    fila(t(n, 170, st='line-height:.8'), etq(eti, a=a_e), gap=26, st='align-self:stretch'), cuerpo + extra,
    f'<div style="position:absolute;right:34px;top:30px">{check(130, a_c, ctinta, 18)}</div>', pad=34)
n1.cara(42.62, VENT('1', 'la primera', 42.72, pal([('simple', 43.35, LA), ('y', 43.79), ('fácil', 43.86, LA), '/', ('de aprender', 44.43)], 170), 44.75, VERDE), HUESO, TINTA, voltea=True)
S(44.75, 'check')
s.estado(45.2, n1=(0, 3, 12, 3), n2=(0, 6, 12, 6), n3=(0, 12, 12, 5))
COMPACTA = lambda n, txt, ctinta: col(fila(t(n, 150, st='line-height:.8'), t(txt, 92), check(90, 0, ctinta, 18), gap=26, st='align-self:stretch'), jc='center')
n1.cara(45.2, COMPACTA('1', 'Simple y fácil', VERDE), HUESO, TINTA)
n2.cara(45.3, VENT('2', 'también', 45.31, pal([('compila', 45.78), '/', ('muy', 46.27), ('rápido', 46.48, LA)], 180), 46.95, TINTA,
                   extra=barra([(0, 0), (46.48, 100, .28, 'o')], TINTA, h=30, fondo='rgba(0,0,0,.16)', st='margin-top:22px;width:980px')), AMA, TINTA, voltea=True)
S(46.48, 'whoosh', .3, .7); S(46.95, 'check')
s.estado(47.2, n2=(0, 6, 12, 3), n3=(0, 9, 12, 8))
n2.cara(47.2, COMPACTA('2', 'Compila muy rápido', TINTA), AMA, TINTA)
n3.cara(47.3, VENT('3', 'por último', 47.4, pal([('muy', 47.84), ('bueno', 48.02), ('si tu app', 48.64), '/', ('espera', 49.32)], 92)
                   + pal([('muchas', 49.66, AMA), ('llamadas', 50.10, AMA)], 136, st='margin-top:8px'), 52.3, VERDE,
                   extra=fila(chip('a otras APIs', HUESO, TINTA, 76, a=51.25), chip('o a la IA', AMA, TINTA, 76, a=52.10), gap=22, st='margin-top:20px')), GOSC, HUESO, voltea=True)
bb.cara(40.83, cen(puntos(16, GO, px=40, sep=22, a=49.66, paso=.11)))
for i in range(0, 16, 3):
    S(49.66 + i * .11, 'tic', g=.6)
S(51.25, 'pop'); S(52.10, 'pop'); S(52.3, 'check')
s.portal('bb')

# ───────── 0:53 · Lo malo, frente a Rust: algunos errores no los ves al compilar sino hasta que lo pruebas
s = V.seccion('e06-go-malo', 53.1, 60.0, 'Lo malo de Go', fondo=HUESO)
m, fr, er, c, p, bb = s.loseta('m', LA, BL), s.loseta('fr', RU), s.loseta('er', AMA, TINTA), s.loseta('c', CARBON), s.loseta('p', CARBON), s.loseta('bb', TINTA)
s.estado(53.1, m=(0, 0, 12, 5), fr=(0, 5, 12, 3), er=(0, 8, 12, 4), c=(0, 12, 6, 5), p=(6, 12, 6, 5), bb=(0, 17, 12, 3))
m.cara(53.12, col(pal([('Lo', 53.13), ('malo', 53.2, TINTA)], 280), jc='center'))
fr.cara(53.12, col(fila(pal([('frente', 53.61), ('a', 54.06)], 136), el(logo('rust', 150), 54.13, fx='gira', d=.4), t('Rust', 136, 54.13, color=TINTA), gap=24), jc='center'))
er.cara(53.12, col(pal([('algunos', 54.74), ('errores', 55.20, LA)], 150),
                   fila(*[el(bicho(84), 54.8 + i * .5, fx='pop', d=.3) for i in range(5)], gap=30)))
for i in range(5):
    S(54.8 + i * .5, 'tic', g=.7)
c.cara(53.12, col(f'<div>{t("no los ves", 96, 55.84)}{t("al compilar", 96, 56.4, color=AMA)}</div>', check(190, 56.6, VERDE, 18)))
p.cara(53.12, cen(el(bicho(150, GRAFITO), 55.2, fx='pop', d=.3)))
bb.cara(53.12, '<div style="position:absolute;inset:0;display:flex;align-items:center">'
        + el(fila(*[bicho(96, HUESO) for _ in range(9)], gap=70), 54.8, tr={'x': [[0, -1500], [54.8, 80, 5.2, 'l']]}) + '</div>')
S(56.6, 'check')
s.estado(57.4, c=(0, 12, 4, 5), p=(4, 12, 8, 5))
c.cara(57.4, col(check(170, 0, VERDE, 18), t('al compilar', 66, color=AMA)))
p.cara(57.42, col(fila(pal([('hasta que', 57.54), '/', ('lo pruebas', 58.17)], 104), equis(140, 58.34, BL, 20), jc='space-between', st='align-self:stretch'), jc='center'), LA, BL, voltea=True)
S(58.34, 'tachon'); S(58.4, 'golpe', g=.8)
s.portal('fr')

# ───────── 1:00 · Rust es el que más tráfico aguanta y el que menos servidor gasta; su compilador atrapa muchos errores antes de subir tu aplicación
s = V.seccion('e07-rust', 60.0, 68.5, 'Rust')
h, tr_, sv, bb, co = s.loseta('h', RU), s.loseta('tr', CARBON), s.loseta('sv', CARBON), s.loseta('bb', GRAFITO), s.loseta('co', HUESO, TINTA)
s.estado(60.0, h=(0, 0, 12, 5), tr=(0, 5, 6, 12), sv=(6, 5, 6, 12), bb=(0, 17, 12, 3))
h.cara(60.02, col(fila(el(logo('rust', 280), 60.03, fx='gira', d=.5), t('Rust', 400, 60.05, st='line-height:.8'), gap=40), jc='center'))
tr_.cara(60.02, col(pal([('más', 60.67), '/', ('tráfico', 60.95, AMA)], 146),
                    fila(*[columna([(0, 0), (60.95 + i * .12, v, .7, 'o')], c, w=120, h=440) for i, (v, c) in enumerate([(5.5, PH), (73, GO), (100, RU)])], gap=24, ai='flex-end'),
                    f'<div>{num([(0, 0), (61.2, 1774, .6)], 60, f="m", fmt="c", a=61.2, color=AMA)}{etq("req/s", a=61.2)}</div>', pad=30))
sv.cara(60.02, col(pal([('menos', 62.49), '/', ('servidor', 62.87, AMA)], 134),
                   waffle([(0, 0), (62.87, 4, .3)], RU, lado=400, st='align-self:center'),
                   fila(num([(0, 0), (62.87, 4, .3)], 190, suf=' %', a=62.87, st='line-height:.8'), check(130, 63.48, VERDE, 18), jc='space-between', st='align-self:stretch'), pad=30))
for i in range(4):
    S(60.95 + i * .16, 'tic', g=.6)
S(60.03, 'golpe'); S(62.87, 'pop'); S(63.48, 'check')
s.estado(64.0, h=(0, 0, 12, 3), tr=(0, 3, 6, 4), sv=(6, 3, 6, 4), co=(0, 7, 12, 10))
h.cara(64.0, col(fila(logo('rust', 170), t('Rust', 220, st='line-height:.8'), gap=30), jc='center'))
tr_.cara(64.0, col(etq('más tráfico', AMA), t('18×', 210, st='line-height:.8')))
sv.cara(64.0, col(etq('menos servidor', AMA), t('4 %', 210, st='line-height:.8')))
BICHOS = fila(*[f'<div style="position:relative">{el(bicho(110), 64.5 + i * .1, fx="pop", d=.3)}'
                f'<div style="position:absolute;left:5px;top:5px">{equis(100, 65.12 + i * .2, LA, 18)}</div></div>' for i in range(5)], gap=44)
co.cara(64.02, col(pal([('su', 64.06), ('compilador', 64.30)], 156), pal([('atrapa', 65.12, LA), '/', ('muchos', 65.56), ('errores', 65.99)], 150), BICHOS,
                   pal([('antes', 66.6), ('de subir', 66.82), '/', ('tu aplicación', 67.27)], 92, 'c'), pad=34))
for i in range(5):
    S(65.12 + i * .2, 'tachon', g=.8)
bb.cara(60.02, cen(puntos(14, RU, px=44, sep=24, a=60.3, paso=.06, on=14)))
s.portal('bb')

# ───────── 1:08 · Lo malo: es un poco difícil de aprender y compila lento
s = V.seccion('e08-rust-malo', 68.5, 72.5, 'Lo malo de Rust', fondo=HUESO)
m, d, l, bb = s.loseta('m', LA, BL), s.loseta('d', TINTA), s.loseta('l', RU), s.loseta('bb', TINTA)
s.estado(68.5, m=(0, 0, 12, 5), d=(0, 5, 12, 6), l=(0, 11, 12, 6), bb=(0, 17, 12, 3))
m.cara(68.52, col(pal([('Lo', 68.6), ('malo', 68.68, TINTA)], 280), jc='center'))
d.cara(68.52, col(fila(pal([('difícil', 69.18, AMA), '/', ('de aprender', 69.78)], 156),
                       trazo('M6 94 H30 V70 H54 V46 H78 V22 H98', 69.2, .9, AMA, 9, 190, 190, '0 0 104 100', e='l'), jc='space-between', st='align-self:stretch'), jc='center'))
l.cara(68.52, cen(el(logo('rust', 200, 'rgba(0,0,0,.25)', RU), 68.9, fx='pop', d=.3)))
bb.cara(68.52, cen(puntos(14, HUESO, px=44, sep=24, a=70.59, paso=.12, on=3)))
for i in range(4):
    S(69.2 + i * .22, 'clic', g=.7)
s.estado(70.5, d=(0, 5, 12, 4), l=(0, 9, 12, 8), dur=.5)
d.cara(70.5, col(fila(f'<div>{t("Difícil", 130, color=AMA)}{t("de aprender", 130)}</div>', trazo('M6 94 H30 V70 H54 V46 H78 V22 H98', 0, .1, AMA, 9, 180, 180, '0 0 104 100'), jc='space-between', st='align-self:stretch'), jc='center'))
l.cara(70.52, col(pal([('compila', 70.59), '/', ('lento', 71.18, TINTA)], 230),
                  barra([(0, 0), (70.59, 13, 1.9, 'l')], HUESO, h=54, fondo='rgba(0,0,0,.2)'), pad=36))
S(71.18, 'golpe', g=.8)
s.portal('bb')

# ───────── 1:12 · Y PHP no necesita compilar, es el más maduro y el que más paquetes tiene, pero es el que más servidor gasta
s = V.seccion('e09-php', 72.5, 79.9, 'PHP')
h, nc, ma, pq, sv, bb = s.loseta('h', PH, TINTA), s.loseta('nc', HUESO, TINTA), s.loseta('ma', VERDE, TINTA), s.loseta('pq', AMA, TINTA), s.loseta('sv', LA, BL), s.loseta('bb', CARBON)
s.estado(72.5, h=(0, 0, 12, 5), nc=(0, 5, 12, 4), ma=(0, 9, 6, 8), pq=(6, 9, 6, 8), bb=(0, 17, 12, 3))
h.cara(72.52, col(fila(pal([('Y', 72.61), ('PHP', 72.63, BL)], 270), el(logo('php', 160, TINTA, PH), 72.75, fx='pop', d=.35), jc='space-between', st='align-self:stretch'), jc='center'))
nc.cara(72.52, col(pal([('no', 72.92, LA), ('necesita', 73.15), '/', ('compilar', 73.92)], 150), jc='center'))
ma.cara(72.52, col(pal([('el más', 75.09), '/', ('maduro', 75.37)], 160), check(240, 75.7, TINTA, 16, st='align-self:flex-end')))
pq.cara(72.52, col(pal([('más', 76.14), '/', ('paquetes', 76.52)], 132), puntos(30, TINTA, px=60, sep=12, a=76.52, paso=.045)))
bb.cara(72.52, cen(puntos(14, PH, px=44, sep=24, a=72.8, paso=.06)))
S(72.63, 'golpe'); S(73.92, 'clic'); S(75.7, 'check')
for i in range(0, 30, 4):
    S(76.52 + i * .045, 'pop', g=.6)
s.estado(78.4, ma=(0, 9, 6, 4), pq=(6, 9, 6, 4), sv=(0, 13, 12, 4))
ma.cara(78.4, col(etq('el más'), fila(t('Maduro', 124), check(84, 0, TINTA, 18), gap=18)))
pq.cara(78.4, col(etq('más'), t('Paquetes', 124)))
sv.cara(78.42, col(fila(pal([('el que más', 78.47), '/', ('servidor', 78.79, TINTA), ('gasta', 79.28, TINTA)], 100), num([(0, 0), (78.79, 52, .5)], 160, suf=' %', a=78.79, st='line-height:.8'),
                        jc='space-between', st='align-self:stretch'), jc='center'))
S(78.79, 'golpe')
s.portal('bb')

# ───────── 1:20 · Y ojo: Go y Rust siguen en beta, así que todavía pueden cambiar
s = V.seccion('e10-beta', 79.9, 84.8, 'Ojo', fondo=AMA)
o, g, r, b, c, bb = s.loseta('o', TINTA, AMA), s.loseta('g', GO, TINTA), s.loseta('r', RU), s.loseta('b', TINTA), s.loseta('c', HUESO, TINTA), s.loseta('bb', TINTA)
s.estado(79.9, o=(0, 0, 12, 6), g=(0, 6, 6, 3), r=(6, 6, 6, 3), b=(0, 9, 12, 5), c=(0, 14, 12, 3), bb=(0, 17, 12, 3))
TRI = (f'<svg width="300" height="300" viewBox="0 0 100 100" style="display:block;flex:none"><path d="M50 8 L96 90 H4 Z" fill="{AMA}" stroke="{AMA}" stroke-width="6" stroke-linejoin="round"/>'
       f'<rect x="45" y="36" width="10" height="30" rx="4" fill="{TINTA}"/><circle cx="50" cy="77" r="6" fill="{TINTA}"/></svg>')
o.cara(79.92, col(fila(el(TRI, 79.95, fx='pop', d=.35), t('Ojo', 440, 80.0, st='line-height:.8'), gap=30), jc='center', ai='center'))
g.cara(79.92, cen(el(logo('go', 150, TINTA), 80.09, fx='pop', d=.3)))
r.cara(79.92, cen(fila(el(logo('rust', 170), 80.33, fx='gira', d=.4), t('Rust', 170, 80.33, color=TINTA), gap=24)))
b.cara(79.92, col(fila(pal([('siguen', 80.63), ('en', 81.12)], 150), chip('beta', AMA, TINTA, 190, a=81.28), gap=26), etq('versiones pre-1.0', AMA, a=81.7), jc='center', ai='center', gap=22))
c.cara(79.92, col(pal([('todavía', 82.32), ('pueden', 82.98), ('cambiar', 83.46, LA)], 108), jc='center'))
bb.cara(79.92, el('', tr={'x': [[0, 0], [79.9, -452.5, 4.9, 'l']]},
                  st=f'position:absolute;left:-100px;top:0;width:1900px;height:100%;background:repeating-linear-gradient(135deg,{AMA} 0 56px,{TINTA} 56px 113.13px)'))
S(80.0, 'alarma', .7, .5); S(80.0, 'golpe'); S(81.28, 'sello')
s.estado(82.98, g=(6, 6, 6, 3), r=(0, 6, 6, 3), dur=.5)
s.portal('c')

# ───────── 1:25 · Para la mayoría PHP sigue alcanzando muy bien; velocidad y algo fácil, Go; lo máximo y que el compilador te cuide, Rust · 1:36 cierre
s = V.seccion('e11-veredicto', 84.8, FIN, '¿Cuál elijo?')
ph, go, ru, bb = s.loseta('ph', PH, TINTA), s.loseta('go', CARBON), s.loseta('ru', CARBON), s.loseta('bb', GRAFITO)
nv, sg, bt = s.loseta('nv', HUESO, TINTA), s.loseta('sg', LA, BL), s.loseta('bt', CARBON)
s.estado(84.8, ph=(0, 0, 12, 11), go=(0, 11, 6, 6), ru=(6, 11, 6, 6), bb=(0, 17, 12, 3))
ph.cara(84.82, col(f'<div>{pal([("Para la", 84.91), "/", ("mayoría", 85.13, BL)], 186)}{t("de los proyectos", 90, 85.56, "c", st="margin-top:16px")}</div>',
                   fila(el(logo('php', 170, TINTA, PH), 86.51, fx='pop', d=.35), pal([('sigue', 86.77), '/', ('alcanzando', 87.22)], 110), gap=30),
                   fila(pal([('muy', 88.12), ('bien', 88.39, BL)], 190), check(170, 88.6, TINTA, 18), gap=24), pad=36))
go.cara(84.82, cen(el(logo('go', 170, GRAFITO), 84.95, fx='pop', d=.3)))
ru.cara(84.82, cen(el(logo('rust', 220, GRAFITO, CARBON), 85.05, fx='pop', d=.3)))
bb.cara(84.82, cen(puntos(14, PH, px=44, sep=24, a=85.2, paso=.06, on=5)))
S(86.51, 'golpe', g=.9); S(88.6, 'check')
s.estado(89.0, ph=(0, 0, 12, 3), go=(0, 3, 12, 10), ru=(0, 13, 12, 4))
ph.cara(89.0, col(fila(logo('php', 120, TINTA, PH), t('La mayoría', 140), check(110, 0, TINTA, 18), gap=28), jc='center'))
go.cara(89.1, col(etq('si necesitas', a=89.17), pal([('velocidad', 89.75), '/', ('y algo', 90.38), ('fácil', 90.65, BL)], 190),
                  fila(flecha(91.3, TINTA, 200, 150), el(logo('go', 280, TINTA), 91.58, fx='pop', d=.4), gap=30), pad=36), GO, TINTA, voltea=True)
ru.cara(89.02, cen(logo('rust', 200, GRAFITO, CARBON)))
S(91.58, 'golpe')
s.estado(92.1, go=(0, 3, 12, 3), ru=(0, 6, 12, 11))
go.cara(92.1, col(fila(logo('go', 110, TINTA), t('Velocidad · fácil', 112), gap=26), jc='center'), GO, TINTA)
ru.cara(92.2, col(etq('y si necesitas', AMA, a=92.27), pal([('lo', 92.86), ('máximo', 93.01, AMA)], 216),
                  pal([('y que el', 93.56), ('compilador', 94.04), '/', ('te cuide', 94.92)], 112, 'c'),
                  fila(flecha(95.2, HUESO, 180, 140), el(logo('rust', 260), 95.46, fx='gira', d=.45), t('Rust', 270, 95.48, st='line-height:.8'), gap=26), pad=36), RU, HUESO, voltea=True)
S(95.46, 'golpe', g=1.1)
s.estado(96.0, ph=(0, 0, 4, 4), go=(4, 0, 4, 4), ru=(8, 0, 4, 4), nv=(0, 4, 12, 7), sg=(0, 11, 7, 6), bt=(7, 11, 5, 6))
ph.cara(96.0, col(logo('php', 96, TINTA, PH), t('Mayoría', 96)))
go.cara(96.0, col(logo('go', 96, TINTA), t('Fácil', 96)), GO, TINTA)
ru.cara(96.0, col(logo('rust', 110), t('Máximo', 96)), RU, HUESO)
nv.cara(96.02, col(pal([('Nos', 96.12), ('vemos', 96.35), '/', ('en el', 96.73), ('próximo', 97.03), '/', ('Log', 97.81, LA)], 178), jc='center'))
sg.cara(96.02, col(etq('Sígueme', a=96.4), t('El Log', 220, 96.55), t('cada semana · Armando', 58, 96.9, 'c')))
bt.cara(96.02, cen(etq('seguir', DIM, a=96.6)))
bt.cara(97.4, col(check(200, 97.5, TINTA, 18), t('Seguir', 150)), VERDE, TINTA, voltea=True)
S(97.5, 'check'); S(97.81, 'golpe', g=.8)

if __name__ == '__main__':
    V.escribe()
