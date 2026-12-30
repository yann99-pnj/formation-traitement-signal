"""Leçon Bruit : ce que gagne une moyenne, et ce qu'elle ne gagne pas."""
import numpy as np

rng = np.random.default_rng(3)
vrai = 1.0
print("  N   bruit blanc   bruit + biais 0,1")
for n in (1, 4, 16, 64, 256):
    essais = vrai + rng.normal(0, 0.5, (20_000, n))
    m = essais.mean(axis=1)
    rms = lambda e: np.sqrt(np.mean((e - vrai)**2))
    print(f"{n:4d}   {rms(m):.3f}         {rms(m + 0.1):.3f}")

x = np.full(200, 5.0) + rng.normal(0, 0.05, 200)
x[::25] = 40.0                                         # un capteur qui donne des valeurs folles
med = np.array([np.median(x[max(0, i - 4):i + 1]) for i in range(200)])
moy = np.array([np.mean(x[max(0, i - 4):i + 1]) for i in range(200)])
print(f"pire erreur avec pics : moyenne {np.abs(moy - 5)[5:].max():.2f}   médiane {np.abs(med - 5)[5:].max():.2f}")
