"""Redesenha em vetor o logo da Blackbeard Barbershop (docs/ig/logo.jpg) e grava:
  assets-src/marca.svg        logo completo com o desgaste (pontinhos) do original
  assets-src/marca-limpa.svg  o mesmo sem desgaste, para tamanhos pequenos
  assets-src/favicon.svg      o "B" num quadrado preto
Uso: python3 assets-src/logo.py   (rodar dentro de site/; precisa de fontTools)
As letras viram contorno (path) a partir da Lilita One (BLACK BEARD) e da Work Sans 600
(EST. 2019 / BARBERSHOP), as duas OFL, em fontes/. O "BLACK BEARD" ganha o leve arco do original."""
import math, pathlib, random
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from fontTools.pens.svgPathPen import SVGPathPen

HERE = pathlib.Path(__file__).resolve().parent
COBRE = "#b9694c"
W = 400  # largura do desenho


class Warp(BasePen):
    """Aplica f(x, y) em todos os pontos e repassa para outra caneta."""
    def __init__(self, gs, out, f):
        super().__init__(gs); self.out, self.f = out, f
    def _moveTo(self, p): self.out.moveTo(self.f(*p))
    def _lineTo(self, p): self.out.lineTo(self.f(*p))
    def _curveToOne(self, a, b, c): self.out.curveTo(self.f(*a), self.f(*b), self.f(*c))
    def _qCurveToOne(self, a, b): self.out.qCurveTo(self.f(*a), self.f(*b))
    def _closePath(self): self.out.closePath()


def linha(fonte, texto, alvo_larg, base_y, cx, track=0.0, arco=0.0, alt=None):
    """Escreve `texto` centrado em cx com largura total `alvo_larg` e altura de maiúscula `alt`
    (se só um for dado, mantém a proporção). arco > 0 sobe o meio da linha."""
    f = TTFont(HERE / "fontes" / fonte)
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    advs = [hmtx[cmap[ord(c)]][0] for c in texto]
    larg_font = sum(advs) + track * (len(texto) - 1)
    ky = alt / f["OS/2"].sCapHeight if alt else alvo_larg / larg_font
    k = alvo_larg / larg_font if alvo_larg else ky
    x0 = cx - larg_font * k / 2
    meia = larg_font * k / 2
    pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
    pos = 0.0
    for c, a in zip(texto, advs):
        if c != " ":
            def f_(x, y, pos=pos):
                X = x0 + (pos + x) * k
                Y = base_y - y * ky
                u = (X - cx) / meia if meia else 0
                return (X, Y - arco * (1 - u * u))
            gs[cmap[ord(c)]].draw(Warp(gs, pen, f_))
        pos += a + track
    return pen.getCommands(), larg_font * k


# medidas tiradas do logo (medido numa ampliação de 900 px): BLACK e BEARD com a mesma largura
# (340 aqui), letras um pouco mais largas que a Lilita (por isso alt menor que a proporção natural),
# EST. 2019 pequeno no topo e BARBERSHOP espaçado embaixo, os dois em cobre.
CX = W / 2
est, _ = linha("WorkSans-600.ttf", "EST. 2019", 104, 33, CX, track=150, alt=12)
black, _ = linha("LilitaOne-Regular.ttf", "BLACK", 340, 145, CX, track=25, arco=5, alt=80)
beard, _ = linha("LilitaOne-Regular.ttf", "BEARD", 340, 238, CX, track=25, arco=5, alt=82)
barber, _ = linha("WorkSans-600.ttf", "BARBERSHOP", 222, 278, CX, track=260, alt=12.5)
VB = "0 0 400 300"

# desgaste: pontinhos claros sobre as letras grandes, sempre os mesmos (semente fixa)
rnd = random.Random(2019)
pontos = []
for _ in range(170):
    x, y = rnd.uniform(28, 372), rnd.uniform(58, 242)
    r = rnd.choice([0.6, 0.8, 0.9, 1.1, 1.4])
    pontos.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>')
mask = ('<mask id="bb-gasto" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="300">'
        '<rect width="400" height="300" fill="#fff"/><g fill="#000">' + "".join(pontos) + "</g></mask>")

def svg(gasto):
    m = f'<defs>{mask}</defs>' if gasto else ""
    attr = ' mask="url(#bb-gasto)"' if gasto else ""
    return (f'<svg viewBox="{VB}" role="img" aria-label="Blackbeard Barbershop, est. 2019">{m}'
            f'<path fill="{COBRE}" d="{est} {barber}"/>'
            f'<path fill="currentColor"{attr} d="{black} {beard}"/></svg>')

(HERE / "marca.svg").write_text(svg(True), encoding="utf-8")
(HERE / "marca-limpa.svg").write_text(svg(False), encoding="utf-8")

# favicon: o B da marca, creme sobre preto
b, _ = linha("LilitaOne-Regular.ttf", "B", 0, 78, 50, alt=58)
fav = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="20" fill="#121110"/>'
       f'<path fill="#f2ebdd" d="{b}"/><rect x="22" y="86" width="56" height="4" fill="{COBRE}"/></svg>')
(HERE / "favicon.svg").write_text(fav, encoding="utf-8")
print("marca.svg", len(svg(True)) // 1024, "KB")
