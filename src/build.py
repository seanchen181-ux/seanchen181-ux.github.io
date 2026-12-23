"""Build index.html (English) and zh/index.html (Chinese) from template.html.
Bilingual text is written as {{English||中文}}, and [[name]] inserts src/parts/name.
Run: python src/build.py   (python src/art.py first if the drawings change)"""
import pathlib, re
here = pathlib.Path(__file__).resolve().parent
root = here.parent
src = (here / "template.html").read_text(encoding="utf-8")
src = re.sub(r"\[\[(\w+)\]\]", lambda m: (here / "parts" / m.group(1)).read_text(encoding="utf-8"), src)
pages = []
for i, out in enumerate(("index.html", "zh/index.html")):
    html = re.sub(r"\{\{(.*?)\|\|(.*?)\}\}", lambda m: m.group(i + 1), src, flags=re.S)
    assert "{{" not in html and "||" not in html and "[[" not in html, out
    (root / out).write_text(html, encoding="utf-8", newline="\n")
    pages.append(html)
    print(out, len(html))

# Heading font: Noto Sans TC Black (OFL), cut down to the characters the headings use.
font = pathlib.Path("C:/Windows/Fonts/NotoSansTC-VF.ttf")
try:
    from fontTools import subset
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
except ImportError:
    subset = None
if subset and font.exists():
    heads = re.findall(r"<(h1|h2|h3|b|summary)\b[^>]*>(.*?)</\1>", " ".join(pages), flags=re.S)
    heads += re.findall(r'<(a|p) class="(?:btn|name|pad)[^>]*>(.*?)</\1>', " ".join(pages), flags=re.S)
    chars = {c for _, h in heads for c in re.sub(r"<[^>]+>", "", h) if ord(c) > 0x2000}
    f = TTFont(font); instancer.instantiateVariableFont(f, {"wght": 900}, inplace=True)
    o = subset.Options(); o.flavor = "woff"; o.layout_features = ["*"]; o.name_IDs = [0, 1, 2, 13, 14]
    s = subset.Subsetter(o); s.populate(unicodes=[ord(c) for c in chars]); s.subset(f)
    f.flavor = "woff"; f.save(root / "fonts/head-tc.woff")
    print("heading font", len(chars), "characters", (root / "fonts/head-tc.woff").stat().st_size, "bytes")
