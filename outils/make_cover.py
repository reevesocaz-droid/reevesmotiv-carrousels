"""Couverture illustrée plein écran (9:16) pour un reel, style « affiche » :
illustration en entier + accroche en majuscules (Anton) sur la zone sombre du bas.

Usage : python3 make_cover.py <dossier> <illustration> "<ACCROCHE>" ["sous-titre"] [y_debut]
  - écrit <dossier>/slide_01.png en 1080x1920 (remplace la slide 1 du reel) ;
  - y_debut (0 à 1, défaut 0.62) : hauteur où commence le texte. Le placer sous le sujet principal.
À lancer APRÈS make_carousel.py et AVANT make_reel.py (make_reel garde telles quelles les slides 1080x1920).
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

W, H = 1080, 1920
ANTON = "/usr/share/fonts/truetype/anton/Anton-Regular.ttf"
INTER = "/usr/share/fonts/opentype/inter/"
ACC = (232, 176, 74)

def find_anton():
    if os.path.exists(ANTON):
        return ANTON
    import subprocess
    out = subprocess.run(["fc-match", "-f", "%{file}", "Anton"], capture_output=True, text=True).stdout
    return out

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in [w for w in text.split(" ") if w]:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def main():
    folder, img = sys.argv[1], sys.argv[2]
    hook = sys.argv[3].upper()
    sub = sys.argv[4] if len(sys.argv) > 4 else ""
    y0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.62
    im = ImageOps.fit(ImageOps.exif_transpose(Image.open(img)).convert("RGB"), (W, H), centering=(0.5, 0.0))
    # dégradé noir sous le texte
    shade = Image.new("L", (W, H), 0)
    ds = ImageDraw.Draw(shade)
    start = int(H * (y0 - 0.12))
    for y in range(start, H):
        ds.line([(0, y), (W, y)], fill=int(min(235, 235 * (y - start) / (H * 0.16))))
    im = Image.composite(Image.new("RGB", (W, H), (8, 6, 4)), im, shade)
    d = ImageDraw.Draw(im)
    margin = 70
    size = 118
    while True:
        f = ImageFont.truetype(find_anton(), size)
        lines = wrap(d, hook, f, W - 2 * margin)
        lh = int(size * 1.12)
        sf = ImageFont.truetype(INTER + "Inter-SemiBold.otf", 42)
        block = len(lines) * lh + (80 if sub else 0)
        if int(H * y0) + block <= H - 170 or size <= 80:
            break
        size -= 4
    y = int(H * y0)
    for ln in lines:
        x = (W - d.textlength(ln, font=f)) / 2
        d.text((x + 3, y + 4), ln, font=f, fill=(0, 0, 0))
        d.text((x, y), ln, font=f, fill=(255, 255, 255))
        y += lh
    if sub:
        y += 22
        for sl in wrap(d, sub, sf, W - 2 * margin):
            d.text(((W - d.textlength(sl, font=sf)) / 2, y), sl, font=sf, fill=ACC)
            y += 56
    hf = ImageFont.truetype(INTER + "Inter-SemiBold.otf", 34)
    d.text((margin, 70), "@reevesmotiv", font=hf, fill=(255, 255, 255))
    im.save(os.path.join(folder, "slide_01.png"))
    print("ok", os.path.join(folder, "slide_01.png"), "taille", size, "lignes", len(lines))

if __name__ == "__main__":
    main()
