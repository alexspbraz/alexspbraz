# Builds the README images. Screenshots in src/ come from the public repos' docs.
import pathlib, re, shutil
from PIL import Image, ImageDraw, ImageFilter
here = pathlib.Path(__file__).parent
brand = here.parent / "brand"
FONT = "font-family=\"'Segoe UI',-apple-system,Helvetica,Arial,sans-serif\""


def duck(name):
    s = (brand / f"{name}.svg").read_text(encoding="utf-8")
    return re.search(r'viewBox="([^"]+)"', s)[1], re.sub(r"^\s*<svg[^>]*>|</svg>\s*$", "", s)


def rounded(im, r):
    big = Image.new("L", (im.width * 4, im.height * 4))
    ImageDraw.Draw(big).rounded_rectangle((0, 0, big.width - 1, big.height - 1), r * 4, fill=255)
    im = im.convert("RGBA")
    im.putalpha(big.resize(im.size, Image.LANCZOS))
    return im


def window(name, w, h=None, box=None):
    im = Image.open(here / f"src/{name}.png").convert("RGB")
    im = im.crop(box or (0, 0, *im.size))
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im = rounded(im.crop((0, 0, w, min(h or im.height, im.height))), 14)
    ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 14, outline="#4A505C", width=2)
    return im


def scene(out, size, colour, items):
    im = Image.new("RGBA", size, colour)
    for name, w, x, y in items:
        win = window(name, w)
        shade = Image.new("RGBA", size)
        shade.paste((0, 0, 0, 120), (x, y + 14), win.getchannel("A"))
        im = Image.alpha_composite(im, shade.filter(ImageFilter.GaussianBlur(24)))
        layer = Image.new("RGBA", size)
        layer.paste(win, (x, y))
        im = Image.alpha_composite(im, layer)
    rounded(im.convert("RGB"), 28).save(here / out, optimize=True)


def button(out, text, w, bg, fg):
    (here / out).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="40" viewBox="0 0 {w} 40"><rect width="{w}" height="40" rx="12" fill="{bg}"/>'
        f'<text x="{w / 2}" y="26" text-anchor="middle" {FONT} font-size="17" font-weight="600" fill="{fg}">{text}</text></svg>\n', encoding="utf-8")


def wave(y, amp, colour, cls):
    d = f"M-400,{y} " + " ".join(f"q100,{-amp} 200,0 t200,0" for _ in range(5)) + " V400 H-400 Z"
    return f'<path class="{cls}" d="{d}" fill="{colour}"/>'


# Duck on the water, one coloured card per project
vb, art = duck("duck-swim")
(here / "banner.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="340" viewBox="0 0 1200 340">
<style>
@media (prefers-reduced-motion: no-preference) {{
.w1 {{ animation: drift 16s linear infinite }}
.w2 {{ animation: drift 11s linear infinite reverse }}
.bob {{ animation: bob 4s ease-in-out infinite }}
@keyframes drift {{ to {{ transform: translateX(400px) }} }}
@keyframes bob {{ 50% {{ transform: translateY(7px) }} }}
}}
</style>
<clipPath id="card"><rect width="1200" height="340" rx="24"/></clipPath>
<g clip-path="url(#card)">
<rect width="1200" height="340" fill="#0F2A3D"/>
{wave(262, 14, "#17506B", "w1")}
<g class="bob"><svg x="90" y="54" width="310" height="260" viewBox="{vb}">{art}</svg></g>
{wave(290, 16, "#2A86A3", "w2")}
</g>
<text x="460" y="182" {FONT} font-size="82" font-weight="700" fill="#FFFFFF">Alexandre Braz</text>
</svg>
''', encoding="utf-8")
button("portfolio.svg", "Portfolio", 124, "#1F6F89", "#FFFFFF")
shutil.copy(here / "src/kofi.png", here / "kofi.png")
card = (1692, 640)
scene("quacktv.png", card, "#D9A21B", [("main", 1090, 90, 80), ("android-live", 360, 1242, 130)])
scene("quackdroid-home.png", card, "#12806A", [("files", 1000, 600, 60), ("home", 1000, 90, 130)])
scene("handling.png", card, "#D6438C", [("compare", 660, 890, 130), ("tune", 660, 140, 70)])
scene("cctv.png", card, "#3D74C4", [("edit", 660, 890, 130), ("saved", 660, 140, 70)])
scene("conflicttool-menu.png", card, "#B5472F", [("conflict-grouped", 660, 890, 130), ("conflict-list", 660, 140, 70)])
