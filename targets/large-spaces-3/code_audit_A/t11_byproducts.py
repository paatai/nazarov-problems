"""By-products 10.1 and 10.2 of the blind reconstruction, tested independently.
10.1: (D) with constant c and Bessel imply E||sum eps_j b_j x_j*|| >= (c^2/32)|b|_2.  Bodies K = conv(+-v^i) (norm of X* = max over vertices); c = exact d(K)-type constant is replaced by
      the smallest value of max_i sum b_j|v_j^i| over the sub-vectors b 1_A/|b 1_A| that the proof uses (all A in supp b), so the test is at least as strong as the claim for this b.
10.2: one step: if sum(|f_j|-b_j)^2 <= delta^2/18, then BOTH signs satisfy D(F+-h) terms on B <= e_j^2 and the mean decreases by at least delta^2 w/2."""
import numpy as np, itertools
rng = np.random.default_rng(11); worst = np.inf
for _ in range(400):
    m = int(rng.integers(2, 9)); k = int(rng.integers(1, 12)); V = rng.normal(size=(k, m))*(10**rng.uniform(-1.5, 0, (k, m))); V /= np.linalg.norm(V, axis=1)[:, None]
    if rng.random() < .5: V = np.where(rng.random((k, m)) < .5, V, 0); V = V[np.linalg.norm(V, axis=1) > 0]
    if len(V) == 0: continue
    b = 10**rng.uniform(-1.5, 0, m); b /= np.linalg.norm(b); c = np.inf
    for A in itertools.product((0, 1), repeat=m):
        A = np.array(A)
        if A.any(): c = min(c, (np.abs(V)@(b*A)).max()/np.linalg.norm(b*A))
    E = np.mean([np.abs(V@(b*np.array(e))).max() for e in itertools.product((1, -1), repeat=m)])
    if c > 1e-6: worst = min(worst, E/(c*c/32))
print('10.1: smallest E||sum eps b x*||/(c^2/32) in 400 bodies: %.1f (must be >= 1)' % worst)
w1 = np.inf
for _ in range(40000):
    m = int(rng.integers(1, 20)); d = 10**rng.uniform(-2, 0); al = 10**rng.uniform(-2, 0, m); kB = int(rng.integers(1, m+1)); B = np.arange(m) < kB; w = np.sum(al[B]**2)
    ph = lambda: np.exp(2j*np.pi*rng.random(m)); x = al*ph()*np.where(B, rng.random(m)**rng.choice([.02, 1]), rng.uniform(1, 1.5, m)); b = np.where(B, al, 0)/np.sqrt(w)
    e = rng.normal(size=m); e *= d/np.sqrt(18)/np.linalg.norm(e); r = b+e; f = np.where(r >= 0, r, 0)*ph(); h = 3*np.sqrt(w)*f; T = (1+d)*al; D = lambda y: np.sum(np.maximum(T-np.abs(y), 0)**2)
    w1 = min(w1, (D(x)-(D(x+h)+D(x-h))/2)/(d*d*w/2))
print('10.2, one step: smallest (decrease of the mean)/(delta^2 w/2) in 40000 configurations: %.4f (must be >= 1)' % w1)
