"""
Genera un QR en forma de corazón (color vino) que apunta a tu página.

Uso:
    python -m pip install "qrcode[pil]"
    python generar_qr_corazon.py https://tu-usuario.github.io/tu-repositorio/
Resultado: qr_corazon.png

IMPORTANTE: prueba el QR con tu celular antes de imprimirlo o enviarlo.
"""
import argparse
import math
from pathlib import Path
from urllib.parse import urlsplit

import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image, ImageDraw

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_OUT = SCRIPT_DIR / "qr_corazon.png"

WINE = (90, 15, 31)
WINE_DARK = (42, 6, 16)
BLUSH = (243, 201, 209)
GOLD = (214, 179, 112)
WHITE = (255, 255, 255)

SIZE = 1800  # tamaño de la imagen final


def valid_url(value):
    parts = urlsplit(value)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise argparse.ArgumentTypeError(
            "usa una URL completa que empiece con http:// o https://"
        )
    return value


def heart_points(cx, cy, scale, n=400):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * scale, cy - y * scale))
    return pts


def small_heart(draw, cx, cy, s, fill):
    # x en [-16,16], y en [-17,12] -> se ajusta a una celda de lado s
    pts = []
    for i in range(60):
        t = 2 * math.pi * i / 60
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s / 33, cy - (y + 2.5) * s / 30))
    draw.polygon(pts, fill=fill)


parser = argparse.ArgumentParser(description="Genera un QR decorativo en forma de corazón.")
parser.add_argument("url", type=valid_url, help="URL pública de la página publicada")
parser.add_argument(
    "-o", "--output", type=Path, default=DEFAULT_OUT,
    help=f"ruta del PNG generado (por defecto: {DEFAULT_OUT})",
)
args = parser.parse_args()

# 1) QR con corrección de errores alta (H) para que aguante el diseño
qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, border=0, box_size=1)
qr.add_data(args.url)
qr.make(fit=True)
matrix = qr.get_matrix()
n = len(matrix)

# 2) Lienzo y corazón grande
img = Image.new("RGB", (SIZE, SIZE), WHITE)
d = ImageDraw.Draw(img)
scale = SIZE / 38
cx, cy = SIZE / 2, SIZE / 2 + scale * 1.2
outer = heart_points(cx, cy, scale)
d.polygon(outer, fill=WINE)
d.polygon(heart_points(cx, cy, scale * 0.93), fill=WINE_DARK)
d.polygon(heart_points(cx, cy, scale * 0.9), outline=GOLD, fill=BLUSH)

# máscara para verificar que el panel del QR queda dentro del corazón
mask = Image.new("L", (SIZE, SIZE), 0)
ImageDraw.Draw(mask).polygon(heart_points(cx, cy, scale * 0.9), fill=255)

# 3) Panel blanco (con zona de silencio) que contiene el QR, lo más grande posible dentro del corazón
quiet = 4  # zona de silencio recomendada alrededor del código
panel_cy = cy - scale * 0.2
panel = SIZE * 0.5
while panel > 200:
    half = panel / 2
    corners = [(cx - half, panel_cy - half), (cx + half, panel_cy - half),
               (cx - half, panel_cy + half), (cx + half, panel_cy + half)]
    probes = corners + [(cx, panel_cy - half), (cx - half / 2, panel_cy - half), (cx + half / 2, panel_cy - half)]
    if all(mask.getpixel((int(x), int(y))) == 255 for x, y in probes):
        break
    panel -= 10
half = panel / 2
x0, y0 = cx - half, panel_cy - half
d.rounded_rectangle([x0, y0, x0 + panel, y0 + panel], radius=28, fill=WHITE)

mod = panel / (n + quiet * 2)
ox, oy = x0 + quiet * mod, y0 + quiet * mod


def in_finder(r, c):
    return (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)


# 4) Dibuja módulos: finders sólidos (más fiables) y el resto como corazoncitos
for r in range(n):
    for c in range(n):
        if not matrix[r][c]:
            continue
        x, y = ox + c * mod, oy + r * mod
        if in_finder(r, c):
            d.rectangle([x, y, x + mod, y + mod], fill=WINE_DARK)
        else:
            small_heart(d, x + mod / 2, y + mod / 2, mod * 0.98, WINE_DARK)

args.output.parent.mkdir(parents=True, exist_ok=True)
img.save(args.output)
print(f"Listo: {args.output}  ->  {args.url}")
print("Escanéalo con tu celular (cámara normal y otra app) antes de entregarlo.")
