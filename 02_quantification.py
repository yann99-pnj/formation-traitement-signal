"""Leçon Quantification : mesurer le bruit ajouté par un convertisseur."""
import numpy as np

t = np.arange(100_000) / 100_000
x = 0.999 * np.sin(2 * np.pi * 997 * t)               # pleine échelle : -1 à +1
for bits in (4, 8, 10, 12, 16):
    q = 2 / 2**bits                                   # pas de quantification
    xq = np.round(x / q) * q
    snr = 10 * np.log10(np.mean(x**2) / np.mean((xq - x)**2))
    print(f"{bits:2d} bits  pas {q:.6f}  SNR mesuré {snr:5.1f} dB   règle 6,02N+1,76 : {6.02 * bits + 1.76:5.1f} dB")
