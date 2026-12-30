"""Leçon Fenêtres : une petite raie cachée à côté d'une grande."""
import numpy as np
from scipy.signal import get_window

FE, N = 1000, 1000
t = np.arange(N) / FE
x = np.sin(2 * np.pi * 100.5 * t) + 0.01 * np.sin(2 * np.pi * 130 * t)   # rapport 1/100 : -40 dB

f = np.fft.rfftfreq(N, 1 / FE)
for nom in ("boxcar", "hann", "blackman"):
    w = get_window(nom, N)
    A = 2 * np.abs(np.fft.rfft(x * w)) / w.sum()      # division par la somme de la fenêtre
    dB = 20 * np.log10(A)
    fond = np.median(dB[122:128])                     # fuite juste à côté de la petite raie
    print(f"{nom:9s} pic {dB.max():6.2f} dB   raie à 130 Hz {dB[130]:6.1f} dB   fuite autour {fond:6.1f} dB")
