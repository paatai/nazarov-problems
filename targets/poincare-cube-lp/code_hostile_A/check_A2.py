"""Hostile check of Theorem A2 (constructor_A Sec. 2).

(1) Rigorous certification of conditions (i),(ii) for ALL p in a range (not only sample p).
    With delta = 2-p both margins are exact exponential sums m(delta) = sum_j c_j exp(lam_j delta), sum_j c_j = 0:
      (i)  psi(eta^2)/eta^2 - Lam
           = (A2/eta^2) e^{-delta ln(A2)/2} - (a1/eta^2) e^{-delta ln(a1)/2} - (1+tau)^2/(2tau^2)
             - (1-tau)^2/(2tau^2) e^{-delta ln(1-2eta)} + (1/tau^2) e^{-delta ln(1-eta)},
      (ii) 1 - eta^delta Lam
           = 1 - (1+tau)^2/(2tau^2) e^{delta ln eta} - (1-tau)^2/(2tau^2) e^{delta(ln eta - ln(1-2eta))}
             + (1/tau^2) e^{delta(ln eta - ln(1-eta))},
    a1=(1+eta)^2, A2=a1+eta^2, tau=eta/(1-eta)  [uses (1+tau)(1-eta)=1, (1-tau)(1-eta)=1-2eta].
    Hence m(delta)/delta = sum_j c_j lam_j E(lam_j delta), E(z)=(e^z-1)/z increasing, so every term is monotone in
    delta and m/delta is enclosed on [da,db] (da = 0 allowed) from endpoint values: no cancellation problem at delta=0.
(2) Random test of the displayed inequality of Theorem A2 on small cubes."""
import itertools, random
import mpmath as mp
from mpmath import iv
iv.dps = 40
mp.mp.dps = 40


def terms(eta, ctx):
    eta = ctx.mpf(eta)
    a1 = (1 + eta)**2; A2 = a1 + eta**2; tau = eta/(1 - eta)
    t1 = [(A2/eta**2, -ctx.log(A2)/2), (-a1/eta**2, -ctx.log(a1)/2), (-(1+tau)**2/(2*tau**2), ctx.mpf(0)),
          (1/tau**2, -ctx.log(1-eta))]
    t2 = [(ctx.mpf(1), ctx.mpf(0)), (-(1+tau)**2/(2*tau**2), ctx.log(eta)), (1/tau**2, ctx.log(eta) - ctx.log(1-eta))]
    if 1 - 2*eta != 0:
        t1.append((-(1-tau)**2/(2*tau**2), -ctx.log(1-2*eta)))
        t2.append((-(1-tau)**2/(2*tau**2), ctx.log(eta) - ctx.log(1-2*eta)))
    return t1, t2


def margins_direct(p, eta):
    p = mp.mpf(p); eta = mp.mpf(eta)
    tau = eta/(1-eta); phi = ((1+tau)**p + (1-tau)**p)/2
    Lam = (phi-1)/tau**2*(1-eta)**(p-2)
    psi = ((1+eta)**2+eta**2)**(p/2) - (1+eta)**p
    return psi/eta**2 - Lam, 1 - eta**(2-p)*Lam


def E_point(z):
    """enclosure of E(z) = (e^z-1)/z for a point interval z (E(0) = 1; series with remainder for tiny |z|)."""
    if z == 0:
        return iv.mpf(1)
    if abs(z).b < mp.mpf('1e-10'):
        r = abs(z)**2               # |E(z) - 1 - z/2| <= |z|^2/6 * e^|z| < |z|^2
        return 1 + z/2 + iv.mpf([-r.b, r.b])
    return (iv.exp(z) - 1)/z


def E(z):
    """E is increasing, so for an interval z the hull of the endpoint values encloses E(z)."""
    lo = E_point(iv.mpf(z.a)); hi = E_point(iv.mpf(z.b))
    return iv.mpf([lo.a, hi.b])


def lower_m_over_delta(T, da, db):
    lo = iv.mpf(0)
    for c, lam in T:
        ta = c*lam*E(lam*da); tb = c*lam*E(lam*db)
        lo += iv.mpf(min(ta.a, tb.a))
    return lo.a


def certify(eta, dlo, dhi, min_w=mp.mpf('1e-9')):
    T1, T2 = terms(iv.mpf(eta), iv)
    stack = [(iv.mpf(dlo), iv.mpf(dhi))]; n_ok = 0; worst = [mp.inf, mp.inf]
    while stack:
        a, b = stack.pop()
        l1 = lower_m_over_delta(T1, a, b); l2 = lower_m_over_delta(T2, a, b)
        if l1 > 0 and l2 > 0:
            n_ok += 1; worst = [min(worst[0], l1), min(worst[1], l2)]
        elif (b - a).b > min_w:
            m = (a + b)/2; stack += [(a, m), (m, b)]
        else:
            return False, (a, b), n_ok, worst
    return True, None, n_ok, worst


if __name__ == '__main__':
    print('sanity: exponential-sum form vs direct formula')
    for p, eta in [('1.3', '0.3'), ('1.7', '0.43'), ('1.99', '0.5'), ('1.5', '0.5')]:
        d = 2 - mp.mpf(p); T1, T2 = terms(eta, mp)
        e1 = sum(c*mp.exp(l*d) for c, l in T1); e2 = sum(c*mp.exp(l*d) for c, l in T2)
        print(f'  p={p} eta={eta}: direct {[mp.nstr(x, 15) for x in margins_direct(p, eta)]}, exp-sum {mp.nstr(e1, 15)}, {mp.nstr(e2, 15)}')
    print('closed-form derivatives at delta=0 (sum c_j lam_j) vs constructor margins_p2.py values')
    for eta in ['0.1', '0.3', '0.4', '0.43', '0.44']:
        T1, T2 = terms(eta, mp)
        print(f'  eta={eta}: m1\'(0) = {mp.nstr(sum(c*l for c, l in T1), 10)}, m2\'(0) = {mp.nstr(sum(c*l for c, l in T2), 10)}')
    eta_star = mp.findroot(lambda e: sum(c*l for c, l in terms(e, mp)[0]), (mp.mpf('0.43'), mp.mpf('0.44')), solver='bisect')
    print('  limit radius eta* (m1\'(0) = 0):', mp.nstr(eta_star, 12))
    print('rigorous certification over whole delta-ranges (delta = 2 - p):')
    for eta, dlo, dhi in [('0.43', 0, 1), ('0.3', 0, 1), ('0.5', '0.5', 1), ('0.5', '0.49', '0.5'), ('0.431', 0, '0.001'),
                          ('0.4315', 0, '0.001')]:
        ok, bad, n_ok, worst = certify(eta, dlo, dhi)
        print(f'  eta={eta}, delta in [{dlo},{dhi}] (p in [{2-mp.mpf(dhi)},{2-mp.mpf(dlo)}]): '
              f'{"CERTIFIED" if ok else "FAILED near delta in " + str(bad)}  ({n_ok} sub-intervals; min lower bounds of m/delta: '
              f'{mp.nstr(worst[0], 4)}, {mp.nstr(worst[1], 4)})')

    print('random test of the displayed inequality of Theorem A2 on {-1,1}^n')
    rng = random.Random(1)
    for n in (2, 3, 4):
        pts = list(itertools.product([1, -1], repeat=n)); idx = {x: i for i, x in enumerate(pts)}
        nbr = [[idx[x[:j] + (-x[j],) + x[j+1:]] for j in range(n)] for x in pts]
        worst_slack = mp.inf; cnt = 0
        for trial in range(3000):
            p = mp.mpf(rng.choice(['1.05', '1.3', '1.6', '1.9', '1.99'])); eta = mp.mpf(rng.choice(['0.2', '0.3', '0.43']))
            m1, m2 = margins_direct(p, eta)
            if m1 <= 0 or m2 <= 0:
                continue
            g = [mp.mpf(rng.uniform(-1, 1)) for _ in pts]
            # remove x_1-coefficient, then scale into the admissible set
            c1 = sum(x[0]*g[i] for i, x in enumerate(pts))/len(pts)
            g = [g[i] - c1*x[0] for i, x in enumerate(pts)]
            if rng.random() < 0.5:   # bias towards mean-zero / large-c cases
                c = sum(g)/len(g); g = [v - c*rng.choice([0, 1]) for v in g]
            gm = lambda G: max(abs(v) for v in G)
            gr = lambda G: max(mp.sqrt(sum(((G[i]-G[nbr[i][j]])/2)**2 for j in range(n))) for i in range(len(pts)))
            s = eta/max(gm(g), gr(g)) * mp.mpf(rng.uniform(0.3, 1))
            g = [s*v for v in g]
            f = [x[0] + g[i] for i, x in enumerate(pts)]
            Ef = sum(f)/len(f)
            grad = [mp.sqrt(sum(((f[i]-f[nbr[i][j]])/2)**2 for j in range(n))) for i in range(len(pts))]
            Psi = sum(v**p for v in grad)/len(f) - sum(abs(v)**p for v in f)/len(f) + abs(Ef)**p
            c = sum(g)/len(g)
            h0 = {}
            for i, x in enumerate(pts):
                key = x[1:]; h0.setdefault(key, []).append(g[i])
            Eh0sq = sum(((a+b)/2 - c)**2 for a, b in h0.values())/len(h0)
            tau = eta/(1-eta); phi = ((1+tau)**p + (1-tau)**p)/2; Lam = (phi-1)/tau**2*(1-eta)**(p-2)
            psi = ((1+eta)**2+eta**2)**(p/2) - (1+eta)**p
            lb = (psi/eta**2 - Lam)*Eh0sq + abs(c)**p - Lam*c**2
            worst_slack = min(worst_slack, Psi - lb); cnt += 1
        print(f'  n={n}: {cnt} admissible random g; min (Psi_p(x1+g) - lower bound of A2) = {mp.nstr(worst_slack, 6)}  (must be >= 0)')
