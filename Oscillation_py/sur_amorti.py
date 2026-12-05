# import matplotlib.pyplot as plt
# import numpy as np
# from matplotlib.animation import FuncAnimation


# rho = 1.6
# w0 = 8.0
# x0 = 2.0
# v0 = -2.0

# if not np.isfinite(rho) or rho <= 1.0:
#     raise ValueError("Le régime sur-amorti exige un facteur rho fini supérieur à 1.")
# if not np.isfinite(w0) or w0 <= 0.0:
#     raise ValueError("La pulsation propre w0 doit être finie et positive.")

# wa = np.sqrt(rho**2 - 1.0) * w0
# coeff_sinh = (v0 + rho * w0 * x0) / wa


# t_max = 10.0 / (rho * w0)
# t = np.linspace(0.0, t_max, 10000)
# enveloppe_exp = np.exp(-rho * w0 * t)
# x = (
#     x0 * np.cosh(wa * t) + coeff_sinh * np.sinh(wa * t)
# ) * enveloppe_exp


# fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
# y_min = np.min(x)
# y_max = np.max(x)
# marge = 0.1 * max(abs(y_min), abs(y_max), 1.0)

# ax.set_xlim(0.0, t_max)
# ax.set_ylim(y_min - marge, y_max + marge)
# ax.axhline(0.0, color="black", linewidth=0.8)
# ax.set_title(
#     rf"Système sur-amorti apériodique "
#     rf"($\rho={rho}$, $\omega_0={w0}$, $x_0={x0}$, $\dot{{x}}_0={v0}$)"
# )
# ax.set_xlabel("Temps $t$ (s)")
# ax.set_ylabel("Position $x(t)$")
# ax.grid(True, linestyle=":", alpha=0.5)

# (ligne_x,) = ax.plot(
#     [],
#     [],
#     color="#1f77b4",
#     linewidth=2.0,
#     label=r"$x(t)$ (sur-amorti)",
# )
# (ligne_exp,) = ax.plot(
#     [],
#     [],
#     color="#d62728",
#     linestyle="--",
#     linewidth=1.2,
#     label=r"$e^{-\rho\omega_0 t}$",
# )
# (point_x,) = ax.plot([], [], marker="o", markersize=6, color="#0b3c5d")
# ax.legend(loc="upper right")

# nb_frames = 90
# indices = np.linspace(1, len(t), nb_frames, dtype=int)


# def init():
#     ligne_x.set_data([], [])
#     ligne_exp.set_data([], [])
#     point_x.set_data([], [])
#     return ligne_x, ligne_exp, point_x


# def update(frame_idx):
#     idx = indices[frame_idx]
#     ligne_x.set_data(t[:idx], x[:idx])
#     ligne_exp.set_data(t[:idx], enveloppe_exp[:idx])
#     point_x.set_data([t[idx - 1]], [x[idx - 1]])
#     return ligne_x, ligne_exp, point_x

# anim = FuncAnimation(
#     fig,
#     update,
#     frames=nb_frames,
#     init_func=init,
#     interval=10,
#     blit=True,
#     repeat=False,
# )

# plt.show()


import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

rho = 1.6
w0 = 8.0
x0 = 2.0
v0 = -2.0

if not np.isfinite(rho) or rho <= 1.0:
    raise ValueError("Le régime sur-amorti exige un facteur rho fini supérieur à 1.")
if not np.isfinite(w0) or w0 <= 0.0:
    raise ValueError("La pulsation propre w0 doit être finie et positive.")

wa = np.sqrt(rho**2 - 1.0) * w0
coeff_sinh = (v0 + rho * w0 * x0) / wa

t_max = 10.0 / (rho * w0)
t = np.linspace(0.0, t_max, 10000)
enveloppe_exp = np.exp(-rho * w0 * t)
x = (
    x0 * np.cosh(wa * t) + coeff_sinh * np.sinh(wa * t)
) * enveloppe_exp

fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
y_min = np.min(x)
y_max = np.max(x)
marge = 0.1 * max(abs(y_min), abs(y_max), 1.0)

ax.set_xlim(0.0, t_max)
ax.set_ylim(y_min - marge, y_max + marge)
ax.axhline(0.0, color="black", linewidth=0.8)
ax.set_title(
    rf"Système sur-amorti apériodique "
    rf"($\rho={rho}$, $\omega_0={w0}$, $x_0={x0}$, $\dot{{x}}_0={v0}$)"
)
ax.set_xlabel("Temps $t$ (s)")
ax.set_ylabel("Position $x(t)$")
ax.grid(True, linestyle=":", alpha=0.5)

(ligne_x,) = ax.plot(
    [],
    [],
    color="#1f77b4",
    linewidth=2.0,
    label=r"$x(t)$ (sur-amorti)",
)
(ligne_exp,) = ax.plot(
    [],
    [],
    color="#d62728",
    linestyle="--",
    linewidth=1.2,
    label=r"$e^{-\rho\omega_0 t}$",
)
(point_x,) = ax.plot([], [], marker="o", markersize=6, color="#0b3c5d")
ax.legend(loc="upper right")

# Exportation PNG de l'état final complet avant de lancer l'animation
ligne_x.set_data(t, x)
ligne_exp.set_data(t, enveloppe_exp)
point_x.set_data([t[-1]], [x[-1]])
fichier_png = f"regime_suramorti_rho{rho}_w0{w0}.png"
fig.savefig(fichier_png, dpi=300)
print(f"Graphique exporté vers : {fichier_png}")

nb_frames = 90
indices = np.linspace(1, len(t), nb_frames, dtype=int)


def init():
    ligne_x.set_data([], [])
    ligne_exp.set_data([], [])
    point_x.set_data([], [])
    return ligne_x, ligne_exp, point_x


def update(frame_idx):
    idx = indices[frame_idx]
    ligne_x.set_data(t[:idx], x[:idx])
    ligne_exp.set_data(t[:idx], enveloppe_exp[:idx])
    point_x.set_data([t[idx - 1]], [x[idx - 1]])
    return ligne_x, ligne_exp, point_x


anim = FuncAnimation(
    fig,
    update,
    frames=nb_frames,
    init_func=init,
    interval=10,
    blit=True,
    repeat=False,
)

plt.show()