#!/usr/bin/env python3
"""아이콘·OG 이미지 생성 — 멍냥 케어 수첩 (단단콩)"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
PEACH = (233, 135, 80)
PEACH_D = (212, 119, 63)
MINT = (140, 190, 160)
CREAM = (255, 248, 241)
PLUM = (74, 58, 61)
INK = (95, 76, 72)
SUB = (130, 106, 100)
FONT_B = "/workspace/fonts/NanumGothic-ExtraBold.ttf"
FONT_R = "/workspace/fonts/NanumGothic-Regular.ttf"


def grad(size, c1, c2, c3=None):
    try:
        import numpy as np
    except Exception:
        return Image.new("RGB", size, c1)
    w, h = size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.clip(xx / max(1, w - 1) * 0.62 + yy / max(1, h - 1) * 0.38, 0, 1)
    c1 = np.array(c1, dtype=np.float32); c2 = np.array(c2, dtype=np.float32)
    if c3 is None:
        arr = c1[None, None, :] + (c2 - c1)[None, None, :] * t[:, :, None]
    else:
        c3 = np.array(c3, dtype=np.float32)
        lo = np.clip(t * 2, 0, 1)[:, :, None]
        hi = np.clip((t - 0.5) * 2, 0, 1)[:, :, None]
        arr = np.where(t[:, :, None] < 0.5,
                       c1[None, None, :] + (c2 - c1)[None, None, :] * lo,
                       c2[None, None, :] + (c3 - c2)[None, None, :] * hi)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def paw(draw, cx, cy, r, col):
    """발바닥: 큰 패드 + 발가락 4개 (발가락이 패드에 살짝 닿도록)"""
    draw.ellipse([cx - r * .50, cy + r * .12, cx + r * .50, cy + r * .86], fill=col)
    for dx, dy, rx, ry in ((-.64, -.26, .195, .245), (-.23, -.62, .205, .255), (.23, -.62, .205, .255), (.64, -.26, .195, .245)):
        draw.ellipse([cx + r * dx - r * rx, cy + r * dy - r * ry,
                      cx + r * dx + r * rx, cy + r * dy + r * ry], fill=col)


def make_icon(size, maskable=False):
    S = size * 4
    base = grad((S, S), (255, 250, 244), (255, 224, 204), (232, 244, 232)).convert("RGBA")
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-S * .25, -S * .32, S * .68, S * .52], fill=(255, 255, 255, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(S * .06))
    base = Image.alpha_composite(base, glow)

    scale = 0.74 if maskable else 0.86
    r = S * 0.34 * scale
    cx, cy = S * 0.5, S * 0.54

    # 흰 테두리
    halo = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    paw(hd, cx, cy, r * 1.13, (255, 255, 255, 235))
    halo = halo.filter(ImageFilter.GaussianBlur(S * .012))
    base = Image.alpha_composite(base, halo)

    # 그림자
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    paw(sd, cx, cy + S * .012, r, (176, 96, 52, 80))
    sh = sh.filter(ImageFilter.GaussianBlur(S * .016))
    base = Image.alpha_composite(base, sh)

    lyr = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lyr)
    paw(d, cx, cy, r, PEACH + (255,))
    base = Image.alpha_composite(base, lyr)

    # 작은 하트 (오른쪽 위)
    d = ImageDraw.Draw(base)
    hx, hy, hr = cx + r * .95, cy - r * .80, S * .044 * scale
    d.ellipse([hx - hr, hy - hr * .95, hx, hy + hr * .05], fill=(255, 255, 255, 245))
    d.ellipse([hx, hy - hr * .95, hx + hr, hy + hr * .05], fill=(255, 255, 255, 245))
    d.polygon([(hx - hr, hy - hr * .05), (hx + hr, hy - hr * .05), (hx, hy + hr * 1.15)], fill=(255, 255, 255, 245))

    if maskable:
        return base.convert("RGB").resize((size, size), Image.LANCZOS)

    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * .225), fill=255)
    base.putalpha(mask)
    return base.resize((size, size), Image.LANCZOS)


def make_og():
    W, H = 1200, 630
    im = grad((W, H), (255, 251, 245), (255, 227, 208), (234, 245, 234)).convert("RGBA")

    lyr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lyr)
    ld.ellipse([W * .66, H * .02, W * 1.02, H * .9], fill=(255, 255, 255, 70))
    lyr = lyr.filter(ImageFilter.GaussianBlur(30))
    im = Image.alpha_composite(im, lyr)

    lyr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lyr)
    paw(d, W * .795, H * .50, 118, (255, 255, 255, 235))
    for x, y, r in ((W * .66, H * .24, 16), (W * .93, H * .20, 11), (W * .70, H * .80, 13)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(233, 135, 80, 90))
    im = Image.alpha_composite(im, lyr)
    d = ImageDraw.Draw(im)

    fb = ImageFont.truetype(FONT_B, 32)
    ft = ImageFont.truetype(FONT_B, 70)
    fs = ImageFont.truetype(FONT_R, 26)
    fd = ImageFont.truetype(FONT_B, 24)

    d.text((78, 86), "단단콩 · 멍냥 케어 수첩", font=fb, fill=(168, 122, 96, 255))
    d.text((76, 150), "우리 아이의 하루를", font=ft, fill=PLUM)
    d.text((76, 230), "가볍게 남겨요", font=ft, fill=PEACH_D)
    d.text((78, 344), "산책 타이머 · 사료 · 물 · 배변 · 체중 · 목욕 · 예방접종", font=fs, fill=INK)
    d.text((78, 386), "나이와 함께한 날 자동 계산 · 다음 접종 D-day · 1080 스토리 카드", font=fs, fill=SUB)
    d.rounded_rectangle([78, 456, 470, 524], radius=34, fill=(255, 255, 255, 215))
    d.text((106, 473), "광고 없음 · 기록은 이 폰에만", font=fd, fill=(196, 104, 58))
    im.convert("RGB").save(os.path.join(OUT, "og.png"), quality=92)


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "icons"), exist_ok=True)
    make_icon(192).save(os.path.join(OUT, "icons", "icon-192.png"))
    make_icon(512).save(os.path.join(OUT, "icons", "icon-512.png"))
    make_icon(512, maskable=True).save(os.path.join(OUT, "icons", "icon-maskable-512.png"))
    make_icon(180).save(os.path.join(OUT, "apple-touch-icon.png"))
    make_og()
    print("done")
