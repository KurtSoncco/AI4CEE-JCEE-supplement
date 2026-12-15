"""Roof framing plan used in the CE120 assignment (S1).

usage: python3 draw_roof_framing_plan.py roof_framing_plan   # writes .pdf, .png and .svg"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out = sys.argv[1]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15})

W, H = 96.0, 60.0          # plan dimensions (ft)
gy = [20.0, 40.0]          # girder lines
colx = 48.0                # interior column line
pur = 8.0                  # purlin spacing (ft)

# figure aspect matches the original image box (1013 x 879 px)
fig = plt.figure(figsize=(10.13 * 0.75, 8.79 * 0.75))
ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
ax.set_xlim(-17, W + 5)
ax.set_ylim(-20, H + 13)
ax.set_aspect("equal")
ax.axis("off")

K = "#1a1a1a"
G = "#7a7a7a"

# perimeter wall (double line)
ax.add_patch(Rectangle((0, 0), W, H, fill=False, lw=2.2, ec=K))
ax.add_patch(Rectangle((0.9, 0.9), W - 1.8, H - 1.8, fill=False, lw=0.8, ec=K))

# purlins: span between girders / walls, every 8 ft
for i in range(1, int(W / pur)):
    x = i * pur
    if abs(x - colx) < 1e-6:
        continue
    ax.plot([x, x], [0.9, H - 0.9], color=G, lw=0.9, zorder=1)

# sub-purlins: shown in one bay only (typical)
for y in [2 + 2 * k for k in range(9)]:
    ax.plot([0.9, pur], [y, y], color=G, lw=0.6, zorder=1)

# girders
for y in gy:
    ax.plot([0.9, W - 0.9], [y, y], color=K, lw=2.6, zorder=2)

# columns
for y in gy:
    ax.add_patch(Rectangle((colx - 0.9, y - 0.9), 1.8, 1.8, fc="white", ec=K, lw=1.4, zorder=3))

# labels with leaders
def lab(txt, xy, xytext, ha="left"):
    ax.annotate(txt, xy=xy, xytext=xytext, ha=ha, va="center", fontsize=15,
                arrowprops=dict(arrowstyle="-|>", lw=0.8, color=K, shrinkA=2, shrinkB=1),
                bbox=dict(fc="white", ec="none", pad=1.2), zorder=5)

lab("Column", (colx + 0.9, gy[1] + 0.9), (colx + 6, gy[1] + 6))
lab("Girder", (72, gy[1]), (74, gy[1] - 7))
lab("Purlins @ 8 ft (typ.)", (pur * 4, 30), (pur * 4 + 3, 30))
lab("Sub-purlins (typ.)", (pur, 9), (pur + 5, 9))

# dimension lines
def hdim(x0, x1, y, txt):
    ax.annotate("", xy=(x0, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.8, color=K, shrinkA=0, shrinkB=0))
    for x in (x0, x1):
        ax.plot([x, x], [y - 1.5, y + 1.5], color=K, lw=0.8)
    ax.text((x0 + x1) / 2, y + 1.8, txt, ha="center", va="bottom", fontsize=15)

def vdim(y0, y1, x, txt):
    ax.annotate("", xy=(x, y0), xytext=(x, y1),
                arrowprops=dict(arrowstyle="<|-|>", lw=0.8, color=K, shrinkA=0, shrinkB=0))
    for y in (y0, y1):
        ax.plot([x - 1.5, x + 1.5], [y, y], color=K, lw=0.8)
    ax.text(x - 2.2, (y0 + y1) / 2, txt, ha="right", va="center", rotation=90, fontsize=15)

hdim(0, colx, H + 6, "48 ft")
hdim(colx, W, H + 6, "48 ft")
vdim(0, H, -6, "3 @ 20 ft = 60 ft")

ax.text(W / 2, -9, "Roof Framing Plan", ha="center", va="center",
        fontsize=17, fontweight="bold")
ax.plot([W / 2 - 15, W / 2 + 15], [-11.2, -11.2], color=K, lw=0.9)

for ext in ("pdf", "png", "svg"):
    fig.savefig(f"{out}.{ext}", dpi=300 if ext == "png" else None, facecolor="white")
print("ok")
