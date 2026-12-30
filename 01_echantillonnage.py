"""Leçon Échantillonnage : un signal trop rapide se déguise en signal lent."""
import numpy as np

FE = 10.0                                    # échantillons par seconde
t = np.arange(8) / FE
print("cos à 1 Hz  :", np.round(np.cos(2 * np.pi * 1 * t), 2))
print("cos à 9 Hz  :", np.round(np.cos(2 * np.pi * 9 * t), 2))
print("cos à 11 Hz :", np.round(np.cos(2 * np.pi * 11 * t), 2))

def frequence_vue(f, fe):
    """Replie f dans l'intervalle 0 .. fe/2."""
    return abs(f - fe * round(f / fe))

for f in (3, 7, 9, 23):
    print(f"{f:2d} Hz échantillonné à {FE:.0f} Hz apparaît à {frequence_vue(f, FE):.0f} Hz")
