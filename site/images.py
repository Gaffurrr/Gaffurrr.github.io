"""Writes the web versions of a game's marketing pictures to assets/<slug>/. Never changes the originals.

Needs Python 3 with Pillow. Example (one line):

  python site/images.py hinge-courier --icon <icon.png> --feature <feature.png>
      --hero <picture.png> 260 880 --shots en <folder> --shots tr <folder> --pick 1 2 4 5 6

--hero   picture, first and last row of the banner on the game page (about 3.2 : 1, no lettering)
--panel  gameplay picture, first and last row of the piece for the chevron on the home page (2.8 : 1, no words)
--shots  language and folder with numbered screenshots; --pick chooses them by position and sets their order
"""
import argparse
import pathlib

from PIL import Image

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"


def load(path):
    return Image.open(path).convert("RGB")


def save(image, target, width, quality=82):
    if image.width > width:
        image = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)
    image.save(target, quality=quality, **({"method": 6} if target.suffix == ".webp" else {"optimize": True}))
    print(f"{target.relative_to(ASSETS.parent).as_posix():44} {image.width} x {image.height}  {target.stat().st_size / 1024:.0f} KB")


def strip(path, top, bottom):
    picture = load(path)
    return picture.crop((0, int(top), picture.width, int(bottom)))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("slug")
    parser.add_argument("--icon")
    parser.add_argument("--feature")
    parser.add_argument("--hero", nargs=3, metavar=("PICTURE", "TOP", "BOTTOM"))
    parser.add_argument("--panel", nargs=3, metavar=("PICTURE", "TOP", "BOTTOM"))
    parser.add_argument("--shots", nargs=2, action="append", default=[], metavar=("LANGUAGE", "FOLDER"))
    parser.add_argument("--pick", nargs="+", type=int, default=[1, 2, 3, 4, 5])
    options = parser.parse_args()

    folder = ASSETS / options.slug
    folder.mkdir(parents=True, exist_ok=True)
    if options.icon:
        save(load(options.icon), folder / "icon.webp", 256, 86)
    if options.feature:
        feature = load(options.feature)
        save(feature, folder / "feature.webp", 1024)
        save(feature, folder / "feature-small.webp", 640)
        save(feature, folder / "feature.jpg", 1024, 84)  # for link previews, which do not all read WebP
    if options.hero:
        save(strip(*options.hero), folder / "hero.webp", 1400)
        save(strip(*options.hero), folder / "hero-small.webp", 700)
    if options.panel:
        save(strip(*options.panel), folder / "panel.webp", 1080)
    for language, source in options.shots:
        files = sorted(pathlib.Path(source).glob("*.png"))
        for number, position in enumerate(options.pick, 1):
            save(load(files[position - 1]), folder / f"{language}-{number}.webp", 540, 80)


main()
