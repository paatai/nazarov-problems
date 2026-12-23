# Curated by Paata Ivanisvili
# Independent simulation of Section 4 of constructor_A.md with the constants of the proof, in 60-digit arithmetic.
# Finite probability space with atoms of very different masses (down to 10^-40), so that an L2-error of size delta_i can be much larger than
# the box on some atoms (holes w_i < rho_i occur) and the psi_j can be unbounded.  The maximum points F_i are exact (all signs enumerated,
# truncation for fixed signs).  Errors h_i = f_i - f_i' of L2 norm exactly delta_i are chosen by four adversaries:
#   0 random; 1 a spike on one tiny atom; 2 the smallest combination of the psi_j that makes many coefficients of G_i vanish; 3 mixture.
# Checked: Step 1, (4.6)-consequences (beta),(gamma) on the actual points, Step 2, Step 3, and Step 4 for the last G_i.
import itertools, random, sys, time
from mpmath import mp, mpf, sqrt, matrix, eigsy, lu_solve
mp.dps = 60

def dot(P, f, g): return sum(p*x*y for p, x, y in zip(P, f, g))
def nrm(P, f): return sqrt(dot(P, f, f))
def sgn(x): return (x > 0) - (x < 0)

def system(rnd, n, N, kind):
    m = [mpf(10)**(-rnd.uniform(0, 1)) for _ in range(N - 6)] + [mpf(10)**(-e) for e in (6, 10, 16, 22, 30, 40)]
    P = [x/sum(m) for x in m]
    psi = []
    base = [mpf(rnd.choice([-1, 1])) for _ in range(N)]
    for j in range(n):
        f = [mpf(rnd.gauss(0, 1)) for _ in range(N)]
        if kind == 1: f = [mpf(rnd.choice([-1, 1])) for _ in range(N)]
        if kind == 2: f = [b + mpf('0.3')*x for b, x in zip(base, f)]                   # almost parallel
        for x in range(N - 6, N):                                                         # part of the L2 norm on tiny atoms
            f[x] = mpf(rnd.gauss(0, 1))/sqrt(P[x])*mpf('0.25') if rnd.random() < .5 else f[x]
        psi.append(f)
    if kind == 3:                                                                         # Gram-Schmidt: orthonormal
        out = []
        for f in psi:
            for g in out:
                c = dot(P, f, g); f = [x - c*y for x, y in zip(f, g)]
            c = nrm(P, f); out.append([x/c for x in f])
        psi = out
    A = matrix(n, n)
    for j in range(n):
        for k in range(n): A[j, k] = dot(P, psi[j], psi[k])
    lam = max(eigsy(A, eigvals_only=True)); s = sqrt(lam)*(1 + mpf(10)**(-40))
    return P, [[x/s for x in f] for f in psi]

def run(seed, n, N, kind, stages, adv, span=7):
    rnd = random.Random(seed); P, psi = system(rnd, n, N, kind)
    beta = min(sum(p*abs(x) for p, x in zip(P, f)) for f in psi)
    a = [mpf(10)**(-rnd.uniform(0, span)) for _ in range(n)]; s = sqrt(sum(x*x for x in a)); a = [x/s for x in a]
    kap = lambda i: beta**2/(32*i*i); eta = lambda i: beta/(100*i); rho1 = 3200/beta**3; rho = lambda i: rho1/mpf(2)**(i-1)
    M = 1 + beta**2*rho1/8; delta = lambda i: kap(i+1)*eta(i+1)**2*rho(i+1)**2/(2*M)
    signs = [(1,)+e for e in itertools.product([1, -1], repeat=n-1)]; signs += [tuple(-x for x in e) for e in signs]
    fe = [[sum(e[j]*a[j]*psi[j][x] for j in range(n)) for x in range(N)] for e in signs]
    Gs = [[mpf(0)]*N]; w = [rho1]*N
    rep = dict(step1=mpf(0), step2=mpf(0), step3=mpf('inf'), beta_=mpf(0), gamma=mpf(0), holes=0, spoiled=0)
    def Lval(F, i): return sum(a[j]*abs(dot(P, F, psi[j])) for j in range(n)) - sum(kap(l)*nrm(P, [u-v for u, v in zip(F, Gs[l-1])])**2 for l in range(1, i+1))
    prev = None
    for i in range(1, stages + 1):
        K = sum(kap(l) for l in range(1, i+1)); c = [sum(kap(l)*Gs[l-1][x] for l in range(1, i+1)) for x in range(N)]; H = Gs[-1]
        best = None
        for f in fe:
            F = [min(max((f[x]/2 + c[x])/K, H[x]-w[x]), H[x]+w[x]) for x in range(N)]; v = Lval(F, i)
            if best is None or v > best[0]: best = (v, F)
        v, F = best; f = [u-t for u, t in zip(F, H)]
        if prev is not None:                                                              # (gamma): L_{i-1}(F_i) <= L_{i-1}(F_{i-1}) + M delta_{i-1}
            rep['gamma'] = max(rep['gamma'], (Lval(F, i-1) - prev)/(M*delta(i-1)))
        rep['step1'] = max(rep['step1'], nrm(P, f)/(eta(i)*rho(i)))
        bad = sum(P[x] for x in range(N) if w[x] < rho(i)*(1 - mpf(10)**(-50)) or abs(f[x]) > rho(i)/2); rep['step2'] = max(rep['step2'], bad/(beta**2/4))
        rep['holes'] += sum(1 for x in range(N) if w[x] < rho(i)*(1 - mpf(10)**(-50)))
        co = [abs(dot(P, F, psi[j])) for j in range(n)]
        for j in range(n):
            if a[j] <= beta*rho(i)/8: rep['step3'] = min(rep['step3'], co[j]/a[j])
        d = delta(i); mode = adv if adv < 3 else rnd.randrange(3)
        if mode == 1:
            x = rnd.randrange(N-6, N); h = [mpf(0)]*N; h[x] = mpf(rnd.choice([-1, 1]))
        elif mode == 2:
            y = [dot(P, F, psi[j]) for j in range(n)]; order = sorted(range(n), key=lambda j: abs(y[j])); h = None
            for m in range(n, 0, -1):
                I = order[:m]; A = matrix(m, m); r = matrix(m, 1)
                for p_ in range(m):
                    r[p_] = y[I[p_]]
                    for q in range(m): A[p_, q] = dot(P, psi[I[p_]], psi[I[q]])
                lam = lu_solve(A, r); hh = [sum(lam[p_]*psi[I[p_]][x] for p_ in range(m)) for x in range(N)]
                if nrm(P, hh) <= d: h = hh; break
            if h is None: h = [t*sgn(y[order[0]]) for t in psi[order[0]]]; mode = 0
        else: h = [mpf(rnd.gauss(0, 1)) for _ in range(N)]
        if mode != 2: c_ = d/nrm(P, h); h = [t*c_ for t in h]
        fp = [u-t for u, t in zip(f, h)]; G = [u+t for u, t in zip(H, fp)]
        rep['beta_'] = max(rep['beta_'], (v - Lval(G, i))/(M*d))
        rep['spoiled'] += sum(1 for j in range(n) if abs(dot(P, G, psi[j])) < a[j])
        prev = v; Gs.append(G); w = [min(rho(i+1), max(w[x]-abs(fp[x]), mpf(0))) for x in range(N)]
    done = [j for j in range(n) if a[j] > beta*rho(stages+1)/8]
    fin = min([abs(dot(P, Gs[-1], psi[j]))/a[j] for j in done] or [mpf('nan')])
    return float(beta), rep, fin, len(done)

if __name__ == '__main__':
    print('Curated by Paata Ivanisvili'); t0 = time.time(); allok = True; stages = 22
    print('kind adv  beta   max |f_i|/(eta_i rho_i)  max (beta)/bound  max (gamma)/bound  max mu(bad)/(beta^2/4)  min |(F_i,psi_j)|/a_j  |(G_last,psi_j)|/a_j (finished)  holes spoiled')
    for kind in range(4):
        for adv in range(4):
            for rep_ in range(2):
                b, r, fin, d = run(1000*kind + 10*adv + rep_, 5, 18, kind, stages, adv)
                good = r['step1'] <= 1 and r['beta_'] <= 1 and r['gamma'] <= 1 and r['step2'] <= 1 and r['step3'] >= 1 and (d == 0 or fin >= mpf('0.5'))
                allok &= bool(good)
                print('%d    %d   %.3f  %.5f   %.3e   %.3e   %.2e   %.3f   %.3f (%d of 5)   %d  %d  %s' % (kind, adv, b, float(r['step1']), float(r['beta_']), float(r['gamma']), float(r['step2']), float(r['step3']), float(fin), d, r['holes'], r['spoiled'], 'ok' if good else 'VIOLATION'), flush=True)
    print('second series: orthonormal systems, a_j down to 10^-8, 36 stages, adversary 2 (it destroys coefficients at the early stages; they have to be repaired later)')
    for rep_ in range(8):
        b, r, fin, d = run(7000 + rep_, 5, 18, 3, 36, 2, span=8)
        good = r['step1'] <= 1 and r['beta_'] <= 1 and r['gamma'] <= 1 and r['step2'] <= 1 and r['step3'] >= 1 and (d == 0 or fin >= mpf('0.5'))
        allok &= bool(good)
        print('%d    %d   %.3f  %.5f   %.3e   %.3e   %.2e   %.3f   %.3f (%d of 5)   %d  %d  %s' % (3, 2, b, float(r['step1']), float(r['beta_']), float(r['gamma']), float(r['step2']), float(r['step3']), float(fin), d, r['holes'], r['spoiled'], 'ok' if good else 'VIOLATION'), flush=True)
    print('all inequalities hold:', allok, ' time %.0f s' % (time.time()-t0))
