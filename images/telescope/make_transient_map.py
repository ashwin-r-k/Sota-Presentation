"""Create a clean, conclusion-oriented 3--8 GHz motivation figure.

Left: examples of transient populations with emission extending into the
GARUDA band. Right: normalized propagation effects relative to 1.4 GHz.
The propagation curves are illustrative scalings: scattering ~ nu^-4 and
dispersion delay ~ nu^-2. They are not source-specific measurements.
"""

import numpy as np
import matplotlib.pyplot as plt

OUT = "transients_3_8GHz_literature_map_updated.png"

examples = [
    ("XTE J1810−197\n(magnetar)", 0.30, 6.15, "#67b34b"),
    ("GC magnetar\nPSR J1745−2900", 4.40, 7.80, "#b08aaa"),
    ("Crab giant\npulses", 1.20, 9.00, "#4f99aa"),
    ("FRB 20121102A\n(repeating FRB)", 4.00, 8.40, "#f39a32"),
]

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(14, 6.2), gridspec_kw={"width_ratios": [1.35, 1]}
)
fig.patch.set_facecolor("white")

# Left panel: science coverage
y = np.arange(len(examples))
for yi, (label, lo, hi, color) in zip(y, examples):
    ax1.barh(yi, hi - lo, left=lo, height=0.56, color=color,
             edgecolor="#333333", linewidth=0.7, alpha=0.92)
    ax1.text(lo + 0.08, yi, label, va="center", ha="left",
             fontsize=10, weight="bold",
             color="white" if color != "#67b34b" else "#102010")
    ax1.text(hi + 0.12, yi, f"{lo:g}–{hi:g} GHz",
             va="center", ha="left", fontsize=9, color="#333333")

ax1.axvspan(3, 8, color="#f2d96b", alpha=0.28, zorder=0)
ax1.axvline(3, color="#b28b00", linestyle="--", linewidth=1)
ax1.axvline(8, color="#b28b00", linestyle="--", linewidth=1)
ax1.text(5.5, len(examples) - 0.42, "GARUDA target band\n3–8 GHz",
         ha="center", va="top", fontsize=10, weight="bold", color="#775d00")
ax1.set_xlim(0, 10.6)
ax1.set_ylim(-0.65, len(examples) - 0.05)
ax1.set_yticks([])
ax1.set_xticks(np.arange(0, 11, 2))
ax1.set_xlabel("Frequency (GHz)", fontsize=11)
ax1.set_title("Relevant transient emission reaches the target band",
              fontsize=13, weight="bold", pad=12)
ax1.grid(axis="x", color="#c8c8c8", linewidth=0.7, alpha=0.7)
ax1.set_axisbelow(True)

# Right panel: propagation advantage
nu = np.linspace(1.0, 10.0, 500)
scattering = (nu / 1.4) ** -4
dispersion = (nu / 1.4) ** -2
ax2.axvspan(3, 8, color="#f2d96b", alpha=0.28, zorder=0)
ax2.plot(nu, scattering, color="#7b4ea3", linewidth=2.8,
         label=r"Multipath scattering: $\tau_{\rm sc}\propto\nu^{-4}$")
ax2.plot(nu, dispersion, color="#218c8d", linewidth=2.8,
         label=r"Dispersion delay: $\Delta t\propto\nu^{-2}$")
ax2.axvline(3, color="#b28b00", linestyle="--", linewidth=1)
ax2.axvline(8, color="#b28b00", linestyle="--", linewidth=1)
ax2.text(5.5, 0.055, "3–8 GHz", ha="center", va="bottom",
         fontsize=10, weight="bold", color="#775d00")
ax2.set_yscale("log")
ax2.set_xlim(1, 10)
ax2.set_ylim(1e-4, 2)
ax2.set_xticks([1, 3, 5, 8, 10])
ax2.set_xlabel("Frequency (GHz)", fontsize=11)
ax2.set_ylabel("Relative effect (normalised to 1.4 GHz)", fontsize=10)
ax2.set_title("Higher frequency preserves sharper burst structure",
              fontsize=13, weight="bold", pad=12)
ax2.grid(which="both", color="#c8c8c8", linewidth=0.6, alpha=0.7)
ax2.legend(loc="lower left", fontsize=9, frameon=True)

fig.text(0.5, 0.015,
         "Propagation scalings are illustrative; source-intrinsic and local scattering can still be important.",
         ha="center", fontsize=9, color="#555555")
for ax in (ax1, ax2):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

plt.tight_layout(rect=[0, 0.045, 1, 1])
plt.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
print(f"Saved {OUT}")
