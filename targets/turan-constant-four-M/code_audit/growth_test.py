# Curated by Paata Ivanisvili
# Direct test of the final statement (constant 4 for few different frequencies): for Lambda = k points with multiplicities, E a union of
# intervals in [0,1], b in [0,1]: growth^2 = |E| K_E(b,b) (an upper bound for (sup|q(b)|/sup_E|q|)^2), K_E = reproducing kernel of H_Lambda in L^2(E).
# Prints rate(b,E,Lambda) = log(|E|K)/(2(n-1)) - log(4/|E|); a positive value that does not tend to 0 like (log n)/n would contradict M2.
import flint, numpy as np, sys, math
from flint import acb, arb, acb_mat
flint.ctx.prec = 1100

def moments(a, b, om, M):
    """int_a^b x^m e^{i om x} dx, m = 0..M"""
    if om == 0:
        return [acb((b**(m+1)-a**(m+1))/(m+1)) for m in range(M+1)]
    I = []; iw = acb(0, 1)*om; ea = (iw*a).exp(); eb = (iw*b).exp()
    for m in range(M+1):
        v = (acb(b)**m*eb-acb(a)**m*ea)/iw
        if m > 0: v -= I[m-1]*m/iw
        I.append(v)
    return I

def kernel(freq, mult, E, bs):
    idx = [(j, r) for j in range(len(freq)) for r in range(mult[j])]; n = len(idx); M = 2*max(mult)-2
    mom = {}
    for i in range(len(freq)):
        for j in range(len(freq)):
            tot = [acb(0)]*(M+1)
            for a, b in E:
                m = moments(a, b, freq[j]-freq[i], M); tot = [u+v for u, v in zip(tot, m)]
            mom[i, j] = tot
    G = acb_mat(n, n, [mom[i, j][r+s] for (i, r) in idx for (j, s) in idx])
    out = []
    W = acb_mat(n, len(bs), [ (acb(b)**r*(acb(0, 1)*freq[j]*b).exp()).conjugate() for (j, r) in idx for b in bs])
    X = G.solve(W)
    for c in range(len(bs)):
        s = acb(0)
        for a in range(n): s += W[a, c].conjugate()*X[a, c]
        out.append(s.real)
    return out

def rate(freq, mult, E, bs):
    n = sum(mult); d = sum((b-a) for a, b in E); K = kernel(freq, mult, E, bs)
    return [float((d*v).log()/(2*(n-1)))-math.log(4/float(d)) for v in K], float(d)

if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2]); N = int(sys.argv[3])
    best = []
    # reference: polynomials on [0,delta], b = 1
    for dl in (0.02, 0.1, 0.3, 0.6):
        r, d = rate([arb(0)], [n], [(arb(0), arb(dl))], [arb(1)]); print("polynomials, E=[0,%.2f], n=%d: rate minus log(4/delta) = %.4f" % (dl, n, r[0]), flush=True)
    for it in range(N):
        k = int(rng.integers(2, 4)); s = 10**rng.uniform(-1.3, 1.0)
        mult = rng.multinomial(n-k, rng.dirichlet(np.ones(k)*3))+1
        fr = np.sort(np.concatenate([[0], rng.random(k-1)])); fr = fr/fr.max()*s*n
        L = int(rng.integers(1, 4)); dl = 10**rng.uniform(-1.7, -0.1)
        cut = rng.dirichlet(np.ones(L)*2)*dl; gaps = rng.dirichlet(np.ones(L+1)*rng.choice([0.3, 1, 3]))*(1-dl)
        pos = 0; E = []
        for q in range(L):
            pos += gaps[q]; E.append((arb(pos), arb(pos+cut[q]))); pos += cut[q]
        bs = [arb(float(u)) for u in np.linspace(0, 1, 9)]
        r, d = rate([arb(float(f)) for f in fr], [int(m) for m in mult], E, bs)
        i = int(np.nanargmax(r)); best.append((r[i], float(d), s, list(map(int, mult)), np.round(fr/n, 3).tolist(), [(round(float(a), 3), round(float(b), 3)) for a, b in E], i/8))
    best.sort(key=lambda z: -z[0])
    for b in best[:6]: print("rate-log(4/delta)=%.4f delta=%.3f s=%.2f mult=%s freq/n=%s E=%s b=%.3f" % b, flush=True)
