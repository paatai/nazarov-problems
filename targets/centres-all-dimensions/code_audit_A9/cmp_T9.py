# Curated by Paata Ivanisvili
# Tests of verify_T9: (1) its tables in ball arithmetic; (2) its lower bounds at random points against quadrature of the definitions in the text;
# (3) smallest reserve by local minimisation (floating point); (4) shifted right sides must fail.
import subprocess, numpy as np
from math import pi, sqrt, gamma
from flint import arb, fmpq, ctx
ctx.prec = 100
subprocess.run(['./verify_T9'], stdout=subprocess.DEVNULL)
L = open('table_T9.txt').read().split('\n')[1:]; M, H, TH = L[0].split(); M = int(M); ex = lambda s: arb(float.fromhex(s)); ok = ex(H) <= arb.pi()/(2*M) and ex(TH) >= arb(4).gamma()/(arb.pi().sqrt()*arb(fmpq(9, 2)).gamma())/6
for i in range(M + 1):
    a = arb.pi()*i/(2*M); q = [ex(x) for x in L[i + 1].split()]; s, c = a.sin(), a.cos()
    if i == 0: s, c = arb(0), arb(1)
    if i == M: s, c = arb(1), arb(0)
    ok = ok and q[0] <= s and s <= q[1] and q[2] <= c and c <= q[3]
print('(1) tables of sin, cos, cell length and theta_8 are correct enclosures:', bool(ok))
N = 40000; ph = (np.arange(N) + .5)/N*pi/2; S, C = np.sin(ph), np.cos(ph); KS = (1, .5, .75, .25, 0, .625, .875, .375, .125); n = 7; g8 = gamma(4)/(sqrt(pi)*gamma(4.5))
def ref(c, t, y, h):
    th = t*y; m = h*t*sqrt(1 - y*y); P = lambda x: np.sqrt(np.maximum(0, x)); I = lambda f: .5*f.mean()*pi/2
    J = [I(np.maximum(t*C, k*th*C + P((1 - th + k*th*(y - t) - k*k*m*m)*S*S - (th - k*th*(y - t) - k*k*th*th)*C*C))) for k in KS]
    A = I(np.maximum(c*C, P(S*S - th))); D = I(np.maximum(np.maximum(c*C, P(m*m/th*S*S - th*C*C)), .5*((c + y)*C + (m/t - sqrt(1 - t*t)/n)*S)))
    z = (7*c - t)/6; mu = np.linspace(0, .4, 200001); d = 8; X = 1 - (1 + 1/d)*mu + (n*c - t)*t/d; N2 = (d/(d - 2))**2*(1 - mu**2 - 2/(d + 1)*X); r = min(z/(1 - g8/6), np.minimum(z + mu/(d - 2), np.sqrt(np.maximum(0, N2))).max())
    return J + [A, D, r, c + max(0, c - t)/6 + (1 - t)/3]
rng = np.random.default_rng(3); X = []
for _ in range(400): t = rng.uniform(.001, .988); c0 = 1 - (1 + g8 - t)/7; X.append((rng.uniform(c0, 1), t, rng.uniform(.001, 1), rng.uniform(0, 1)))
out = subprocess.run(['./verify_T9', 'p'], input='\n'.join('%.17g %.17g %.17g %.17g' % x for x in X), capture_output=True, text=True).stdout.split('\n'); lo = np.array([[float(z) for z in o.split()] for o in out if o]); R = np.array([ref(*x) for x in X]); D = R - lo
print('(2) definition minus lower bound, 400 points: J in [%.1e, %.1e], A in [%.1e, %.1e], D in [%.1e, %.1e]; upper bound minus right side: region 1 [%.1e, %.1e], region 2 [%.1e, %.1e]' % (D[:, :9].min(), D[:, :9].max(), D[:, 9].min(), D[:, 9].max(), D[:, 10].min(), D[:, 10].max(), -D[:, 11].max(), -D[:, 11].min(), -D[:, 12].max(), -D[:, 12].min()))
from scipy.optimize import minimize
def ref2(x, reg, dd=8):
    c0 = 1 - (1 + g8 - x[1])/7; t = x[1]; c = x[0]
    if not (max(c0, 0) <= c <= 1 and 1e-6 <= x[2] <= 1 and 0 <= x[3] <= 1 and (1e-6 <= t <= .9 if reg == 1 else .9 <= t <= .9875)): return 9
    r = ref(c, t, x[2], x[3]); th = t*x[2]; m = x[3]*t*sqrt(1 - x[2]**2); return max(r[:9]) + max(r[9], r[10]) - r[11 if reg == 1 else 12]
N = 3000; ph = (np.arange(N) + .5)/N*pi/2; S, C = np.sin(ph), np.cos(ph)
for reg in (1, 2):
    best = (9, None)
    for _ in range(14):
        t = rng.uniform(.02, .9) if reg == 1 else rng.uniform(.9, .98); c0 = 1 - (1 + g8 - t)/7; r = minimize(ref2, [rng.uniform(c0, 1), t, rng.uniform(.1, .95), rng.uniform(0, 1)], args=(reg,), method='Nelder-Mead', options=dict(maxiter=260, xatol=1e-5, fatol=1e-8)); best = min(best, (r.fun, tuple(np.round(r.x, 4))))
    print('(3) region %d: smallest reserve found %.5f at (c,t,y,h) = %s' % (reg, best[0], tuple(float(v) for v in best[1])), flush=True)
for sh, mb in (('0.003', '2e-5'), ('0.0075', '2e-3'), ('0.02', '4e-3')):
    r = subprocess.run(['./verify_T9', sh, mb], capture_output=True, text=True); print('(4) right sides raised by %s, smallest box %s: exit code %d; %s' % (sh, mb, r.returncode, ' | '.join(l for l in r.stdout.split('\n') if l.startswith('region'))))
