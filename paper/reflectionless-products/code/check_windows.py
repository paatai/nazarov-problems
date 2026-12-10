"""Evidence only (blind reconstruction G, N060).  Single thread, runs in a few minutes at most.

Check 1 (window defect of the boundary-singular solution).
  nu = t_+^{lam} dt with lam = beta/2 - 1 is NOT k-reflectionless (Prop. G: ell(g) = Theta g(0)),
  violates (H1), and its field is constant (= 2/beta) on (0, oo).  For the screened window
  I = [0, r) the window identity (2.2) of the report fails by exactly
      Q(r) = int_0^r t^lam int_r^oo (tau - t)^(-beta) tau^lam dtau dt,
  and Q(r) should equal Theta = pi cot(pi beta/2) B(beta/2, 1 - beta) for every r > 0.
  This is the defect that Lemma E (endpoint admissibility) rules out for reflectionless measures.
  The inner integral is computed after tau = r/u:  r^sigma int_0^1 u^(sigma-1) (r - t u)^(-beta) du.

Check 2 (bookkeeping of the renormalization in Lemma E on Theorem J's measure).
  nu^C = delta_{-1} + c_beta t_+^{beta/2} (1/(1+t) + C) dt.  We evaluate the absolutely convergent
  field W(t) = int [k(t - tau) - k(-tau) 1_{|tau|>1}] dnu(tau) at t = -1 (the atom), t = 0 (the
  screened gap endpoint, via the split W(0) = W_f(0) - C_n - int_(0,delta] tau^-beta dnu with
  delta = 1/2) and t = 0.7, for C = C* = (2-beta)/(2 beta) and C = C* + 1.
  Expected: W(0) = W(0.7) for both C; W(-1) = W(0) only for C = C*.
  The tail tau > 2 is computed after tau = 1/u.
"""

import mpmath as mp

mp.mp.dps = 25


def theta_closed(beta):
    s = mp.mpf(beta) / 2
    return mp.pi * mp.cot(mp.pi * s) * mp.beta(s, 1 - beta)


def window_defect(beta, r):
    """Q(r) after tau = r/u, u = w^(1/sigma), t = r v^(1/sigma):
    Q(r) = r^(2 sigma - beta) sigma^(-2) int_0^1 int_0^1 (1 - (v w)^(1/sigma))^(-beta) dw dv."""
    beta = mp.mpf(beta)
    s = beta / 2
    p = 1 / s
    val = mp.quad(lambda v, w: (1 - (v * w) ** p) ** (-beta), [0, 1], [0, mp.mpf(1) / 2, 1])
    return r ** (2 * s - beta) * val / s ** 2


def window_defect_iterated(beta, r):
    """Same quantity as an iterated integral in the original variables t (outer) and u (inner)."""
    beta = mp.mpf(beta)
    s = beta / 2
    p = 1 / s

    def inner(t):
        return r ** s / s * mp.quad(lambda w: (r - t * w ** p) ** (-beta), [0, mp.mpf(1) / 2, 1])

    return mp.quad(lambda v: (r ** s / s) * inner(r * v ** p), [0, mp.mpf(1) / 2, 1])


def k(x, beta):
    if x == 0:
        return mp.mpf(0)
    return mp.sign(x) * abs(x) ** (-beta)


def field_J(beta, C, t):
    beta = mp.mpf(beta)
    s = beta / 2
    cb = mp.sin(mp.pi * s) / mp.pi
    rho = lambda tau: cb * tau ** s * (1 / (1 + tau) + C)
    f = lambda tau: (k(t - tau, beta) - (k(-tau, beta) if tau > 1 else 0)) * rho(tau)
    # for tau > 2 > t: k(t - tau) + tau^-beta = -tau^-beta * expm1(-beta * log1p(-t/tau)), cancellation-free
    f_tail = lambda tau: -tau ** (-beta) * mp.expm1(-beta * mp.log1p(-t / tau)) * rho(tau)
    if 0 < t < 1:
        # tau = t -+ x^q with q = 1/(1-beta): |t - tau|^-beta dtau = q dx exactly
        q = 1 / (1 - beta)
        rho_c = lambda tau: rho(max(tau, mp.mpf(0)))
        left = q * mp.quad(lambda x: rho_c(t - x ** q), [0, t ** (1 / q)], maxdegree=10)
        right = -q * mp.quad(lambda x: rho_c(t + x ** q), [0, (1 - t) ** (1 / q)], maxdegree=10)
        near = left + right + mp.quad(f, [1, 2], maxdegree=10)
    else:
        near = mp.quad(f, [0, 1, 2], maxdegree=10)
    p = 1 / s
    tail = mp.quad(lambda w: f_tail(w ** (-p)) * w ** (-p - 1) / s, [0, mp.mpf(2) ** (-s)], maxdegree=10)
    return k(t + 1, beta) + near + tail


def lemmaE_split(beta, C, delta=mp.mpf(1) / 2):
    beta = mp.mpf(beta)
    s = beta / 2
    cb = mp.sin(mp.pi * s) / mp.pi
    rho = lambda tau: cb * tau ** s * (1 / (1 + tau) + C)
    W_f0 = 1 - mp.quad(lambda tau: tau ** (-beta) * rho(tau), [delta, 1])
    C_n = 0
    near = mp.quad(lambda tau: tau ** (-beta) * rho(tau), [0, delta])
    return W_f0, C_n, near


if __name__ == "__main__":
    print("Check 1: window defect Q(r) of t_+^(beta/2-1) dt versus Theta")
    for beta in (0.3, 0.5, 0.8):
        th = theta_closed(beta)
        q1 = window_defect(beta, mp.mpf(1))
        q2 = window_defect_iterated(beta, mp.mpf("0.25"))
        print(f"  beta={beta}: Theta={mp.nstr(th, 14)}  Q(1) [2D]={mp.nstr(q1, 14)}"
              f"  Q(0.25) [iterated]={mp.nstr(q2, 14)}"
              f"  |Q(1)-Theta|={mp.nstr(abs(q1 - th), 3)}  |Q(0.25)-Theta|={mp.nstr(abs(q2 - th), 3)}")
    print("Check 2: Theorem J measure, field at -1, 0, 0.7 and the Lemma E split at 0")
    for beta in (0.3, 0.5, 0.8):
        Cs = (2 - mp.mpf(beta)) / (2 * mp.mpf(beta))
        for C in (Cs, Cs + 1):
            Wm1 = field_J(beta, C, mp.mpf(-1))
            W0 = field_J(beta, C, mp.mpf(0))
            W07 = field_J(beta, C, mp.mpf("0.7"))
            Wf0, Cn, near = lemmaE_split(beta, C)
            print(f"  beta={beta} C={mp.nstr(C, 6)}: W(-1)={mp.nstr(Wm1, 12)} W(0)={mp.nstr(W0, 12)}"
                  f" W(0.7)={mp.nstr(W07, 12)} | W_f(0)-C_n-near={mp.nstr(Wf0 - Cn - near, 12)}"
                  f" | W(-1)-W(0)={mp.nstr(Wm1 - W0, 3)} W(0.7)-W(0)={mp.nstr(W07 - W0, 3)}")
