"""Draw the small SVG illustrations into src/parts. Run: python src/art.py"""
import math, pathlib, re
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

# Quantum security on FPGA: a qubit's state sphere feeding a chip that holds a checked lock
s = '<g fill="none" stroke="#fff" stroke-width="3"><circle cx="58" cy="75" r="48"/><ellipse cx="58" cy="75" rx="48" ry="14" stroke-width="2"/><path d="M58 27v96" stroke-width="2" stroke-dasharray="3 5"/></g>'
s += '<path d="M58 75L84 45" stroke="#f5b82e" stroke-width="5" stroke-linecap="round"/><circle cx="85" cy="44" r="7" fill="#f5b82e"/>'
s += "".join(f'<circle class="blip" style="--i:{c}" cx="{117+c*11}" cy="{y}" r="3" fill="#f5b82e"/>' for y in (57, 75, 93) for c in range(3))
s += '<path d="M168 39V29M188 39V29M208 39V29M168 111v10M188 111v10M208 111v10M224 57h10M224 75h10M224 93h10" stroke="#fff" stroke-width="5"/>'
s += '<rect x="152" y="39" width="72" height="72" fill="none" stroke="#fff" stroke-width="3"/>'
s += '<path d="M178 71v-7a10 10 0 0 1 20 0v7" fill="none" stroke="#f5b82e" stroke-width="5"/><rect x="170" y="70" width="36" height="28" fill="#f5b82e"/><path d="M180 84l6 6 11-12" fill="none" stroke="#15191b" stroke-width="4.500"/>'.replace("4.500", "4.5")
save("quantum", s)

# Visual reasoning: attention goes back to a cue before answering
s = '<rect x="14" y="12" width="212" height="126" fill="none" stroke="#fff" stroke-width="3"/><g fill="#fff"><circle cx="62" cy="56" r="17"/><path d="M160 104l20-34 20 34z"/><rect x="100" y="86" width="28" height="28"/></g>'
s += '<path d="M90 44C120 26 152 34 170 54" fill="none" stroke="#f5b82e" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
s += '<g class="focus" fill="none" stroke="#f5b82e" stroke-width="5"><path d="M34 42V28h14M76 28h14v14M90 70v14H76M48 84H34V70"/></g>'
save("reasoning", s)

# Curve tracing: the traced path jumps to the neighbouring line where the two run close
s = '<g fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"><path d="M18 34C74 34 80 66 120 66S170 28 212 28"/><path d="M18 116C74 116 80 84 120 84S170 122 212 122"/></g>'
s += '<path class="trace" pathLength="100" d="M18 34C74 34 80 66 114 66C128 66 112 84 126 84C162 84 170 122 212 122" fill="none" stroke="#f5b82e" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
s += '<circle cx="18" cy="34" r="9" fill="#f5b82e"/><g fill="#15191b" stroke="#fff" stroke-width="3"><circle cx="18" cy="116" r="7.5"/><circle cx="220" cy="28" r="8.5"/><circle cx="220" cy="122" r="8.5"/></g><circle cx="220" cy="122" r="4" fill="#f5b82e"/>'
save("trace", s)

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
