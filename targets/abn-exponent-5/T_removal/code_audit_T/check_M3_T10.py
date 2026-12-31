# Curated by Paata Ivanisvili
# (i) constructor_M, Lemma 3: obstacle solution w for nu = sum 2 pi g R_i/r_i 1_{J_i}: w >= H_i on J_i, |{w>0}| <= 2 sum R_i (explicit constants).  (ii) constructor_T, Lemma T10: filling algorithm, growth <= (4/3) eta log2(4/s).
# (iii) constructor_T, Section 6: X_S(0) for the chain +-[d_i, d_i Q/2], d_i = Q^{i-1}.
import math, numpy as np
from scipy.linalg import toeplitz
from martin import Martin
rng = np.random.default_rng(1)
def Rof(H, g, r):
    lo, hi = r, r*2+H/g+r
    for _ in range(100): m = (lo+hi)/2; lo, hi = (m, hi) if 2*g*m*math.log(m/r) < H else (lo, m)
    return (lo+hi)/2
def obstacle(J, nu, g, h, L):                       # largest w >= 0 with Lambda w = nu - pi g on {w>0}
    a, b = min(p for p, q in J)-L, max(q for p, q in J)+L; n = int((b-a)/h); x = a+h*(np.arange(n)+.5); f = np.full(n, -math.pi*g)
    for (p, q), v in zip(J, nu): f[(x > p) & (x < q)] += v
    d = np.arange(n).astype(float); d[0] = 1; row = -1/(h*(d*d-.25))/np.pi; row[0] = 4/h/np.pi; M = toeplitz(row); act = np.ones(n, bool)
    for it in range(300):
        I = np.flatnonzero(act); w = np.zeros(n); w[I] = np.linalg.solve(M[np.ix_(I, I)], f[I]); r = M @ w-f; new = (act & (w > 0)) | (~act & (r < -1e-10))
        if (new == act).all(): break
        act = new
    return x, w, act
worst = [9., 0.]; edge = 0
for it in range(150):
    m = int(rng.integers(1, 5)); g = float(np.exp(rng.uniform(-1, 1))); y = 0.; J = []
    for i in range(m): y += float(np.exp(rng.uniform(-2.5, .5))); r = float(np.exp(rng.uniform(-2.5, 0))); J.append((y, y+r)); y += r
    H = [g*(q-p)*float(np.exp(rng.uniform(-2, 3))) for p, q in J]; R = [Rof(h, g, q-p) for h, (p, q) in zip(H, J)]; nu = [2*math.pi*g*Ri/(q-p) for Ri, (p, q) in zip(R, J)]; L = 1.2*sum(R)+.3
    if y+2*L > 22: continue
    x, w, act = obstacle(J, nu, g, .012, L); edge = max(edge, w[0], w[-1])
    for h, (p, q) in zip(H, J): k = (x > p) & (x < q); worst[0] = min(worst[0], w[k].min()/h)
    worst[1] = max(worst[1], act.sum()*.012/(2*sum(R)))
print(f'(i) Lemma 3 (M): min of w/H_i on J_i = {worst[0]:.3f} (claim >= 1); max |{{w>0}}|/(2 sum R_i) = {worst[1]:.3f} (claim <= 1); w at the ends of the window: {edge:.1e}')
bad = 0; g1 = 0
for it in range(4000):
    n = int(rng.integers(2, 60)); s = float(np.exp(rng.uniform(-9, -4))); l = np.maximum(np.exp(rng.uniform(-9, 0, n)), 1e-9); l = np.maximum(l/l.sum(), s); l /= l.sum(); s = l.min(); eta = min(.5, .25/math.log2(4/s))*float(rng.uniform(.3, 1)); a = 0; C = []
    for i in range(n): a += eta*l[max(0, i-1):i+1].min()*float(np.exp(rng.uniform(-3, 1.2))); C.append((a, a+l[i])); a += l[i]
    ch = True
    while ch:
        ch = False
        for i in range(len(C)):
            for j in range(i+1, len(C)):
                if C[j][0]-C[i][1] < eta*min(C[i][1]-C[i][0], C[j][1]-C[j][0]): C[i:j+1] = [(C[i][0], C[j][1])]; ch = True; break
            if ch: break
    gr = sum(q-p for p, q in C)-1; g1 = max(g1, gr/((4/3)*eta*math.log2(4/s)))
print(f'(ii) Lemma T10: 4000 random sets, up to 60 intervals: max of growth/((4/3) eta log2(4/s)) = {g1:.3f} (claim <= 1)')
for Q in (10, 100, 1000):
    out = []
    for n in range(1, 5 if Q < 1000 else 4): S = sorted([(sg*Q**i, sg*Q**i*Q/2)[::sg] for i in range(n) for sg in (1, -1)]); S = [tuple(sorted(p)) for p in S]; out.append(float(Martin([tuple(map(float, p)) for p in S]).X([0.])[0]))
    print(f'(iii) Q = {Q}: X_S(0) for n = 1, 2, ...: {[float(f"{v:.4g}") for v in out]}')
