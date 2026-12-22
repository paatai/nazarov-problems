# Curated by Paata Ivanisvili
# Checks by the recorder of the inequality behind the mean width bound for d >= 7 (N121; ../../centroid-circumcentre-3/blind_reconstruction_A2.md, Lemmas 1-4, Theorem A, Section 4).
# (1), (2): floating point tests (evidence only). (3): ball arithmetic, J(chi) >= 1+0.17 sin^2 chi for cos(chi/2) in [.01,.9999]; the rest of the range is covered by the proof by hand.
import numpy as np, math
from flint import arb, ctx
ctx.prec = 120
rng = np.random.default_rng(5)
def f(b, a):
    r = np.maximum(np.abs(b), np.abs(a))+np.abs(a)
    with np.errstate(divide='ignore', invalid='ignore'):
        l = np.where((np.abs(b) > np.abs(a)) & (a != 0), np.log(np.abs(b)/np.where(a == 0, 1, np.abs(a))), 0.0)
    return r+np.sign(b)*a*l
worst = 1e9
for _ in range(200000):
    n = rng.integers(2, 6); a = rng.normal(size=n)*np.exp(rng.normal(size=n)*1.5); lam = rng.exponential(size=n); lam /= lam.sum(); a = a-np.dot(lam, a); b = rng.normal()*math.exp(rng.normal()*1.5)
    W = max(b, a.max())-min(b, a.min()); worst = min(worst, (W-np.dot(lam, f(b, a)))/W)
print('(1) Lemma 1, 200000 random data: smallest relative difference %.1e (>= 0)' % worst)
def J(c):
    s, k = math.sin(c/2), math.cos(c/2); return .5*(1+s+k+k*k*math.atanh(s)-s*s*math.atanh(k))
N = 2000000; th = (np.arange(N)+.5)*2*math.pi/N
print('(2) closed formula for J against numerical integration: largest error %.0e' % max(abs(J(c)-np.mean(f(np.cos(th-c), np.cos(th)))*2*math.pi/8) for c in (.3, 1., 1.7, 2.4, 3.)))
def g(k):
    s = (1-k*k).sqrt(); return (1+s+k+k*k*((1+s)/k).log()-s*s*((1+k)/s).log())/2-1-4*arb('0.17')*s*s*k*k
stack, n = [(0.01, 0.9999)], 0
while stack:
    l, r = stack.pop(); n += 1
    if g(arb(l).union(arb(r))) > 0: continue          # the union is a ball that contains [l,r]
    assert r-l > 1e-9, 'undecided'; m = (l+r)/2; stack += [(l, m), (m, r)]
print('(3) J >= 1+0.17 sin^2 chi for cos(chi/2) in [.01,.9999]: verified with %d boxes' % n)
ks = np.linspace(1e-4, 1-1e-7, 2000001); ss = np.sqrt(1-ks**2); Q = (.5*(1+ss+ks+ks**2*np.log((1+ss)/ks)-ss**2*np.log((1+ks)/ss))-1)/(4*ss**2*ks**2); i = Q.argmin()
print('    infimum of (J-1)/sin^2 chi (floating point): %.5f at chi = %.3f; the proof needs a constant > 1/(d-1), so it cannot give d = 6' % (Q[i], 2*math.acos(ks[i])))
for d in range(7, 2001):
    assert .17*(d-1)-1 > 0 and d-.34*(d-1) > 0 and d*(1-1/d)-.5*(d-1) > 0
print('    the three coefficients at the end of Section 4 are positive for d = 7,...,2000')
