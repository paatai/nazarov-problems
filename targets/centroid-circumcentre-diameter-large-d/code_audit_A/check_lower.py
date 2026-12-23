# Own tests of Theorem 1 (a).  Parts 1, 2: ball arithmetic. Parts 3, 4: evidence only.
import numpy as np
from flint import arb, acb, ctx
ctx.prec = 200
def Y(d, g):   # left side minus right side of the equation for c_d at gamma = g (t = cos a); strictly decreasing in g
    h = (d+1)*g/d; a0 = h.acos()
    return acb.integral(lambda a, _: (a.cos()-g)*a.cos()**(d-2)*a.sin()**2, acb(0), acb(a0)).real-h**d/((d-1)*d*(d+1))
# 1. c_d < (d-2)/(d-1) for d = 5..150; the opposite for d = 3, 4
for d in range(5, 151): assert Y(d, arb(d-2)/(d-1)) < 0, d
assert Y(3, arb(1)/2) > 0 and Y(4, arb(2)/3) > 0
print('1. c_d < (d-2)/(d-1) proved for 5 <= d <= 150; c_3 > 1/2, c_4 > 2/3 (so k = 3 does not beat c_4/2)')
def cd(d):
    lo, hi = arb(1)/2, arb(d)/(d+1)
    for _ in range(50):
        m = ((lo+hi)/2).mid(); lo, hi = (m, hi) if Y(d, m) > 0 else (lo, m)
    return float(lo.mid())
# the numbers of the text for d = 5, 6, 7
s = arb(1)/10; I = lambda p: s**(arb(p)+1)/(arb(p)+1)
L5 = arb(2).sqrt()*(I(arb(1)/2)/4-arb(29)/16*I(arb(3)/2)+arb(67)/16*I(arb(5)/2)); assert L5 < arb(475)/100000 and (arb(9)/10)**5/120 > arb(492)/100000
q = lambda d: 4*(arb(2)/3-arb(4)/(5*d))*(d+1)/(arb(d).sqrt()*arb(d-1)**(arb(3)/2)); assert q(6) < arb(546)/1000 and arb(8)/3*8/(arb(7).sqrt()*arb(6)**(arb(3)/2)) < arb(549)/1000
print('   d = 5: bound %s < 0.00475, right side %s; q_6 = %s' % (L5.str(6), ((arb(9)/10)**5/120).str(6), q(6).str(6)))
# 2. elementary bounds: best k, comparison with (1/sqrt2)(d-1)/(d+3) in integers
def low(d, k): return np.sqrt((k-1)/(2*(k+1)))*(d-k+1)/(d-k+2)
for d in range(3, 2000):
    k = (d+1)//2 if d % 2 else d//2+1; assert 2 <= k <= d-1
    assert (k-1)*(d-k+1)**2*(d+3)**2 > (k+1)*(d-k+2)**2*(d-1)**2
print('2. bound with the stated k > (1/sqrt2)(d-1)/(d+3): exact integers, 3 <= d < 2000')
print('   d: c_d/2, best elementary bound (k)'); print('   '+'; '.join('%d: %.4f, %.5f (%d)' % ((d, cd(d)/2)+max((low(d, k), k) for k in range(2, d))) for d in (4, 5, 6, 8, 10, 12, 20)))
# 3. exact formula (3.1): quasi Monte Carlo over the simplex; k = 2 with Beta functions
from scipy.special import gammaln
rng = np.random.default_rng(1)
def simplex(k):
    E = np.eye(k)-1/k; P = E@np.linalg.svd(E)[2].T[:, :k-1]; return P/np.linalg.norm(P, axis=1)[:, None]
def EX(k, N=400000):
    B = rng.exponential(size=(N, k)); B /= B.sum(1)[:, None]; return 1-((B**2).sum(1)-(1-(B**2).sum(1))/(k-1))
beta2 = lambda p: np.exp(gammaln(p+1)+.5*np.log(np.pi)-gammaln(p+1.5))/2       # mean of (1-x^2)^p over [-1,1]
worst = 9; best = {}
for d in (3, 4, 5, 6, 8, 10, 20):
    for k in range(2, d):
        n = d-k+1; X = EX(k) if k > 2 else None
        r = n/(n+1)*((X**((n+1)/2)).mean()/(X**(n/2)).mean() if k > 2 else beta2((n+1)/2)/beta2(n/2)); v = np.sqrt((k-1)/(2*k))*r; worst = min(worst, v/low(d, k)); best[d] = max(best.get(d, (0, 0)), (v, k))
print('3. exact value / elementary bound, smallest quotient: %.5f (has to be > 1); best exact values: %s' % (worst, {d: (round(float(v), 4), k) for d, (v, k) in best.items()}))
# 4. genuine bodies K_eps in R^d: circumcentre, diameter, centroid from random points of the body
for d, k, eps in ((5, 3, .1), (6, 3, .1), (6, 4, .1), (10, 6, .1), (20, 11, .05)):
    P = simplex(k); n = d-k+1; N = 200000; B = rng.exponential(size=(N, k)); B /= B.sum(1)[:, None]; xi = B@P; m = np.sqrt(np.maximum(1-(xi**2).sum(1), 0)); w = m**n
    rho = m*rng.random(N)**(1/n); a = np.linspace(0, eps, 4001)[1:]; W = np.sin(a)**(n-2); c = np.cumsum(W); c /= c[-1]; th = np.interp(rng.random(N), c, a); y = rng.normal(size=(N, n-1)); y /= np.linalg.norm(y, axis=1)[:, None]
    x = np.c_[xi, rho*np.cos(th), (rho*np.sin(th))[:, None]*y]; g = (w[:, None]*x).sum(0)/w.sum(); D = np.sqrt(2*k/(k-1)); i, j = rng.integers(0, N, (2, 2000000)); far = np.sqrt(((x[i]-x[j])**2).sum(1).max())
    print('4. d=%d k=%d eps=%.2f: max |x| = %.4f, largest sampled distance %.4f <= diam %.4f, |g|/diam = %.4f, elementary bound %.4f, c_d/2 = %.4f' % (d, k, eps, np.linalg.norm(x, axis=1).max(), far, D, np.linalg.norm(g)/D, low(d, k), cd(d)/2))
