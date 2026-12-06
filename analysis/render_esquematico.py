"""Renderiza un esquemático LTspice (.asc) con Matplotlib (estilo LTspice).
Soporta los símbolos usados en Lab5_G02.asc: voltage, res, cap y UniversalOpAmp2."""
import sys, re
from collections import Counter
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

asc, out = sys.argv[1], sys.argv[2]
lines = open(asc, encoding="utf-8", errors="ignore").read().splitlines()
wires, flags, syms, texts = [], [], [], []
cur = None
for l in lines:
    p = l.split()
    if not p: continue
    if p[0] == "WIRE": wires.append(tuple(map(int, p[1:5])))
    elif p[0] == "FLAG": flags.append((int(p[1]), int(p[2]), p[3]))
    elif p[0] == "SYMBOL":
        cur = dict(kind=p[1].split("\\")[-1], x=int(p[2]), y=int(p[3]), rot=p[4], attr={}); syms.append(cur)
    elif p[0] == "SYMATTR" and cur is not None: cur["attr"][p[1]] = " ".join(p[2:])
    elif p[0] == "TEXT": texts.append((int(p[1]), int(p[2]), " ".join(p[5:])))

def tf(rot):
    m = rot.startswith("M"); a = int(rot[1:])
    def f(x, y):
        if m: x = -x
        for _ in range(a // 90): x, y = -y, x
        return x, y
    return f

WC, CC, TC = "#1a3d8f", "#111111", "#000000"
fig, ax = plt.subplots(figsize=(17, 7.6), dpi=160)
ax.set_facecolor("white")
for x1, y1, x2, y2 in wires: ax.plot([x1, x2], [y1, y2], color=WC, lw=1.6, solid_capstyle="round", zorder=2)

def poly(s, pts, **kw):
    f = tf(s["rot"]); P = [f(*q) for q in pts]
    ax.plot([s["x"] + a for a, b in P], [s["y"] + b for a, b in P], color=CC, lw=1.5, zorder=3, **kw)

for s in syms:
    k, n, v = s["kind"], s["attr"].get("InstName", ""), s["attr"].get("Value", "")
    f = tf(s["rot"])
    if k == "res":
        poly(s, [(16, 16), (16, 32)]); poly(s, [(16, 80), (16, 96)])
        zz = [(16, 32)] + [(4 if i % 2 == 0 else 28, 36 + i * 8) for i in range(5)] + [(16, 80)]
        poly(s, zz); c = f(16, 56); vert = s["rot"] in ("R0", "R180")
    elif k == "cap":
        poly(s, [(16, 0), (16, 24)]); poly(s, [(16, 40), (16, 64)])
        poly(s, [(0, 24), (32, 24)]); poly(s, [(0, 40), (32, 40)]); c = f(16, 32); vert = s["rot"] in ("R0", "R180")
    elif k == "voltage":
        poly(s, [(0, 16), (0, 16)]); th = np.linspace(0, 2 * np.pi, 80)
        poly(s, list(zip(40 * np.cos(th), 56 + 40 * np.sin(th))))
        poly(s, [(0, 96), (0, 96)])
        poly(s, [(-8, 36), (8, 36)]); poly(s, [(0, 28), (0, 44)]); poly(s, [(-8, 76), (8, 76)])
        c = f(0, 56); vert = True
    elif "OpAmp" in k:
        poly(s, [(-32, -32), (32, 0), (-32, 32), (-32, -32)])
        poly(s, [(0, -32), (0, -16)]); poly(s, [(0, 32), (0, 16)])
        for (px, py), lab in (((-24, 16), "+"), ((-24, -16), "−")):
            q = f(px, py); ax.text(s["x"] + q[0], s["y"] + q[1], lab, ha="center", va="center", fontsize=9, color=CC, zorder=4)
        c = f(0, 0); vert = None
    cx, cy = s["x"] + c[0], s["y"] + c[1]
    if vert is None:
        ax.text(cx + 12, cy - 30, n, ha="left", va="bottom", fontsize=8.5, color=TC, fontweight="bold")
    elif vert:
        ax.text(cx + (50 if k != "voltage" else 48), cy - 7, n, ha="left", va="center", fontsize=8.5, color=TC, fontweight="bold")
        ax.text(cx + (50 if k != "voltage" else 48), cy + 9, v, ha="left", va="center", fontsize=7.6, color=TC)
    else:
        ax.text(cx, cy - 26, n, ha="center", va="center", fontsize=8.5, color=TC, fontweight="bold")
        ax.text(cx, cy + 26, v, ha="center", va="center", fontsize=7.6, color=TC)

for x, y, name in flags:
    if name == "0":
        up = any((a, b) == (x, y) and d > y or (c, d) == (x, y) and b > y for a, b, c, d in wires)
        sg = -1 if up else 1
        for i, w in enumerate((16, 10, 4)): ax.plot([x - w, x + w], [y + sg * (2 + i * 6)] * 2, color=CC, lw=1.5, zorder=3)
    else:
        ax.text(x, y - 6, name, ha="center", va="bottom", fontsize=9, color="#7a0000", fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.15", fc="#fff6e0", ec="#c46d00", lw=0.8), zorder=5)
# Uniones (≥ 3 extremos de cable en el mismo punto)
ends = Counter()
for x1, y1, x2, y2 in wires: ends[(x1, y1)] += 1; ends[(x2, y2)] += 1
for (x, y), c in ends.items():
    if c >= 3: ax.plot(x, y, "s", color=WC, ms=4.2, zorder=4)
for x, y, t in texts:
    ax.text(x, y, t.lstrip("!"), ha="left", va="center", fontsize=9.5, color="#000000", family="monospace")
ax.set_xlim(30, 1740); ax.set_ylim(660, 30); ax.set_aspect("equal"); ax.axis("off")
ax.text(1240, 470, "U1–U4: UniversalOpAmp2 (level2) · VCC = +12 V · VEE = −12 V", fontsize=8.5, color="#444")
ax.set_title("Lab5_G02.asc — Cadena de acondicionamiento de ECG (Grupo G02) · LTspice 26.1.1", fontsize=12, fontweight="bold")
plt.tight_layout(); plt.savefig(out, facecolor="white"); print("ok", out)
