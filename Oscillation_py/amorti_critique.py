# import matplotlib.pyplot as plt
# import numpy as np
# from matplotlib.animation import FuncAnimation

# # Pour un amortissement critique (rho = 1), l'équation du mouvement est
# # x'' + 2*w0*x' + w0**2*x = 0. La pulsation doit être positive.
# w0 = 2.5
# x0 = 4.0
# v0 = -6.0

# if not w0 > 0.0:
#     raise ValueError("La pulsation propre w0 doit être positive.")

# # La solution critique est (x0 + B*t)*exp(-w0*t). Sa dérivée donne la vitesse ;
# # B est fixé par la condition initiale x'(0) = v0.
# B = v0 + w0 * x0

# # Dix constantes de temps amènent le facteur exponentiel à exp(-10), proche
# # de zéro. Les tableaux x et v sont pré-calculés afin que l'animation ne fasse
# # que révéler les valeurs, plutôt que recalculer les exponentielles par image.
# t_max = 10.0 / w0
# t = np.linspace(0.0, t_max, 10000)
# x = (x0 + B * t) * np.exp(-w0 * t)
# v = (v0 - w0 * B * t) * np.exp(-w0 * t)

# # Position et vitesse sont affichées ensemble pour comparer leur évolution ;
# # leurs unités diffèrent, d'où une échelle verticale commune descriptive.
# fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
# y_min = min(np.min(x), np.min(v))
# y_max = max(np.max(x), np.max(v))
# marge = 0.12 * max(abs(y_min), abs(y_max), 1.0)

# ax.set_xlim(0.0, t_max)
# ax.set_ylim(y_min - marge, y_max + marge)
# ax.axhline(0.0, color="black", linewidth=0.8)
# ax.set_title(
#     rf"Oscillateur amorti critique "
#     rf"($\rho=1$, $\omega_0={w0}$, $x_0={x0}$, $\dot{{x}}_0={v0}$)"
# )
# ax.set_xlabel("Temps $t$ (s)")
# ax.set_ylabel("Position $x(t)$ et vitesse $v(t)$")
# ax.grid(True, linestyle=":", alpha=0.5)

# # Les artistes sont créés une seule fois, puis mis à jour à chaque image.
# # Le point mobile suit la position x(t), tandis que les deux courbes montrent
# # simultanément la position et sa dérivée temporelle, la vitesse.
# (ligne_x,) = ax.plot(
#     [],
#     [],
#     color="#1f77b4",
#     linewidth=2.2,
#     label=r"$x(t) = [x_0 + (\dot{x}_0 + \omega_0 x_0)t]e^{-\omega_0 t}$",
# )
# (ligne_v,) = ax.plot(
#     [],
#     [],
#     color="#ff7f0e",
#     linestyle="--",
#     linewidth=1.6,
#     label=r"$v(t) = \dot{x}(t)$",
# )
# (point_x,) = ax.plot([], [], marker="o", markersize=6, color="#0b3c5d")
# ax.legend(loc="upper right")

# # Les 90 images donnent une progression lisible. L'indice final vaut len(t)
# # pour inclure aussi le dernier échantillon de l'intervalle de temps.
# nb_frames = 90
# indices = np.linspace(1, len(t), nb_frames, dtype=int)


# def init():
#     # L'initialisation vide tous les objets animés avant le premier dessin.
#     ligne_x.set_data([], [])
#     ligne_v.set_data([], [])
#     point_x.set_data([], [])
#     return ligne_x, ligne_v, point_x


# def update(frame_idx):
#     # On dévoile le même intervalle de temps sur les deux courbes. Les tranches
#     # NumPy sont des vues et ne dupliquent pas les données.
#     idx = indices[frame_idx]
#     ligne_x.set_data(t[:idx], x[:idx])
#     ligne_v.set_data(t[:idx], v[:idx])
#     point_x.set_data([t[idx - 1]], [x[idx - 1]])
#     return ligne_x, ligne_v, point_x


# # blit limite le rafraîchissement aux trois artistes animés ; les axes, titres
# # et grille, qui ne changent pas, ne sont donc pas redessinés à chaque image.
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

# Pour un amortissement critique (rho = 1), l'équation du mouvement est
# x'' + 2*w0*x' + w0**2*x = 0. La pulsation doit être positive.
w0 = 2.5
x0 = 4.0
v0 = -6.0

if not w0 > 0.0:
    raise ValueError("La pulsation propre w0 doit être positive.")

# La solution critique est (x0 + B*t)*exp(-w0*t). Sa dérivée donne la vitesse ;
# B est fixé par la condition initiale x'(0) = v0.
B = v0 + w0 * x0

# Dix constantes de temps amènent le facteur exponentiel à exp(-10), proche
# de zéro. Les tableaux x et v sont pré-calculés afin que l'animation ne fasse
# que révéler les valeurs, plutôt que recalculer les exponentielles par image.
t_max = 10.0 / w0
t = np.linspace(0.0, t_max, 10000)
x = (x0 + B * t) * np.exp(-w0 * t)
v = (v0 - w0 * B * t) * np.exp(-w0 * t)

# Position et vitesse sont affichées ensemble pour comparer leur évolution ;
# leurs unités diffèrent, d'où une échelle verticale commune descriptive.
fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
y_min = min(np.min(x), np.min(v))
y_max = max(np.max(x), np.max(v))
marge = 0.12 * max(abs(y_min), abs(y_max), 1.0)

ax.set_xlim(0.0, t_max)
ax.set_ylim(y_min - marge, y_max + marge)
ax.axhline(0.0, color="black", linewidth=0.8)
ax.set_title(
    rf"Oscillateur amorti critique "
    rf"($\rho=1$, $\omega_0={w0}$, $x_0={x0}$, $\dot{{x}}_0={v0}$)"
)
ax.set_xlabel("Temps $t$ (s)")
ax.set_ylabel("Position $x(t)$ et vitesse $v(t)$")
ax.grid(True, linestyle=":", alpha=0.5)

# Les artistes sont créés une seule fois, puis mis à jour à chaque image.
# Le point mobile suit la position x(t), tandis que les deux courbes montrent
# simultanément la position et sa dérivée temporelle, la vitesse.
(ligne_x,) = ax.plot(
    [],
    [],
    color="#1f77b4",
    linewidth=2.2,
    label=r"$x(t) = [x_0 + (\dot{x}_0 + \omega_0 x_0)t]e^{-\omega_0 t}$",
)
(ligne_v,) = ax.plot(
    [],
    [],
    color="#ff7f0e",
    linestyle="--",
    linewidth=1.6,
    label=r"$v(t) = \dot{x}(t)$",
)
(point_x,) = ax.plot([], [], marker="o", markersize=6, color="#0b3c5d")
ax.legend(loc="upper right")

# Exportation PNG de l'état final complet avant de lancer l'animation
ligne_x.set_data(t, x)
ligne_v.set_data(t, v)
point_x.set_data([t[-1]], [x[-1]])
fichier_png = f"oscillateur_critique_w0{w0}_x0{x0}_v0{v0}.png"
fig.savefig(fichier_png, dpi=300)
print(f"Graphique exporté vers : {fichier_png}")

# Les 90 images donnent une progression lisible. L'indice final vaut len(t)
# pour inclure aussi le dernier échantillon de l'intervalle de temps.
nb_frames = 90
indices = np.linspace(1, len(t), nb_frames, dtype=int)


def init():
    # L'initialisation vide tous les objets animés avant le premier dessin.
    ligne_x.set_data([], [])
    ligne_v.set_data([], [])
    point_x.set_data([], [])
    return ligne_x, ligne_v, point_x


def update(frame_idx):
    # On dévoile le même intervalle de temps sur les deux courbes. Les tranches
    # NumPy sont des vues et ne dupliquent pas les données.
    idx = indices[frame_idx]
    ligne_x.set_data(t[:idx], x[:idx])
    ligne_v.set_data(t[:idx], v[:idx])
    point_x.set_data([t[idx - 1]], [x[idx - 1]])
    return ligne_x, ligne_v, point_x


# blit limite le rafraîchissement aux trois artistes animés ; les axes, titres
# et grille, qui ne changent pas, ne sont donc pas redessinés à chaque image.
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