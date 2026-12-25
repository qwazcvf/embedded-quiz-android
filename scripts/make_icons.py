from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE_ICON = Path(__file__).resolve().with_name("science-type-sigma.ico")
RES = ROOT / "app" / "src" / "main" / "res"


def master_icon() -> Image.Image:
    source = Image.open(SOURCE_ICON).convert("RGBA")
    white = Image.new("RGBA", source.size, (255, 255, 255, 255))
    return Image.alpha_composite(white, source).convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS)


def main() -> None:
    master = master_icon()
    densities = {
        "mdpi": 48,
        "hdpi": 72,
        "xhdpi": 96,
        "xxhdpi": 144,
        "xxxhdpi": 192,
    }
    for density, size in densities.items():
        folder = RES / f"mipmap-{density}"
        folder.mkdir(parents=True, exist_ok=True)
        master.resize((size, size), Image.Resampling.LANCZOS).save(folder / "ic_launcher.png", optimize=True)

        round_master = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
        draw = ImageDraw.Draw(round_master)
        draw.ellipse((0, 0, 1023, 1023), fill=(255, 255, 255, 255))
        sigma = master.resize((720, 720), Image.Resampling.LANCZOS).convert("RGBA")
        round_master.alpha_composite(sigma, (152, 152))
        round_master.resize((size, size), Image.Resampling.LANCZOS).save(folder / "ic_launcher_round.png", optimize=True)

    drawable = RES / "drawable-nodpi"
    drawable.mkdir(parents=True, exist_ok=True)
    foreground = Image.new("RGBA", (432, 432), (0, 0, 0, 0))
    foreground.alpha_composite(master.resize((320, 320), Image.Resampling.LANCZOS).convert("RGBA"), (56, 56))
    foreground.save(drawable / "ic_launcher_foreground.png", optimize=True)

    preview = ROOT / "icon-preview"
    preview.mkdir(exist_ok=True)
    master.save(preview / "app-icon-1024.png", optimize=True)
    round_master.resize((512, 512), Image.Resampling.LANCZOS).save(preview / "app-icon-round-512.png", optimize=True)


if __name__ == "__main__":
    main()
