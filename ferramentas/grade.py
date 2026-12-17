"""Prévia da grade do Instagram em 3 colunas.

Uso: python ferramentas/grade.py [AAAA-MM-DD] [saida.jpg]
Monta a grade com os posts de posts/ até a data (inclusive), do mais novo para o mais antigo,
pulando pastas de stories e as listadas em ferramentas/arquivados.txt (um nome de pasta por linha).
A capa de cada post é a versão mais nova de 01 (01-vN.jpg) ou capa.jpg (reels).
Recorte 3:4, como a grade do perfil.
"""
import re, sys, pathlib
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(__file__).resolve().parent.parent
ate = sys.argv[1] if len(sys.argv) > 1 else '9999-12-31'
out = sys.argv[2] if len(sys.argv) > 2 else str(R / 'grade.jpg')
arq = R / 'ferramentas' / 'arquivados.txt'
skip = {l.strip() for l in arq.read_text().splitlines() if l.strip() and not l.startswith('#')} if arq.exists() else set()
def capa(d):
    fs = [f.name for f in d.iterdir()]
    v = sorted((int(m.group(1)), f) for f in fs if (m := re.fullmatch(r'01-v(\d+)\.(?:jpg|png)', f)))
    if v: return d / v[-1][1]
    for n in ('01.jpg', '01.png', 'capa.jpg', 'capa.png'):
        if n in fs: return d / n
pastas = sorted((d for d in (R / 'posts').iterdir() if d.is_dir() and d.name[:10] <= ate
                 and 'stories' not in d.name and d.name not in skip), reverse=True)
itens = [(d.name, c) for d in pastas if (c := capa(d))][:12]
W, H, G = 360, 480, 6
img = Image.new('RGB', (3 * W + 2 * G, ((len(itens) + 2) // 3) * (H + G)), 'white')
try: fnt = ImageFont.truetype('/root/.fonts/SpaceMono-Bold.ttf', 18)
except Exception: fnt = ImageFont.load_default()
for k, (nome, f) in enumerate(itens):
    im = Image.open(f).convert('RGB'); s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)))
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x0, y0, x0 + W, y0 + H)); d = ImageDraw.Draw(im)
    d.rectangle((0, H - 30, W, H), fill=(0, 0, 0)); d.text((8, H - 26), nome[:10] + ' ' + nome[11:30], fill='white', font=fnt)
    img.paste(im, ((k % 3) * (W + G), (k // 3) * (H + G)))
img.save(out, quality=88); print(out, len(itens), 'posts')
