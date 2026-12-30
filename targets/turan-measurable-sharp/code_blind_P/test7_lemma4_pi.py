# Curated by Paata Ivanisvili
# Test 7: one factor in linear order (Lemma 6 of the report; Lemma 4 in an earlier numbering) in the range h L <= pi with the explicit point x of the proof (L=1, I=[0,1]).
import numpy as np
rng = np.random.default_rng(3)
t = np.linspace(0, 1, 2001); worst = {"0": -9, "A": -9, "B1": -9, "B2": -9}; cnt = dict.fromkeys(worst, 0)
for it in range(60000):
    h = np.pi*(1 if rng.random() < .3 else rng.random()); r = np.exp(rng.normal(0, .3)) if rng.random() < .4 else 1.0
    phi = rng.uniform(0, 2*np.pi); t0 = rng.choice([rng.random(), 0., 1.]); z = r*np.exp(1j*phi)
    S0 = abs(np.sin((h*t0-phi)/2))
    zs = [(phi + 2*np.pi*k)/h for k in (-2, -1, 0, 1, 2)]; zs = [x for x in zs if 0 <= x <= 1]
    mx = [(phi + np.pi + 2*np.pi*k)/h for k in (-2, -1, 0, 1, 2)]; mx = [x for x in mx if 0 < x < 1]
    if S0 < 1e-12: case, x = "0", .3
    elif zs: case, x = "A", zs[0]
    elif mx: case = "B2"; x = np.cos(h*mx[0]/2)                       # xi = cos a, a = h(t1-alpha)/2
    else: case = "B1"; x = 0. if abs(np.sin((h-phi)/2)) >= abs(np.sin(phi/2)) else 1.
    ex = (abs(np.exp(1j*h*t0)-z)*np.abs(t-x) - np.abs(np.exp(1j*h*t)-z)).max()
    worst[case] = max(worst[case], ex); cnt[case] += 1
print("max of |e(t0)-z||t-x|/L - |e(t)-z| per case (must be <= rounding):", {k: float(v) for k, v in worst.items()}, cnt)
# is pi the limit of Lemma 4?  zero at the left end, t0 = maximum of |sin|, hL slightly larger than pi
for hL in (3.0, np.pi, 3.2, 3.4):
    t0 = min(1, np.pi/hL); best = min(np.max(np.sin(hL*t0/2)*np.abs(t-x) - np.abs(np.sin(hL*t/2))) for x in np.linspace(0, 1, 401))
    print("hL =", round(hL, 4), " min over x of the max excess =", round(float(best), 6))
