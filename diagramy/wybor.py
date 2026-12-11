#!/usr/bin/env python3
"""Generuje diagramy/wybor.svg — schemat blokowy wyboru kontenera.
Uruchom: python3 diagramy/wybor.py > diagramy/wybor.svg  (potem ./build.sh)"""

W, H = 1780, 2000
out = []
DW, DH = 210, 96          # romb
LW, LH = 170, 44          # liść (kontener)


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def lines(cx, cy, txt, cls, step=18):
    parts = txt.split("\n")
    y0 = cy - (len(parts) - 1) * step / 2
    for i, p in enumerate(parts):
        out.append(f'<text x="{cx}" y="{y0 + i * step}" class="{cls}" text-anchor="middle" dominant-baseline="central">{esc(p)}</text>')


def diamond(cx, cy, txt):
    out.append(f'<path d="M{cx} {cy - DH / 2}L{cx + DW / 2} {cy}L{cx} {cy + DH / 2}L{cx - DW / 2} {cy}Z" class="dg-box"/>')
    lines(cx, cy, txt, "dg-q")


def leaf(cx, cy, name, cls="dg-h", w=LW):
    out.append(f'<rect x="{cx - w / 2}" y="{cy - LH / 2}" width="{w}" height="{LH}" rx="{LH / 2}" class="{cls}"/>')
    lines(cx, cy, name, "dg-tw")


def edge(pts, label=None, lx=0, ly=0, yes=False):
    d = "M" + "L".join(f"{x} {y}" for x, y in pts)
    cls, mk = ("dg-lk", "dg-ahk") if yes else ("dg-l", "dg-ah")
    out.append(f'<path d="{d}" class="{cls}" marker-end="url(#{mk})"/>')
    if label:
        out.append(f'<text x="{lx}" y="{ly}" class="{"dg-mh" if yes else "dg-m"}">{label}</text>')


def note(x, y, txt, anchor="middle"):
    out.append(f'<text x="{x}" y="{y}" class="dg-m" text-anchor="{anchor}">{esc(txt)}</text>')


hd, hw = DH / 2, DW / 2

# ---- start i adaptery (górny rząd) ----
out.append(f'<rect x="110" y="20" width="140" height="44" rx="22" class="dg-inv"/>')
lines(180, 42, "START", "dg-tinv")
edge([(180, 64), (180, 150 - hd - 4)])
diamond(180, 150, "Interesuje Cię tylko\n„następny” element?")
diamond(500, 150, "Ostatnio dodany?\n(LIFO)")
diamond(820, 150, "Najdawniej dodany?\n(FIFO)")
edge([(180 + hw, 150), (500 - hw - 4, 150)], "tak", 300, 140, yes=True)
edge([(500 + hw, 150), (820 - hw - 4, 150)], "nie", 620, 140)
edge([(500, 150 + hd), (500, 270 - LH / 2 - 4)], "tak", 510, 230, yes=True)
leaf(500, 270, "stack")
edge([(820, 150 + hd), (820, 270 - LH / 2 - 4)], "tak", 830, 230, yes=True)
leaf(820, 270, "queue")
edge([(820 + hw, 150), (1100 - 90 - 4, 150)], "nie", 940, 140)
leaf(1100, 150, "priority_queue", w=180)
note(1100, 196, "najwyższy priorytet")
note(1100, 214, "według komparatora")

# ---- po kluczu? ----
edge([(180, 150 + hd), (180, 400 - hd - 4)], "nie", 190, 300)
diamond(180, 400, "Szukasz elementów\npo kluczu?")

# ---- sekwencyjne (lewa kolumna) ----
out.append('<text x="80" y="470" class="dg-mh" text-anchor="middle">SEKWENCYJNE</text>')
edge([(180, 400 + hd), (180, 580 - hd - 4)], "nie", 190, 466)
diamond(180, 580, "Rozmiar stały, znany\nprzy kompilacji?")
edge([(180 + hw, 580), (440 - LW / 2 - 4, 580)], "tak", 296, 570, yes=True)
leaf(440, 580, "array")
edge([(180, 580 + hd), (180, 740 - hd - 4)], "nie", 190, 660)
diamond(180, 740, "Często wstawiasz\nlub usuwasz\nna początku?")
edge([(180 + hw, 740), (440 - LW / 2 - 4, 740)], "tak", 296, 730, yes=True)
leaf(440, 740, "deque")
edge([(180, 740 + hd), (180, 900 - hd - 4)], "nie", 190, 820)
diamond(180, 900, "Często wstawiasz\nlub usuwasz\nw środku?")
edge([(180 + hw, 900), (440 - hw - 4, 900)], "tak", 296, 890, yes=True)
diamond(440, 900, "Iteratory muszą\nprzetrwać? splice?")
edge([(440, 900 + hd), (440, 1060 - hd - 4)], "tak", 450, 980, yes=True)
diamond(440, 1060, "Wystarczy przejście\ntylko w przód?")
edge([(440 + hw, 1060), (690 - 75 - 4, 1060)], "tak", 560, 1050, yes=True)
leaf(690, 1060, "forward_list", w=150)
edge([(440, 1060 + hd), (440, 1190 - LH / 2 - 4)], "nie", 450, 1140)
leaf(440, 1190, "list")
edge([(440 + hw, 900), (800, 900), (800, 1320), (180 + 110 + 4, 1320)], "nie", 560, 890)
note(810, 1180, "vector i tak", "start")
note(810, 1198, "bywa szybszy", "start")
edge([(180, 900 + hd), (180, 1320 - LH / 2 - 4)], "nie", 190, 980)
leaf(180, 1320, "vector (domyślnie)", cls="dg-k", w=220)

# ---- asocjacyjne ----
FX = 1380  # środek rodzin
AX = 940   # oś pytań asocjacyjnych


def family(cy, prefix, extra=""):
    title = f"rodzina {prefix}…" if prefix else "rodzina drzewo (bez prefiksu)"
    out.append(f'<text x="{FX + 14}" y="{cy - hd - 14}" class="dg-mh">{title}{extra}</text>')
    diamond(FX, cy, "Klucze mogą\nsię powtarzać?")
    vy, ly = cy + 150, cy + 280
    for side, multi in ((-1, ""), (1, "multi")):
        vx = FX + side * 185
        lab = "tak" if multi else "nie"
        edge([(FX + side * hw, cy), (vx, cy), (vx, vy - hd - 4)], lab, vx + 8, cy + 24, yes=bool(multi))
        diamond(vx, vy, "Do klucza przypisana\njest wartość?")
        for dx, kind, yl in ((-90, "map", "tak"), (90, "set", "nie")):
            edge([(vx + (-1 if dx < 0 else 1) * hw * 0.5, vy + hd * 0.5), (vx + dx, ly - LH / 2 - 4)],
                 yl, vx + dx + (-30 if dx < 0 else 10), vy + 80, yes=(yl == "tak"))
            leaf(vx + dx, ly, f"{prefix}{multi}{kind}")


out.append(f'<text x="{AX}" y="330" class="dg-mh" text-anchor="middle">ASOCJACYJNE</text>')
edge([(180 + hw, 400), (AX - hw - 4, 400)], "tak", 300, 390, yes=True)
diamond(AX, 400, "Potrzebna kolejność\nkluczy lub zakresy?")
edge([(AX + hw, 400), (FX, 400), (FX, 590 - hd - 4)], "nie", AX + hw + 12, 390)
family(590, "unordered_")
edge([(AX, 400 + hd), (AX, 1010 - hd - 4)], "tak", AX + 10, 700, yes=True)
diamond(AX, 1010, "Głównie odczyt,\nrzadkie zmiany?")
edge([(AX + hw, 1010), (FX, 1010), (FX, 1160 - hd - 4)], "tak", AX + hw + 12, 1000, yes=True)
family(1160, "flat_", " · C++23")
edge([(AX, 1010 + hd), (AX, 1660), (FX - hw - 4, 1660)], "nie", AX + 10, 1300)
family(1660, "")

M = 64  # margines wokół schematu
print(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W + 2 * M} {H + 2 * M}" width="{W + 2 * M}" height="{H + 2 * M}">')
print(f'<g transform="translate({M} {M})">')
print("\n".join(out))
print("</g></svg>")
