#!/usr/bin/env python3
"""Render hook/subtitle overlays in the user-approved sample format and composite onto a clean lip-sync video.
Usage: render_format.py <folder> <clean_video> <voice> <output> <total_duration>
Cues/hooks are defined per folder name below.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_XBOLD = "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf"

VIDEOS = {
    "bo-sung-2026-12-29-2100-cham-chi-chua-du-da": {
        "hook": ["GỬI NGƯỜI CHĂM CHỈ", "MÀ VẪN CHƯA DƯ DẢ"],
        "cues": [
            (0.00, 3.47, ["Con chăm chỉ mà tiền bạc", "vẫn chưa dư dả."]),
            (3.47, 5.76, ["Thần Tài chúc con", "gặp đúng cơ hội,"]),
            (5.76, 7.32, ["công sức được đền đáp,"]),
            (7.32, 8.63, ["việc làm hanh thông"]),
            (8.63, 11.09, ["và dành được khoản dư", "cho gia đình."]),
            (11.09, 12.07, ["Bình luận:"]),
            (12.07, 99.0, ["Đón nhận nhé!"]),
        ],
    },
    "bo-sung-2026-12-30-2100-me-de-minh-sau-cung": {
        "hook": ["GỬI NGƯỜI MẸ LUÔN", "ĐỂ MÌNH SAU CÙNG"],
        "cues": [
            (0.00, 1.87, ["Con luôn lo cho", "cả nhà trước,"]),
            (1.87, 3.56, ["phần mình", "để sau cùng."]),
            (3.56, 5.15, ["Bà chúc con", "tiền bạc đủ đầy,"]),
            (5.15, 7.16, ["lo nhà cửa yên ổn,"]),
            (7.16, 8.65, ["vẫn còn khoản nhỏ", "chăm sóc bản thân"]),
            (8.65, 10.64, ["và biếu cha mẹ."]),
            (10.64, 11.55, ["Bình luận:"]),
            (11.55, 99.0, ["Con xứng đáng nhé!"]),
        ],
    },
    "bo-sung-2027-01-01-2100-bat-dau-viec-moi": {
        "hook": ["GỬI NGƯỜI SẮP BẮT ĐẦU", "MỘT VIỆC MỚI"],
        "cues": [
            (0.00, 3.78, ["Con sắp bắt đầu một việc mới,", "lòng vừa mong vừa lo."]),
            (3.78, 6.03, ["Thần Tài chúc con", "gặp người tử tế,"]),
            (6.03, 7.39, ["bước đầu thuận lợi,"]),
            (7.39, 8.95, ["tiền bạc dần ổn định"]),
            (8.95, 10.94, ["và công sức sớm", "có kết quả."]),
            (10.94, 11.78, ["Bình luận:"]),
            (11.78, 99.0, ["Con bắt đầu nhé!"]),
        ],
    },
}

def fit_font(draw, lines, font_path, max_size, max_width):
    size = max_size
    while size > 20:
        font = ImageFont.truetype(font_path, size)
        if all(draw.textlength(line, font=font) <= max_width for line in lines):
            return font, size
        size -= 2
    return ImageFont.truetype(font_path, size), size

def draw_centered(draw, lines, font, box, fill, line_gap=8, stroke=0):
    x0, y0, x1, y1 = box
    ascent, descent = font.getmetrics()
    heights = [ascent + descent for _ in lines]
    total = sum(heights) + line_gap * (len(lines) - 1)
    y = y0 + (y1 - y0 - total) / 2
    for line, h in zip(lines, heights):
        bbox = draw.textbbox((0, 0), line, font=font, stroke_width=stroke)
        w = bbox[2] - bbox[0]
        draw.text(((x0 + x1 - w) / 2 - bbox[0], y - bbox[1]), line, font=font,
                  fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
        y += h + line_gap

def make_hook(lines, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    box = (10, 14, 710, 170)
    d.rounded_rectangle(box, radius=30, fill=(122, 8, 18, 255),
                        outline=(216, 164, 32, 255), width=3)
    font, _ = fit_font(d, lines, FONT_XBOLD, 47, 660)
    draw_centered(d, lines, font, box, (255, 205, 40, 255), line_gap=10)
    img.crop((10, 14, 710, 170)).save(path)

def make_sub(lines, path):
    """Subtitle PNG cropped to its box; returns the box top y.

    Box height auto-fits the number of lines (1 line is much shorter
    than 2 lines) instead of always using the two-line height, so a
    one-line cue does not leave a large empty black area. The box
    stays centred on the same point, so the text does not jump.
    """
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    font, _ = fit_font(d, lines, FONT_BOLD, 43, 640)
    ascent, descent = font.getmetrics()
    line_gap = 8
    text_h = (ascent + descent) * len(lines) + line_gap * (len(lines) - 1)
    box_h = text_h + 24  # vertical padding; 2 lines = 150px as before, 1 line shrinks
    cy = 1017
    y0 = round(cy - box_h / 2)
    box = (22, y0, 698, y0 + box_h)
    d.rounded_rectangle(box, radius=20, fill=(0, 0, 0, 168))
    draw_centered(d, lines, font, box, (255, 255, 255, 255), line_gap=line_gap, stroke=1)
    img.crop(box).save(path)
    return y0

def main():
    folder, clean, voice, output, total = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])
    spec = VIDEOS[os.path.basename(os.path.normpath(folder))]
    overlay_dir = os.path.join(folder, "overlay-format")
    os.makedirs(overlay_dir, exist_ok=True)
    hook_png = os.path.join(overlay_dir, "hook.png")
    make_hook(spec["hook"], hook_png)
    cue_pngs = []
    for i, (a, b, lines) in enumerate(spec["cues"]):
        p = os.path.join(overlay_dir, f"sub-{i:02d}.png")
        y0 = make_sub(lines, p)
        cue_pngs.append((a, min(b, total), p, y0))

    inputs = ["-i", clean, "-i", voice, "-loop", "1", "-t", str(total), "-i", hook_png]
    for _, _, p, _ in cue_pngs:
        inputs += ["-loop", "1", "-t", str(total), "-i", p]
    # video pad to total, then hook overlay, then each subtitle overlay in its window
    filters = [f"[0:v]tpad=stop_mode=clone:stop_duration=1,trim=0:{total},setpts=PTS-STARTPTS[base]",
               "[base][2:v]overlay=10:14[v0]"]
    prev = "v0"
    for i, (a, b, _, y0) in enumerate(cue_pngs):
        out = f"v{i+1}"
        filters.append(f"[{prev}][{3+i}:v]overlay=22:{y0}:enable='between(t,{a},{b})'[{out}]")
        prev = out
    filters.append(f"[{prev}]format=yuv420p[vout]")
    filters.append(f"[1:a]apad=whole_dur={total}[aout]")
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
        "-filter_complex", ";".join(filters),
        "-map", "[vout]", "-map", "[aout]", "-t", str(total),
        "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-r", "30",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", output]
    subprocess.run(cmd, check=True)
    print(output)

if __name__ == "__main__":
    main()
