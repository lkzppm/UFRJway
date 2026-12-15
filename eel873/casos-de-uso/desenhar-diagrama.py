#!/usr/bin/env python3
"""Desenha o Diagrama de Casos de Uso do UFRJway a partir de diagrama-casos-de-uso.puml.

O .puml é a fonte do modelo (atores, casos de uso, associações, generalizações,
<<include>> e <<extend>>). Este script lê o .puml e só acrescenta as POSIÇÕES de cada
elemento (layout manual, para evitar os cruzamentos do layout automático do PlantUML).
Nenhum elemento ou relação é definido aqui: se o .puml mudar, a figura muda junto.

Uso:  python3 desenhar-diagrama.py        (gera .svg e, se houver rsvg-convert, .png)
"""
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import ImageFont

AQUI = Path(__file__).resolve().parent
PUML = AQUI / "diagrama-casos-de-uso.puml"
SVG = AQUI / "diagrama-casos-de-uso.svg"
PNG = AQUI / "diagrama-casos-de-uso.png"

FONTE = "Arial, 'Liberation Sans', Helvetica, sans-serif"
TAM = 14
_TTF = None
for cand in ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
    if Path(cand).exists():
        _TTF = cand
        break


def largura(txt, tam=TAM):
    if _TTF:
        return ImageFont.truetype(_TTF, tam).getlength(txt)
    return len(txt) * tam * 0.55


# ----------------------------------------------------------------------------
# 1. Leitura do modelo (.puml)
# ----------------------------------------------------------------------------
def ler_modelo(texto):
    atores, casos, rel = {}, {}, []
    sistema = None
    linhas = texto.splitlines()
    i = 0
    while i < len(linhas):
        ln = linhas[i].strip()
        i += 1
        if not ln or ln.startswith("'"):
            continue
        m = re.match(r'actor\s+"([^"]+)"\s+as\s+(\w+)(\s+<<actor>>)?', ln)
        if m:
            atores[m.group(2)] = {"rotulo": m.group(1).replace("\\n", "\n"),
                                   "sistema": bool(m.group(3))}
            continue
        m = re.match(r'rectangle\s+"([^"]+)"', ln)
        if m:
            sistema = m.group(1)
            continue
        m = re.match(r'usecase\s+"([^"]+)"\s+as\s+(\w+)', ln)
        if m:
            casos[m.group(2)] = {"rotulo": m.group(1), "pontos": []}
            continue
        m = re.match(r'usecase\s+(\w+)\s+as\s+"(.*)$', ln)
        if m:  # caso de uso com compartimento de pontos de extensão (várias linhas)
            uid, corpo = m.group(1), [m.group(2)]
            while not corpo[-1].endswith('"'):
                corpo.append(linhas[i].strip())
                i += 1
            corpo[-1] = corpo[-1][:-1]
            nome = corpo[0]
            pontos = [c for c in corpo[1:] if c and c != "--" and not c.endswith(":")]
            casos[uid] = {"rotulo": nome, "pontos": pontos}
            continue
        if "[hidden]" in ln:
            continue
        m = re.match(r'(\w+)\s+--\|>\s+(\w+)', ln)
        if m:
            rel.append(("gen", m.group(1), m.group(2), None))
            continue
        m = re.match(r'(\w+)\s+\.\.>\s+(\w+)\s*:\s*<<(include|extend)>>(.*)', ln)
        if m:
            extra = m.group(4).replace("\\n", " ").strip()
            rel.append((m.group(3), m.group(1), m.group(2), extra or None))
            continue
        m = re.match(r'(\w+)\s+--\s+(\w+)\s*$', ln)
        if m:
            rel.append(("assoc", m.group(1), m.group(2), None))
    return sistema, atores, casos, rel


# ----------------------------------------------------------------------------
# 2. Layout manual (só posições; centro x, y em px)
# ----------------------------------------------------------------------------
LARG, ALT = 1640, 1245
FRONT = (300, 70, 1305, 1210)          # x0, y0, x1, y1 da fronteira do sistema

POS = {
    "Membro": (170, 316),
    "Passageiro": (170, 585),
    "Motorista": (70, 832),
    "Admin": (170, 1085),
    "Email": (1480, 110),
    "Contato": (1480, 374),
    "Mapas": (1480, 528),
    "Push": (1480, 770),
    "UC02": (618, 168),
    "UC03": (407, 194),
    "UC20": (440, 452),
    "UC19": (655, 238),
    "UC18": (511, 326),
    "UC11": (432, 513),
    "UC25": (845, 996),
    "UC04": (540, 755),
    "UC23": (449, 989),
    "UC24": (478, 1157),
    "UC01": (873, 156),
    "UC12": (1063, 232),
    "UC21": (975, 288),
    "UC15": (878, 422),
    "UC16": (680, 490),
    "UC09": (1055, 504),
    "UC10": (486, 674),
    "UC14": (513, 575),
    "UC13": (815, 633),
    "UC17": (529, 889),
    "UC06": (1006, 1094),
    "UC07": (820, 761),
    "UC08": (826, 818),
    "UC05": (967, 937),
    "UC22": (409, 1079),
}

AZUL = "#1F4E79"
FUNDO_UC = "#EAF2FB"


# ----------------------------------------------------------------------------
# 3. Geometria
# ----------------------------------------------------------------------------
class Elipse:
    def __init__(self, uid, caso, cx, cy):
        self.id, self.cx, self.cy = uid, cx, cy
        self.nome = caso["rotulo"]
        self.pontos = caso["pontos"]
        w = largura(self.nome)
        if self.pontos:
            w = max(w, max(largura(p, TAM - 2) for p in self.pontos) + 10, largura("pontos de extensão:", TAM - 2))
            self.rx = w / 2 + 52
            self.ry = 22 + 9 * (len(self.pontos) + 1) + 8
        else:
            self.rx = w / 2 + 26
            self.ry = 21

    def borda(self, px, py):
        """Ponto da borda da elipse na direção de (px, py)."""
        dx, dy = px - self.cx, py - self.cy
        if dx == 0 and dy == 0:
            return self.cx, self.cy
        t = 1 / math.sqrt((dx / self.rx) ** 2 + (dy / self.ry) ** 2)
        return self.cx + dx * t, self.cy + dy * t

    def contem(self, x, y, folga=3):
        return ((x - self.cx) / (self.rx + folga)) ** 2 + ((y - self.cy) / (self.ry + folga)) ** 2 < 1


class Ator:
    def __init__(self, aid, ator, cx, cy):
        self.id, self.cx, self.cy = aid, cx, cy
        self.linhas = ator["rotulo"].split("\n")
        self.sistema = ator["sistema"]
        tw = max(largura(l) for l in self.linhas)
        if self.sistema:
            self.w = max(tw, largura("«actor»")) + 24
            self.h = 22 + 18 * len(self.linhas) + 8
            self.caixa = (cx - self.w / 2, cy - self.h / 2, cx + self.w / 2, cy + self.h / 2)
        else:
            # boneco: cabeça em cy-38, pés em cy+22; texto abaixo
            self.w = max(tw, 40)
            self.h = 60 + 18 * len(self.linhas)
            self.caixa = (cx - 22, cy - 50, cx + 22, cy + 26)
            self.caixa_txt = (cx - tw / 2, cy + 28, cx + tw / 2, cy + 30 + 18 * len(self.linhas))

    def borda(self, px, py):
        x0, y0, x1, y1 = self.caixa
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = px - cx, py - cy
        if dx == 0 and dy == 0:
            return cx, cy
        tx = ((x1 - x0) / 2) / abs(dx) if dx else float("inf")
        ty = ((y1 - y0) / 2) / abs(dy) if dy else float("inf")
        t = min(tx, ty) * 1.08
        return cx + dx * t, cy + dy * t

    def retangulos(self):
        r = [self.caixa]
        if not self.sistema:
            r.append(self.caixa_txt)
        return r


def seg_cruza_ret(p, q, ret, passos=60):
    x0, y0, x1, y1 = ret
    for k in range(1, passos):
        t = k / passos
        x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
        if x0 - 2 < x < x1 + 2 and y0 - 2 < y < y1 + 2:
            return True
    return False


def seg_cruza_elipse(p, q, e, passos=120):
    for k in range(1, passos):
        t = k / passos
        x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
        if e.contem(x, y):
            return True
    return False


# ----------------------------------------------------------------------------
# 4. Desenho
# ----------------------------------------------------------------------------
def svg_texto(x, y, txt, tam=TAM, anchor="middle", peso="normal", estilo="normal", cor="#111"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONTE}" font-size="{tam}" '
            f'font-weight="{peso}" font-style="{estilo}" fill="{cor}" text-anchor="{anchor}">{escape(txt)}</text>')


def desenhar_ator(a):
    out = []
    if a.sistema:
        x0, y0, x1, y1 = a.caixa
        out.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}" '
                   f'fill="#FFFFFF" stroke="#222" stroke-width="1.4"/>')
        out.append(svg_texto(a.cx, y0 + 18, "«actor»", TAM - 2, estilo="italic", cor="#333"))
        for k, l in enumerate(a.linhas):
            out.append(svg_texto(a.cx, y0 + 38 + 18 * k, l))
    else:
        cx, cy = a.cx, a.cy
        out.append(f'<g fill="none" stroke="#222" stroke-width="1.6">'
                   f'<circle cx="{cx}" cy="{cy-38}" r="10" fill="#FFFFFF"/>'
                   f'<line x1="{cx}" y1="{cy-28}" x2="{cx}" y2="{cy}"/>'
                   f'<line x1="{cx-18}" y1="{cy-18}" x2="{cx+18}" y2="{cy-18}"/>'
                   f'<line x1="{cx}" y1="{cy}" x2="{cx-15}" y2="{cy+22}"/>'
                   f'<line x1="{cx}" y1="{cy}" x2="{cx+15}" y2="{cy+22}"/></g>')
        for k, l in enumerate(a.linhas):
            out.append(svg_texto(cx, cy + 42 + 17 * k, l))
    return out


def desenhar_caso(e):
    out = [f'<ellipse cx="{e.cx:.1f}" cy="{e.cy:.1f}" rx="{e.rx:.1f}" ry="{e.ry:.1f}" '
           f'fill="{FUNDO_UC}" stroke="{AZUL}" stroke-width="1.5"/>']
    if not e.pontos:
        out.append(svg_texto(e.cx, e.cy + 5, e.nome))
        return out
    topo = e.cy - e.ry
    yl = topo + 30
    out.append(svg_texto(e.cx, topo + 22, e.nome, peso="bold"))
    meia = e.rx * math.sqrt(max(0.0, 1 - ((yl - e.cy) / e.ry) ** 2))
    out.append(f'<line x1="{e.cx-meia:.1f}" y1="{yl:.1f}" x2="{e.cx+meia:.1f}" y2="{yl:.1f}" '
               f'stroke="{AZUL}" stroke-width="1.2"/>')
    out.append(svg_texto(e.cx, yl + 17, "pontos de extensão:", TAM - 2, estilo="italic", cor="#333"))
    for k, p in enumerate(e.pontos):
        out.append(svg_texto(e.cx, yl + 34 + 16 * k, p, TAM - 2, cor="#222"))
    return out


def ponta_aberta(px, py, ang, tam=12):
    a1, a2 = ang + math.radians(152), ang - math.radians(152)
    return (f'<polyline points="{px+tam*math.cos(a1):.1f},{py+tam*math.sin(a1):.1f} {px:.1f},{py:.1f} '
            f'{px+tam*math.cos(a2):.1f},{py+tam*math.sin(a2):.1f}" fill="none" stroke="#333" stroke-width="1.4"/>')


def triangulo_vazado(px, py, ang, tam=16):
    a1, a2 = ang + math.radians(155), ang - math.radians(155)
    return (f'<polygon points="{px:.1f},{py:.1f} {px+tam*math.cos(a1):.1f},{py+tam*math.sin(a1):.1f} '
            f'{px+tam*math.cos(a2):.1f},{py+tam*math.sin(a2):.1f}" fill="#FFFFFF" stroke="#222" stroke-width="1.4"/>')


# Deslocamento do rótulo de cada <<include>>/<<extend>> (dx, dy a partir do meio da linha).
ROTULO_DESLOC = {
    ("UC15", "UC13"): (2, -22),
    ("UC16", "UC13"): (-40, 6),
    ("UC14", "UC13"): (-30, 36),
}

# Pontos intermediários (cotovelos) de linhas que precisam contornar algo.
COTOVELOS = {}


def main():
    sistema, atores_m, casos_m, rel = ler_modelo(PUML.read_text(encoding="utf-8"))
    faltando = [k for k in list(atores_m) + list(casos_m) if k not in POS]
    if faltando:
        sys.exit(f"Sem posição no layout: {faltando}")
    atores = {k: Ator(k, v, *POS[k]) for k, v in atores_m.items()}
    casos = {k: Elipse(k, v, *POS[k]) for k, v in casos_m.items()}
    nos = {**atores, **casos}

    linhas_svg, rotulos_svg, avisos = [], [], []
    segmentos = []  # para checagem de colisão

    for tipo, a, b, extra in rel:
        A, B = nos[a], nos[b]
        cot = COTOVELOS.get((a, b), [])
        pts_alvo = cot[0] if cot else (B.cx, B.cy)
        p = A.borda(*pts_alvo)
        pts_orig = cot[-1] if cot else (A.cx, A.cy)
        q = B.borda(*pts_orig)
        if tipo == "gen" and isinstance(B, Ator) and not B.sistema:
            q = (B.cx + (6 if A.cx > B.cx else -6 if A.cx < B.cx else 0), B.caixa_txt[3] + 4)
        caminho = [p] + cot + [q]
        for s0, s1 in zip(caminho, caminho[1:]):
            segmentos.append((s0, s1, a, b))
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in caminho)
        ang = math.atan2(q[1] - caminho[-2][1], q[0] - caminho[-2][0])
        if tipo == "assoc":
            linhas_svg.append(f'<polyline points="{d}" fill="none" stroke="#333" stroke-width="1.2"/>')
        elif tipo == "gen":
            # linha até a base do triângulo
            bx, by = q[0] - 14 * math.cos(ang), q[1] - 14 * math.sin(ang)
            d2 = " ".join(f"{x:.1f},{y:.1f}" for x, y in caminho[:-1] + [(bx, by)])
            linhas_svg.append(f'<polyline points="{d2}" fill="none" stroke="#222" stroke-width="1.4"/>')
            linhas_svg.append(triangulo_vazado(q[0], q[1], ang))
        else:
            linhas_svg.append(f'<polyline points="{d}" fill="none" stroke="#333" stroke-width="1.3" '
                              f'stroke-dasharray="7,5"/>')
            linhas_svg.append(ponta_aberta(q[0], q[1], ang))
            # rótulo no meio do maior trecho
            i_maior = max(range(len(caminho) - 1),
                          key=lambda k: math.dist(caminho[k], caminho[k + 1]))
            m0, m1 = caminho[i_maior], caminho[i_maior + 1]
            mx, my = (m0[0] + m1[0]) / 2, (m0[1] + m1[1]) / 2
            dx, dy = ROTULO_DESLOC.get((a, b), (0, 0))
            mx, my = mx + dx, my + dy
            txt1 = f"«{tipo}»"
            w = max(largura(txt1, TAM - 1), largura(extra or "", TAM - 2)) + 8
            h = 34 if extra else 18
            rotulos_svg.append(f'<rect x="{mx-w/2:.1f}" y="{my-13:.1f}" width="{w:.1f}" height="{h}" '
                               f'fill="#FFFFFF" fill-opacity="0.92"/>')
            rotulos_svg.append(svg_texto(mx, my, txt1, TAM - 1, cor="#222"))
            if extra:
                rotulos_svg.append(svg_texto(mx, my + 16, extra, TAM - 2, estilo="italic", cor="#333"))

    # ---------- checagem de colisões (linhas que atravessam elementos alheios) ----------
    for p, q, a, b in segmentos:
        for k, e in casos.items():
            if k in (a, b):
                continue
            if seg_cruza_elipse(p, q, e):
                avisos.append(f"linha {a}–{b} atravessa {k}")
        for k, at in atores.items():
            if k in (a, b):
                continue
            for r in at.retangulos():
                if seg_cruza_ret(p, q, r):
                    avisos.append(f"linha {a}–{b} atravessa o ator {k}")
    ids = list(casos)
    for i, k1 in enumerate(ids):
        for k2 in ids[i + 1:]:
            e1, e2 = casos[k1], casos[k2]
            if abs(e1.cx - e2.cx) < e1.rx + e2.rx and abs(e1.cy - e2.cy) < e1.ry + e2.ry + 4:
                avisos.append(f"elipses {k1} e {k2} muito próximas")

    x0, y0, x1, y1 = FRONT
    for e in casos.values():
        if e.cx - e.rx < x0 + 8 or e.cx + e.rx > x1 - 8:
            avisos.append(f"{e.id} encosta na fronteira")

    corpo = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{LARG}" height="{ALT}" '
             f'viewBox="0 0 {LARG} {ALT}">',
             f'<rect width="{LARG}" height="{ALT}" fill="#FFFFFF"/>',
             svg_texto(LARG / 2, 34, "Diagrama de Casos de Uso — UFRJway (MVP)", 20, peso="bold"),
             f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#FCFDFF" '
             f'stroke="{AZUL}" stroke-width="2"/>',
             svg_texto(x0 + 14, y0 + 24, sistema or "", 17, anchor="start", peso="bold", cor=AZUL)]
    corpo += linhas_svg
    for e in casos.values():
        corpo += desenhar_caso(e)
    for a in atores.values():
        corpo += desenhar_ator(a)
    corpo += rotulos_svg
    corpo.append(svg_texto(x0, ALT - 12,
                           "Notação UML 2.5 (deck 33). Sufixo \"-\" = subfunção; sem sufixo = objetivo do usuário "
                           "(deck 33, slide 48). Atores com objetivos à esquerda, com responsabilidades à direita "
                           "(deck 33, slide 18).", 12, anchor="start", cor="#444"))
    corpo.append("</svg>")
    SVG.write_text("\n".join(corpo), encoding="utf-8")
    print(f"SVG gerado: {SVG.name} ({len(casos)} casos de uso, {len(atores)} atores, {len(rel)} relações)")
    for av in avisos:
        print("AVISO:", av)
    if shutil.which("rsvg-convert"):
        subprocess.run(["rsvg-convert", "-z", "1.5", "-b", "white", "-o", str(PNG), str(SVG)], check=True)
        print(f"PNG gerado: {PNG.name}")


if __name__ == "__main__":
    main()
