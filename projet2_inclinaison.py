"""Projet 2 : angle d'inclinaison d'un robot, filtre complémentaire sur une IMU simulée."""
import numpy as np

FE, DT = 100, 0.01
rng = np.random.default_rng(1)
t = np.arange(0, 60, DT)
angle = 15 * np.sin(2 * np.pi * 0.2 * t) + 5 * np.sin(2 * np.pi * 0.9 * t)       # degrés
vitesse = np.gradient(angle, DT)

gyro = vitesse + 1.5 + rng.normal(0, 0.3, t.size)                 # biais de 1,5 deg/s
secousses = 4 * np.sin(2 * np.pi * 12 * t)                        # moteurs, en degrés équivalents
accel = angle + secousses + rng.normal(0, 2, t.size)              # atan2(ax, az), bruité

def complementaire(tau):
    a = tau / (tau + DT)
    est = np.zeros(t.size); est[0] = accel[0]
    for k in range(1, t.size):
        est[k] = a * (est[k - 1] + gyro[k] * DT) + (1 - a) * accel[k]
    return est

rms = lambda e: np.sqrt(np.mean(e[500:]**2))
integre = accel[0] + np.cumsum(gyro) * DT
print(f"gyromètre intégré seul : erreur {rms(integre - angle):5.1f} deg (dérive de {1.5 * 60:.0f} deg par minute)")
print(f"accéléromètre seul     : erreur {rms(accel - angle):5.1f} deg")
for tau in (0.05, 0.2, 0.5, 2, 10):
    print(f"complémentaire tau={tau:<5} : erreur {rms(complementaire(tau) - angle):5.2f} deg")

repos = 1.5 + rng.normal(0, 0.3, 200)                             # 2 s immobile au démarrage
gyro = gyro - repos.mean()
for tau in (0.5, 2):
    print(f"biais retiré, tau={tau:<5}    : erreur {rms(complementaire(tau) - angle):5.2f} deg")
