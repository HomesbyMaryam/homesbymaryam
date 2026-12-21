#!/usr/bin/env python3
"""Branded social graphics for a Homes by Maryam Journal post.

Usage:
    python3 scripts/journal_graphics.py _posts/2027-01-05-some-slug.md
    python3 scripts/journal_graphics.py --og-only _posts/*.md     (share cards only, e.g. backfill)

Writes two files:
    assets/images/journal/<slug>-og.jpg       1200 x 630  (link previews: Facebook,
                                               LinkedIn, X, WhatsApp, iMessage, Google)
    _social/images/<slug>-portrait.jpg         1080 x 1350 (Instagram / Facebook feed)

Needs only Pillow (python3 -m pip install --user pillow).
Fonts are the site's own (Cormorant Garamond + Jost, SIL OFL) in scripts/fonts/.
"""
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "scripts" / "fonts"
SERIF = FONTS / "CormorantGaramond[wght].ttf"
SERIF_ITALIC = FONTS / "CormorantGaramond-Italic[wght].ttf"
SANS = FONTS / "Jost[wght].ttf"
PHOTO = ROOT / "assets" / "images" / "photos" / "maryam-headshot-studio.jpg"

IVORY = "#FAF7F2"
ESPRESSO = "#2A2622"
WALNUT = "#4A3F36"
ASH = "#6E665C"
GOLD_DEEP = "#8C6F26"

NAME = "Maryam Haghighi, REALTOR\u00ae"
ROLE = "King City Specialist \u00b7 RE/MAX Your Community Realty"
URL = "homesbymaryam.ca"


def frontmatter(md_path):
    text = Path(md_path).read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        sys.exit("No YAML frontmatter found in " + str(md_path))
    fm = {}
    for line in m.group(1).splitlines():
        km = re.match(r'^([A-Za-z_]+):\s*(.*)$', line)
        if km:
            fm[km.group(1)] = km.group(2).strip()
    def unquote(v):
        return v[1:-1] if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'" else v
    tone = re.findall(r"#[0-9A-Fa-f]{6}", fm.get("tone", "")) or ["#FAF7F2", "#E4DCCD"]
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", Path(md_path).stem)
    return {
        "title": unquote(fm.get("title", "")),
        "category": unquote(fm.get("category", "Journal")),
        "tone": tone[:2] if len(tone) >= 2 else [tone[0], tone[0]],
        "slug": slug,
    }


def font(path, size, weight=None):
    f = ImageFont.truetype(str(path), size)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def gradient(size, c0, c1):
    """Diagonal gradient (top-left light to bottom-right dark), like the site's blog cards."""
    w, h = size
    a, b = hex_rgb(c0), hex_rgb(c1)
    small = Image.new("RGB", (64, 64))
    px = small.load()
    for y in range(64):
        for x in range(64):
            t = (x / 63 * 0.45 + y / 63 * 0.55)
            px[x, y] = tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
    return small.resize((w, h), Image.BICUBIC)


def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def balanced(draw, text, f, max_w):
    """Wrap, then narrow the measure while the line count holds, so lines come out even."""
    lines = wrap(draw, text, f, max_w)
    w = max_w
    while w > max_w * 0.5:
        trial = wrap(draw, text, f, w - 8)
        if len(trial) != len(lines):
            break
        lines, w = trial, w - 8
    return lines


def fit_title(draw, text, max_w, max_lines, sizes, weight=400):
    for s in sizes:
        f = font(SERIF, s, weight)
        lines = wrap(draw, text, f, max_w)
        if len(lines) <= max_lines and all(draw.textlength(l, font=f) <= max_w for l in lines):
            return f, balanced(draw, text, f, max_w), s
    f = font(SERIF, sizes[-1], weight)
    return f, wrap(draw, text, f, max_w)[:max_lines], sizes[-1]


def spaced(draw, xy, text, f, fill, tracking=0.12):
    """Uppercase eyebrow with letter spacing."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + f.size * tracking
    return x


def photo_crop(box_w, box_h, focus=(0.47, 0.0), zoom=1.0):
    im = Image.open(PHOTO).convert("RGB")
    W, H = im.size
    target = box_w / box_h
    ch = min(H, int(W / target)) / zoom
    cw = ch * target
    cx = W * focus[0]
    left = max(0, min(W - cw, cx - cw / 2))
    top = max(0, min(H - ch, H * focus[1]))
    return im.crop((int(left), int(top), int(left + cw), int(top + ch))).resize((box_w, box_h), Image.LANCZOS)


def circle(img):
    mask = Image.new("L", (img.width * 4, img.height * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, mask.width - 1, mask.height - 1), fill=255)
    return mask.resize(img.size, Image.LANCZOS)


def og_image(meta, out):
    W, H = 1200, 630
    PHOTO_W = 400
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img)

    # Photo panel on the right, with the category gradient as a thin seam.
    img.paste(photo_crop(PHOTO_W, H, focus=(0.47, 0.02), zoom=1.45), (W - PHOTO_W, 0))
    img.paste(gradient((10, H), *meta["tone"]), (W - PHOTO_W - 10, 0))

    pad, text_w = 72, W - PHOTO_W - 10 - 72 * 2
    # Large faint italic initial, echoing the blog-card cover mark.
    mark = font(SERIF_ITALIC, 250, 400)
    initial = meta["category"][:1].upper()
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((W - PHOTO_W - 10 - 200, 372), initial, font=mark,
                               fill=hex_rgb(meta["tone"][1]) + (46,))
    img.paste(layer, (0, 0), layer)
    d = ImageDraw.Draw(img)

    eyebrow = font(SANS, 19, 500)
    spaced(d, (pad, 70), (meta["category"] + "  \u00b7  The Journal").upper(), eyebrow, GOLD_DEEP)

    tf, lines, size = fit_title(d, meta["title"], text_w, 4, list(range(68, 43, -2)), 500)
    lh = int(size * 1.08)
    block_h = lh * len(lines)
    y = 130 + max(0, (300 - block_h) // 2)
    for line in lines:
        d.text((pad, y), line, font=tf, fill=ESPRESSO)
        y += lh

    d.line((pad, 478, pad + 64, 478), fill=hex_rgb(meta["tone"][1]), width=2)
    d.text((pad, 500), NAME, font=font(SANS, 23, 500), fill=ESPRESSO)
    d.text((pad, 534), ROLE, font=font(SANS, 17, 400), fill=ASH)
    d.text((pad, 562), URL, font=font(SANS, 17, 500), fill=WALNUT)

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "JPEG", quality=86, optimize=True, progressive=True)


def portrait_image(meta, out):
    W, H = 1080, 1350
    img = gradient((W, H), *meta["tone"])
    m = 64
    panel = Image.new("RGB", (W - 2 * m, H - 2 * m), IVORY)
    img.paste(panel, (m, m))
    d = ImageDraw.Draw(img)

    initial = meta["category"][:1].upper()
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((W - m - 300, 700), initial, font=font(SERIF_ITALIC, 400, 400),
                               fill=hex_rgb(meta["tone"][1]) + (40,))
    img.paste(layer, (0, 0), layer)
    d = ImageDraw.Draw(img)

    x, text_w = m + 72, W - 2 * m - 144
    spaced(d, (x, m + 84), (meta["category"] + "  \u00b7  The Journal").upper(), font(SANS, 24, 500), GOLD_DEEP)

    tf, lines, size = fit_title(d, meta["title"], text_w, 5, list(range(104, 59, -4)), 500)
    lh = int(size * 1.06)
    block_h = lh * len(lines)
    y = m + 170 + max(0, (560 - block_h) // 2)
    for line in lines:
        d.text((x, y), line, font=tf, fill=ESPRESSO)
        y += lh

    d.line((x, 905, x + 80, 905), fill=hex_rgb(meta["tone"][1]), width=3)
    d.text((x, 935), "Read it on the Journal", font=font(SERIF_ITALIC, 40, 400), fill=WALNUT)
    d.text((x, 990), URL + "/journal", font=font(SANS, 24, 500), fill=WALNUT)

    # Footer: round portrait, name, brokerage (brokerage name is required in ads).
    av = 150
    face = photo_crop(av, av, focus=(0.47, 0.09), zoom=2.9)
    fy = H - m - 72 - av
    img.paste(face, (x, fy), circle(face))
    d.text((x + av + 32, fy + 30), NAME, font=font(SANS, 30, 500), fill=ESPRESSO)
    d.text((x + av + 32, fy + 78), "King City Specialist", font=font(SANS, 23, 400), fill=ASH)
    d.text((x + av + 32, fy + 110), "RE/MAX Your Community Realty", font=font(SANS, 23, 400), fill=ASH)

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "JPEG", quality=88, optimize=True, progressive=True)


def main():
    args = sys.argv[1:]
    og_only = "--og-only" in args
    posts = [a for a in args if a != "--og-only"]
    if not posts:
        sys.exit(__doc__)
    for post in posts:
        meta = frontmatter(post)
        if not meta["title"]:
            sys.exit(f"{post} has no title.")
        og = ROOT / "assets" / "images" / "journal" / f"{meta['slug']}-og.jpg"
        og_image(meta, og)
        print(og.relative_to(ROOT))
        if not og_only:
            portrait = ROOT / "_social" / "images" / f"{meta['slug']}-portrait.jpg"
            portrait_image(meta, portrait)
            print(portrait.relative_to(ROOT))
        print(f"frontmatter line:  image: /assets/images/journal/{meta['slug']}-og.jpg")


if __name__ == "__main__":
    main()
