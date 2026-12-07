"""Cross-check (evidence): the genuine spherical harmonic T_n(Phi_n + 1), computed by direct summation of
sum_k a_k W^k F_k(x) with the degree-n Taylor polynomial Phi_n of Psi(w) = exp(A(e^w-1)) - 1 (high precision, massive
cancellation), agrees with the bent-path integral of the *entire* function Psi + 1 used in q1_toy_mechanism.py.
Small case: n = 300, A = 5, rho = 2, c = 2.0.
"""
import mpmath as mp

mp.mp.dps = 60
n, A, rho, c = 300, mp.mpf(5), mp.mpf(2), mp.mpf(2)
delta = mp.tan(c / (2 * n))

# Taylor coefficients b_k of exp(A(e^w - 1)):  (k+1) b_{k+1} = sum_{i=0}^k A/i! * b_{k-i}
b = [mp.mpf(1)]
for k in range(0, n):
    b.append(sum(A / mp.factorial(i) * b[k - i] for i in range(k + 1)) / (k + 1))
a = [mp.mpf(0)] + b[1:]                                   # Phi_n + 1 has coefficients 1, b_1, ..., b_n


def F(j, x):
    """2F1(-n, n+1; 1+j; x) as a terminating sum."""
    s, t = mp.mpf(0), mp.mpf(1)
    for m in range(n + 1):
        s += t
        t *= mp.mpf((-n + m) * (n + 1 + m)) / ((1 + j + m) * (m + 1)) * x
        if t == 0:
            break
    return s


def K(x, t):
    s, term = mp.mpf(0), -mp.mpf(n * (n + 1)) * x
    for m in range(1, n + 1):
        s += term
        term *= mp.mpf((-n + m) * (n + 1 + m)) * x * (1 - t) / ((m + 1) * m)
        if abs(term) < mp.mpf(10) ** -50:
            break
    return s


def direct(W):
    zeta = delta * W / rho
    x = abs(zeta) ** 2 / (1 + abs(zeta) ** 2)
    tot = mp.mpf(1) * F(0, x)
    for k in range(1, n + 1):
        tot += a[k] * W ** k * F(k, x)
    return tot


def path(W):
    zeta = delta * W / rho
    x = abs(zeta) ** 2 / (1 + abs(zeta) ** 2)
    g = lambda w: mp.exp(A * (mp.exp(w) - 1))
    if mp.re(W) <= 0:
        legs = [(mp.mpf(0), W)]
    else:
        s = 1 if mp.im(W) >= 0 else -1
        legs = [(mp.mpf(0), 1j * s * mp.pi / 2), (1j * s * mp.pi / 2, W)]
    I = 0
    for p, q in legs:
        I += mp.quad(lambda tau: g(p + tau * (q - p)) * K(x, (p + tau * (q - p)) / W), [0, 0.05, 0.2, 1]) * (q - p) / W
    return g(W) + I, F(0, x)


print("max |b_k W^k| on |W|=2 (cancellation scale): %s" % mp.nstr(max(abs(bk) * 2 ** k for k, bk in enumerate(b)), 5))
for W in (mp.mpc(-1.9, 0.3), mp.mpc(-0.5, 1.2), mp.mpc(0.4, 1.8), mp.mpc(1.2, -1.6), mp.mpc(0.0, -2.0)):
    d = direct(W)
    p, P = path(W)
    print("W=%-22s direct T_n(Phi_n+1)=%-28s path=%-28s |diff|=%s   u=Re-P_n=%s"
          % (mp.nstr(W, 3), mp.nstr(d, 12), mp.nstr(p, 12), mp.nstr(abs(d - p), 3), mp.nstr(mp.re(d) - P, 6)))
