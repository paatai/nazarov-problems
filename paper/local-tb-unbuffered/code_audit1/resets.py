# Curated by Paata Ivanisvili
# Paper audit 1, test 4 (own code): one period of the walk with resets (Section 7.1, Lemma 7.1): 2 k_2 plain visits, then k_1 reset visits.
# Entrance data (v,w) -> next entrance data by Table 2: exit at the first node, weight mu: (w/mu - v, 2v); later exit, weight mu^2/(1-mu) (upper bound): (-v, 2v).
# Reset: (g,A): (v,w) -> (v + g Y, w - g Y), g = v + w ; (h,B): (v',w') -> (v' + w' + 2 w' Y, 0), the same Y ~ N(0,1/2) (limit law of zeta/Lambda), sigma = +-1 by symmetry.
# Printed: max over the direction of the start vector of E|V_end|^p and E|V'_end|^q (over the event that all visits of the period end with an exit), and the
# slope in mu compared with the exponents in the proof.
import itertools, numpy as np
rng = np.random.default_rng(3)
def growth(k1, k2, mu, r, kind, S=4000):
    th = np.linspace(0, np.pi, 41); best = 0
    Y = rng.normal(size=(k1, S))*np.sqrt(.5)
    for t in th:
        tot = 0
        for ch in itertools.product((0, 1), repeat=k1+2*k2):
            if sum(ch) > 2: continue                                  # three or more late exits have weight O(mu^3) relative; they only make the number smaller
            v = np.full(S, np.cos(t)); w = np.full(S, np.sin(t)); wt = 1.0
            for i, c in enumerate(ch):
                if i >= 2*k2:
                    y = Y[i-2*k2]
                    if kind == 'g': g = v+w; v, w = v+g*y, w-g*y
                    else: v, w = v+w+2*w*y, 0*w
                if c == 0: v, w = w/mu-v, 2*v; wt *= mu
                else: v, w = -v, 2*v; wt *= mu*mu/(1-mu)
            tot += wt*np.mean(np.abs(v)**r+np.abs(w)**r)
        best = max(best, tot)
    return best
for p, q, k1, k2 in ((1.2, 2.2, 2, 2), (1.1, 2.6, 4, 3), (1.3, 2.05, 3, 3)):
    assert (p-1)*(q-1) < 1
    e1, e2 = k1*(1-p)+k2*(2-p)-p/2, k1+k2*(2-q)-q/2; assert e1 > 0 and e2 > 0
    a = [growth(k1, k2, 2.0**-n, p, 'g') for n in (8, 12, 16)]; b = [growth(k1, k2, 2.0**-n, q, 'h') for n in (8, 12, 16)]
    print('p=%.2f q=%.2f k1=%d k2=%d: one period multiplies E|V|_p^p by %.1e %.1e %.1e (nu = 8, 12, 16), slope %.2f >= %.2f ; E|V\'|_q^q by %.1e %.1e %.1e, slope %.2f >= %.2f'
          % (p, q, k1, k2, *a, np.log2(a[1]/a[2])/4, e1, *b, np.log2(b[1]/b[2])/4, e2))
# without resets the second pair fails: plain visits only
for q in (2.2, 2.6): print('q=%.1f, 6 plain visits, no reset: E|V\'|_q^q multiplied by %.1e, %.1e (nu = 8, 12): grows as mu -> 0' % (q, growth(0, 3, 2.0**-8, q, 'h'), growth(0, 3, 2.0**-12, q, 'h')))
