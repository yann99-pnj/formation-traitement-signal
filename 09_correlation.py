"""Leçon Corrélation : mesurer une distance par écho, noyé dans le bruit."""
import numpy as np
from scipy.signal import chirp, correlate

FE, C = 200_000, 343.0                                 # Hz, vitesse du son (m/s) à 20 °C
t = np.arange(int(0.005 * FE)) / FE
emis = chirp(t, 35_000, t[-1], 45_000) * np.hanning(t.size)

distance = 1.70
retard = int(round(2 * distance / C * FE))
rng = np.random.default_rng(5)
recu = rng.normal(0, 0.3, int(0.03 * FE))
recu[retard:retard + t.size] += 0.2 * emis             # écho plus faible que le bruit

snr = 10 * np.log10(np.mean((0.2 * emis)**2) / 0.3**2)
R = correlate(recu, emis, mode="valid")
pic = np.abs(R).argmax()
print(f"rapport signal sur bruit : {snr:.1f} dB")
print(f"retard trouvé : {pic / FE * 1000:.3f} ms   distance : {pic / FE * C / 2:.3f} m   (vraie : {distance} m)")
print(f"pic / bruit de la corrélation : {np.abs(R)[pic] / np.std(np.delete(R, slice(pic - 300, pic + 300))):.1f}")
