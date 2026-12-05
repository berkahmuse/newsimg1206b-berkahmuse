#!/usr/bin/env python3
"""Draw entry.png: a cream broadsheet front page for 6 December 2026."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 230)
INK = (28, 26, 24)
MUT = (92, 86, 76)
RULE = (60, 56, 50)
RED = (165, 32, 32)
DATE = "6 Dec 2026"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIFB = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, fnt, fill, width, leading):
    for line in wrap(d, text, fnt, width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def story(d, x, y, width, kicker, headline, body, source):
    d.text((x, y), kicker.upper(), font=f(BOLD, 13), fill=RED)
    tag = f"{source} • {DATE}"
    d.text((x + width - d.textlength(tag, font=f(BOLD, 12)), y + 1),
           tag, font=f(BOLD, 12), fill=MUT)
    y = block(d, x, y + 22, headline, f(SERIFB, 23), INK, width, 27)
    y = block(d, x, y + 3, body, f(SERIF, 16), MUT, width, 21)
    return y


def tree_scene(d, box):
    """Snowy square, Christmas tree, drone silhouette: Zaporizhzhia."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(196, 212, 228))
    d.rectangle((x0, y1 - 52, x1, y1), fill=(240, 244, 248))
    for bx, bh in [(x0 + 18, 96), (x0 + 92, 128), (x1 - 150, 112), (x1 - 76, 84)]:
        d.rectangle((bx, y1 - 52 - bh, bx + 58, y1 - 52), fill=(112, 128, 148))
        for wy in range(y1 - 52 - bh + 12, y1 - 66, 24):
            d.rectangle((bx + 10, wy, bx + 24, wy + 12), fill=(250, 220, 140))
            d.rectangle((bx + 34, wy, bx + 48, wy + 12), fill=(250, 220, 140))
    cx = (x0 + x1) // 2
    for i, (half, top) in enumerate([(96, y1 - 70), (74, y1 - 118), (50, y1 - 162)]):
        d.polygon([(cx - half, top + 52), (cx + half, top + 52), (cx, top - 34)],
                  fill=(34, 92, 58))
    d.rectangle((cx - 7, y1 - 66, cx + 7, y1 - 44), fill=(90, 60, 36))
    for ox, oy in [(-52, -84), (30, -104), (-18, -140), (44, -66), (-66, -58)]:
        d.ellipse((cx + ox - 6, y1 + oy - 6, cx + ox + 6, y1 + oy + 6), fill=(220, 60, 60))
    d.polygon([(cx, y1 - 208), (cx + 9, y1 - 188), (cx - 9, y1 - 188)], fill=(245, 190, 60))
    # drone
    dx, dy = x1 - 118, y0 + 44
    d.line([(dx - 30, dy - 14), (dx + 30, dy + 14)], fill=INK, width=4)
    d.line([(dx - 30, dy + 14), (dx + 30, dy - 14)], fill=INK, width=4)
    d.ellipse((dx - 12, dy - 9, dx + 12, dy + 9), fill=INK)
    for ox, oy in [(-34, -18), (34, -18), (-34, 18), (34, 18)]:
        d.ellipse((dx + ox - 11, dy + oy - 4, dx + ox + 11, dy + oy + 4),
                  outline=INK, width=3)
    d.text((x0 + 14, y0 + 12), "Artists' Square, Zaporizhzhia, in snow",
           font=f(SANS, 14), fill=(70, 80, 96))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle((24, 20, 1000, 24), fill=RULE)
    title = "The Sunday Broadsheet"
    d.text(((W - d.textlength(title, font=f(SERIFB, 54))) / 2, 34),
           title, font=f(SERIFB, 54), fill=INK)
    sub = "Sunday 6 December 2026  •  world news reported into this morning  •  one page"
    d.text(((W - d.textlength(sub, font=f(SANS, 17))) / 2, 100),
           sub, font=f(SANS, 17), fill=MUT)
    d.rectangle((24, 128, 1000, 131), fill=RULE)
    d.rectangle((24, 136, 1000, 138), fill=RULE)

    # lead, left
    tree_scene(d, (36, 154, 612, 392))
    d.text((36, 406), "UKRAINE  •  LEAD STORY", font=f(BOLD, 14), fill=RED)
    d.text((612 - d.textlength(f"Sky News • {DATE}", font=f(BOLD, 13)), 406),
           f"Sky News • {DATE}", font=f(BOLD, 13), fill=MUT)
    y = block(d, 36, 430, "Drone strikes families gathered by the Christmas tree",
              f(SERIFB, 36), INK, 576, 41)
    block(d, 36, y + 4,
          "Five people were injured in Zaporizhzhia, including a two-year-old girl and her "
          "infant brother, as a Russian drone detonated beside the city's tree. Other "
          "strikes on homes killed at least four people.",
          f(SERIF, 18), MUT, 576, 24)

    # right column
    d.line([(636, 154), (636, 640)], fill=RULE, width=2)
    y = story(d, 656, 154, 332, "Pakistan",
              "Eight hostages killed at copper-gold mine",
              "An Australian and two South Africans died at Reko Diq in Balochistan; "
              "officials said all the attackers were killed.", "AP / CNN")
    d.line([(656, y + 12), (988, y + 12)], fill=(180, 172, 156), width=1)
    y = story(d, 656, y + 24, 332, "China",
              "Tunnel fire death toll rises to 26",
              "A semi-trailer blaze filled Fujian's Jikeng tunnel with smoke and "
              "trapped a passenger bus behind it.", "Xinhua")
    d.line([(656, y + 12), (988, y + 12)], fill=(180, 172, 156), width=1)
    story(d, 656, y + 24, 332, "Diplomacy",
          "MI6 chief urges AI crisis hotline",
          "Blaise Metreweli warned in Doha of 'unprecedented danger' and called "
          "for West-China hotlines on AI risks.", "Reuters")

    # bottom three columns
    d.rectangle((24, 652, 1000, 655), fill=RULE)
    cols = [
        ("Technology", "Nvidia chief 'could not recall' 200 times",
         "Jensen Huang's private House interview transcript was released as Nvidia "
         "missed an SEC filing deadline.", "AP"),
        ("Markets", "US sheds 6,000 jobs; AI stocks slide",
         "November payrolls fell unexpectedly while Nvidia-led losses dragged "
         "Wall Street down on Friday.", "AP"),
        ("Europe", "Lagarde offered World Economic Forum chair",
         "The ECB president was offered the WEF's top job after she steps down "
         "next year, in a unanimous board vote.", "AP / WEF"),
        ("Mediterranean", "23 migrants die off Tunisia",
         "Four children were among those recovered after a boat sank off Chebba; "
         "14 people were rescued.", "AFP / Reuters"),
        ("Sport", "Ghana, South Africa near World Cup",
         "Both finished top of their playoff pool in Morocco, a step from the "
         "2027 Women's World Cup.", "Reuters"),
        ("Japan", "Kobe passes first vacancy tax",
         "The city approved Japan's first tax on vacant condos as empty homes "
         "multiply across the country.", "Nikkei Asia"),
    ]
    for i, (kick, head, body, src) in enumerate(cols):
        x = 36 + (i % 3) * 328
        y = 668 + (i // 3) * 168
        if i % 3:
            d.line([(x - 14, y), (x - 14, y + 148)], fill=(180, 172, 156), width=1)
        story(d, x, y, 300, kick, head, body, src)
    d.rectangle((24, 1000, 1000, 1003), fill=RULE)
    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
