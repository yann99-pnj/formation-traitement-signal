"""Leçon IIR : Butterworth, temps réel ou sans retard."""
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt, sosfreqz

FE, FC = 1000, 50
for ordre in (1, 2, 4):
    sos = butter(ordre, FC, fs=FE, output="sos")
    _, H = sosfreqz(sos, worN=[50, 100, 200], fs=FE)
    print(f"ordre {ordre} : " + "  ".join(f"{f} Hz {20 * np.log10(abs(h)):6.1f} dB" for f, h in zip((50, 100, 200), H))
          + f"   {len(sos) * 5} multiplications par échantillon")

sos = butter(2, FC, fs=FE, output="sos")
print("coefficients b :", np.round(sos[0, :3], 6), " a :", np.round(sos[0, 3:], 6))

t = np.arange(2000) / FE
propre = np.sin(2 * np.pi * 10 * t)
x = propre + 0.5 * np.random.default_rng(1).normal(size=t.size)
for nom, y in (("brut", x), ("sosfilt (temps réel)", sosfilt(sos, x)), ("sosfiltfilt (différé)", sosfiltfilt(sos, x))):
    print(f"{nom:22s} erreur rms {np.sqrt(np.mean((y - propre)[200:-200]**2)):.3f}")
