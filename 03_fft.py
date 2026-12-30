"""Leçon FFT : retrouver des fréquences et leurs vraies amplitudes."""
import numpy as np

FE, N = 1000, 1000                                    # 1 seconde de signal
t = np.arange(N) / FE
rng = np.random.default_rng(0)
x = 0.5 + 2.0 * np.sin(2 * np.pi * 50 * t) + 0.7 * np.sin(2 * np.pi * 120 * t) + rng.normal(0, 1, N)

X = np.fft.rfft(x)                                    # signal réel : moitié utile seulement
f = np.fft.rfftfreq(N, 1 / FE)
A = np.abs(X) / N
A[1:-1] *= 2                                          # l'autre moitié de l'énergie

print(f"résolution : {f[1]:.1f} Hz   fréquence maximale : {f[-1]:.0f} Hz")
for k in np.argsort(A)[::-1][:5]:
    print(f"{f[k]:5.0f} Hz   amplitude {A[k]:.2f}")
