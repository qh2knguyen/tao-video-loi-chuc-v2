#!/usr/bin/env python3
"""Render hook banner + subtitle box overlays matching the approved sample format.

Usage: dung-overlay.py <config.json> <output-dir>
Config: {"hook": ["LINE 1", "LINE 2"],
         "subs": [{"start": 0.0, "end": 3.43, "lines": ["...", "..."]}, ...]}
Writes overlay-00.png, overlay-01.png, ... (720x1280 transparent)
and prints an ffmpeg filter fragment file path list to stdout as JSON.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
FONT = "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf"
HOOK_BG = (125, 10, 22, 255)        # dark red
HOOK_BORDER = (242, 201, 76, 255)   # gold
HOOK_TEXT = (255, 216, 61, 255)     # yellow
SUB_BG = (10, 8, 6, 168)            # translucent black-brown
SUB_TEXT = (255, 255, 255, 255)


def fit_font(lines, max_width, start_size):
    size = start_size
    while size > 20:
        font = ImageFont.truetype(FONT, size)
        if all(font.getlength(line) <= max_width for line in lines):
            return font, size
        size -= 2
    return ImageFont.truetype(FONT, size), size


def draw_centered(draw, lines, font, cx, cy, line_gap, fill):
    heights = []
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        heights.append(bbox[3] - bbox[1])
    total = sum(heights) + line_gap * (len(lines) - 1)
    y = cy - total / 2
    for line, h in zip(lines, heights):
        bbox = draw.textbbox((0, 0), line, font=font)
        w = bbox[2] - bbox[0]
        draw.text((cx - w / 2 - bbox[0], y - bbox[1]), line, font=font, fill=fill)
        y += h + line_gap


def render(hook_lines, sub_lines):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Hook banner: near-full width at the very top, large rounded corners.
    d.rounded_rectangle([10, 14, W - 10, 190], radius=42,
                        fill=HOOK_BG, outline=HOOK_BORDER, width=3)
    font, _ = fit_font(hook_lines, 640, 54)
    draw_centered(d, hook_lines, font, W / 2, 102, 14, HOOK_TEXT)
    # Subtitle box: near-full width over the tray area, above TikTok UI.
    # Height auto-fits the number of lines (1 line is much shorter than
    # 2 lines) instead of always using the two-line height, so a
    # one-line cue does not leave a large empty black area. The box
    # stays centred on the same point, so the text does not jump.
    font, _ = fit_font(sub_lines, 628, 46)
    line_gap = 10
    text_h = sum(
        d.textbbox((0, 0), line, font=font)[3]
        - d.textbbox((0, 0), line, font=font)[1]
        for line in sub_lines
    ) + line_gap * (len(sub_lines) - 1)
    box_h = text_h + 36  # vertical padding, top + bottom
    cy = 1005
    d.rounded_rectangle([18, cy - box_h / 2, W - 18, cy + box_h / 2],
                        radius=24, fill=SUB_BG)
    draw_centered(d, sub_lines, font, W / 2, cy, line_gap, SUB_TEXT)
    return img


def main():
    cfg = json.load(open(sys.argv[1], encoding="utf-8"))
    outdir = sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    result = []
    for i, sub in enumerate(cfg["subs"]):
        img = render(cfg["hook"], sub["lines"])
        path = os.path.join(outdir, f"overlay-{i:02d}.png")
        img.save(path)
        result.append({"path": path, "start": sub["start"], "end": sub["end"]})
    print(json.dumps(result))


if __name__ == "__main__":
    main()
