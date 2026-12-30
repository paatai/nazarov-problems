# Curated by Paata Ivanisvili
# Search for sets E, S in R_- of given measures a, b (unions of grid cells) that allow the largest level M, i.e. a function g in V_n
# with |<g,psi_p>| >= 1/2, |g| <= 2 and |g 1_{R_- \ E}|^2 + |g^ 1_{R_- \ S}|^2 as small as possible (= e^{-2M}).
# Alternating minimization: g-step (linear solve), set-step (E, S = largest cells of |g|^2, |g^|^2).  Every step lowers the tail.
import sys, math, random, time
from hidden import *
flint.ctx.prec = 260
n = int(sys.argv[1]); a = float(sys.argv[2]); b = float(sys.argv[3]); seed = int(sys.argv[4]); iters = int(sys.argv[5])
R = math.sqrt(n/math.pi)+0.6; dx = 0.04; G = int(R/dx); grid = [-(i+.5)*dx for i in range(G)]
Hh = [herm(arb(x), n)[0][:n] for x in grid]; HM = arb_mat(Hh)
p = (-0.5, -0.5); psi = acb_mat([[c] for c in packet(*p, n)])
ph = [acb(1), acb(0, -1), acb(-1), acb(0, 1)]
cache = {}
def C(i):   # cumulative matrix at -i*dx
    if i not in cache:
        if len(cache) > 260: cache.clear()
        cache[i] = arb_mat(cum(arb(-i)*arb(dx), n))
    return cache[i]
def runs(cells):
    cells = sorted(cells); out = []
    for i in cells:
        if out and out[-1][1] == i: out[-1][1] = i+1
        else: out.append([i, i+1])
    return out
def W(cells):
    M = C(0)
    for i, j in runs(cells): M = M-(C(i)-C(j))
    return M
def solve(E, S, m):
    Q = acb_mat(W(E))+rotated(W(S), n); T = Q; t = (arb(-2)*m).exp()/4
    Q = acb_mat([[Q[i, j]+(t if i == j else 0) for j in range(n)] for i in range(n)])
    X = Q.solve(psi, algorithm="approx")
    q = sum((psi[j, 0].conjugate()*X[j, 0] for j in range(n)), acb(0)).real
    g = [X[j, 0]/(2*q) for j in range(n)]               # <g,psi> = 1/2
    tot = float((1/(4*q)).mid().log())                   # log of  tail + e^{-2m}|g|^2/4
    nrm = float(sum((abs(c)**2 for c in g), arb(0)).mid())
    return g, -tot/2, nrm
def dens(g):
    v = acb_mat(HM)*acb_mat([[c] for c in g]); w = acb_mat(HM)*acb_mat([[c*ph[k % 4]] for k, c in enumerate(g)])
    f = lambda z: float((abs(z)**2).mid().log()) if abs(z).mid() > 0 else -1e9
    return [f(v[i, 0]) for i in range(G)], [f(w[i, 0]) for i in range(G)]
ka, kb = round(a/dx), round(b/dx); rnd = random.Random(seed)
def start(k, kind):
    if kind == 0: return set(range(k))                                                  # interval next to 0
    if kind == 1:                                                                       # dyadic pieces
        s = set(); L = 6
        for r in range(L):
            c = int(G*0.9*2.0**(-r)); s |= set(range(max(0, c-k//L), c))
        return s
    return set(rnd.sample(range(G), k))                                                 # random cells
E, S = start(ka, seed if seed < 2 else 2), start(kb, seed if seed < 2 else 2)
m = 2*math.pi**2*a*b; best = 0; t0 = time.time()
for it in range(iters):
    g, M, nrm = solve(E, S, m); best = M
    de, ds = dens(g)
    if it % 5 == 0 or it == iters-1:
        print(f"seed {seed} it {it:3d} m={m:.1f} M={M:7.3f} |g|^2={nrm:.2f} M/(2pi^2 ab)={M/(2*math.pi**2*a*b):.3f} pieces {len(runs(E))},{len(runs(S))}  E={[(round(-j*dx,2),round(-i*dx,2)) for i,j in runs(E)][:6]} S={[(round(-j*dx,2),round(-i*dx,2)) for i,j in runs(S)][:6]} [{time.time()-t0:.0f}s]", flush=True)
    E2 = set(sorted(range(G), key=lambda i: -de[i])[:ka]); S2 = set(sorted(range(G), key=lambda i: -ds[i])[:kb])
    if E2 == E and S2 == S and abs(m-M-0.35) < .02: break
    E, S = E2, S2; m = M+0.35
print(f"RESULT n={n} a={a} b={b} seed {seed}: M={best:.3f}, M/(2 pi^2 ab)={best/(2*math.pi**2*a*b):.3f}, log^2 M={math.log(best)**2:.2f}, (1+a)(1+b)={(1+a)*(1+b):.2f}", flush=True)
