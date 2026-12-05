# NumPy sert aux calculs vectorisés sur tout l'axe du temps ; Matplotlib
# dessine les courbes et met à jour leurs données au fil de l'animation.
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from pathlib import Path


C = 2.0
w0 = 10.0
rho = 0.1
phi = -np.pi / 4


if not 0.0 <= rho < 1.0:
    raise ValueError("Le facteur d'amortissement doit être compris entre 0 et 1.")

wa = w0 * np.sqrt(1.0 - rho**2)

t_max = (10.0 / (rho * w0)) if rho > 0 else 100.0
t = np.linspace(0.0, t_max, 10000)

# L'enveloppe décroît exponentiellement ; le cosinus fait osciller la
# position à l'intérieur de cette enveloppe.
enveloppe = C * np.exp(-rho * w0 * t)
x = enveloppe * np.cos(wa * t + phi)

# Choix de la police pour les textes de la figure. Matplotlib utilisera
# sa police de remplacement si Constantia n'est pas installée.
plt.rcParams["font.family"] = "Constantia"

# L'espace réservé par constrained_layout évite que les titres et les axes
# soient coupés lorsque la fenêtre est affichée.
fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)

# Les limites restent fixes pendant l'animation afin que l'échelle ne saute
# pas ; la ligne horizontale sert de repère pour les positions positives/négatives.
ax.set_xlim(0.0, t_max)
ax.set_ylim(-1.1 * C, 1.1 * C)
ax.axhline(0.0, color="black", linewidth=0.8)
ax.set_title("Oscillateur harmonique amorti (tracé progressif)")
ax.set_xlabel("Temps $t$ (s)")
ax.set_ylabel("Position $x(t)$")
ax.grid(True, linestyle=":", alpha=0.5)

# Les artistes sont créés vides : update() leur fournit les portions de
# données à afficher à chaque image. Les deux enveloppes bornent le signal.
(ligne_x,) = ax.plot(
    [],
    [],
    color="#1f77b4",
    linewidth=2.0,
    label=r"$x(t) = [C\cos(\omega_a t + \phi)]e^{-\rho\omega_0 t}$",
)
(ligne_env_pos,) = ax.plot(
    [],
    [],
    color="#d62728",
    linestyle="--",
    linewidth=1.2,
    label=r"Enveloppe $\pm C e^{-\rho\omega_0 t}$",
)
# L'enveloppe inférieure n'a pas besoin d'une seconde entrée de légende.
(ligne_env_neg,) = ax.plot([], [], color="#f71606", linestyle="--", linewidth=1.2)
# Ce marqueur indique le point atteint par le tracé progressif.
(point_courant,) = ax.plot([], [], marker="o", markersize=6, color="#0b3c5d")

ax.legend(loc="upper right")

# 250 images donnent une progression lisible sans traiter les 10 000 points
# comme autant d'images. Chaque indice associe une image à une portion du signal.
nb_frames = 250
indices = np.linspace(1, len(t) - 1, nb_frames, dtype=int)


def init():
    # Matplotlib appelle init_func au démarrage ; partir de données vides
    # garantit que l'animation commence sans courbe ni marqueur résiduel.
    ligne_x.set_data([], [])
    ligne_env_pos.set_data([], [])
    ligne_env_neg.set_data([], [])
    point_courant.set_data([], [])
    # Avec blit=True, retourner les artistes modifiés permet à Matplotlib
    # de ne redessiner que ces éléments plutôt que toute la figure.
    return ligne_x, ligne_env_pos, ligne_env_neg, point_courant


def update(frame_idx):
    # L'indice choisi détermine la portion déjà révélée. Le point final utilise
    # idx - 1, car les tranches Python s'arrêtent juste avant leur borne droite.
    idx = indices[frame_idx]
    t_sub = t[:idx]
    x_sub = x[:idx]
    env_sub = enveloppe[:idx]

    # Met à jour le signal, ses deux enveloppes et le marqueur de progression.
    ligne_x.set_data(t_sub, x_sub)
    ligne_env_pos.set_data(t_sub, env_sub)
    ligne_env_neg.set_data(t_sub, -env_sub)
    point_courant.set_data([t[idx - 1]], [x[idx - 1]])
    return ligne_x, ligne_env_pos, ligne_env_neg, point_courant


# interval est le délai demandé entre deux images ; repeat=False laisse
# l'animation s'arrêter à la dernière image. La variable anim est conservée
# pour empêcher sa collecte avant l'affichage.
anim = FuncAnimation(
    fig,
    update,
    frames=nb_frames,
    init_func=init,
    interval=15,
    blit=True,
    repeat=False,
)

# Export PNG de la courbe complète (placé après FuncAnimation et avant plt.show()).
dossier_resultats = Path(__file__).resolve().parent / "resultats"
dossier_resultats.mkdir(parents=True, exist_ok=True)
chemin_png = dossier_resultats / "oscillation_sous_amortie.png"

fig_export, ax_export = plt.subplots(figsize=(9, 5), constrained_layout=True)
ax_export.set_xlim(0.0, t_max)
ax_export.set_ylim(-1.1 * C, 1.1 * C)
ax_export.axhline(0.0, color="black", linewidth=0.8)
ax_export.set_title("Oscillateur harmonique amorti")
ax_export.set_xlabel("Temps $t$ (s)")
ax_export.set_ylabel("Position $x(t)$")
ax_export.grid(True, linestyle=":", alpha=0.5)

ax_export.plot(
    t,
    x,
    color="#1f77b4",
    linewidth=2.0,
    label=r"$x(t) = [C\cos(\omega_a t + \phi)]e^{-\rho\omega_0 t}$",
)
ax_export.plot(
    t,
    enveloppe,
    color="#d62728",
    linestyle="--",
    linewidth=1.2,
    label=r"Enveloppe $\pm C e^{-\rho\omega_0 t}$",
)
ax_export.plot(t, -enveloppe, color="#f71606", linestyle="--", linewidth=1.2)
ax_export.legend(loc="upper right")

fig_export.savefig(chemin_png, dpi=300)
plt.close(fig_export)  # Ferme la figure d'export en mémoire sans l'afficher


anim = FuncAnimation(
    fig,
    update,
    frames=nb_frames,
    init_func=init,
    interval=15,
    blit=True,
    repeat=False,
)

# Affiche la fenêtre interactive.
plt.show()