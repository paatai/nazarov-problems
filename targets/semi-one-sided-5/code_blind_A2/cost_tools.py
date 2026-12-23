# Curated by Paata Ivanisvili
# Ball arithmetic (python-flint, Arb): every printed inequality that is marked "certified" is a theorem about the exact input decimals.
from flint import arb, acb, ctx
ctx.prec = 300

def atoms(weights, xs):
    p = [arb(w) for w in weights]
    s = sum(p, arb(0))
    p = [w / s for w in p]                                  # "weights proportional to"
    z = [acb(2 * arb(x)).exp_pi_i() for x in xs]            # exp(2 pi i x)
    return p, z

def moments(p, z, qmax):                                    # mu^(q) = int conj(zeta)^q dmu
    return [sum((pj * zj.conjugate() ** q for pj, zj in zip(p, z)), acb(0)) for q in range(qmax + 1)]

def delta_coeffs(mom, M, kmax, sign=-1):                    # exp(sign*2M sum_{q>=1} mom(q) z^q)
    d = [acb(1)]
    for k in range(1, kmax + 1):
        s = acb(0)
        for q in range(1, k + 1):
            s += q * mom[q] * d[k - q]
        d.append(sign * 2 * M * s / k)
    return d

def inner(f, g):                                            # <f,g> = sum f conj(g)
    return sum((a * b.conjugate() for a, b in zip(f, g)), acb(0))

def ev(f, z):
    r = acb(0)
    for c in reversed(f):
        r = r * z + c
    return r

def family(p, z, M, K):
    """returns e_i, alpha_i, v for mu = M*mubar, K = sorted list"""
    ks = [0] + list(K); kmax = ks[-1]
    mom = moments(p, z, kmax)
    d = delta_coeffs(mom, M, kmax)
    phi = delta_coeffs(mom, M, kmax, sign=+1)
    es = []; als = []
    for k in ks:
        c = [d[k - i].conjugate() if i <= k else acb(0) for i in range(kmax + 1)]
        for e in es + es:                                   # second pass only improves the radii
            s = inner(c, e)
            c = [a - s * b for a, b in zip(c, e)]
        nrm = inner(c, c).real.sqrt()
        e = [a / nrm for a in c]
        es.append(e)
        als.append(sum((phi[q] * e[q].conjugate() for q in range(kmax + 1)), acb(0)))
    v = [sum((als[i] * es[i][q] for i in range(len(es))), acb(0)) for q in range(kmax + 1)]
    # direct check of the constraints: v(0)=1, (delta v)^(k)=0 for k in K
    res = [v[0] - 1] + [sum((d[k - q] * v[q] for q in range(k + 1)), acb(0)) for k in K]
    return es, als, v, res

def E_coeffs(M, n):                                         # coefficients of exp(2Mz/(1-z))
    return delta_coeffs([acb(0)] + [acb(1)] * n, M, n, sign=+1)

def abs2(w):
    return w.real * w.real + w.imag * w.imag
