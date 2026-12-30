# Curated by Paata Ivanisvili
# Own evaluation of (4.3) (program matrix_from_43.py of the R10 audit: 4-dimensional jets, no formulas of the constructor) for the certificate that is linear in s.
# For every s the functions are built from the file: exponents (a+b(s-7/5))/1000, coefficients c0+c1*(s-sm)/hm. Output: w^{s-7/5} M in the scaled coordinates of verify_S.
import os, sys, random, subprocess
from mpmath import mp, mpf, sqrt, exp, log, cos, sin
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = open(os.path.join(HERE, '../n047_R10_audit_code/matrix_from_43.py') if os.path.exists(os.path.join(HERE, '../n047_R10_audit_code')) else '/tmp/r10/matrix_from_43.py').read()
CERT = open(sys.argv[1]).read().strip().split('\n'); HD = [int(x) for x in CERT[1].split()]; SM, HM, NT = [int(x) for x in CERT[2].split()]
exec(SRC[SRC.index('class J:'):SRC.index('def scales(r)')])
def Q(x): return mpf(x.numerator)/x.denominator
def setS(sv):                                  # sv: exact rational number
    global s, s1, e, m, i0, j0, eta, eta1, eta2, N, n0, a0, T, SG
    d = sv-Fr(HD[0], 1000); s = Q(sv); s1, e, m, i0, j0, eta, eta1, eta2 = [Q(Fr(HD[1+2*i], 1000)+Fr(HD[2+2*i], 1000)*d) for i in range(8)]
    N = s1+1; n0 = 1-(s1-s)/2; a0 = s1-3; SG = Q(d); tau = (sv-Fr(SM, 10**6))/Fr(HM, 10**6); T = []
    for l in CERT[3:]:
        w = l.split(); ex = [Q(Fr(int(w[2+2*i]), 1000)+Fr(int(w[3+2*i]), 1000)*d) for i in range(3)]; T.append((w[0], int(w[1]), *ex, int(w[8]), Q(Fr(int(w[9]), 10**9)+Fr(int(w[10]), 10**9)*tau)))
def scales(r):
    jd = s+1-e-m; cz = -2*jd-2+j0
    return [[-(s+1)+SG, -i0+SG, -s-3+eta+SG, -s-1-eta1+SG], [-j0+SG, -j0+SG, -j0-2+SG, cz+SG], [m, m, m+2, N+eta2], [mpf(0)]*4][r]
def scaledS(r, u, v, w3):
    u, v = mpf(u), mpf(v)
    if r == 3: a, b = u, v; z = mpf(1); fr = (mpf(1), mpf(0))
    else: z = exp(u); fr = (cos(v), sin(v)); a, b = (1+z*fr[0], z*fr[1]) if r == 0 else (z*fr[0], z*fr[1]) if r == 1 else (fr[0]/z, fr[1]/z)
    M, H = form([a, b*w3[0], b*w3[1], b*w3[2]]); R2 = a*a+b*b; w = (sqrt((a-1)**2+b*b)*sqrt(R2)/((1+R2)/2))**SG
    B = [[fr[0], *[fr[1]*q for q in w3]], [-fr[1], *[fr[0]*q for q in w3]]]; V = [q+[0, 0] for q in B]+[[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
    if r == 0: V[2] = [n0/z*q for q in B[0]]+[1, 0]
    G = [[sum(V[i][k]*M[k][l]*V[n][l] for k in range(6) for l in range(6)) for n in range(4)] for i in range(4)]; sg = scales(r); sc = [z**(-q/2) for q in sg]
    return [w*G[i][n]*sc[i]*sc[n] for i in range(4) for n in range(i, 4)]+[w*H*sc[1]**2]
def unit():
    th, ph = random.uniform(.2, 1.3), random.uniform(0, 6.28); return [sin(mpf(th))*cos(mpf(ph)), sin(mpf(th))*sin(mpf(ph)), cos(mpf(th))]
if __name__ == '__main__':
    mp.dps = 160; n, seed, exe = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]; random.seed(seed); pts = []
    for r in range(4):
        for i in range(n):
            if r < 3: u = random.uniform(-80, -20) if i % 3 == 0 else random.uniform(-20, -4) if i % 3 == 1 else random.uniform(-4, -1); v = random.uniform(0.001, 3.1405)
            else: u, v = random.uniform(-2.75, 2.75), random.uniform(0.001, 2.75)
            sv = [1.333, 1.4, 1.3665][i % 5] if i % 5 < 3 else random.uniform(1.333, 1.4); pts.append((r, u, v, sv))
    out = subprocess.run(exe, input=''.join('%d %.17g %.17g %.17g\n' % q for q in pts), capture_output=True, text=True).stdout.strip().split('\n'); assert len(out) == len(pts); bad = 0; wid = [0]*4; dif = [0]*4
    for (r, u, v, sv), l in zip(pts, out):
        setS(Fr(sv)); X = scaledS(r, u, v, unit()); w = [mpf(q) for q in l.split()]
        for k in range(11):
            lo, hi = w[2*k], w[2*k+1]; wid[r] = max(wid[r], hi-lo); dif[r] = max(dif[r], abs((lo+hi)/2-X[k])/(1+abs(X[k])))
            if not lo-mpf(10)**-60 <= X[k] <= hi+mpf(10)**-60: bad += 1; print('NOT CONTAINED', r, u, v, sv, k, mp.nstr(X[k], 12), l.split()[2*k:2*k+2])
    print('points per region', n, ', values outside the intervals:', bad, ', largest width', [mp.nstr(q, 3) for q in wid], ', largest relative difference to the midpoint', [mp.nstr(q, 3) for q in dif])
