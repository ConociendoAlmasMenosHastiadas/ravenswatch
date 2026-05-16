import numpy as np
import matplotlib.pyplot as plt

M = np.arange(50, 201)
P = np.arange(5, 101)

# rows = M, cols = P  →  M on Y-axis, P on X-axis
P_grid, M_grid = np.meshgrid(P, M)

# DamageMult simplifies to M*P/10000 + 1
E = (1 + M_grid / 100) * (P_grid / 100) + (1 - P_grid / 100)

# Armor reduction line plot
armor = np.arange(0, 201)
armor_percent_reduction = armor * 100 / (100 + armor)

vitality = np.arange(10, 151)
health_percent = 100 + vitality

fig_armor, ax_armor = plt.subplots(figsize=(8, 5))
ax_armor.plot(armor, armor_percent_reduction, color="steelblue", linewidth=2)
ax_armor.set_xlabel("Armor", fontsize=12)
ax_armor.set_ylabel("Damage Reduction (%)", fontsize=12)
ax_armor.set_title("Effective Armor Reduction = armor·100 / (100 + armor)", fontsize=12)
ax_armor.grid(True, alpha=0.4)
ax_armor.set_xlim(0, 200)
ax_armor.set_ylim(0, 80)
fig_armor.tight_layout()

fig, ax = plt.subplots(figsize=(8, 12))

# Heatmap
im = ax.imshow(
    E,
    origin="lower",
    aspect="auto",
    extent=[P.min(), P.max(), M.min(), M.max()],
    cmap="jet",
    alpha=0.85,
)
ax.set_aspect("equal")
cbar = fig.colorbar(im, ax=ax)
cbar.set_label("Damage Multiplier", fontsize=12)

# Contours
contours = ax.contour(P, M, E, levels=14, colors="white", alpha=0.45, linewidths=0.8)
ax.clabel(contours, inline=True, fontsize=7, fmt="%.2f")

# Gradient quiver (downsampled)
step = 12
P_q, M_q = P[::step], M[::step]
Pg, Mg = np.meshgrid(P_q, M_q)
dP = Mg / 10000.0   # ∂E/∂P
dM = Pg / 10000.0   # ∂E/∂M
mag = np.hypot(dP, dM)
ax.quiver(Pg, Mg, dP / mag, dM / mag,
          color="white", alpha=0.75, scale=22, width=0.004)

# Greedy path
p_path, m_path = [5], [50]
p_cur, m_cur = 5, 50
while p_cur < 100 or m_cur < 200:
    can_p = p_cur < 100
    can_m = m_cur < 200
    if can_p and can_m:
        if m_cur >= p_cur:
            p_cur += 1
        else:
            m_cur += 1
    elif can_p:
        p_cur += 1
    else:
        m_cur += 1
    p_path.append(p_cur)
    m_path.append(m_cur)

ax.plot(p_path, m_path, color="black", linewidth=2.2, label="Greedy path")
ax.plot(p_path[0],  m_path[0],  "o", color="lime",  markersize=9, label="Start (CC=5, CM=50)")
ax.plot(p_path[-1], m_path[-1], "s", color="black",  markersize=9, label="End (CC=100, CM=200)")
ax.legend(fontsize=10, loc="upper left")

ax.set_xlabel("Critical Chance", fontsize=12)
ax.set_ylabel("Crit Multiplier", fontsize=12)
ax.set_title("Damage Multiplier  |  arrows: gradient  |  line: greedy path", fontsize=12)

plt.tight_layout()

# ── Plot 3: Effective health vs vitality, one trace per armor value ───────
fig_health, ax_health = plt.subplots(figsize=(10, 6))

# Reference: armor = 0 (health_percent unmodified)
ax_health.plot(vitality, health_percent, color="black", linewidth=2.5,
               linestyle="--", label="Armor = 0 (reference)", zorder=5)

# Traces for armor 10, 20, ... 100 — default color cycle
armor_trace_vals = np.arange(10, 201, 10)
for a in armor_trace_vals:
    ar = a * 100 / (100 + a)
    hp = (100 + vitality) / (1 - ar / 100)
    ax_health.plot(vitality, hp, linewidth=1.5, label=f"Armor = {a}")

ax_health.set_xlabel("Vitality", fontsize=12)
ax_health.set_ylabel("Effective Health (%)", fontsize=12)
ax_health.set_title("Effective Health vs Vitality by Armor", fontsize=13)
ax_health.legend(fontsize=9, loc="upper left", ncol=2)

# X axis: 0–150, major every 10, minor every 5
ax_health.set_xlim(vitality[0], vitality[-1])
ax_health.set_xticks(np.arange(vitality[0], vitality[-1] + 1, 10))
ax_health.set_xticks(np.arange(vitality[0], vitality[-1] + 1, 5), minor=True)

# Y axis: clamp bottom to 100, top rounded up to next 10%
# compute true max from data
max_armor = armor_trace_vals[-1]
hp_max = (100 + vitality[-1]) / (1 - ((max_armor * 100 / (100 + max_armor)) / 100))
y_top = np.ceil(hp_max / 10) * 10
ax_health.set_ylim(100, y_top)
ax_health.set_yticks(np.arange(100, y_top + 1, 10))
ax_health.set_yticks(np.arange(100, y_top + 1, 5), minor=True)

ax_health.grid(True, which="major", alpha=0.4)
ax_health.grid(True, which="minor", alpha=0.15)
fig_health.tight_layout()

# ── Plot 4: Contour — EH as function of armor and vitality (0–200 each) ──
v4 = np.arange(10, 201)
a4 = np.arange(0, 201)
V4, A4 = np.meshgrid(v4, a4)
EH4 = (100 + V4) * (100 + A4) / 100   # simplified bilinear form

fig4, ax4 = plt.subplots(figsize=(7.6, 8))
eh_min = 100
eh_max = int(np.ceil(EH4.max() / 10) * 10)
levels = np.arange(eh_min, eh_max + 1, 10)
cf = ax4.contourf(v4, a4, EH4, levels=levels, cmap="jet", vmin=eh_min, vmax=eh_max)
cs = ax4.contour(v4, a4, EH4, levels=levels, colors="black", linewidths=0.4, alpha=0.5)
ax4.clabel(cs, inline=True, fontsize=7, fmt="%g")
cbar4 = fig4.colorbar(cf, ax=ax4)
cbar4.set_label("Effective Health (%)", fontsize=12)
ax4.set_aspect("equal", adjustable="box")
ax4.set_xlabel("Vitality", fontsize=12)
ax4.set_ylabel("Armor", fontsize=12)
ax4.set_title("Effective Health = (100 + Vitality)·(100 + Armor) / 100", fontsize=12)
fig4.tight_layout()

plt.show()
