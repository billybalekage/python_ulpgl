import numpy as np
import matplotlib.pyplot as plt


# Donnees du probleme en unite s SI

L = 0.500                       # longeur selon Ox (m)
l = 0.100                       # longeur selon Oy (m)
m = 15.0                        # masse (kg)
g = 9.81                        # acceleration de la pesanteur (m/s^2)
N = 100                         # Vitesse de rotation (tr/min)

omega = 2 * np.pi * N / 60.0    # vitesse angulaire (rad/s)
a = np.sqrt(L**2 + l**2)        # longeur de la diagonale O' O'' (m)
b = L / 2.0                     # longeur de la demi-diagonale O' O'' (m)
phi = np.arctan(l / L)          # angle de la diagonale O' O'' (rad)

# 1. Tenseur d'inertie dans Oxyz
I_xx = (1/12) * m * l**2
I_yy = (1/12) * m * L**2
I_zz = I_xx + I_yy

I_Oxyz = np.array([
    [I_xx, 0.0, 0.0],
    [0, I_yy, 0.0],
    [0.0, 0.0, I_zz]
])

print(" 1. Tenseur d'inertie dans Oxyz :")
print(I_Oxyz, "\n")

# 2. Tenseur d'inertie dans OXYZ (Variable tensorielle)
# Matrice de passage P de Oxyz vers OXYZ
P = np.array([
    [np.cos(phi),   -np.sin(phi),   0.0],
    [np.sin(phi),   np.cos(phi),    0.0],
    [0.0,           0.0,            1.0]
])

# Loi de varience tensorielle : I_OXYZ = P * I_Oxyz * P^T
I_OXYZ = P.T @ I_Oxyz @ P

I_XX = I_OXYZ[0, 0]
I_YY = I_OXYZ[1, 1]
I_ZZ = I_OXYZ[2, 2]

I_XY = I_OXYZ[0, 1]

print(" 2. Tenseur d'inertie dans OXYZ :")
print(I_OXYZ, "\n")
print(f"I_XX = {I_XX:.6f} kg.m^2")
print(f"I_YY = {I_YY:.6f} kg.m^2")
print(f"I_ZZ = {I_ZZ:.6f} kg.m^2")
print(f"I_XY = {I_XY:.6f} kg.m^2")

# 3. Evolition des efforts aux palliers (t in [0, 1 s])
t = np.linspace(0, 1, 2000) # 2000 points sur l'interval [0, 1] s
F_dyn_amp = (I_XY * omega**2) / a
F_stat = (m * g) / 2.0

F_01_h = F_dyn_amp * np.cos(omega * t)
F_02_h = -F_dyn_amp * np.cos(omega * t)

F_01_v = F_stat + F_dyn_amp * np.sin(omega * t)
F_02_v = F_stat - F_dyn_amp * np.sin(omega * t)

print(f"Amplitude dynamique (I_XY * omega^2 / L ) = { F_dyn_amp:.2f} N")
print(f"Charge statique par pallier (m*g/2) = { F_stat:.3f} N")

# 4. Trace des graphe
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11,8), sharex=True)

# Graphe des efforts horizontales
ax1.plot(t, F_01_h, label=r"$F_{O'h}(t)$", color="tab:blue", linewidth=1.2)
ax1.plot(t, F_02_h, label=r"$F_{O''h}(t)$", color="tab:orange", linestyle="--", linewidth=1.2)
ax1.set_title("Evolution des efforts horizontales $O'$ et $O''$ pendant 1 s", fontsize=12, fontweight="bold")
ax1.set_ylabel("Effort horizontal (N)", fontsize=11)
ax1.grid(True, linestyle=":", alpha=0.7)
ax1.legend(loc="upper right")

# Efforts verticaux
ax2.plot(t, F_01_v, label=r"$F_{O'v}(t)$", color="tab:green", linewidth=1.2)
ax2.plot(t, F_02_v, label=r"$F_{O''v}(t)$", color="tab:red", linestyle="--", linewidth=1.2)
ax2.axhline(F_stat, color="black", linestyle="-.", linewidth=0.9, label=f"Poids/2 = {F_stat:.2f} N")
ax2.set_title("Evolution des efforts verticaux $O'$ et $O''$ pendant 1 s", fontsize=12, fontweight="bold")
ax2.set_xlabel(" Temps t (s)", fontsize=11)
ax2.set_ylabel("Effors vertical (N)", fontsize=11)
ax2.grid(True, linestyle=":", alpha=0.7)
ax2.legend(loc="upper right")

plt.tight_layout()
plt.savefig("Evolution_des_efforts.png", dpi=300)
plt.show()