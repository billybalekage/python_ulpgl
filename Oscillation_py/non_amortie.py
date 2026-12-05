# import matplotlib.pyplot as plt
# import numpy as np
# from matplotlib.animation import FuncAnimation
# from pathlib import Path

# # Le régime non amorti vérifie x'' + w0**2 * x = 0. w0 doit être
# # strictement positif pour définir une pulsation et une période.
# w0 = 3.0
# x0 = 3.5
# v0 = -4.5

# if not w0 > 0.0:
#     raise ValueError("La pulsation propre w0 doit être positive.")

# # La solution issue des conditions initiales s'écrit aussi sous la forme
# # C*cos(w0*t + phi). Les coordonnées du cosinus et du sinus donnent
# # C*cos(phi) = x0 et -C*sin(phi) = v0/w0 : atan2 conserve le bon quadrant.
# terme_sin = v0 / w0
# C = np.hypot(x0, terme_sin)
# phi = np.arctan2(-terme_sin, x0)

# # Quatre périodes rendent plusieurs oscillations visibles sans prolonger
# # inutilement le tracé. Un échantillonnage dense donne une courbe régulière.
# periode = 2.0 * np.pi / w0
# t_max = 4.0 * periode
# t = np.linspace(0.0, t_max, 10000)
# x = x0 * np.cos(w0 * t) + terme_sin * np.sin(w0 * t)

# # Les limites fixes gardent la même échelle pendant l'animation. Les deux
# # lignes pointillées montrent l'amplitude constante du régime non amorti.
# fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
# ax.set_xlim(0.0, t_max)
# ax.set_ylim(-1.15 * C, 1.15 * C)
# ax.axhline(0.0, color="black", linewidth=0.8)
# ax.axhline(
#     C,
#     color="#d62728",
#     linestyle="--",
#     linewidth=1.1,
#     label=rf"Amplitude constante $\pm C$ ($C={C:.2f}$)",
# )
# ax.axhline(-C, color="#d62728", linestyle="--", linewidth=1.1)
# ax.set_title(
#     rf"Oscillateur non amorti ($\omega_0={w0}$, $x_0={x0}$, "
#     rf"$\dot{{x}}_0={v0}$, $\phi={phi:.2f}$ rad)"
# )
# ax.set_xlabel("Temps $t$ (s)")
# ax.set_ylabel("Position $x(t)$")
# ax.grid(True, linestyle=":", alpha=0.5)

# # La courbe et le marqueur commencent vides ; update() révèle ensuite le signal
# # jusqu'à l'instant courant, sans recréer les objets graphiques à chaque image.
# (ligne_x,) = ax.plot(
#     [],
#     [],
#     color="#1f77b4",
#     linewidth=2.2,
#     label=r"$x(t) = C\cos(\omega_0 t + \phi)$",
# )
# (point_x,) = ax.plot([], [], marker="o", markersize=6, color="#0b3c5d")
# ax.legend(loc="upper right")

# # Chaque image avance dans la série pré-calculée. La borne len(t) inclut
# # l'échantillon final ; les indices restent valides pour les tranches et le point.
# nb_frames = 90
# indices = np.linspace(1, len(t), nb_frames, dtype=int)


# def init():
#     # Réinitialiser les artistes garantit que l'animation repart d'une figure vide.
#     ligne_x.set_data([], [])
#     point_x.set_data([], [])
#     return ligne_x, point_x


# def update(frame_idx):
#     # Les tranches sont des vues des tableaux NumPy : elles évitent de recalculer
#     # la solution ou de copier les données à chaque image.
#     idx = indices[frame_idx]
#     ligne_x.set_data(t[:idx], x[:idx])
#     point_x.set_data([t[idx - 1]], [x[idx - 1]])
#     return ligne_x, point_x


# # blit redessine uniquement la courbe et le marqueur retournés par update(),
# # ce qui évite de redessiner les axes et la grille à chaque image.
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
from pathlib import Path

# Le régime non amorti vérifie x'' + w0**2 * x = 0. w0 doit être
# strictement positif pour définir une pulsation et une période.
w0 = 3.0
x0 = 3.5
v0 = -4.5

if not w0 > 0.0:
    raise ValueError("La pulsation propre w0 doit être positive.")

# La solution issue des conditions initiales s'écrit aussi sous la forme
# C*cos(w0*t + phi). Les coordonnées du cosinus et du sinus donnent
# C*cos(phi) = x0 et -C*sin(phi) = v0/w0 : atan2 conserve le bon quadrant.
terme_sin = v0 / w0
C = np.hypot(x0, terme_sin)
phi = np.arctan2(-terme_sin, x0)

# Quatre périodes rendent plusieurs oscillations visibles sans prolonger
# inutilement le tracé. Un échantillonnage dense donne une courbe régulière.
periode = 2.0 * np.pi / w0
t_max = 4.0 * periode
t = np.linspace(0.0, t_max, 10000)
x = x0 * np.cos(w0 * t) + terme_sin * np.sin(w0 * t)

# Les limites fixes gardent la même échelle pendant l'animation. Les deux
# lignes pointillées montrent l'amplitude constante du régime non amorti.
fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
ax.set_xlim(0.0, t_max)
ax.set_ylim(-1.15 * C, 1.15 * C)
ax.axhline(0.0, color="black", linewidth=0.8)
ax.axhline(
    C,
    color="#d62728",
    linestyle="--",
    linewidth=1.1,
    label=rf"Amplitude constante $\pm C$ ($C={C:.2f}$)",
)
ax.axhline(-C, color="#d62728", linestyle="--", linewidth=1.1)
ax.set_title(
    rf"Oscillateur non amorti ($\omega_0={w0}$, $x_0={x0}$, "
    rf"$\dot{{x}}_0={v0}$, $\phi={phi:.2f}$ rad)"
)
ax.set_xlabel("Temps $t$ (s)")
ax.set_ylabel("Position $x(t)$")
ax.grid(True, linestyle=":", alpha=0.5)

# La courbe et le marqueur commencent vides ; update() révèle ensuite le signal
# jusqu'à l'instant courant, sans recréer les objets graphiques à chaque image.
(ligne_x,) = ax.plot(
    [],
    [],
    color="#1f77b4",
    linewidth=2.2,
    label=r"$x(t) = C\cos(\omega_0 t + \phi)$",
)
(point_x,) = ax.plot([], [], marker="o", markersize=6, color="#0b3c5d")
ax.legend(loc="upper right")

# Exportation PNG de l'état final complet avant de lancer l'animation
ligne_x.set_data(t, x)
point_x.set_data([t[-1]], [x[-1]])
fichier_png = Path(f"oscillateur_non_amorti_w0{w0}_C{C:.2f}.png")
fig.savefig(fichier_png, dpi=300)
print(f"Graphique exporté vers : {fichier_png}")

# Chaque image avance dans la série pré-calculée. La borne len(t) inclut
# l'échantillon final ; les indices restent valides pour les tranches et le point.
nb_frames = 90
indices = np.linspace(1, len(t), nb_frames, dtype=int)


def init():
    # Réinitialiser les artistes garantit que l'animation repart d'une figure vide.
    ligne_x.set_data([], [])
    point_x.set_data([], [])
    return ligne_x, point_x


def update(frame_idx):
    # Les tranches sont des vues des tableaux NumPy : elles évitent de recalculer
    # la solution ou de copier les données à chaque image.
    idx = indices[frame_idx]
    ligne_x.set_data(t[:idx], x[:idx])
    point_x.set_data([t[idx - 1]], [x[idx - 1]])
    return ligne_x, point_x


# blit redessine uniquement la courbe et le marqueur retournés par update(),
# ce qui évite de redessiner les axes et la grille à chaque image.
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