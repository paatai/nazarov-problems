"""Randomized check of Lemma G (paths for the k-star construction); evidence only."""
import numpy as np

rng = np.random.default_rng(7)
worst = {"G1_dist": np.inf, "G1_norm": -np.inf, "G1_len": -np.inf, "G2": np.inf, "G3_ratio": np.inf}
sign_fail = 0; tested = 0
for trial in range(20000):
    k = int(rng.integers(1, 9))
    s0 = (np.pi / 2) / np.sin(np.pi / (2 * k))
    rho = 2 * s0 * (1 + 5 * rng.random())
    zeta1 = rho * np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
    dirs = np.exp(1j * np.arange(k) * np.pi / k)
    dist = lambda z: np.abs((np.multiply.outer(dirs, z)).imag)
    if not np.all(dist(np.array([zeta1])) > np.pi / 2):
        continue
    tested += 1
    phi1 = np.angle(zeta1) % (2 * np.pi)
    j = int(np.floor(phi1 / (np.pi / k)))
    sigma = (-1) ** j
    q = s0 * np.exp(1j * (j + 0.5) * np.pi / k)
    t = np.linspace(0, 1, 401)
    G1 = q + t * (zeta1 - q)
    worst["G1_dist"] = min(worst["G1_dist"], dist(G1).min() - np.pi / 2)
    if np.any(np.sign(np.sin(k * np.angle(G1))) != sigma):
        sign_fail += 1
    worst["G1_norm"] = max(worst["G1_norm"], (np.abs(G1) - abs(zeta1)).max())
    worst["G1_len"] = max(worst["G1_len"], abs(zeta1 - q) / (2 * abs(zeta1)))
    worst["G2"] = min(worst["G2"], abs(zeta1) - s0)
    if np.sign(np.sin(k * phi1)) != sigma:
        sign_fail += 1
    worst["G3_ratio"] = min(worst["G3_ratio"], abs(np.sin(k * phi1)) * abs(zeta1) / k)
print("endpoints tested:", tested)
print("min over Gamma_1 of dist to lines - pi/2 (should be >= 0, up to rounding):", worst["G1_dist"])
print("max over Gamma_1 of |zeta| - |zeta_1| (should be <= 0):", worst["G1_norm"])
print("max length(Gamma_1)/(2|zeta_1|) (should be <= 1):", worst["G1_len"])
print("min |zeta_1| - s0 (should be >= 0):", worst["G2"])
print("min |sin k phi_1| |zeta_1| / k (should be > 1):", worst["G3_ratio"])
print("sign failures:", sign_fail)
ok = worst["G1_dist"] >= -1e-9 and worst["G1_norm"] <= 1e-9 and worst["G1_len"] <= 1 and worst["G2"] >= 0 and worst["G3_ratio"] > 1 and sign_fail == 0
print("LEMMA G CHECK PASSED" if ok else "LEMMA G CHECK FAILED")
