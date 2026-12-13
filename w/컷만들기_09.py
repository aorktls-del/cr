# 웹툰 5번째 장(00_09.webp) 만들기 — 도입부_V4
import sys, os, json, importlib.util
from PIL import Image, ImageDraw, ImageFilter
sys.dont_write_bytecode = True
P = "C:/Users/aorkw/OneDrive/문서/Clude folder/.claude/skills/크랙-캐릭터제작/scripts/make_panels.py"
sp = importlib.util.spec_from_file_location("mp", P); mp = importlib.util.module_from_spec(sp); sp.loader.exec_module(mp)

def bubble(im, txt, cx, cy, tx, ty):
    S = 4; W, H = im.size
    m = Image.new("L", (W*S, H*S), 0); d = ImageDraw.Draw(m)
    f = mp.font(mp.FONT_B, 26); L = txt.split("\n")
    tw = max(ImageDraw.Draw(im).textlength(t, font=f) for t in L)
    w, h = tw + 56, 30 + 34*len(L)
    x0, y0 = cx - w/2, cy - h/2
    bx = min(max(tx - (tx - cx) * 0.35, x0 + 44), x0 + w - 44)
    by = cy + (8 if ty > cy else -8)
    d.rounded_rectangle([v*S for v in (x0, y0, x0+w, y0+h)], radius=32*S, fill=255)
    d.polygon([(int(a*S), int(b*S)) for a, b in ((bx-13, by), (bx+13, by), (tx, ty))], fill=255)
    edge = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(9))
    im.paste((20, 20, 20), (0, 0), edge.resize((W, H), Image.LANCZOS))
    im.paste((255, 255, 255), (0, 0), m.resize((W, H), Image.LANCZOS))
    d = ImageDraw.Draw(im)
    for k, t in enumerate(L):
        d.text((cx - d.textlength(t, font=f)/2, y0 + 14 + 34*k), t, font=f, fill=(15, 15, 15))

base = os.path.dirname(os.path.abspath(__file__))
ps = json.load(open(os.path.join(base, "panels.json"), encoding="utf-8"))["panels"]
for p in ps:
    p["image"] = os.path.join(base, p["image"])
im = mp.real_page([{k: v for k, v in p.items() if k != "bubble"} for p in ps])
for (cy, top), p in zip(mp.UNIT_Y, ps):
    if p.get("bubble"):
        b, t = p["bubble_at"], p["tail"]
        bubble(im, p["bubble"], mp.SX + mp.SW*b[0], top + mp.SH*b[1], mp.SX + mp.SW*t[0], top + mp.SH*t[1])
out_webp = os.path.join(base, "00_09.webp")
out_png = os.path.join(base, "00_09_미리보기.png")
im.save(out_webp, "WEBP", quality=90)
im.save(out_png, "PNG")
print("SAVED:", out_webp, im.size, os.path.getsize(out_webp))
