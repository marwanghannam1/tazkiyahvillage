"""Makes the Tazkiyah Village copies of the 148 badge posters from the friendofallah-site ones: our logo and web address,
and only "Date completed" at the bottom (no mentor or signature). Run `python brand_posters.py` if those posters change, then publish."""
import sys, pymupdf, build, brand_pdf
from concurrent.futures import ProcessPoolExecutor
SRC = build.FOA / "downloads/badges"; OUT = brand_pdf.OUT / "badges"; FONT = brand_pdf.FONT; F = brand_pdf.F; PURPLE = brand_pdf.PURPLE; GREY = (.48, .42, .37)
def one(a):
    name, logo = a; d = pymupdf.open(SRC / name); p = d[0]; L = pymupdf.open("pdf", logo); mid = p.rect.width / 2
    small = [r for r in p.search_for("friendofallah.com") if r.y0 < 700]
    for t in ("Name of mentor", "Signature", "Date completed", "friendofallah.com", "friendofallah.com/badges", "Friend of Allah"):
        r = [q for q in p.search_for(t)]; assert r, (name, t)
        for q in r: p.add_redact_annot(q + (0, 1, 0, -1), fill=False)
    p.apply_redactions(images=0, graphics=0)
    for l in p.get_links(): p.delete_link(l)
    p.draw_rect(pymupdf.Rect(245, 36, 350, 57), color=None, fill=(1, 1, 1)); p.draw_rect(pymupdf.Rect(50, 769, 546, 773), color=None, fill=(1, 1, 1))
    p.show_pdf_page(pymupdf.Rect(mid - 61, 30, mid + 65, 58), L, 0)
    p.draw_rect(pymupdf.Rect(mid - 85, 771, mid + 85, 771.75), color=None, fill=GREY)
    def put(t, y, z, c, x=None): x = mid - F.text_length(t, z) / 2 if x is None else x; p.insert_text((x, y), t, fontname="tv", fontfile=FONT, fontsize=z, color=c); return pymupdf.Rect(x, y - z, x + F.text_length(t, z), y + 2)
    put("Date completed", 783.5, 8, GREY)
    p.insert_link({"kind": pymupdf.LINK_URI, "from": put("tazkiyahvillage.com/badges", 807.5, 8.5, PURPLE), "uri": "https://tazkiyahvillage.com/badges"})
    for r in small: z = min(6, r.width / F.text_length("tazkiyahvillage.com", 1)); put("tazkiyahvillage.com", r.y1 - 1.9, z, (.66, .6, .55), r.x0)
    m = d.metadata; m["title"] = m["title"].replace("Friend of Allah", "Tazkiyah Village"); m["author"] = "Tazkiyah Village"; d.set_metadata(m); d.subset_fonts()
    d.save(OUT / name, garbage=4, deflate=True); d = pymupdf.open(OUT / name); t = d[0].get_text()
    return name if len(d) != 1 or any(w in t for w in ("mentor", "Signature", "riend of Allah", "friendofallah")) or "tazkiyahvillage.com/badges" not in t else None
if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); logo = brand_pdf.logo()[0].tobytes(); fs = sorted(f.name for f in SRC.glob("*.pdf"))[:int(sys.argv[1]) if len(sys.argv) > 1 else None]
    with ProcessPoolExecutor(4) as x: bad = [r for r in x.map(one, [(f, logo) for f in fs], chunksize=8) if r]
    print(len(fs), "posters; problems:", bad)
