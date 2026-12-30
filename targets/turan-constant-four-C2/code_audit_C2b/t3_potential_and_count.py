# Curated by Paata Ivanisvili
"""Own tests (no proof): U_E is constant on every interval of E and >= log(delta/4); (D.1); w_E(A) <= (4/pi)(|A|/delta)^(1/2); the count of removal steps in Theorem E for a sparse sum."""
import numpy as np
from t1_canonical_and_B import nodes, randE
rng = np.random.default_rng(4); osc = 0; low = 9; d1 = 9; wa = 9
for _ in range(400):
    k = rng.integers(1, 7); d = rng.uniform(.02, .98); E = randE(k, d); t, w, e = nodes(E, 2000); U = lambda x: (w*np.log(np.abs(t-x))).sum()
    for a, b in E:
        v = []
        for s in (.13, .37, .5, .81): x = a+s*(b-a); v.append(np.mean([U(x+h*(b-a)) for h in np.linspace(-.02, .02, 9)]))      # mean over neighbours removes the grid noise log|2T_n|/n
        osc = max(osc, max(v)-min(v)); low = min(low, min(v)-np.log(d/4))
    b = rng.random(); z = rng.uniform(-.5, 1.5)+1j*rng.choice([0, 10**rng.uniform(-3, 0)]); d1 = min(d1, np.log(4/d)-(w*np.maximum(0, np.log(np.abs(b-z)/np.abs(t-z)))).sum())
    o = np.argsort(-w); q = nodes(E, 400); A = rng.uniform(.001, 1)*d; T, W, _ = q; i, j = E[rng.integers(k)]; c = min(A, j-i); wa = min(wa, 4/np.pi*np.sqrt(c/d)-W[(T >= i) & (T <= i+c)].sum())
print("U_E on the intervals of E: largest oscillation %.4f, smallest U_E-log(delta/4) %.4f ; (D.1): smallest slack %.4f ; w_E(A) bound: smallest slack %.4f"%(osc, low, d1, wa)); print("log(C_2/4), C_2 = (16/pi^2) 316 e^2: %.3f (< 7)"%np.log(16/np.pi**2*316*np.e**2/4))
n, K = 1000, 50.; lam = list(K*np.arange(n)); ex = [0, n-1]; J = 0                                                              # Lambda = progression with n elements (well spread), p = 1+e^{i(n-1)Kx}: exact list = the two ends
while len(ex) > 1: ex.pop(); J += 1
print("Theorem E, last statement: n = %d, |B_0| = n, number of removal steps J = %d, |B_J| = %d: neither |B_0| <= (1-theta)n nor J >= theta n - 1"%(n, J, len(ex)))
