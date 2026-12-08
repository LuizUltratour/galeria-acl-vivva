"""
Gera thumbs (900 px) e large (2560 px, visualizador) a partir de assets/imagens.
Os nomes de saída vêm do CATALOGO em build_index.py (ex.: piscina-1.jpg).
Uso: py generate_thumbs.py [--force]
"""
from PIL import Image, ImageOps
import os, sys
from build_index import BASE, originals, entries

FORCE = '--force' in sys.argv
JOBS = [('thumbs', 900, 82), ('large', 2560, 86)]

src = originals()
n = 0
for num, name, _, _ in entries():
    im = None
    for out_root, size, q in JOBS:
        out_dir = os.path.join(BASE, 'assets', out_root)
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, name + '.jpg')
        if os.path.exists(out) and not FORCE:
            continue
        if im is None:
            im = ImageOps.exif_transpose(Image.open(src[num])).convert('RGB')
        c = im.copy()
        c.thumbnail((size, size), Image.LANCZOS)
        c.save(out, 'JPEG', quality=q, optimize=True, progressive=True)
        n += 1
    print('ok', num, '->', name)
print('gerados:', n)
