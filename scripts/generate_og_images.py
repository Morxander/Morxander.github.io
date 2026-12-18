#!/usr/bin/env python3
"""Generate branded PNG social cards for Hugo blog posts without a hero image."""

from __future__ import annotations

import ast
import re
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "content" / "blog"
OUTPUT = ROOT / "static" / "blog" / "og"
WIDTH, HEIGHT = 1200, 627


def front_matter(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", text, re.DOTALL)
    return match.group(1) if match else ""


def scalar(data: str, key: str) -> str:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*(.*?)\s*$", data)
    if not match:
        return ""
    value = match.group(1)
    if value.startswith(("'", '"')):
        try:
            return str(ast.literal_eval(value))
        except (SyntaxError, ValueError):
            return value.strip("'\"")
    return value.split(" #", 1)[0].strip()


def has_header_image(data: str) -> bool:
    if scalar(data, "image"):
        return True
    images = re.search(r"(?ms)^images:\s*\n((?:[ \t]+-.*\n?)*)", data)
    return bool(images and images.group(1).strip())


def wrap_title(title: str, max_chars: int = 23, max_lines: int = 3) -> list[str]:
    words = title.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if current and len(candidate) > max_chars:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(".,:;-") + "…"
    return lines


def slug_for(path: Path, data: str) -> str:
    slug = scalar(data, "slug") or path.stem
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", slug.strip()).strip("-").lower()
    if not slug:
        raise ValueError(f"Could not determine slug for {path}")
    return slug


def generate(path: Path, magick: str) -> Path | None:
    data = front_matter(path)
    if not data or scalar(data, "draft").lower() == "true" or has_header_image(data):
        return None

    title = scalar(data, "title") or path.stem.replace("-", " ").title()
    title_lines = wrap_title(title)
    output = OUTPUT / f"{slug_for(path, data)}-v2.png"
    output.parent.mkdir(parents=True, exist_ok=True)

    args = [
        magick,
        "-size", f"{WIDTH}x{HEIGHT}", "gradient:#101826-#26344a",
        "-fill", "#29385e", "-draw", "circle 1160,90 1160,470",
        "-fill", "#3e4d7b", "-draw", "circle 1160,90 1160,320",
        "-fill", "#8b9cff", "-draw", "roundrectangle 78,110 91,520 6,6",
        "-font", "Arial", "-pointsize", "80", "-fill", "white",
    ]
    first_y = int((HEIGHT - len(title_lines) * 90) / 2 + 67)
    for index, line in enumerate(title_lines):
        args.extend(["-annotate", f"+128+{first_y + 90 * index}", line])

    args.extend(["-strip", "-define", "png:compression-level=9", str(output)])
    subprocess.run(args, check=True, cwd=ROOT)
    return output


def main() -> None:
    magick = shutil.which("magick") or shutil.which("convert")
    if not magick:
        raise SystemExit("ImageMagick is required; install it with `brew install imagemagick`.")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    expected: set[str] = set()
    generated = 0
    for post in sorted(POSTS.glob("*.md")):
        if post.stem == "_index":
            continue
        output = generate(post, magick)
        if output:
            expected.add(output.name)
            generated += 1
    for existing in OUTPUT.glob("*.png"):
        if existing.name not in expected:
            existing.unlink()
    print(f"Generated {generated} social preview image(s) in {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
