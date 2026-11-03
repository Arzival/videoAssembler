"""YouTube · Archivo #02 «5 hackeos que cambiaron internet»: configuración común de los guiones yt-archivo02-*.py.
Voz: ~/Documents/Videos/youtube/archivo/2/voz/voz-editada.wav (764.69 s). Tiempos en segundos de esa voz.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import archivo_largo as A

FIN = 765.9
TICKER = ('ARCHIVO 02  ·  5 HACKEOS QUE CAMBIARON INTERNET  ·  MORRIS 1988  ·  WANNACRY 2017  ·  I LOVE YOU 2000  ·  '
          'SAMY 2005  ·  XZ UTILS 2024  ·  ')
A.configura(2, FIN, TICKER)

# capítulos [id, inicio, fin]: cada uno empieza justo antes de su primera palabra
CAPS = dict(intro=(0.0, 32.25), c1_morris=(32.25, 162.35), c2_wannacry=(162.35, 333.6), c3_iloveyou=(333.6, 475.8),
            c4_samy=(475.8, 586.1), c5_xz=(586.1, 729.9), cierre=(729.9, FIN))
