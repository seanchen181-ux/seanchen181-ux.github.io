"""Build index.html (English) and zh/index.html (Chinese) from template.html.
Bilingual text is written as {{English||中文}}. Run: python src/build.py"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "src/template.html").read_text(encoding="utf-8")
for i, out in enumerate(("index.html", "zh/index.html")):
    html = re.sub(r"\{\{(.*?)\|\|(.*?)\}\}", lambda m: m.group(i + 1), src, flags=re.S)
    assert "{{" not in html and "||" not in html, out
    (root / out).write_text(html, encoding="utf-8", newline="\n")
    print(out, len(html))
