"""Makes the English programme afresh from the Dropbox original, with every Arabic letter in Amiri (as on friendofallah.com):
sources/Full-Programme-en.pdf, then run brand_pdf.py. `python programme_en.py humbleness` makes that single sheet instead."""
import pathlib, re, sys, tempfile, urllib.request
sys.dont_write_bytecode = True
sys.path.insert(0, "C:/Users/alraw/Dropbox/Community/Tazkiya/40 Days/Website")
import full_programme as F
from playwright.sync_api import sync_playwright
OUT = pathlib.Path(__file__).parent / "sources"
def arabic_font():   # Amiri's Arabic letters only, so accented English letters keep their own font
    q = urllib.request.Request("https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=swap", headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0 Safari/537.36"})
    b = re.findall(r"/\* arabic \*/\s*(@font-face \{.*?\})", urllib.request.urlopen(q, timeout=20).read().decode(), re.S); assert len(b) == 2, b
    return "".join(b).replace("'Amiri'", "'AmiriAr'")
def render(h, out):
    a = "body { font-family: var(--font), "; assert a in h
    h = h.replace(a, "body { font-family: var(--font), 'AmiriAr', ").replace("<style>", "<style>" + arabic_font(), 1)
    t = pathlib.Path(tempfile.mkdtemp()) / "p.html"; t.write_text(h, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); g = b.new_page(); g.goto(t.as_uri(), wait_until="networkidle")
        g.evaluate("async()=>{await Promise.all(['400 16px Amiri','700 16px Amiri','400 16px AmiriAr','700 16px AmiriAr'].map(f=>document.fonts.load(f,'الله')));await document.fonts.ready}"); g.wait_for_timeout(2500)
        assert g.evaluate("['Amiri','AmiriAr'].every(n=>[...document.fonts].some(f=>f.family.replace(/\"/g,'')==n&&f.status=='loaded'))"), "Arabic font did not load"
        print("spilling pages:", g.evaluate("[...document.querySelectorAll('.page')].filter(e=>e.scrollHeight>e.clientHeight+2).length"))
        g.pdf(path=str(OUT / out), prefer_css_page_size=True, print_background=True); b.close()
if len(sys.argv) > 1:
    F.build_sheets(); s = next(s for s in F.SHEETS if s["key"] == sys.argv[1])
    render(F.doc(F.page_html(s, "Details of exercises", f'Details of exercises · part of the <a href="{F.SITE}/journey#full-programme">Full Programme</a>'), f"{s['title']} · Details of exercises · Friend of Allah"), sys.argv[1] + ".pdf")
else:
    F.render = lambda h, out: render(h, "Full-Programme-en.pdf"); F.programme("en")
