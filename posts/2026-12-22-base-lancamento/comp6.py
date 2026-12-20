import os, sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
J = [("feed", "bg_feed.png", "mask_feed.png", (520, 1040), (110, 200)), ("story", "bg_story.png", "mask_story.png", (680, 1360), (200, 440))]
fr = sorted(os.listdir("fr6"))
def job(args):
    nome, bg, mk, sz, pos, f = args
    b = Image.open(bg).convert("RGB"); m = Image.open(mk).convert("L")
    im = Image.open(f"fr6/{f}").convert("RGB").resize(sz, Image.LANCZOS)
    b.paste(im, pos, m); b.save(f"c6_{nome}/{f}", quality=90)
for nome, *_ in J: os.makedirs(f"c6_{nome}", exist_ok=True)
tasks = [(n, bg, mk, sz, pos, f) for (n, bg, mk, sz, pos) in J for f in fr]
with ProcessPoolExecutor(2) as ex: list(ex.map(job, tasks, chunksize=20))
print(len(tasks))
