"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
MARCA = (HERE / "marca.svg").read_text(encoding="utf-8")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900&family=Rye&family=Work+Sans:wght@500;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#121110;color:#f2ebdd;font-family:'Work Sans';position:relative}}
.esq{{position:absolute;left:64px;top:40px;width:560px}}
.logo{{width:400px;color:#f2ebdd}} .logo svg{{width:100%;height:auto;display:block}}
.velho{{font:400 62px/1 Rye;color:#e2b13c;margin-top:10px}}
.sub{{font:500 25px/1.35 'Work Sans';color:#d9cfbf;margin-top:16px}}
.selos{{position:absolute;left:64px;bottom:62px;display:flex;gap:14px}}
.selo{{background:#e2b13c;color:#121110;border-radius:6px;padding:12px 18px;font:900 28px/1 'Big Shoulders Display';letter-spacing:.04em;text-transform:uppercase}}
.selo.l{{background:transparent;color:#f2ebdd;border:2px solid #f2ebdd}}
.foto{{position:absolute;right:300px;top:70px;width:250px;height:330px;border:8px solid #fbf6ec;transform:rotate(-4deg);box-shadow:0 30px 50px -20px #000;overflow:hidden}}
.foto img{{width:100%;height:100%;object-fit:cover}}
.foto2{{right:58px;top:120px;width:250px;height:300px;transform:rotate(3deg)}}
.placa{{position:absolute;right:120px;bottom:70px;width:330px;background:#fbf6ec;color:#121110;border:3px solid #121110;box-shadow:0 0 0 6px #fbf6ec,0 0 0 8px #b9694c,0 26px 40px -16px #000;border-radius:10px;text-align:center;padding:16px 10px 14px;transform:rotate(2deg)}}
.placa p{{font:400 21px/1 Rye;color:#8c4a31}} .placa b{{display:block;font:900 64px/.9 'Big Shoulders Display';letter-spacing:.05em;text-transform:uppercase;margin-top:6px}}
.placa small{{display:block;font:600 16px/1.2 'Work Sans';margin-top:6px}}
.xadrez{{position:absolute;left:0;right:0;bottom:0;height:30px;background:repeating-conic-gradient(#121110 0 25%,#f4f1ea 0 50%) 0 0/30px 30px}}
</style></head><body>
<div class="foto"><img src="{IMG}/corte.jpg"></div>
<div class="foto foto2"><img src="{IMG}/camiseta.jpg"></div>
<div class="esq">
  <div class="logo">{MARCA}</div>
  <p class="velho">Old is cool</p>
  <p class="sub">Barber on James Joyce Street, Dublin 1</p>
</div>
<div class="selos"><span class="selo">4.7 on Google</span><span class="selo l">Open 7 days a week</span></div>
<div class="placa"><p>Come in, we're</p><b>Open</b><small>Mon to Sat 10am til 7pm · Sun 11 til 5</small></div>
<div class="xadrez"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
