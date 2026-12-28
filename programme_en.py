# Makes sources/Full-Programme-en.pdf afresh from the Dropbox original, waiting for the Arabic font (Amiri) to load. Then run brand_pdf.py.
import sys,pathlib,tempfile; sys.dont_write_bytecode=True
W=r"C:/Users/alraw/Dropbox/Community/Tazkiya/40 Days/Website"; sys.path.insert(0,W)
import full_programme as F
from playwright.sync_api import sync_playwright
here=pathlib.Path(tempfile.mkdtemp())
def render(h,out):
    (here/'en.html').write_text(h,encoding='utf-8')
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome'); g=b.new_page(); g.goto((here/'en.html').as_uri(),wait_until='networkidle')
        g.evaluate("async()=>{await Promise.all(['400 16px Amiri','700 16px Amiri'].map(f=>document.fonts.load(f,'الله')));await document.fonts.ready}"); g.wait_for_timeout(2500)
        print(g.evaluate("[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family+f.weight).join()"))
        g.pdf(path=str(pathlib.Path(__file__).parent/'sources/Full-Programme-en.pdf'),prefer_css_page_size=True,print_background=True); b.close()
F.render=render; F.programme('en')
