import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle
from now import F, NOW
NEW = dict(NOW); NEW["dealerCart"] = (33, -31); NEW["feedbackStand"] = (50, -25)
print("new problems:", F.check(NEW)[0])
LBL = {"dealerCart": "night market", "feedbackStand": "feedback stand", "thanksBoard": "Thank You board", "fishMarket": "fish market", "leaderboards": "leaderboards", "pitySign": "pity sign"}
fig, axes = plt.subplots(1, 2, figsize=(14, 8.6))
for ax, pos, title in ((axes[0], NOW, "Before"), (axes[1], NEW, "After (#3189)")):
    _, G = F.check(pos)
    ax.add_patch(Rectangle((0, -70), 60, 140, fc="#efe4cf", ec="#a0522d"))
    for x0, x1, z0, z1 in F.LANE:
        ax.add_patch(Rectangle((max(x0, 0), z0), x1 - max(x0, 0), z1 - z0, fc="#f7f2e7", ec="none"))
    ax.add_patch(Rectangle((-3.5, -3.5), 7, 7, fc="#c9a23a"))
    ax.text(1, 4.5, "cannon", fontsize=8)
    for _, p in F.EDGE:
        ax.add_patch(Polygon(p, fc="#555"))
    for n, g in G.items():
        if g["c"][0] < 0: continue
        moved = pos[n] != NOW[n] or (title == "Before" and n in ("dealerCart", "feedbackStand"))
        ax.add_patch(Polygon(g["poly"], fc="#d2603a" if moved else "#4a78a8", ec="k", lw=0.6))
        if g["ring"]: ax.add_patch(Circle(g["ring"], F.RING, fill=False, ec="#e8892b"))
        ax.text(g["c"][0], g["c"][1] - 4.5, LBL.get(n, n), fontsize=9, ha="center", weight="bold" if moved else "normal")
    if title.startswith("After"):
        for n in ("dealerCart", "feedbackStand"):
            ax.annotate("", xy=NEW[n], xytext=NOW[n], arrowprops=dict(arrowstyle="->", color="#b03020", lw=1.6, ls="--"))
    ax.set_xlim(-6, 62); ax.set_ylim(-72, 72); ax.set_aspect("equal"); ax.set_title(title + ": the square's east half, north up"); ax.set_xticks([]); ax.set_yticks([])
fig.tight_layout(); fig.savefig("/mnt/project-files/Animation-Engineer/images/feedback-stand-3189.png", dpi=110)
