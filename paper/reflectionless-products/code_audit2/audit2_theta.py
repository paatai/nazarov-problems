"""Paper audit 2: Proposition G with singularity-removing substitutions (evidence only).

nu = t_+^lam dt, lam = beta/2 - 1.  Checks:
 (i)  V(t) = int k(t - tau) tau_+^lam dtau = 0 (t = 1.7), and V != 0 for gamma = lam +- 0.05;
 (ii) Theta := int_0^inf e(x) x^lam dx, with e(x) = int_{y>0,|x-y|<1} k(x-y) y^lam dy computed from its definition,
      against the closed form pi cot(pi beta/2) B(beta/2, 1-beta); and the log-integral of the proof.
"""
import mpmath as mp

mp.mp.dps = 25


def int_pow_left(f, a, lam):
    """int_0^a f(y) y^lam dy, lam > -1, via y = a v^{1/(1+lam)}."""
    return a ** (1 + lam) / (1 + lam) * mp.quad(lambda v: f(a * v ** (1 / (1 + lam))), [0, 1])


def int_sing(f, c, h, beta, side):
    """int over (c-h, c) (side=-1) or (c, c+h) (side=+1) of f(y) |y-c|^{-beta} dy, via |y-c| = h u^{1/(1-beta)}."""
    p = 1 / (1 - beta)
    return h ** (1 - beta) / (1 - beta) * mp.quad(lambda u: f(c + side * h * u ** p), [0, 1])


def V(t, gamma, beta):
    """int_0^inf k(t - tau) tau^gamma dtau, split at t/2, t, 2t."""
    t = mp.mpf(t)
    left0 = int_pow_left(lambda y: (t - y) ** (-beta), t / 2, gamma)
    left1 = int_sing(lambda y: y ** gamma, t, t / 2, beta, -1)
    right1 = int_sing(lambda y: y ** gamma, t, t, beta, +1)
    # int_{2t}^inf (y-t)^-beta y^gamma dy with y = 2t/u: t^{1-beta+gamma} 2^{1+gamma} int_0^1 (2-u)^-beta u^{beta-gamma-2} du
    ex = beta - gamma - 2
    right2 = t ** (1 - beta + gamma) * 2 ** (1 + gamma) * int_pow_left(lambda u: (2 - u) ** (-beta), mp.mpf(1), ex)
    return left0 + left1 - right1 - right2


def e(x, beta, lam):
    x = mp.mpf(x)
    if x < 1:
        # from the definition, e(x) is a bounded difference of two terms of size x^{-beta/2}; by part (i) (checked
        # analytically and by V above) it equals int_1^inf w^-beta (x+w)^lam dw, which has no cancellation
        return mp.quad(lambda w: w ** (-beta) * (x + w) ** lam, [1, 2, mp.inf])
    # (x-1, x-1/2): y = x-1+w, w = (1/2) v^{1/(1+lam)}; the factor ((x-1+w)/w)^lam is bounded by 1
    q = 1 / (1 + lam)
    c = mp.mpf(1) / 2
    leftA = c ** (1 + lam) / (1 + lam) * mp.quad(
        lambda v: (lambda w: (1 - w) ** (-beta) * ((x - 1 + w) / w) ** lam)(c * v ** q), [0, 1])
    leftB = int_sing(lambda y: y ** lam, x, c, beta, -1)
    right = int_sing(lambda y: y ** lam, x, 1, beta, +1)
    return leftA + leftB - right


for beta in [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8")]:
    lam = beta / 2 - 1
    Theta = mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta)
    v0 = V("1.7", lam, beta)
    vm = V("1.7", lam - mp.mpf("0.05"), beta)
    vp = V("1.7", lam + mp.mpf("0.05"), beta)
    # Theta = int_0^1 e x^lam (substitution at 0) + int_1^inf e x^lam
    th0 = int_pow_left(lambda xx: e(xx, beta, lam), mp.mpf(1), lam)
    th1 = mp.quad(lambda xx: e(xx, beta, lam) * xx ** lam, [1, 2, 4, 16, mp.inf])
    logint = int_pow_left(lambda u: (1 - u) ** (-beta) * mp.log(1 / u), mp.mpf(1) / 2, lam) + int_sing(
        lambda u: u ** lam * mp.log(1 / u), mp.mpf(1), mp.mpf(1) / 2, beta, -1)
    print(f"beta={float(beta)}: V(1.7) at lam: {mp.nstr(v0,3)}; at lam-0.05: {mp.nstr(vm,6)}; at lam+0.05: {mp.nstr(vp,6)}")
    print(f"    Theta closed = {mp.nstr(Theta,18)}; int e x^lam = {mp.nstr(th0+th1,18)}; log-integral = {mp.nstr(logint,18)}")
    print(f"    e(x)>0 sample: {[mp.nstr(e(xx,beta,lam),6) for xx in ['0.01','0.5','0.99','1','1.5','3','10']]}")
