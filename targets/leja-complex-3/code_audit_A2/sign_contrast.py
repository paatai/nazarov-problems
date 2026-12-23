# Curated by Paata Ivanisvili
# Hostile audit A2 of leja-complex-3 (N162): the sign of the first-order term, own program, evidence only.
# (1) Two references at abscissas -a, b and height eta*(distance), M far nodes spread over 0.5 <= |t| <= 1 at height T|t|, T = 1/6.
#     Total two-reference cost sum_j Phi(z_j) for references on the supporting line (eta = 0), above it (eta = T, convex corner)
#     and below it (eta = -T, non-convex curve with the same slopes).
# (2) The same with wrong weights: a/(a+b) and b/(a+b) exchanged, and equal weights 1/2, 1/2.
# (3) Exact I_1 for rounds [2 near nodes, M far nodes].  RESULT: I_1 is very small in the convex AND in the non-convex case,
#     because the exact minimum uses other references than the scheme.  So this test does not show that the Key Lemma needs
#     convexity; it only shows that the two-reference inequality does.
# (4) The far-field formula of Section 7.1.
import numpy as np
rng = np.random.default_rng(1)
T = 1/6
def total(a, b, eta, M, w=None):
    f = np.linspace(.5, 1, M//2); t = np.concatenate([f, -f]); z = t+1j*T*np.abs(t)
    al = b/(a+b) if w is None else (a/(a+b) if w == 'swapped' else .5)
    return (al*np.log(np.abs(z+a-1j*eta*a))+(1-al)*np.log(np.abs(z-b-1j*eta*b))-np.log(np.abs(z))).sum()
print("(1) sum of Phi over M = 1000 far nodes")
for a, b in ((.1, .1), (.1, .02), (.02, .1), (.01, .01)):
    print("    a = %.2f b = %.2f : on the line %9.4f   above (convex) %9.4f   below (non-convex) %+9.4f" % (a, b, total(a, b, 0, 1000), total(a, b, T, 1000), total(a, b, -T, 1000)))
print("(2) far nodes on one side only matter for wrong weights: a = 0.1, b = 0.02, nodes at 0.5..1 on the right")
f = np.linspace(.5, 1, 1000); z = f+1j*T*f; a, b = .1, .02
for nm, al in (('b/(a+b)', b/(a+b)), ('a/(a+b)', a/(a+b)), ('1/2', .5)):
    print("    weight of the left reference = %-8s: sum Phi = %+.3f" % (nm, (al*np.log(np.abs(z+a))+(1-al)*np.log(np.abs(z-b))-np.log(np.abs(z))).sum()))
def log_I(x):
    q = len(x)-1; cost = np.full(q+1, np.inf); cost[q] = 0.0
    for j in range(q-1, 0, -1):
        c = cost[j+1:]+np.log(np.maximum(np.abs(x[j+1:]-x[j]), 1e-300)); cost[j+1:] = c; cost[j] = c.min()
    return (cost[1:]+np.log(np.abs(x[1:]))).min()-np.log(np.abs(x[1:])).sum()
def config(rounds, M, rho, eta):
    pts = []
    for r in range(rounds):
        f = rng.uniform(.5, 1, M)*rng.choice([-1, 1], M); n = rho*np.array([1+.3*rng.random(), -1-.3*rng.random()])
        pts += [n+1j*eta*np.abs(n), f+1j*T*np.abs(f)]
    return np.concatenate([[0], np.concatenate(pts), [1.05*rho*(1+1j*eta)]])
print("(3) exact log I_1, rho = 0.02, M = 200 random far nodes per round, 1, 2, 4 rounds")
for nm, eta in (('convex', T), ('non-convex', -T)):
    print("    %-10s %s" % (nm, ' '.join('%9.2f' % log_I(config(r, 200, .02, eta)) for r in (1, 2, 4))))
print("(4) references -0.01, +0.01 on a segment, node at distance 1 and angle psi")
for deg in (9.46, 40, 44, 46, 60, 90, 120, 136):
    z = np.exp(1j*np.radians(deg)); a = b = .01; P = .5*np.log(abs(z+a))+.5*np.log(abs(z-b))
    print("    psi = %6.2f deg: Phi = %+.3e, formula -(ab/2) cos(2 psi) = %+.3e" % (deg, P, -.5*a*b*np.cos(2*np.radians(deg))))
