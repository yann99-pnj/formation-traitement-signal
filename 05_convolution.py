"""Leçon Convolution : la moyenne glissante, à la main puis avec NumPy."""
import numpy as np

x = np.array([0, 0, 0, 6, 0, 0, 3, 3, 3, 3], float)
h = np.ones(3) / 3

y = np.zeros(len(x))
for n in range(len(x)):
    for k in range(len(h)):
        if n - k >= 0:
            y[n] += h[k] * x[n - k]                   # poids x échantillon passé
print("entrée :", x)
print("sortie :", y)
print("identique à np.convolve :", np.allclose(y, np.convolve(x, h)[:len(x)]))
