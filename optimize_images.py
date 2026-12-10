#!/usr/bin/env python3
"""Resize oversized photographs and save them as progressive JPEGs.

Quality stays high (84). Files already small enough for the layout are left
alone. The logo is never rewritten.
"""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent / "images"
MAX_EDGE = 2200
SMALL_EDGE = 1100
QUALITY = 84
SMALL_QUALITY = 82


def save_jpeg(image, path, quality):
    image.convert("RGB").save(
        path,
        "JPEG",
        quality=quality,
        optimize=True,
        progressive=True,
        subsampling=2,
    )


def fit(image, edge):
    copy = image.copy()
    copy.thumbnail((edge, edge), Image.Resampling.LANCZOS)
    return copy


def main():
    changed = 0
    before = 0
    after = 0
    for path in sorted(ROOT.rglob("*")):
        if path.suffix.lower() not in {".jpg", ".jpeg"}:
            continue
        if path.stem.endswith("-sm"):
            continue
        original_size = path.stat().st_size
        with Image.open(path) as image:
            image = image.convert("RGB")
            width, height = image.size
            needs_resize = max(width, height) > MAX_EDGE
            needs_recompress = original_size > 450_000
            if not needs_resize and not needs_recompress:
                continue
            large = fit(image, MAX_EDGE) if needs_resize else image
            small_path = path.with_name(path.stem + "-sm.jpg")
            if max(width, height) > SMALL_EDGE + 100:
                save_jpeg(fit(image, SMALL_EDGE), small_path, SMALL_QUALITY)
            temporary = path.with_suffix(".opt.jpg")
            save_jpeg(large, temporary, QUALITY)
        new_size = temporary.stat().st_size
        if needs_resize or new_size < original_size:
            temporary.replace(path)
            changed += 1
            before += original_size
            after += new_size
            print(f"{original_size/1e6:6.2f} -> {new_size/1e6:5.2f} MB  {path.relative_to(ROOT)}")
        else:
            temporary.unlink()
    print(f"rewrote {changed} files, {before/1e6:.1f} MB -> {after/1e6:.1f} MB")


if __name__ == "__main__":
    main()
