"""Projet 3 : commander un robot avec les touches d'un téléphone (DTMF), algorithme de Goertzel."""
import numpy as np

FE, N = 8000, 205                                      # 25,6 ms par bloc
LIGNES, COLONNES = (697, 770, 852, 941), (1209, 1336, 1477)
TOUCHES = ["123", "456", "789", "*0#"]
ORDRES = {"2": "avance", "8": "recule", "4": "gauche", "6": "droite", "5": "stop"}

def goertzel(x, f):
    """Puissance à une seule fréquence : 1 multiplication par échantillon."""
    c = 2 * np.cos(2 * np.pi * f / FE)
    s1 = s2 = 0.0
    for v in x:
        s1, s2 = v + c * s1 - s2, s1
    return s1 * s1 + s2 * s2 - c * s1 * s2

def touche(x):
    pl = [goertzel(x, f) for f in LIGNES]
    pc = [goertzel(x, f) for f in COLONNES]
    i, j = int(np.argmax(pl)), int(np.argmax(pc))
    energie = len(x) * np.sum(x**2) / 2                # maximum possible pour un son pur
    net = pl[i] > 4 * sorted(pl)[-2] and pc[j] > 4 * sorted(pc)[-2]
    if net and (pl[i] + pc[j]) > 0.5 * energie:        # deux sons nets, et presque rien d'autre
        return TOUCHES[i][j]
    return None

def son(c, bruit, rng):
    i = next(k for k, l in enumerate(TOUCHES) if c in l); j = TOUCHES[i].index(c)
    t = np.arange(N) / FE
    p = rng.uniform(0, 2 * np.pi, 2)
    return np.sin(2 * np.pi * LIGNES[i] * t + p[0]) + np.sin(2 * np.pi * COLONNES[j] * t + p[1]) + rng.normal(0, bruit, N)

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print(" ".join(f"{c}:{ORDRES.get(touche(son(c, 0.3, rng)), '?')}" for c in "24685"))
    for bruit in (0.3, 0.7, 1.0, 1.5):
        r = [(c, touche(son(c, bruit, rng))) for c in "1234567890*#" * 40]
        juste = np.mean([a == b for a, b in r]); faux = np.mean([b is not None and a != b for a, b in r])
        snr = 10 * np.log10(1 / bruit**2)
        print(f"SNR {snr:5.1f} dB : reconnues {100 * juste:5.1f} %, fausses {100 * faux:.1f} %")
    vide = [touche(rng.normal(0, 1, N)) for _ in range(2000)]
    print(f"fausses alarmes sur du bruit seul : {sum(v is not None for v in vide)} sur 2000")
