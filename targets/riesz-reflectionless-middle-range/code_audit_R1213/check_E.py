# Curated by Paata Ivanisvili
# indep_E.cpp against the direct evaluation (A) of lam_direct.py: point values (mode eval) and Taylor models of random boxes in (plane) x (s) (mode cells).
# Compared: H w^{s-sref}, G rho^2 w^{s-sref}, and the integrand lam b^{s'-1} da db/(dX dY) (without the factor (1+y)^{s'-1} on axis cells).
import sys, random, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__)); fn, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); exec(open(os.path.join(HERE, 'lam_direct.py')).read().split('# ---------------------------------------------------------------- (B)')[0])
C = Cert(fn); random.seed(seed); mp.dps = 90; F = lambda x: Fr(float(x))
def truth(ch, u, y, s, axis, hy=None):             # u=log z, y=angle or tau (mpf), s Fraction
    z = exp(u)
    if ch < 4: X = -u if ch in (0, 2) else u; Y = y if ch < 2 else mp.pi-y; jac = 1
    else: X, V = (z, z*y) if ch == 4 else (-z, z*y) if ch == 5 else (z*y, z); Y = mp.pi-V; jac = z*z
    zt = mp.exp(mp.mpc(X, Y)); den = 1+zt if ch < 4 else 1-mp.exp(mp.mpc(X, Y-mp.pi)); p = zt/den; rho = 1/abs(den); R = abs(zt)/abs(den); b = p.imag; dens = b**(Q(C.s1)-1)*abs(zt)**2/abs(den)**4*jac
    th, ph = random.uniform(.3, 1.2), random.uniform(0, 6.28); w3 = [sin(mpf(th))*cos(mpf(ph)), sin(mpf(th))*sin(mpf(ph)), cos(mpf(th))]; H, G, lam = direct(C, s, [p.real]+[b*q for q in w3]); w = (rho*R/((1+R*R)/2))**Q(s-C.sref)
    return H*w, G*rho*rho*w, lam*dens/((y)**(Q(C.s1)-1) if axis else 1)
pts = []
for i in range(n):
    ch = i % 7; s = float(random.choice([C.sm-C.hm, C.sm+C.hm, C.sm+C.hm*Fr(random.uniform(-1, 1))])); p = random.choice([random.uniform(0, 3), random.uniform(3, 30), random.uniform(30, 90)]); u = -p if ch < 2 else -1.1781-p if ch < 4 else .1638-p; v = random.uniform(.003, 1.57) if ch < 4 else random.uniform(.003, 1) if ch < 6 else random.uniform(-1, 1); pts.append((ch, u, v, s))
out = subprocess.run([os.environ.get('EXE', './indep_E'), fn, 'eval'], input=''.join('%d %.17g %.17g %.17g\n' % q for q in pts), capture_output=True, text=True).stdout.strip().split('\n'); bad = 0; md = [0]*3
mp.dps = 160
for q, l in zip(pts, out):
    w = [mpf(x) for x in l.split()]; t = truth(q[0], mpf(q[1]), mpf(q[2]), F(q[3]), False)
    for k in range(3): bad += abs(t[k]-w[2*k]) > w[2*k+1]; md[k] = max(md[k], abs(t[k]/w[2*k]-1))
print('points', n, 'outside the bounds:', bad, 'largest relative difference of H, G, integrand', [mp.nstr(x, 3) for x in md])
m = int(sys.argv[4]); out = subprocess.run([os.environ.get('EXE', './indep_E'), fn, 'cells', str(m), str(seed), str(float(C.hm))], capture_output=True, text=True).stdout.strip().split('\n'); idx = [(d-j, j) for d in range(9) for j in range(d+1)]; bad = tests = 0; mx = [0]*3; simple = 0
for c in range(0, len(out), 4):
    h = out[c].split(); ch = int(h[1]); u, hu, v, hv = [F(x) for x in h[2:6]]; ax = int(h[6]); s0, hs = F(h[7]), F(h[8]); sim = int(h[9]); simple += sim; M = [[mpf(x) for x in l.split()] for l in out[c+1:c+4]]
    for t in range(3):
        x, y, sg = [F(random.choice([-1, 1, random.uniform(-1, 1)])) for _ in 'xys']; y = F(random.uniform(-.95, 1)) if ax and y == -1 else y; T = truth(ch, Q(u+hu*x), Q(v+hv*y), s0+hs*sg, ax); mon = [Q(x)**i*Q(y)**j for i, j in idx]; ps = [Q(sg)**k for k in range(4)]
        for k in range(3):
            p = sum(ps[l]*sum(a*b for a, b in zip(M[k][1+45*l:46+45*l], mon)) for l in range(4)); g = p-T[k]; tests += 1
            if (abs(g) > M[k][0]) if not (sim and k == 2) else (g > M[k][0]): bad += 1; print('VIOLATION', h, k, mp.nstr(g, 4), mp.nstr(M[k][0], 4))
            elif M[k][0] > 0 and not (sim and k == 2): mx[k] = max(mx[k], abs(g)/M[k][0])
print('boxes', len(out)//4, '(simpler bound in %d)' % simple, 'tests', tests, 'violations', bad, 'largest ratio error/bound', [mp.nstr(x, 3) for x in mx])
