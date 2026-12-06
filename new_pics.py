# New picture functions for the Dec 5 entry — paste into render_dec5.py
# after pic_btc, and add keys to PICS:
#   "asteroid": pic_asteroid, "vote": pic_vote, "flood": pic_flood,
#   "pool": pic_pool, "space_run": pic_space_run, "atom": pic_atom,
#   "register": pic_register, "match": pic_match.
# They use only names the renderer already defines: font, SANS, SANS_B,
# INK, RED, MUTED, NAVY2. Each draws inside (x, y, w, h); the number badge
# (top-left) and data chip (bottom-right) are drawn on top afterwards, so
# keep meaningful labels out of those corners.

def pic_asteroid(d, x, y, w, h):
    """Tianwen-2 sampling asteroid Kamo'oalewa: dark space, grey cratered
    rock, small probe with solar panels and a sample arm."""
    d.rectangle([x, y, x + w, y + h], fill=(14, 20, 42))
    for sx, sy in ((0.08, 0.12), (0.30, 0.08), (0.55, 0.15), (0.85, 0.10),
                   (0.18, 0.30), (0.92, 0.35)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2],
                  fill=(220, 220, 220))
    # asteroid, centre-right
    ax, ay = x + w * 0.62, y + h * 0.55
    ar = min(w, h) * 0.30
    d.ellipse([ax - ar, ay - ar, ax + ar, ay + ar], fill=(150, 145, 135))
    for cx, cy, cr in ((-0.4, -0.3, 0.10), (0.3, 0.2, 0.13),
                       (0.1, -0.45, 0.07)):
        d.ellipse([ax + cx * ar - cr * ar, ay + cy * ar - cr * ar,
                   ax + cx * ar + cr * ar, ay + cy * ar + cr * ar],
                  fill=(120, 115, 105))
    # probe with solar panels, left of the rock
    px, py = x + w * 0.22, y + h * 0.42
    d.rectangle([px - 9, py - 5, px + 9, py + 5], fill=(210, 210, 210))
    d.rectangle([px - 26, py - 3, px - 10, py + 3], fill=(40, 90, 180))
    d.rectangle([px + 10, py - 3, px + 26, py + 3], fill=(40, 90, 180))
    d.ellipse([px - 3, py - 8, px + 3, py - 2], fill=(255, 210, 90))
    # sample arm reaching to the rock
    d.line([px + 9, py + 2, ax - ar + 2, ay], fill=(220, 220, 220), width=2)
    d.ellipse([ax - ar - 1, ay - 3, ax - ar + 5, ay + 3], fill=(255, 210, 90))


def pic_vote(d, x, y, w, h):
    """Gambia marble ballot: wooden ballot box, paper going in, three
    coloured marbles (the marble-vote system) at bottom-left."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    # ballot paper sliding into the slot
    d.polygon([(x + w * 0.44, y + h * 0.06), (x + w * 0.60, y + h * 0.06),
               (x + w * 0.56, y + h * 0.34), (x + w * 0.40, y + h * 0.34)],
              fill=(255, 255, 255), outline=(40, 90, 160))
    d.line([x + w * 0.45, y + h * 0.16, x + w * 0.58, y + h * 0.16],
           fill=(40, 90, 160), width=1)
    d.line([x + w * 0.44, y + h * 0.24, x + w * 0.57, y + h * 0.24],
           fill=(40, 90, 160), width=1)
    # box
    bx0, by0 = x + w * 0.30, y + h * 0.34
    bx1, by1 = x + w * 0.72, y + h * 0.92
    d.rectangle([bx0, by0, bx1, by1], fill=(160, 130, 90))
    d.rectangle([bx0 - 3, by0 - 6, bx1 + 3, by0], fill=(120, 95, 60))
    d.rectangle([bx0 + w * 0.10, by0 + 2, bx1 - w * 0.10, by0 + 6],
                fill=(60, 60, 60))
    # marbles
    for i, col in enumerate(((200, 60, 50), (40, 90, 160), (60, 140, 80))):
        mx = x + w * (0.10 + i * 0.09)
        my = y + h * 0.80
        d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=col,
                  outline=(255, 255, 255))
    f = font(SANS_B, 9)
    d.text((x + w * 0.76, y + h * 0.78), "7", font=f, fill=MUTED)


def pic_flood(d, x, y, w, h):
    """Gaza displacement camps flooded: grey rain sky, two tents
    half-submerged in flood water."""
    d.rectangle([x, y, x + w, y + h * 0.45], fill=(130, 148, 165))
    for i in range(6):
        rx = x + w * (0.08 + i * 0.16)
        d.line([rx, y + 5, rx - 3, y + 16], fill=(200, 210, 220), width=1)
    # water
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(28, 90, 150))
    for i in range(3):
        d.arc([x + w * (0.05 + i * 0.32), y + h * 0.62,
               x + w * (0.25 + i * 0.32), y + h * 0.86],
              180, 360, fill=(140, 200, 240), width=2)
    # tent 1 (left, upright)
    tx = x + w * 0.14
    d.polygon([(tx, y + h * 0.78), (tx + w * 0.13, y + h * 0.30),
               (tx + w * 0.26, y + h * 0.78)], fill=(210, 190, 150))
    d.polygon([(tx + w * 0.10, y + h * 0.78), (tx + w * 0.13, y + h * 0.58),
               (tx + w * 0.16, y + h * 0.78)], fill=(90, 70, 50))
    # tent 2 (right, tilted, half-submerged)
    ux = x + w * 0.58
    d.polygon([(ux, y + h * 0.80), (ux + w * 0.10, y + h * 0.42),
               (ux + w * 0.26, y + h * 0.72), (ux + w * 0.20, y + h * 0.80)],
              fill=(180, 160, 130))


def pic_pool(d, x, y, w, h):
    """Swimming world records: pool lanes, a swimmer mid-stroke,
    stopwatch top-right."""
    d.rectangle([x, y, x + w, y + h], fill=(40, 120, 190))
    # lane ropes
    for i, fy in enumerate((0.28, 0.55, 0.82)):
        yy = y + h * fy
        for j in range(8):
            lx = x + w * (0.04 + j * 0.12)
            d.rectangle([lx, yy, lx + w * 0.07, yy + 3],
                        fill=(255, 255, 255) if (i + j) % 2 == 0
                        else (240, 60, 60))
    # swimmer, centre
    sx, sy = x + w * 0.45, y + h * 0.52
    d.ellipse([sx - 6, sy - 6, sx + 6, sy + 6], fill=(255, 255, 255))
    d.line([sx + 4, sy, sx + 26, sy + 4], fill=(255, 255, 255), width=4)
    d.arc([sx + 8, sy - 16, sx + 30, sy + 2], 270, 30,
          fill=(255, 255, 255), width=3)
    d.line([sx + 26, sy + 4, sx + 38, sy - 4], fill=(255, 255, 255), width=3)
    d.line([sx + 26, sy + 4, sx + 38, sy + 10], fill=(255, 255, 255), width=3)
    # stopwatch, top-right
    wx, wy = x + w * 0.86, y + h * 0.22
    d.ellipse([wx - 9, wy - 9, wx + 9, wy + 9], fill=(255, 255, 255),
              outline=INK, width=1)
    d.line([wx, wy, wx, wy - 6], fill=INK, width=2)
    d.line([wx, wy, wx + 5, wy + 2], fill=INK, width=2)
    d.line([wx, wy - 9, wx, wy - 12], fill=INK, width=2)


def pic_space_run(d, x, y, w, h):
    """Anil Menon runs a marathon on the ISS: black space, Earth arc
    below, runner on a treadmill with harness straps."""
    d.rectangle([x, y, x + w, y + h], fill=(8, 10, 24))
    for sx, sy in ((0.08, 0.10), (0.30, 0.06), (0.55, 0.12), (0.85, 0.08),
                   (0.15, 0.28), (0.92, 0.30)):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2],
                  fill=(220, 220, 220))
    # Earth arc along the bottom, kept inside the picture box (a pieslice
    # bounding box would spill past both side edges into the neighbouring
    # cards)
    d.rectangle([x, y + h * 0.84, x + w, y + h], fill=(40, 90, 180))
    d.ellipse([x + w * 0.05, y + h * 0.60, x + w * 0.95, y + h],
              fill=(40, 90, 180))
    d.ellipse([x + w * 0.12, y + h * 0.86, x + w * 0.34, y + h],
              fill=(60, 140, 80))
    # treadmill platform
    d.rectangle([x + w * 0.30, y + h * 0.70, x + w * 0.72, y + h * 0.78],
                fill=(120, 120, 130))
    d.rectangle([x + w * 0.30, y + h * 0.70, x + w * 0.72, y + h * 0.72],
                fill=(60, 60, 70))
    # runner (white suit), mid-stride — geometry scaled to h so the
    # feet stay inside the picture box at small size
    rx, ry = x + w * 0.51, y + h * 0.30
    hr = max(4, h * 0.10)
    d.ellipse([rx - hr, ry - hr, rx + hr, ry + hr], fill=(255, 255, 255))
    d.line([rx, ry + hr, rx - 2, ry + h * 0.32], fill=(255, 255, 255),
           width=4)
    d.line([rx - 2, ry + h * 0.32, rx - 12, ry + h * 0.46],
           fill=(255, 255, 255), width=3)
    d.line([rx - 2, ry + h * 0.32, rx + 10, ry + h * 0.44],
           fill=(255, 255, 255), width=3)
    d.line([rx - 2, ry + h * 0.14, rx - 12, ry + h * 0.24],
           fill=(255, 255, 255), width=3)
    d.line([rx - 2, ry + h * 0.14, rx + 10, ry + h * 0.22],
           fill=(255, 255, 255), width=3)
    # harness straps from shoulders to the platform
    d.line([rx - 4, ry + h * 0.12, x + w * 0.34, y + h * 0.70],
           fill=(240, 200, 60), width=1)
    d.line([rx + 2, ry + h * 0.12, x + w * 0.68, y + h * 0.70],
           fill=(240, 200, 60), width=1)


def pic_atom(d, x, y, w, h):
    """Zaporizhzhia plant back on grid: two cooling towers with steam,
    yellow lightning bolt for power restored."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))

    def tower(tx0, tx1):
        d.polygon([(tx0, y + h), (tx0 + 5, y + h * 0.38),
                   (tx0 + 2, y + h * 0.14), (tx1 - 2, y + h * 0.14),
                   (tx1 - 5, y + h * 0.38), (tx1, y + h)],
                  fill=(200, 200, 205), outline=(150, 150, 155))

    tower(x + w * 0.06, x + w * 0.34)
    tower(x + w * 0.38, x + w * 0.62)
    # steam puffs above the towers
    for sx, sy in ((0.20, 0.10), (0.50, 0.06)):
        cx, cy = x + w * sx, y + h * sy
        d.ellipse([cx - 8, cy - 4, cx + 8, cy + 4], fill=(220, 220, 225))
    # lightning bolt, right
    bx = x + w * 0.74
    d.polygon([(bx + 8, y + h * 0.10), (bx - 2, y + h * 0.52),
               (bx + 6, y + h * 0.52), (bx - 2, y + h * 0.92),
               (bx + 14, y + h * 0.42), (bx + 6, y + h * 0.42)],
              fill=(240, 180, 40))
    f = font(SANS_B, 9)
    d.text((x + w * 0.06, y + h * 0.82), "GRID", font=f, fill=(60, 120, 60))


def pic_register(d, x, y, w, h):
    """South Sudan voter registration: clipboard with checked rows and a
    women/men split bar (women 50.5%)."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    # clipboard, left
    cx0, cy0 = x + w * 0.06, y + h * 0.08
    cx1, cy1 = x + w * 0.52, y + h * 0.94
    d.rectangle([cx0, cy0, cx1, cy1], fill=(160, 130, 90))
    d.rectangle([cx0 + 4, cy0 + 8, cx1 - 4, cy1 - 4], fill=(255, 255, 255))
    d.rectangle([cx0 + w * 0.16, cy0 - 2, cx0 + w * 0.30, cy0 + 8],
                fill=(90, 90, 95))
    for i in range(3):
        yy = cy0 + 16 + i * 12
        # tick
        d.line([cx0 + 8, yy + 2, cx0 + 12, yy + 6], fill=(40, 140, 60),
               width=2)
        d.line([cx0 + 12, yy + 6, cx0 + 18, yy - 2], fill=(40, 140, 60),
               width=2)
        d.line([cx0 + 22, yy + 2, cx1 - 10, yy + 2], fill=(180, 180, 180),
               width=2)
    # women/men split bars, right
    bx = x + w * 0.58
    f = font(SANS, 8)
    f2 = font(SANS_B, 8)
    d.text((bx, y + 2), "WOMEN 50.5%", font=f2, fill=(40, 90, 160))
    d.rectangle([bx, y + 10, bx + w * 0.34, y + 17], fill=(40, 90, 160))
    d.text((bx, y + 20), "MEN 49.5%", font=f2, fill=MUTED)
    d.rectangle([bx, y + 28, bx + w * 0.33, y + 33], fill=(170, 170, 170))
    d.text((bx, y + h - 12), "2.86m", font=font(SANS_B, 10), fill=INK)


def pic_match(d, x, y, w, h):
    """Brentford 1-1 Man City: green pitch, goal net, ball in the net,
    88th-minute marker."""
    d.rectangle([x, y, x + w, y + h], fill=(60, 140, 70))
    d.line([x, y + h * 0.55, x + w, y + h * 0.55], fill=(255, 255, 255),
           width=2)
    f = font(SANS_B, 11)
    d.text((x + w * 0.40, y + 3), "88'", font=f, fill=(255, 255, 255))
    # goal net, right
    gx, gy = x + w * 0.66, y + h * 0.12
    d.rectangle([gx, gy, gx + w * 0.28, gy + h * 0.48],
                outline=(255, 255, 255), width=2)
    for i in range(1, 4):
        d.line([gx + i * w * 0.07, gy, gx + i * w * 0.07, gy + h * 0.48],
               fill=(220, 220, 220), width=1)
        d.line([gx, gy + i * h * 0.12, gx + w * 0.28, gy + i * h * 0.12],
               fill=(220, 220, 220), width=1)
    # ball in the net
    bx, by = gx + w * 0.14, gy + h * 0.28
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(255, 255, 255),
              outline=(40, 40, 40))
    d.polygon([(bx, by - 4), (bx + 4, by - 1), (bx + 2, by + 4),
               (bx - 2, by + 4), (bx - 4, by - 1)], fill=(30, 30, 30))
    # boot + ball trail, left
    d.ellipse([x + w * 0.16, y + h * 0.78, x + w * 0.24, y + h * 0.86],
              fill=(255, 255, 255), outline=(40, 40, 40))
