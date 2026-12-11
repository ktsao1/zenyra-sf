"""Noriega Street in teal ink, as an ink-scroll elevation: the Outer Sunset's row houses stepping down the hill
toward Ocean Beach, telephone wires sagging along the street, and across the water to the north the Golden Gate
Bridge coming out of the fog in front of the Marin Headlands. A wind-bent Monterey cypress frames the left edge.

Run: python3 sunset-ink.py out.svg, then render at 2400 x 1450 with headless Chrome:
  "Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=2400,1450 --screenshot=out.png file:///.../out.svg
"""

import random, math, sys

# Three directions for review (2026-12-10):
#   a  Refined:    the same scene, with every shape tied into one wash: even row tints, gradient fog, a dune that
#                  dissolves downward, and a soft continuous band of beach grass instead of dark tufts.
#   b  Mist:       more empty paper. Heavier fog, paler houses, no grass; the bridge and the cypress are the only darks.
#   c  Brushwork:  pen-and-wash. Firm ink outlines with light fills, dotted cypress foliage, and a few long
#                  calligraphic grass sweeps riding one big dune stroke.
STYLE = sys.argv[2] if len(sys.argv) > 2 else "a"   # "a" is the one on the site (Kevin, 2026-12-10)
S = {
    "a": dict(fill=.26, outline=1.0, win=.32, fog=.75, grass="band", dune_edge=.45, surf=1.0, wire=.32, cyp=.95, far=.5, mid=.72),
    "b": dict(fill=.14, outline=.45, win=.18, fog=1.0, grass="none", dune_edge=0, surf=0, wire=.16, cyp=.8, far=.18, mid=.36),
    "c": dict(fill=.12, outline=1.5, win=.2, fog=.6, grass="sweep", dune_edge=.75, surf=1.2, wire=.4, cyp=1.0, far=.55, mid=.8),
}[STYLE]

W, H = 2400, 1450
R = random.Random(7)

INK = "#0b4241"; MID = "#2c7270"; LIGHT = "#5fa3a0"; PALE = "#a9cfcb"; PAPER = "#f6f4ee"

out = []
def add(s): out.append(s)

def jitter(v, a): return v + R.uniform(-a, a)

def poly(points, fill="none", stroke="none", sw=1, op=1, filt=None, extra=""):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points) + " Z"
    f = f' filter="url(#{filt})"' if filt else ""
    add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"{f} {extra}/>')

def line(x1, y1, x2, y2, stroke=INK, sw=2, op=1, filt="brush"):
    add(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" fill="none" opacity="{op}" filter="url(#{filt})"/>')

def path(d, stroke=INK, sw=2, op=1, fill="none", filt="brush"):
    add(f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" fill="{fill}" opacity="{op}" filter="url(#{filt})"/>')

def ridge(y0, amp, step, x0=-50, x1=W + 50, seed=0):
    rr = random.Random(seed)
    pts = []
    x = x0
    phase = rr.uniform(0, 6)
    while x <= x1:
        y = y0 + amp * math.sin(x / 520 + phase) + amp * .45 * math.sin(x / 190 + phase * 2) + rr.uniform(-amp * .12, amp * .12)
        pts.append((x, y)); x += step
    return pts

defs = f"""
<defs>
  <filter id="brush" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
  <filter id="wash" x="-10%" y="-10%" width="120%" height="120%">
    <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="9" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="12" xChannelSelector="R" yChannelSelector="G" result="d"/>
    <feGaussianBlur in="d" stdDeviation="1.6" result="b"/>
    <feTurbulence type="fractalNoise" baseFrequency="0.45" numOctaves="2" seed="4" result="grain"/>
    <feColorMatrix in="grain" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -.55 1.12" result="ga"/>
    <feComposite in="b" in2="ga" operator="in"/>
  </filter>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
    <feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="5" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="40" xChannelSelector="R" yChannelSelector="G" result="d"/>
    <feGaussianBlur in="d" stdDeviation="14"/>
  </filter>
  <filter id="fog" x="-30%" y="-60%" width="160%" height="220%">
    <feTurbulence type="fractalNoise" baseFrequency="0.008 0.03" numOctaves="3" seed="12" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="90" xChannelSelector="R" yChannelSelector="G" result="d"/>
    <feGaussianBlur in="d" stdDeviation="22"/>
  </filter>
  <filter id="foliage" x="-10%" y="-10%" width="120%" height="120%">
    <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="3" seed="21" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="18" xChannelSelector="R" yChannelSelector="G" result="d"/>
    <feGaussianBlur in="d" stdDeviation="1.2"/>
  </filter>
  <linearGradient id="fogband" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#f6f4ee" stop-opacity="0"/><stop offset=".5" stop-color="#f6f4ee" stop-opacity="1"/><stop offset="1" stop-color="#f6f4ee" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="fadeDownLight" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#5fa3a0" stop-opacity=".22"/><stop offset=".55" stop-color="#5fa3a0" stop-opacity=".06"/><stop offset="1" stop-color="#5fa3a0" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="fadeDownPale" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#a9cfcb" stop-opacity=".55"/><stop offset=".5" stop-color="#a9cfcb" stop-opacity=".18"/><stop offset="1" stop-color="#a9cfcb" stop-opacity="0"/>
  </linearGradient>
  <filter id="paper">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="2" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.04  0 0 0 0 0.26  0 0 0 0 0.25  0 0 0 0.05 0"/>
  </filter>
</defs>"""

def brokenline(x1, y1, x2, y2, color, sw, op):
    """An edge drawn in two or three strokes with gaps, like a brush lifting off."""
    n = R.choice((1, 2, 2, 3))
    cuts = sorted(R.uniform(.1, .9) for _ in range(n - 1))
    ts = [0] + cuts + [1]
    for a, b in zip(ts, ts[1:]):
        a2 = a + R.uniform(0, .04); b2 = b - R.uniform(0, .06)
        if b2 <= a2: continue
        line(x1 + (x2 - x1) * a2, y1 + (y2 - y1) * a2, x1 + (x2 - x1) * b2, y1 + (y2 - y1) * b2, stroke=color, sw=sw * R.uniform(.7, 1.3), op=op * R.uniform(.6, 1))

def house(x, base, w, h, color, op, scale=1.0):
    """A Sunset stucco row house: flat front with a parapet, a bay window upstairs, a garage below."""
    roof = base - h
    poly([(x, base), (x, roof), (x + w, roof), (x + w, base)], fill=PAPER, op=1)
    poly([(x, base), (x, roof), (x + w, roof), (x + w, base)], fill=color, op=op * S["fill"] * R.uniform(.85, 1.15), filt="wash")
    brokenline(x, base, x, roof, color, 2.4 * scale * S["outline"], op)
    brokenline(x + w, roof, x + w, base, color, 2.4 * scale * S["outline"], op * .7)
    style = R.random()
    if style < .25:      # Mediterranean: a little tiled pent roof
        path(f"M{x - 4 * scale:.1f},{roof + 4:.1f} L{x + w * .15:.1f},{roof - 12 * scale:.1f} L{x + w * .85:.1f},{roof - 12 * scale:.1f} L{x + w + 4 * scale:.1f},{roof + 4:.1f}", stroke=color, sw=3 * scale, op=op, fill="none")
        for k in range(6):
            xx = x + w * (.18 + k * .13)
            line(xx, roof - 10 * scale, xx - 3, roof + 2, stroke=color, sw=1.2 * scale, op=op * .6)
    elif style < .45:    # stepped parapet
        path(f"M{x:.1f},{roof:.1f} L{x + w * .3:.1f},{roof:.1f} L{x + w * .3:.1f},{roof - 10 * scale:.1f} L{x + w * .7:.1f},{roof - 10 * scale:.1f} L{x + w * .7:.1f},{roof:.1f} L{x + w:.1f},{roof:.1f}", stroke=color, sw=2.6 * scale, op=op)
    else:
        brokenline(x - 3 * scale, roof + 2, x + w + 3 * scale, roof + 2, color, 3.4 * scale, op)
    # garage
    gw = w * R.uniform(.42, .5); gx = x + w * R.uniform(.08, .14); gh = h * .3
    poly([(gx, base), (gx, base - gh), (gx + gw, base - gh), (gx + gw, base)], fill=color, op=op * S["win"] * 1.1, filt="wash")
    brokenline(gx, base - gh, gx + gw, base - gh, color, 2 * scale, op * .9)
    # entry stairs
    sx = gx + gw + w * .08
    for k in range(3):
        line(sx + k * 4 * scale, base - k * gh / 4, x + w - 5 * scale, base - k * gh / 4, stroke=color, sw=1.4 * scale, op=op * .55)
    wy0 = roof + h * .2; wy1 = roof + h * .55
    if R.random() < .65:
        bx0 = x + w * .12; bx1 = x + w * .88; inset = w * .1
        poly([(bx0, wy0), (bx1, wy0), (bx1, wy1), (bx1 - inset, wy1 + h * .06), (bx0 + inset, wy1 + h * .06), (bx0, wy1)], fill=color, op=op * S["win"], filt="wash")
        path(f"M{bx0:.1f},{wy1:.1f} L{bx0 + inset:.1f},{wy1 + h * .06:.1f} L{bx1 - inset:.1f},{wy1 + h * .06:.1f} L{bx1:.1f},{wy1:.1f}" , stroke=color, sw=2 * scale * S["outline"], op=op * .9)
        for k in (1, 2):
            xx = bx0 + (bx1 - bx0) * k / 3
            line(xx, wy0 + 3, xx, wy1, stroke=PAPER, sw=2.2 * scale, op=.8)
    else:
        n = 2 if w < 80 * scale else 3
        ww = (w * .76) / n
        for k in range(n):
            xx = x + w * .12 + k * ww
            poly([(xx + 4, wy0), (xx + ww - 4, wy0), (xx + ww - 4, wy1), (xx + 4, wy1)], fill=color, op=op * S["win"], filt="wash")
            if STYLE == "c":
                path(f"M{xx + 4:.1f},{wy0:.1f} L{xx + ww - 4:.1f},{wy0:.1f} L{xx + ww - 4:.1f},{wy1:.1f} L{xx + 4:.1f},{wy1:.1f} Z", stroke=color, sw=1.2 * scale, op=op * .6)

def cypress(x, base, h, spread, lean, op=1.0, color=INK, seed=0):
    """Monterey cypress shaped by the onshore wind: a thick twisting trunk and flat tiers of foliage blown east."""
    rr = random.Random(seed)
    top = base - h
    # trunk as a tapered, bending filled shape
    pts_l, pts_r = [], []
    for k in range(13):
        t = k / 12
        cx = x + lean * .55 * t ** 1.4 + 26 * math.sin(t * 5 + seed)
        cy = base - h * .78 * t
        wdt = 30 * (1 - t) + 7
        pts_l.append((cx - wdt / 2, cy)); pts_r.append((cx + wdt / 2, cy))
    poly(pts_l + pts_r[::-1], fill=color, op=op * .9, filt="brush")
    # limbs reaching downwind
    tips = []
    for k in range(6):
        t = rr.uniform(.35, .85)
        sx = x + lean * .55 * t ** 1.4 + 26 * math.sin(t * 5 + seed); sy = base - h * .78 * t
        ex = sx + (lean / abs(lean or 1)) * rr.uniform(.2, .9) * spread * .7 + rr.uniform(-spread * .3, spread * .2)
        ey = top + h * rr.uniform(.0, .3)
        path(f"M{sx:.1f},{sy:.1f} Q{(sx + ex) / 2 + rr.uniform(-30, 30):.1f},{(sy + ey) / 2 - 30:.1f} {ex:.1f},{ey:.1f}", stroke=color, sw=rr.uniform(5, 11), op=op * .85)
        tips.append((ex, ey))
    # flat, dense shelves of foliage at the limb tips: an irregular dark mass, a lighter top edge, ink dots
    for (ex, ey) in tips + [(x + lean * .6, top)]:
        w = spread * rr.uniform(.35, .55)
        hgt = w * rr.uniform(.18, .26)
        pts = []
        for k in range(28):
            ang = 2 * math.pi * k / 28
            rad = 1 + rr.uniform(-.18, .22)
            yy = math.sin(ang) * hgt * rad
            if yy < 0: yy *= .55          # flatter top, fuller underside
            pts.append((ex + math.cos(ang) * w * .5 * rad, ey + yy))
        poly(pts, fill=color, op=op * (.42 if STYLE == "c" else .78), filt="foliage")
        poly([(px, py - hgt * .25) for px, py in pts], fill=color, op=op * .25, filt="wash")
        for k in range(110 if STYLE == "c" else 45):
            bx = ex + rr.uniform(-w * .5, w * .5)
            by = ey - hgt * rr.uniform(.2, .7)
            ln = rr.uniform(6, 14)
            line(bx - ln / 2, by, bx + ln / 2, by + rr.uniform(-2, 2), stroke=color, sw=rr.uniform(3, 6), op=op * rr.uniform(.5, .9), filt="foliage")


add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add(defs)
add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

HZ = 760                                   # the sea's horizon

# ---- Marin Headlands behind the bridge -------------------------------------------------------------
pts = []
for i in range(61):
    x = 1980 + (W + 80 - 1980) * i / 60
    t = i / 60
    y = HZ - 190 * math.sin(math.pi * min(1, t * 1.25)) ** .8 * (.8 + .2 * math.sin(x / 90)) if t < .8 else HZ - 190 * (.8 + .2 * math.sin(x / 90))
    pts.append((x, y + R.uniform(-4, 4)))
poly(pts + [(W + 80, HZ + 10), (1980, HZ + 10)], fill=PALE, op=.65, filt="wash")
poly([(x, y + 50) for x, y in pts[20:]] + [(W + 80, HZ + 10), (pts[20][0], HZ + 10)], fill=LIGHT, op=.25, filt="wash")

# ---- the Pacific -------------------------------------------------------------------------------------
add(f'<rect x="900" y="{HZ}" width="{W - 850}" height="{1300 - HZ}" fill="url(#fadeDownPale)" opacity=".75"/>')
line(900, HZ, W + 40, HZ, stroke=MID, sw=2.2, op=.5)
for k in range(16):
    y = HZ + 8 + (k ** 1.6) * 3.2
    x = 1000 + R.uniform(-80, 80)
    while x < W + 40:
        L = R.uniform(60, 220) * (1 + k * .1)
        if R.random() < .6:
            line(x, y + R.uniform(-1.5, 1.5), x + L, y + R.uniform(-1.5, 1.5), stroke=LIGHT, sw=1.2 + k * .08, op=R.uniform(.25, .5))
        x += L + R.uniform(40, 180)

# ---- the Golden Gate Bridge --------------------------------------------------------------------------
BD = 660                                   # roadway
T1, T2 = 1800, 2200
TOP1, TOP2 = 380, 400
def tower(x, top, w):
    for side in (-1, 1):
        poly([(x + side * w * .5 - 7, HZ + 8), (x + side * w * .5 + 7, HZ + 8), (x + side * w * .4 + 5, top), (x + side * w * .4 - 5, top)], fill=INK, op=.85, filt="brush")
    for k, t in enumerate((0, .2, .4, .6)):
        yy = top + (BD - top) * t
        poly([(x - w * .45, yy), (x + w * .45, yy), (x + w * .45, yy + 12 - k * 2), (x - w * .45, yy + 12 - k * 2)], fill=INK, op=.75, filt="brush")
    line(x - w * .5, BD + 6, x + w * .5, BD + 6, stroke=INK, sw=6, op=.8)
def cable(xa, ya, xb, yb, sag, n=60):
    return [(xa + (xb - xa) * i / n, ya + (yb - ya) * i / n + sag * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
tower(T1, TOP1, 40); tower(T2, TOP2, 36)
main = cable(T1, TOP1 + 6, T2, TOP2 + 6, BD - 10 - (TOP1 + TOP2) / 2)
left = cable(1560, BD - 2, T1, TOP1 + 6, 46)
right = cable(T2, TOP2 + 6, W + 60, BD - 30, 40)
for pts_ in (main, left, right):
    path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts_), stroke=INK, sw=3, op=.85)
    for (x, y) in pts_[1:-1]:
        if BD - y > 10:
            line(x, y, x, BD, stroke=INK, sw=1.1, op=.45)
line(1540, BD, W + 40, BD - 4, stroke=INK, sw=7, op=.85)
line(1540, BD + 10, W + 40, BD + 6, stroke=INK, sw=2.5, op=.6)
# the south approach on piers, landing behind the hill
for px in (1580, 1640, 1700):
    line(px, BD + 12, px, HZ + 6, stroke=INK, sw=5, op=.6)
# fog wrapping the towers' feet
def fogband(y, h, op, x0=-60, x1=W + 60):
    add(f'<rect x="{x0}" y="{y - h / 2:.0f}" width="{x1 - x0}" height="{h:.0f}" fill="url(#fogband)" opacity="{op:.2f}" filter="url(#fog)"/>')
fogband(HZ - 6, 90, .95 * S["fog"] / .75 if STYLE != "c" else .8, 1400)
fogband(TOP2 + 170, 50, .55 * S["fog"], 1650)
if STYLE == "b":
    fogband(TOP2 + 60, 70, .5, 1650)

# ---- the hill: three rows of row houses stepping down toward the beach ---------------------------------
def slope_row(x0, x1, y0, y1, wmin, wmax, hmin, hmax, color, op, scale, seed):
    rr = random.Random(seed)
    x = x0
    items = []
    while x < x1:
        w = rr.uniform(wmin, wmax)
        base = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        items.append((x, base, w, rr.uniform(hmin, hmax) * (1.2 if rr.random() < .12 else 1)))
        x += w + rr.uniform(0, 2)
    for (x, base, w, h) in items:
        house(x, base, w, h, color, op, scale)
    return items

# far row, high on the hill and pale in the fog
slope_row(-40, 1420, 640, 800, 40, 58, 44, 66, LIGHT, S["far"], .55, 21)
fogband(700, 110, .7 * S["fog"] / .75, -60, 1600)
# middle row
slope_row(-40, 1440, 800, 960, 60, 84, 70, 100, MID, S["mid"], .75, 22)
fogband(890, 70, .45 * S["fog"] / .75, -60, 1500)
# the street along the near row: a sloping kerb, with telephone poles and wires
SX0, SY0, SX1, SY1 = -40, 1000, 1560, 1200
def street_y(x): return SY0 + (SY1 - SY0) * (x - SX0) / (SX1 - SX0)
# near row
items = slope_row(-40, 1300, 988, 1145, 88, 122, 125, 175, INK, .9 if STYLE != "b" else .7, 1.0, 23)
poly([(SX0, street_y(SX0) - 12), (SX1, street_y(SX1) - 12), (SX1, H + 20), (SX0, H + 20)], fill=PAPER, op=1)
poly([(SX0, street_y(SX0) - 12), (W + 60, street_y(W + 60) - 12), (W + 60, H + 20), (SX0, H + 20)], fill="url(#fadeDownLight)", op=1)
brokenline(SX0, street_y(SX0) - 12, 1250, street_y(1250) - 12, MID, 3.2, .7)
if STYLE != "b":
    brokenline(SX0, street_y(SX0) + 40, 1150, street_y(1150) + 40, MID, 2.0, .3)
poles = []
for px in (250, 720, 1190):
    by = street_y(px) - 12
    line(px, by, px + 3, by - 470, stroke=INK, sw=7, op=.8)
    line(px - 40, by - 440, px + 44, by - 443, stroke=INK, sw=4.5, op=.75)
    line(px - 30, by - 410, px + 34, by - 412, stroke=INK, sw=3.5, op=.65)
    poles.append((px, by))
for dy in (440, 410):
    for (ax, ay), (bx, by_) in zip([(-80, poles[0][1] - dy - 40)] + poles, poles + [(1700, poles[-1][1] - dy + 120)]):
        a = (ax - 36, ay - dy) if ax > 0 else (ax, ay)
        b = (bx - 36, by_ - dy) if bx < 1600 else (bx, by_)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 46
        for off in (0, 70):
            path(f"M{a[0] + off:.1f},{a[1]:.1f} Q{mx + off:.1f},{my:.1f} {b[0] + off:.1f},{b[1]:.1f}", stroke=INK, sw=1.3, op=S["wire"])

if STYLE == "b":
    fogband(1010, 220, .75, -60, 1700)
    fogband(1180, 200, .6, -60, W + 60)

# ---- the foreground hill: one landform from edge to edge --------------------------------------------------
# Its crest follows Kevin's sketch (2026-12-10): high at the left edge under the cypress, a long low valley,
# a rise toward the middle, then straight on into the dune above the beach.
SKETCH = [(-60, 1200), (0, 1210), (180, 1262), (300, 1352), (420, 1408), (560, 1384), (760, 1330), (900, 1268), (1040, 1244), (1200, 1240)]
def _spline(x):
    p = SKETCH
    for k in range(len(p) - 1):
        if p[k][0] <= x <= p[k + 1][0]: break
    p0 = p[max(k - 1, 0)]; p1 = p[k]; p2 = p[k + 1]; p3 = p[min(k + 2, len(p) - 1)]
    t = (x - p1[0]) / (p2[0] - p1[0])
    # Catmull-Rom on y, uniform in t: smooth through every point of the sketch
    return .5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t * t + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t ** 3)
def _dune(x):
    i = (x - 1300) / ((W + 60 - 1300) / 29)
    return 1228 - min(1, max(0, i) / 5) * (46 + 34 * math.sin(i / 3.2))
def crest(x):
    if x <= 1200: return _spline(x)
    if x >= 1420: return _dune(x)
    t = (x - 1200) / 220; t = t * t * (3 - 2 * t)
    return _spline(1200) * (1 - t) + _dune(x) * t
# surf: long soft lines on the water just behind the dune
for k in (range(4) if S["surf"] else []):
    y = 1112 + k * 18
    x = 1300 + k * 40
    while x < W + 40:
        L = R.uniform(160, 420)
        path(f"M{x:.1f},{y + R.uniform(-3, 3):.1f} q{L / 4:.1f},{-5:.1f} {L / 2:.1f},0 t{L / 2:.1f},0", stroke=LIGHT, sw=R.uniform(1.4, 2.4), op=R.uniform(.28, .45) * S["surf"])
        x += L + R.uniform(40, 140)
xs = [-60 + i * 15 for i in range(int((W + 120) / 15) + 1)]
dune = [(x, crest(x)) for x in xs]
body = dune + [(W + 60, H + 400), (-60, H + 400)]
poly(body, fill=PAPER, op=.9, filt="soft")
poly(body, fill="url(#fadeDownPale)", op=1, filt="wash")
if S["dune_edge"]:
    for a in range(0, len(dune) - 1, 8):
        seg = dune[a:a + 9]
        path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in seg), stroke=MID, sw=3.2 if STYLE == "c" else 2.2, op=S["dune_edge"] * R.uniform(.6, 1))
if S["grass"] == "band":
    # a continuous band along the crest: thick where the noise says, thin elsewhere, never a lone tuft
    x = 150                                    # clear of the cypress trunk
    while x < W + 30:
        dens = .5 + .5 * math.sin(x / 140) * math.sin(x / 57 + 1.3)
        if R.random() < .25 + .75 * max(0, dens):
            y = crest(x) + R.uniform(-2, 10)
            h = R.uniform(18, 46) * (.6 + .6 * max(0, dens))
            lean = R.uniform(2, 22)
            col = MID if R.random() < .45 else LIGHT
            path(f"M{x:.1f},{y:.1f} Q{x + lean * .25:.1f},{y - h * .6:.1f} {x + lean:.1f},{y - h:.1f}", stroke=col, sw=R.uniform(1, 2), op=R.uniform(.3, .6))
        x += R.uniform(3, 8)
    # a wash laid over the blade roots so they grow out of the hill
    poly([(x, y - 4) for x, y in dune] + [(x, y + 30) for x, y in dune[::-1]], fill=PALE, op=.35, filt="soft")
elif S["grass"] == "sweep":
    # a handful of long calligraphic sweeps, each a tapered stroke, grouped in drifts along the crest
    for gx in (560, 1080, 1520, 1880, 2260):
        for k in range(R.randint(4, 7)):
            x = gx + R.gauss(0, 34)
            y = crest(x) + R.uniform(0, 8)
            h = R.uniform(70, 150)
            lean = R.uniform(30, 90)
            tip = (x + lean, y - h)
            ctrl = (x + lean * .15, y - h * .65)
            wbase = R.uniform(5, 8)
            path(f"M{x - wbase / 2:.1f},{y:.1f} Q{ctrl[0] - wbase / 3:.1f},{ctrl[1]:.1f} {tip[0]:.1f},{tip[1]:.1f} Q{ctrl[0] + wbase / 3:.1f},{ctrl[1] + 4:.1f} {x + wbase / 2:.1f},{y:.1f} Z",
                 stroke="none", sw=0, fill=INK if R.random() < .5 else MID, op=R.uniform(.45, .75))

# ---- a Monterey cypress framing the left edge ------------------------------------------------------------
cypress(30, 1300, 640, 520, 200, op=S["cyp"], seed=3)

add(f'<rect width="{W}" height="{H}" filter="url(#paper)"/>')
add('</svg>')
open(sys.argv[1], "w").write("\n".join(out))
