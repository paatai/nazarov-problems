# Curated by Paata Ivanisvili
# Hostile audit A2 of leja-complex-3 (N162): near-extremal configurations for I_tau (own program, evidence only).
# I_tau is computed exactly by dynamic programming over all switching sequences.  For given Delta (D = 1) the nodes are moved by
# a random local search that maximizes log I_tau, on (i) a straight segment, (ii) the bent segment with exterior turning
# arctan(1/6) (base point at the corner, close to it, or far from it), (iii) a polygonal arc with 40 corners of the same turning,
# (iv) for contrast, the bent segment with turning pi/2 and the closed disc boundary (circle with centre as base point).
import numpy as np, sys
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rng = np.random.default_rng(seed)
TH = np.arctan(1/6)

def log_I(x, lt=0.0):
    """x = (x_0,...,x_q); lt = log(1/tau); min over all switching sequences of m*lt + log of the product, minus log prod|x_0-x_j|"""
    q = len(x)-1; A = np.log(np.maximum(np.abs(x[:, None]-x[None, :]), 1e-300))
    cost = np.full(q+1, np.inf); cost[q] = lt
    for j in range(q-1, 0, -1):
        c = cost[j+1:]+A[j+1:, j]; cost[j+1:] = c; cost[j] = c.min()+lt
    return (cost[1:]+A[1:, 0]).min()-A[0, 1:].sum()

def bent(theta):
    def z(s): return np.where(s >= 0, s, -s*np.exp(1j*(np.pi-theta)))
    return z
def poly(theta, k, r):
    c = np.sort(r.uniform(-1, 1, k)); w = r.dirichlet(np.ones(k)*.3)*theta; g = np.linspace(-1.2, 1.2, 48001)
    ang = -theta/2+(w[None, :]*(g[:, None] > c[None, :])).sum(1); Z = np.concatenate([[0], np.cumsum(np.exp(1j*ang[1:])*np.diff(g))])
    return lambda s: np.interp(s, g, Z.real)+1j*np.interp(s, g, Z.imag)
circle = lambda s: np.where(np.abs(s) < 1e-15, 0, np.exp(1j*np.pi*s))

def optimize(z, s0, q, Dl, lt, steps, lohi=(-1.0, 1.0)):
    """parameter s in [lohi]; distance constraint |x_j-x_0| in [Dl, 1] for j < q, last point free"""
    x0 = z(np.array([s0]))[0]
    def ok(s, last): d = abs(z(np.array([s]))[0]-x0); return d <= 1+1e-12 and (d >= Dl or (last and d > 1e-12))
    def prop():
        while True:
            s = s0+rng.choice([-1, 1])*np.exp(rng.uniform(np.log(Dl), np.log(2)))
            if lohi[0] <= s <= lohi[1] and ok(s, False): return s
    best = -np.inf
    for restart in range(3):
        s = np.array([prop() for _ in range(q)]); X = np.concatenate([[x0], z(s)]); v = log_I(X, lt); T0 = 0.5
        for it in range(steps):
            i = rng.integers(q); old = s[i]; r = rng.random()
            if r < .5: new = s0+(old-s0)*np.exp(rng.normal()*rng.choice([.02, .3]))
            elif r < .6: new = 2*s0-old
            else: new = prop()
            if not (lohi[0] <= new <= lohi[1]) or not ok(new, i == q-1): continue
            Y = X.copy(); Y[i+1] = z(np.array([new]))[0]; u = log_I(Y, lt); temp = T0*(1-it/steps)+1e-3
            if u > v or rng.random() < np.exp((u-v)/temp): s[i], X, v = new, Y, u
            best = max(best, v)
    return best

if __name__ == '__main__':
    steps = 2500
    cases = [('segment, x0 middle', bent(0.0), 0.0), ('bent, x0 = corner', bent(TH), 0.0), ('bent, x0 near corner', bent(TH), 0.003),
             ('bent, x0 = 0.3', bent(TH), 0.3), ('40 corners, x0 middle', poly(TH, 40, rng), 0.0), ('turning pi/2, x0 near corner', bent(np.pi/2), 0.003)]
    for lt in (0.0, np.log(2.0)):
        print("tau = %.2f   columns: Delta = 1e-1, 1e-2, 1e-4;  entries: max log I_tau / log(D/Delta)  for q = 8, 16, 32" % np.exp(-lt), flush=True)
        for name, z, s0 in cases:
            row = []
            for Dl in (1e-1, 1e-2, 1e-4):
                if abs(s0) > 0 and Dl < abs(s0)/300: pass
                row.append(' '.join('%6.3f' % (optimize(z, s0, q, Dl, lt, steps)/np.log(1/Dl)) for q in (8, 16, 32)))
            print("  %-30s %s" % (name, '  |  '.join(row)), flush=True)
