"""Projet 1 : trouver un défaut de roulement dans une vibration, par analyse d'enveloppe."""
import numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert

FE, DUREE = 20_000, 2.0
ROTATION = 25.0                                        # tours par seconde (1500 tr/min)
# Géométrie du roulement : 9 billes, rapport diamètre bille / diamètre moyen = 0,2, contact droit
N_BILLES, RAPPORT = 9, 0.2
F_EXT = N_BILLES / 2 * ROTATION * (1 - RAPPORT)        # défaut sur la bague extérieure
F_INT = N_BILLES / 2 * ROTATION * (1 + RAPPORT)        # défaut sur la bague intérieure

def vibration(defaut, graine=0):
    rng = np.random.default_rng(graine)
    t = np.arange(int(FE * DUREE)) / FE
    x = 1.0 * np.sin(2 * np.pi * ROTATION * t) + 0.4 * np.sin(2 * np.pi * 2 * ROTATION * t)   # balourd
    x += rng.normal(0, 0.3, t.size)
    if defaut:
        for tc in np.arange(0, DUREE, 1 / F_EXT):      # chaque choc fait sonner la carcasse à 4 kHz
            i = int((tc + rng.normal(0, 1e-5)) * FE)
            tau = np.arange(min(200, t.size - i)) / FE
            if i >= 0: x[i:i + tau.size] += 1.0 * np.exp(-tau * 1500) * np.sin(2 * np.pi * 4000 * tau)
    return x

def spectre(x):
    w = np.hanning(x.size)
    return np.fft.rfftfreq(x.size, 1 / FE), 2 * np.abs(np.fft.rfft((x - x.mean()) * w)) / w.sum()

def enveloppe(x):
    sos = butter(4, [3000, 5000], "bandpass", fs=FE, output="sos")     # autour de la résonance
    return np.abs(hilbert(sosfiltfilt(sos, x)))

def emergence(f, A, f0):
    """Hauteur de la raie f0 par rapport au bruit voisin."""
    raie = A[np.abs(f - f0) < 1.5].max()
    voisin = np.median(A[(np.abs(f - f0) > 3) & (np.abs(f - f0) < 20)])
    return raie / voisin

if __name__ == "__main__":
    print(f"fréquence attendue : bague extérieure {F_EXT:.0f} Hz, intérieure {F_INT:.0f} Hz")
    for nom, d in (("sain", False), ("défaut", True)):
        x = vibration(d)
        f, A = spectre(x)
        fe, Ae = spectre(enveloppe(x))
        print(f"{nom:7s} rms {x.std():.2f}   spectre direct à {F_EXT:.0f} Hz : x{emergence(f, A, F_EXT):.1f}   "
              f"enveloppe : ext x{emergence(fe, Ae, F_EXT):.1f}, int x{emergence(fe, Ae, F_INT):.1f}")
