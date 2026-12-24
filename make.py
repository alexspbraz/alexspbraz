# Builds banner.svg (duck inlined: GitHub's <img> cannot load external files).
import pathlib, re
here = pathlib.Path(__file__).parent
duck = (here.parent / "brand/duck-bust.svg").read_text(encoding="utf-8")
duck = re.sub(r"^\s*<svg[^>]*>|</svg>\s*$", "", duck)
font = "font-family=\"'Segoe UI',-apple-system,Helvetica,Arial,sans-serif\""
(here / "banner.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320">
<rect width="1200" height="320" rx="20" fill="#141826"/>
<svg x="30" y="0" width="320" height="320" viewBox="0 0 1024 1024">{duck}</svg>
<g {font}>
<text x="400" y="145" font-size="72" font-weight="700" fill="#FFFFFF">Alexandre Braz</text>
<rect x="404" y="171" width="90" height="6" rx="3" fill="#F0702A"/>
<text x="400" y="230" font-size="34" fill="#B9C0D4">Desktop apps, FiveM tools and a homelab</text>
</g>
</svg>
''', encoding="utf-8")
