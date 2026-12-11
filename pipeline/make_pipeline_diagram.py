import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

NAVY, BLUE, INK, MUTE = "#0f3057", "#1d6fa5", "#1c2733", "#5d6b79"
stages = [("1. Data source", "Chicago Data Portal\n(SODA API, ijzp-q8t2)"),
          ("2. Ingestion", "Python requests + pandas\n(paged calls, selected columns)"),
          ("3. Storage", "CSV.gz in data/raw\nCSV in data/processed"),
          ("4. Preprocessing", "pandas: cleaning, daily\ndistrict counts, lag and\nrolling features"),
          ("5. Analytics and\nmodeling", "scikit-learn: Linear Reg.,\nRandom Forest, allocation\nsimulation"),
          ("6. Dashboard", "Plotly standalone HTML\n(GitHub Pages optional)")]
fig, ax = plt.subplots(figsize=(8.5, 4.7)); ax.set_xlim(0, 8.5); ax.set_ylim(0, 4.7); ax.axis("off")
w, h, gap = 2.4, 1.5, 0.5
xs = [0.1 + i * (w + gap) for i in range(3)]
ys = [2.95, 0.95]
centers = []
for i, (t, d) in enumerate(stages):
    r, c = divmod(i, 3); x, y = xs[c], ys[r]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03", fc="#e8f1f8", ec=NAVY, lw=1.6))
    ax.text(x + w / 2, y + h - 0.36, t, ha="center", va="center", fontsize=10.5, linespacing=1.15, fontweight="bold", color=NAVY)
    ax.text(x + w / 2, y + 0.5, d, ha="center", va="center", fontsize=9, color=INK, linespacing=1.3)
    centers.append((x, y))
arrow = dict(arrowstyle="->", lw=1.8, color=BLUE)
for i in (0, 1, 3, 4):
    r, c = divmod(i, 3)
    ax.annotate("", xy=(xs[c + 1], ys[r] + h / 2), xytext=(xs[c] + w, ys[r] + h / 2), arrowprops=arrow)
# connector from box 3 down and back to box 4
x3, y3 = xs[2] + w / 2, ys[0]; x4, y4 = xs[0] + w / 2, ys[1] + h
ax.plot([x3, x3, x4], [y3, 2.7, 2.7], color=BLUE, lw=1.8)
ax.annotate("", xy=(x4, y4 + 0.03), xytext=(x4, 2.7), arrowprops=arrow)
ax.text(4.25, 0.35, "Refresh: scheduled weekly batch (for example every Monday) re-downloads data, rebuilds features,\nre-forecasts the next 7 days and regenerates the dashboard; the model is retrained monthly.",
        ha="center", va="center", fontsize=8.6, color=MUTE, linespacing=1.4)
plt.savefig("data_pipeline.png", dpi=250, bbox_inches="tight", facecolor="white"); print("saved")
