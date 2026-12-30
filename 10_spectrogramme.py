"""Leçon Temps-fréquence : un moteur qui accélère, vu par morceaux."""
import numpy as np
from scipy.signal import chirp, spectrogram

FE = 2000
t = np.arange(4 * FE) / FE
x = chirp(t, 50, 4, 450) + 0.3 * np.random.default_rng(0).normal(size=t.size)
for n in (128, 512, 4096):
    f, tt, S = spectrogram(x, FE, "hann", nperseg=n, noverlap=n // 2)
    crete = f[S.argmax(axis=0)]
    vrai = 50 + 100 * tt
    print(f"fenêtre {n:4d} points : durée {n / FE * 1000:4.0f} ms, pas {FE / n:5.1f} Hz, "
          f"erreur moyenne {np.abs(crete - vrai).mean():5.1f} Hz")
