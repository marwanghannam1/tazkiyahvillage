"""Makes the Tazkiyah Village copies of the Full Programme PDF (English, Arabic, Urdu, Bangla) from the friendofallah-site ones.
Run `python brand_pdf.py` if those PDFs change, then publish as usual. Only the logo, website address and links change."""
import pathlib, pymupdf, build
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).parent; SRC = build.FOA / "downloads"; OUT = R / "static/downloads"; OUT.mkdir(exist_ok=True)
FONT = "C:/Windows/Fonts/seguibl.ttf"; F = pymupdf.Font(fontfile=FONT); PURPLE = (0x5a / 255, 0x24 / 255, 0x87 / 255); W = "tazkiyahvillage.com"
W1, W2 = 126, 28   # logo size in points
def logo():
    svg = f'<svg viewBox="0 0 260 260" width="36" height="36"><polygon points="{build.star(128, 106)}" fill="#c9962e"/><polygon points="{build.star(112, 94)}" fill="#5a2487"/><g transform="translate(62 72) scale(1.15)" fill="none" stroke="#f4d58d" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"><path d="M60 10v14M60 24c5 14 34 20 34 42v14M60 24c-5 14-34 20-34 42v14"/></g></svg>'
    h = lambda rtl: f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kaushan+Script"><style>@page{{size:{W1}pt {W2}pt;margin:0}}body{{margin:0;height:{W2}pt;display:flex;align-items:center;gap:5pt;direction:{"rtl" if rtl else "ltr"};font:15pt/1 "Kaushan Script";color:#5a2487;white-space:nowrap}}</style>{svg}<span>Tazkiyah Village</span>'
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); g = b.new_page(); out = []
        for rtl in (0, 1): g.set_content(h(rtl), wait_until="load"); g.evaluate("document.fonts.ready"); assert g.evaluate("document.fonts.check('15pt \"Kaushan Script\"')"); out.append(pymupdf.open("pdf", g.pdf(prefer_css_page_size=True, print_background=True)))
        b.close()
    return out
if __name__ == "__main__":
    L = logo()
    for s in ("", "-ar", "-ur", "-bn"):
        d = pymupdf.open(SRC / f"Friend-of-Allah-Full-Programme{s}.pdf" if s else R / "sources/Full-Programme-en.pdf"); rtl = s in ("-ar", "-ur")   # English: made by programme_en.py, with the right Arabic font
        for p in d:
            w = p.rect.width; box = pymupdf.Rect(20, 12, 20 + W1, {"-ar": 44, "-ur": 42.5}.get(s, 40.5)); links = [l for l in p.get_links() if "friendofallah.com" in l.get("uri", "")]
            if rtl: box = pymupdf.Rect(w - box.x1, box.y0, w - box.x0, box.y1)
            urls = [(r, "/badges" if r.width > 1.25 * F.text_length("friendofallah.com", r.height / 1.36) else "") for r in p.search_for("friendofallah.com/badges") + [q for q in p.search_for("friendofallah.com") if q.y0 > 568]]
            for r, _ in urls: p.add_redact_annot(r + (0, 1.5, 0, -1.5), fill=False)
            if not s: p.add_redact_annot(pymupdf.Rect(49, 20, 116, 38), fill=False)
            p.apply_redactions(images=0, graphics=0)
            for l in links: p.delete_link(l)
            p.draw_rect(box, color=None, fill=(1, 1, 1)); p.show_pdf_page(pymupdf.Rect(box.x0 + 2, 13, box.x1 - (0 if not rtl else 2), 13 + W2 - 1), L[rtl], 0)
            for r, tail in urls:
                foot = r.y0 > 568; t = W + ("" if foot else "/badges"); z = min(6.8 if foot else 8, r.width / F.text_length("friendofallah.com" + ("" if foot else "/badges"), 1)); n = F.text_length(t, z); x = r.x1 - n if rtl else r.x0
                p.insert_text((x, r.y1 - r.height * .24), t, fontname="tv", fontfile=FONT, fontsize=z, color=PURPLE)
                p.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(x, r.y0, x + n, r.y1), "uri": "https://" + t})
        m = d.metadata; m["title"] = "Tazkiyah Village · The Full Programme"; d.set_metadata(m); d.subset_fonts()
        f = OUT / f"Tazkiyah-Village-Full-Programme{s}.pdf"; d.save(f, garbage=4, deflate=True); d = pymupdf.open(f)
        left = [i + 1 for i, p in enumerate(d) if "friendofallah" in p.get_text() or any("friendofallah" in l.get("uri", "") for l in p.get_links())]
        print(f.name, len(d), "pages", f.stat().st_size // 1024, "KB; old address left on:", left, "; new on:", sum("tazkiyahvillage.com" in p.get_text() for p in d))
