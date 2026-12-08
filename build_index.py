"""Gera index.html a partir de index.src.html + o catálogo abaixo.
Uso: py generate_thumbs.py  e depois  py build_index.py"""
import os, re, json, struct, unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, 'assets', 'imagens')

# (id, rótulo da aba, [(ambiente, [números dos renders])]) — a ordem aqui é a ordem na galeria.
# O número é o "N" de "AR-AP_RENDER_R05_N - Foto.png".
# Fotos do mesmo ambiente têm o mesmo nome (sem numeração na tela).
CATALOGO = [
    ('arquitetura', 'Arquitetura', [
        ('Vista aérea', [0]),
        ('Fachada', [44, 45, 3]),
        ('Entrada', [1, 2, 4]),
    ]),
    ('rooftop', 'Rooftop', [
        ('Piscina', [43, 42]),
        ('Churrasqueira', [40, 39]),
        ('Lounge', [41]),
    ]),
    ('social', 'Social', [
        ('Salão de festas', [34, 33, 36, 38]),
        ('Salão de jogos', [28, 27]),
        ('Redário', [18, 17, 19]),
        ('Praça', [24]),
    ]),
    ('kids-pet', 'Kids & Pet', [
        ('Brinquedoteca', [26, 25]),
        ('Playground', [23]),
        ('Pet place', [20]),
    ]),
    ('facilidades', 'Facilidades', [
        ('Coworking', [29, 30]),
        ('Lavanderia', [22, 21]),
        ('Mini market', [16]),
        ('Espaço beleza', [31]),
    ]),
]

def slug(s):
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def originals():
    """número do render -> caminho do original"""
    out = {}
    for f in os.listdir(SRC):
        m = re.search(r'R05_(\d+)\b', f)
        if m: out[int(m.group(1))] = os.path.join(SRC, f)
    return out

def entries():
    """(número, arquivo de saída sem extensão, categoria, ambiente)"""
    for cid, _, places in CATALOGO:
        for place, nums in places:
            for k, n in enumerate(nums, 1):
                yield n, '%s-%d' % (slug(place), k), cid, place

def jpeg_size(path):
    with open(path, 'rb') as f:
        f.read(2)
        while True:
            marker, length = struct.unpack('>HH', f.read(4))
            if 0xFFC0 <= marker <= 0xFFC3:
                h, w = struct.unpack('>xHH', f.read(5))
                return w, h
            f.seek(length - 2, 1)

if __name__ == '__main__':
    cats = [{'id': c, 'label': l} for c, l, _ in CATALOGO]
    items = []
    for _, name, cid, place in entries():
        w, h = jpeg_size(os.path.join(BASE, 'assets', 'thumbs', name + '.jpg'))
        items.append({'f': name, 'c': cid, 'p': place, 'a': round(w / h, 4)})
    with open(os.path.join(BASE, 'index.src.html'), encoding='utf-8') as f:
        html = f.read()
    html = html.replace('/*CATS*/[]', json.dumps(cats, ensure_ascii=False))
    html = html.replace('/*ITEMS*/[]', json.dumps(items, ensure_ascii=False))
    with open(os.path.join(BASE, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(html)
    missing = set(originals()) - {n for n, *_ in entries()}
    if missing: print('AVISO: renders fora do catalogo:', sorted(missing))
    print(len(cats), 'categorias,', len(items), 'imagens')
