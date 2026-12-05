#!/usr/bin/env python3
"""Draw the entry image: a one-page newspaper front page summing up the
world news of Friday 4 December 2026. Pure Pillow, deterministic output:
same input, same bytes, every run. Writes entry.png (1024x1024) next to
this file, and to MAKEFUN_OUTPUT_DIR when that is set (local test runs).
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
GREY = (90, 86, 76)
LIGHT_LINE = (200, 192, 172)
DARK_BAR = (20, 20, 20)
PANEL = (255, 253, 246)

FONTS = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731
SANS_I = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped text; returns the y just below the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- icons
def icon_tanker(d, x, y, s):
    """Oil tanker on waves with a sea mine and a blast star."""
    # sea
    d.line([(x, y + s * 0.78), (x + s, y + s * 0.78)], fill=BLUE, width=5)
    d.line([(x + s * 0.1, y + s * 0.88), (x + s * 0.9, y + s * 0.88)],
           fill=BLUE, width=4)
    # hull
    d.polygon([(x + s * 0.05, y + s * 0.45), (x + s * 0.62, y + s * 0.45),
               (x + s * 0.55, y + s * 0.72), (x + s * 0.12, y + s * 0.72)],
              fill=(60, 60, 60))
    # deck + containers
    d.rectangle([x + s * 0.12, y + s * 0.28, x + s * 0.30, y + s * 0.45],
                fill=RED)
    d.rectangle([x + s * 0.33, y + s * 0.32, x + s * 0.48, y + s * 0.45],
                fill=(220, 160, 40))
    d.rectangle([x + s * 0.50, y + s * 0.36, x + s * 0.60, y + s * 0.45],
                fill=BLUE)
    # funnel
    d.rectangle([x + s * 0.60, y + s * 0.30, x + s * 0.68, y + s * 0.45],
                fill=INK)
    # mine: spiky circle
    cx, cy, r = x + s * 0.82, y + s * 0.30, s * 0.09
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.line([(cx + math.cos(a) * r, cy + math.sin(a) * r),
                (cx + math.cos(a) * r * 1.7, cy + math.sin(a) * r * 1.7)],
               fill=INK, width=4)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)
    # blast star above the deck
    bx, by, br = x + s * 0.30, y + s * 0.10, s * 0.11
    pts = []
    import math
    for i in range(12):
        a = math.radians(i * 30)
        rr = br if i % 2 == 0 else br * 0.45
        pts.append((bx + math.cos(a) * rr, by + math.sin(a) * rr))
    d.polygon(pts, fill=(240, 180, 30))


def icon_blast(d, x, y, s):
    """Warning triangle with a blast star: the Sarov explosion."""
    d.polygon([(x + s * 0.5, y + s * 0.05), (x + s * 0.95, y + s * 0.88),
               (x + s * 0.05, y + s * 0.88)], outline=RED, width=6)
    d.polygon([(x + s * 0.5, y + s * 0.12), (x + s * 0.88, y + s * 0.82),
               (x + s * 0.12, y + s * 0.82)], fill=(250, 225, 120))
    import math
    bx, by, br = x + s * 0.5, y + s * 0.52, s * 0.20
    pts = []
    for i in range(12):
        a = math.radians(i * 30)
        rr = br if i % 2 == 0 else br * 0.45
        pts.append((bx + math.cos(a) * rr, by + math.sin(a) * rr))
    d.polygon(pts, fill=RED)


def icon_chart_down(d, x, y, s):
    """Falling market chart with a red arrow."""
    d.line([(x + s * 0.08, y + s * 0.85), (x + s * 0.92, y + s * 0.85)],
           fill=INK, width=4)
    d.line([(x + s * 0.08, y + s * 0.85), (x + s * 0.08, y + s * 0.10)],
           fill=INK, width=4)
    pts = [(x + s * 0.14, y + s * 0.25), (x + s * 0.34, y + s * 0.38),
           (x + s * 0.50, y + s * 0.32), (x + s * 0.68, y + s * 0.55),
           (x + s * 0.86, y + s * 0.72)]
    d.line(pts, fill=RED, width=6, joint="curve")
    ax, ay = pts[-1]
    d.polygon([(ax, ay + s * 0.10), (ax - s * 0.09, ay - s * 0.04),
               (ax + s * 0.09, ay - s * 0.04)], fill=RED)


def icon_briefcase(d, x, y, s):
    """Briefcase: the jobs report."""
    d.rectangle([x + s * 0.30, y + s * 0.12, x + s * 0.70, y + s * 0.28],
                outline=INK, width=5)
    d.rectangle([x + s * 0.08, y + s * 0.28, x + s * 0.92, y + s * 0.85],
                fill=BLUE)
    d.rectangle([x + s * 0.08, y + s * 0.28, x + s * 0.92, y + s * 0.48],
                fill=(40, 95, 145))
    d.rectangle([x + s * 0.44, y + s * 0.42, x + s * 0.56, y + s * 0.58],
                fill=(220, 160, 40))


def icon_pin(d, x, y, s):
    """Map pin with a flame: unrest in Papua."""
    d.ellipse([x + s * 0.18, y + s * 0.05, x + s * 0.82, y + s * 0.68],
              fill=RED)
    d.polygon([(x + s * 0.18, y + s * 0.45), (x + s * 0.82, y + s * 0.45),
               (x + s * 0.50, y + s * 0.95)], fill=RED)
    d.ellipse([x + s * 0.36, y + s * 0.20, x + s * 0.64, y + s * 0.48],
              fill=(255, 255, 255))
    d.text((x + s * 0.40, y + s * 0.22), "!", font=SANS_B(int(s * 0.30)),
           fill=RED)


def icon_flags(d, x, y, s):
    """Two small flags (UK and France) crossed by a red X: the fake transcript row."""
    # UK-ish flag: blue with white/red cross
    d.rectangle([x, y + s * 0.10, x + s * 0.44, y + s * 0.42], fill=(30, 60, 140))
    d.rectangle([x + s * 0.18, y + s * 0.10, x + s * 0.26, y + s * 0.42],
                fill=(255, 255, 255))
    d.rectangle([x, y + s * 0.22, x + s * 0.44, y + s * 0.30],
                fill=(255, 255, 255))
    d.rectangle([x + s * 0.20, y + s * 0.10, x + s * 0.24, y + s * 0.42],
                fill=RED)
    d.rectangle([x, y + s * 0.24, x + s * 0.44, y + s * 0.28], fill=RED)
    # France: blue-white-red vertical stripes
    fx = x + s * 0.52
    d.rectangle([fx, y + s * 0.10, fx + s * 0.15, y + s * 0.42],
                fill=(30, 60, 140))
    d.rectangle([fx + s * 0.15, y + s * 0.10, fx + s * 0.30, y + s * 0.42],
                fill=(255, 255, 255))
    d.rectangle([fx + s * 0.30, y + s * 0.10, fx + s * 0.45, y + s * 0.42],
                fill=RED)
    # red X across both flags
    d.line([(x, y + s * 0.02), (x + s * 0.97, y + s * 0.48)], fill=RED, width=7)
    d.line([(x + s * 0.97, y + s * 0.02), (x, y + s * 0.48)], fill=RED, width=7)


# ---------------------------------------------------------------- layout
def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30  # margin
    rx = W - mx

    # ---- masthead
    y = 22
    rule(d, mx, y, rx, 3)
    y += 10
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=SERIF_B(54))
    d.text(((W - tw) / 2, y), title, font=SERIF_B(54), fill=INK)
    y += 66
    rule(d, mx, y, rx, 2)
    y += 6
    # date bar
    d.rectangle([mx, y, rx, y + 46], fill=DARK_BAR)
    date = "FRIDAY  4  DECEMBER  2026"
    dw = d.textlength(date, font=SANS_B(32))
    d.text(((W - dw) / 2, y + 7), date, font=SANS_B(32), fill=(255, 255, 255))
    y += 46 + 6
    rule(d, mx, y, rx, 3)
    y += 10

    # ---- lead story: Hormuz
    lead_top = y
    icon_tanker(d, rx - 230, y + 6, 210)
    tx = mx
    d.text((tx, y), "STRAIT OF HORMUZ", font=SANS_B(24), fill=RED)
    y += 32
    y = para(d, (tx, y), "Iran says 3 more tankers hit mines in the strait",
             SANS_B(38), 640, 45)
    y += 4
    y = para(d, (tx, y),
             "Revolutionary Guards claim overnight blasts; the reports are "
             "unverified, and oil slips as Gulf shipping risk rises.",
             SANS(22), 640, 27, fill=(50, 50, 50))
    y = max(y, lead_top + 182)
    y += 8
    rule(d, mx, y, rx, 2)
    y += 12

    # ---- 2x2 grid: Sarov, Markets, Jobs, Papua
    cells = [
        ("SAROV, RUSSIA", "Blast kills 5 at Russia's nuclear arms centre",
         "Fire at the Sarov research site; officials say no radiation leaked.",
         icon_blast),
        ("MARKETS", "Nvidia delays filing; stocks slide",
         "Shares fall about 7%; the S&P 500 drops 1.5% as the AI rally "
         "unwinds. Bitcoin sinks below $50,000.", icon_chart_down),
        ("JOBS, USA", "US payrolls fall 6,000",
         "November jobs come in far below the 90,000 expected; unemployment "
         "dips to 4.0%.", icon_briefcase),
        ("PAPUA, INDONESIA", "Papua riots toll reaches 62",
         "Police say 62 killed and 69 hurt in the unrest; thousands have "
         "fled their homes.", icon_pin),
    ]
    col_w = (rx - mx - 24) // 2
    cell_h = 184
    gx, gy = mx, y
    for i, (kicker, head, deck, icon) in enumerate(cells):
        cx = gx + (i % 2) * (col_w + 24)
        cy = gy + (i // 2) * (cell_h + 12)
        d.rectangle([cx, cy, cx + col_w, cy + cell_h], fill=PANEL,
                    outline=LIGHT_LINE, width=2)
        ix = cx + col_w - 108
        icon(d, ix, cy + 14, 96)
        tw_ = col_w - 132
        d.text((cx + 16, cy + 12), kicker, font=SANS_B(19), fill=RED)
        hy = para(d, (cx + 16, cy + 40), head, SANS_B(26), tw_, 31)
        para(d, (cx + 16, hy + 6), deck, SANS(19), tw_, 24,
             fill=(50, 50, 50))
    y = gy + 2 * cell_h + 12 + 10
    rule(d, mx, y, rx, 2)
    y += 10

    # ---- wide strip: Europe / fake transcript
    icon_flags(d, rx - 150, y - 4, 150)
    d.text((mx, y), "EUROPE", font=SANS_B(19), fill=RED)
    y = para(d, (mx, y + 26),
             "Russia summons UK and French envoys over 'fake' transcript",
             SANS_B(26), rx - mx - 170, 31)
    y = para(d, (mx, y + 2),
             "About 40 nations meeting in Paris vow a tougher clampdown on "
             "Russia's shadow fleet.", SANS(20), rx - mx - 170, 24,
             fill=(50, 50, 50))
    y += 8
    rule(d, mx, y, rx, 3)
    y += 8

    # ---- ticker strip
    tick = ("ETHIOPIA VOTES FOR PRESIDENTIAL SYSTEM  •  WILDLIFE "
            "CROSSING OPENS NEAR L.A.  •  TRUMP BREAKS GROUND ON TSMC "
            "ARIZONA PHASE  •  GONZÁLEZ RETURNS FROM EXILE  •  PHILIPPINE "
            "VP TESTIFIES AT IMPEACHMENT TRIAL  •  KIM JONG UN ENDS "
            "CHINA VISIT")
    ty = y
    d.rectangle([mx, ty, rx, ty + 68], fill=DARK_BAR)
    para(d, (mx + 14, ty + 5), tick, SANS_B(15), rx - mx - 28, 20,
         fill=(255, 255, 255))
    y = ty + 68 + 5

    # ---- footer
    foot = ("Every story above happened, or was first reported, "
            "on Friday 4 December 2026.")
    fw = d.textlength(foot, font=SANS_I(19))
    d.text(((W - fw) / 2, y), foot, font=SANS_I(19), fill=GREY)
    return img


def main():
    img = draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    here = os.path.dirname(os.path.abspath(__file__))
    img.save(os.path.join(here, "entry.png"), "PNG", optimize=True)
    # A base64 copy of the same bytes, for the repository: the entry
    # program decodes it back to entry.png at run time.
    import base64
    with open(os.path.join(here, "entry.png"), "rb") as handle:
        blob = base64.b64encode(handle.read()).decode("ascii")
    with open(os.path.join(here, "entry.png.b64"), "w") as handle:
        for i in range(0, len(blob), 76):
            handle.write(blob[i:i + 76] + "\n")
    if out_dir:
        img.save(os.path.join(out_dir, "entry.png"), "PNG", optimize=True)


if __name__ == "__main__":
    main()
