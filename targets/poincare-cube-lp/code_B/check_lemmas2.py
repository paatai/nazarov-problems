"""Re-check of (E1)-(E3) (evidence only): double precision for |t| >= 1e-3, 50-digit mpmath on a log grid for
small |t| (the double-precision run of check_lemmas.py loses ~1e-4 relative accuracy at |t|~1e-6 by cancellation).
Also K_q = sup_t (|1+t|^q-1-qt)/|t|^q (t != 0) versus 2^{2-q}."""
import numpy as np
import mpmath as mp

mp.mp.dps = 50
ts = np.concatenate([-np.logspace(-3, 4, 20001), np.logspace(-3, 4, 20001), np.linspace(-5, 5, 20000)])
ts = ts[np.abs(ts) >= 1e-3]
worst = {'E1': 1e9, 'E2': 1e9, 'E3': 1e9}
for q in np.linspace(1.0001, 2.0, 200):
    lhs = np.abs(1+ts)**q
    e1 = 1 + q*ts + 2**(2-q)*np.abs(ts)**q - lhs
    e2 = 1 + q*ts + ts**2 - lhs
    e3 = (lhs - 1 - q*ts) - q*(q-1)/2*ts**2*(1+np.abs(ts))**(q-2)
    worst['E1'] = min(worst['E1'], np.min(e1/np.abs(ts)**q))
    worst['E2'] = min(worst['E2'], np.min(e2/ts**2))
    worst['E3'] = min(worst['E3'], np.min(e3/(ts**2*(1+np.abs(ts))**(q-2))))
print("double precision, |t|>=1e-3: min relative slack", {k: float(v) for k, v in worst.items()})

wmp = {'E1': mp.mpf(10), 'E2': mp.mpf(10), 'E3': mp.mpf(10)}
for q in [mp.mpf(x) for x in ['1.0001', '1.2', '1.5', '1.8', '1.9', '1.99', '1.9999', '2']]:
    for e in range(-12, -2):
        for s in [-1, 1]:
            for m in [1, 2, 5]:
                t = s*m*mp.mpf(10)**e
                lhs = abs(1+t)**q
                e1 = (1 + q*t + 2**(2-q)*abs(t)**q - lhs)/abs(t)**q
                e2 = (1 + q*t + t**2 - lhs)/t**2
                e3 = ((lhs - 1 - q*t) - q*(q-1)/2*t**2*(1+abs(t))**(q-2))/(t**2*(1+abs(t))**(q-2))
                wmp['E1'] = min(wmp['E1'], e1); wmp['E2'] = min(wmp['E2'], e2); wmp['E3'] = min(wmp['E3'], e3)
print("mpmath 50 digits, 1e-12<=|t|<=5e-3: min relative slack", {k: mp.nstr(v, 6) for k, v in wmp.items()})

for q in [1.5, 1.8, 1.9, 1.99]:
    r = (np.abs(1+ts)**q - 1 - q*ts)/np.abs(ts)**q
    i = np.argmax(r)
    print(f"q={q}: K_q ~ {r[i]:.6f} (at t={ts[i]:.4f}) <= 2^(2-q) = {2**(2-q):.6f}")
