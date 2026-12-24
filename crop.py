# App screenshots fitted to one shape (900x530), so the grid lines up.
import io, urllib.request, pathlib
from PIL import Image, ImageOps
out = pathlib.Path(__file__).parent / "shots"; out.mkdir(exist_ok=True)
for name, path in {"quacktv": "QuackTV/main/.github/images/main.png", "quackdroid": "QuackDroid/main/docs/files.png",
                   "handling": "Quack-HandlingEditor/main/docs/tune.png", "cctv": "Quack-CCTVEditor/main/docs/saved.png"}.items():
    im = Image.open(io.BytesIO(urllib.request.urlopen("https://raw.githubusercontent.com/alexspbraz/" + path).read())).convert("RGB")
    w, h = im.size
    if w < h: im = ImageOps.pad(im.crop((0, 0, w, w * 10 // 17)), (900, 530))
    else: im = ImageOps.pad(im, (900, 530), color="#141826")
    im.save(out / f"{name}.png", optimize=True)
    print(name, (w, h))
