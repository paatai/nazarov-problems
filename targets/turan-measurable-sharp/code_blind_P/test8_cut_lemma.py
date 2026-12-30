# Curated by Paata Ivanisvili
# Test 8: one factor in the CUT coordinate, all hL <= 2 pi.  I=[0,1], t0 in I, c(t)=t-t0 for t>t0, c(t)=t-t0+1 for t<t0.
# Claim: |e^{iht}-z| >= |e^{iht0}-z| |c(t)-chi|, chi=c(x) for a zero x in I of |sin((ht-phi)/2)|, chi=1-t0 if there is none.
# Also the circle version: min(1,|sin((t-f)/2)|/sin(f/2)) >= |u(t)-u(f)|/pi for |F0|<=pi.
import numpy as np
rng = np.random.default_rng(8)
t = np.linspace(0, 1, 2003); worst = {"A": -9., "B": -9., "S0=0": -9.}; cnt = dict.fromkeys(worst, 0)
strict = 9.
for it in range(80000):
    h = 2*np.pi*(1 if rng.random() < .25 else rng.random()); r = np.exp(rng.normal(0, .3)) if rng.random() < .3 else 1.0
    phi = rng.uniform(0, 2*np.pi) if rng.random() < .7 else rng.choice([0., h % (2*np.pi)]) + rng.normal(0, .01)
    t0 = rng.choice([rng.random(), 0., 1., .5]); z = r*np.exp(1j*phi); S0 = abs(np.sin((h*t0-phi)/2))
    c = np.where(t > t0, t-t0, t-t0+1); keep = np.abs(t-t0) > 1e-12
    zs = [(phi + 2*np.pi*k)/h for k in range(-3, 4)]; zs = [x for x in zs if 0 <= x <= 1 and abs(x-t0) > 1e-9]
    if S0 < 1e-9: case, chis = "S0=0", [.37]
    elif zs: case, chis = "A", [(x-t0 if x > t0 else x-t0+1) for x in zs]     # every zero in I must work
    else: case, chis = "B", [1-t0]
    for chi in chis:
        ex = (abs(np.exp(1j*h*t0)-z)*np.abs(c-chi) - np.abs(np.exp(1j*h*t)-z))[keep].max()
        worst[case] = max(worst[case], float(ex)); cnt[case] += 1
print("max excess per case:", worst, cnt)
w = -9.
for it in range(20000):
    m = rng.integers(1, 6); en = np.sort(rng.uniform(0, 2*np.pi, 2*m)); L = (en[1::2]-en[::2]).sum()
    if L > np.pi: continue
    U = lambda s: sum(np.clip(s, a, b)-a for a, b in en.reshape(-1, 2)); f = rng.uniform(0, 2*np.pi); s = np.linspace(1e-9, 2*np.pi-1e-9, 700)
    w = max(w, float((np.abs(U(s)-U(f))/np.pi - np.minimum(1, np.abs(np.sin((s-f)/2))/np.sin(f/2))).max()))
print("circle version, |F0|<=pi: max excess", w)
