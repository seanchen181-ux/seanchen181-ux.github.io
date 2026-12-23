"""Draw the small SVG illustrations into src/parts. Run: python src/art.py"""
import math, pathlib, random, re
P = pathlib.Path(__file__).resolve().parent / "parts"
root = P.parent.parent
f = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
def save(name, body, box="0 0 240 150"):
    (P / name).write_text(f'<svg class="art" viewBox="{box}" aria-hidden="true">{body}</svg>', encoding="utf-8")

cat = (root / "img/cat.svg").read_text(encoding="utf-8")
(P / "cat").write_text(re.sub(r"</?svg[^>]*>", "", cat).strip(), encoding="utf-8")

# Ultrasound: probe and echo arcs
def arc(r, a=40, cx=120, cy=8):
    x = r * math.sin(math.radians(a)); y = r * math.cos(math.radians(a))
    return f"M{f(cx-x)} {f(cy+y)}A{r} {r} 0 0 0 {f(cx+x)} {f(cy+y)}"
s = '<g fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round">'
s += "".join(f'<path class="wave" style="--i:{i}" d="{arc(r)}"/>' for i, r in enumerate((42, 62, 82, 102, 122))) + "</g>"
s += '<ellipse cx="136" cy="92" rx="21" ry="13" fill="#f5b82e"/><path d="M102 4h36v14q0 6-6 6h-24q-6 0-6-6z" fill="#f5b82e"/>'
save("ultrasound", s)

# Cochlea spiral with electrode contacts
pts = []
for i in range(121):
    t = i / 120; a = math.radians(180 + 900 * t); r = 64 * (1 - t) ** .85 + 7
    pts.append((124 + r * 1.12 * math.cos(a), 78 + r * math.sin(a)))
s = f'<path d="M6 78H{f(pts[0][0])}L' + "L".join(f"{f(x)} {f(y)}" for x, y in pts[1:]) + '" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
s += "".join(f'<circle class="blip" style="--i:{n}" cx="{f(pts[i][0])}" cy="{f(pts[i][1])}" r="6" fill="#f5b82e"/>' for n, i in enumerate((2, 8, 14, 20, 27, 34, 42, 51, 61, 73)))
save("cochlea", s)

# dSTORM: blurred light on the left, located molecules on the right
random.seed(7); s = ""
curve = lambda x, k: (74 + 34 * math.sin(x / 38 + k * 2.1) + (k - .5) * 22)
for k in (0, 1):
    for i in range(46):
        x = 8 + i * 4.9 + random.uniform(-2, 2); y = curve(x, k) + random.gauss(0, 1.6)
        s += (f'<circle cx="{f(x)}" cy="{f(y)}" r="11" fill="#fff" opacity=".13"/>' if x < 118 else
              f'<circle class="blip" style="--i:{i%9}" cx="{f(x)}" cy="{f(y)}" r="2.4" fill="#f5b82e"/>')
s += "".join(f'<circle cx="{f(random.uniform(4,116))}" cy="{f(random.uniform(6,144))}" r="{f(random.uniform(1,2.2))}" fill="#fff" opacity=".45"/>' for _ in range(60))
s += '<path d="M120 4v142" stroke="#fff" stroke-width="2"/>'
save("dstorm", s)

# Visual reasoning: attention goes back to a cue before answering
s = '<rect x="14" y="12" width="212" height="126" fill="none" stroke="#fff" stroke-width="3"/><g fill="#fff"><circle cx="62" cy="56" r="17"/><path d="M160 104l20-34 20 34z"/><rect x="100" y="86" width="28" height="28"/></g>'
s += '<path d="M90 44C120 26 152 34 170 54" fill="none" stroke="#f5b82e" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
s += '<g class="focus" fill="none" stroke="#f5b82e" stroke-width="5"><path d="M34 42V28h14M76 28h14v14M90 70v14H76M48 84H34V70"/></g>'
save("reasoning", s)

# Ring oscillator: eleven inverters
s = '<circle cx="120" cy="120" r="84" fill="none" stroke="#15191b" stroke-width="3"/>'
for i in range(11):
    s += f'<g transform="rotate({f(i*360/11)} 120 120) translate(120 36)"><g class="inv" style="--i:{i}"><path d="M-14-13v26L10 0z"/><circle cx="14" cy="0" r="4.5"/></g></g>'
save("ring", s, "0 0 240 240")

# Reading a scan: the trainee's notes against the reference
s = ""
for i, (w, k) in enumerate(((150, 0), (110, 0), (136, 1), (92, 0), (124, 2))):
    y = 14 + i * 26
    s += f'<path d="M8 {y}h{w}" stroke="#15191b" stroke-width="9"/>'
    s += (f'<path d="M212 {y}h{w}" stroke="#0c7a54" stroke-width="9"/>' if k == 0 else
          f'<rect x="212" y="{y-6}" width="{w}" height="12" fill="none" stroke="#b3261e" stroke-width="3" stroke-dasharray="7 5"/>' if k == 1 else
          f'<path d="M212 {y}h{w}" stroke="#b3261e" stroke-width="9"/>')
save("reading", s, "0 0 370 132")
# Streaming 3x3 convolution: two buffered rows, the window, and the pixels already out
s = ""
for r in range(7):
    for c in range(7):
        k = r * 7 + c; held = 2 * 7 + 2 <= k <= 4 * 7 + 4
        s += f'<rect x="{18+c*19}" y="{54+r*19}" width="16" height="16" fill="{"#3fa67d" if held else "#39423f"}"/>'
s += '<rect x="53.5" y="89.5" width="58" height="58" fill="none" stroke="#f5b82e" stroke-width="5"/>'
s += '<path d="M160 118.500h22M174 109l10 9.500-10 9.500" fill="none" stroke="#fff" stroke-width="4"/>'.replace("500", "5")
for r in range(5):
    for c in range(5):
        k = r * 5 + c
        s += f'<rect x="{200+c*19}" y="{73+r*19}" width="16" height="16" ' + (f'class="blip" style="--i:{k}" fill="#f5b82e"/>' if k <= 12 else 'fill="#39423f"/>')
save("conv", s, "0 0 312 234")

print(sorted(p.name for p in P.iterdir()))
