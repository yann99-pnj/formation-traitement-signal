"""Leçon FIR : passe-bas à 50 Hz, calculé par la méthode de la fenêtre."""
import numpy as np
from scipy.signal import firwin, freqz, lfilter

FE, FC, M = 1000, 50, 101
n = np.arange(M) - (M - 1) / 2
h = 2 * FC / FE * np.sinc(2 * FC / FE * n) * np.hamming(M)      # sinus cardinal x fenêtre
h /= h.sum()                                                    # gain 1 à 0 Hz
print("écart maximal avec firwin :", f"{np.abs(h - firwin(M, FC, fs=FE)).max():.1e}")

for f in (0, 20, 50, 70, 100, 200):
    _, H = freqz(h, worN=[f], fs=FE)
    print(f"{f:3d} Hz   gain {20 * np.log10(abs(H[0])):7.1f} dB")
print(f"retard : {(M - 1) / 2 / FE * 1000:.0f} ms, le même à toutes les fréquences")

t = np.arange(2000) / FE
y = lfilter(h, 1, np.sin(2 * np.pi * 10 * t) + np.sin(2 * np.pi * 200 * t))
attendu = np.sin(2 * np.pi * 10 * (t - (M - 1) / 2 / FE))
print(f"erreur après filtrage : {np.abs(y - attendu)[200:].max():.3f}")
