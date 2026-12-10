"""Core geometry for blind reconstruction E (N123).  Independent code (no reuse of earlier passes).

Body: h = 1 + f, f = sum_k (c_k cos k t + s_k sin k t) over even k (pi-periodic).
beta_plus(theta,u): normal angle in (theta, theta+pi) of the upper endpoint of the chord <x,e(theta)> = u.
"""
import numpy as np

class Body:
    def __init__(self, ks, cs, ss=None):
        self.ks = np.asarray(ks, dtype=float)
        self.cs = np.asarray(cs, dtype=float)
        self.ss = np.zeros_like(self.cs) if ss is None else np.asarray(ss, dtype=float)

    def fd(self, t, j):
        """j-th derivative of f at points t."""
        t = np.asarray(t, dtype=float)
        out = np.zeros_like(t)
        for k, c, s in zip(self.ks, self.cs, self.ss):
            # d^j/dt^j [c cos kt + s sin kt]
            ph = j * np.pi / 2
            out += (k ** j) * (c * np.cos(k * t + ph) + s * np.sin(k * t + ph))
        return out

    def a(self, j):
        """sup norm of f^{(j)} (on a fine grid, plus small safety: exact for single modes)."""
        kmax = max(1.0, float(np.max(self.ks))) if len(self.ks) else 1.0
        n = int(64 * kmax) + 4096
        t = np.linspace(0, np.pi, n, endpoint=False)
        return float(np.max(np.abs(self.fd(t, j))))

    def dnorms(self):
        a = [self.a(j) for j in range(4)]
        d = np.cumsum(a)
        return a, d

    def h(self, t):
        return 1.0 + self.fd(t, 0)

    def rho(self, t):
        return 1.0 + self.fd(t, 0) + self.fd(t, 2)

    def beta_plus(self, theta, u, iters=60):
        theta = np.asarray(theta, dtype=float)
        u = np.broadcast_to(np.asarray(u, dtype=float), theta.shape).copy()
        beta = theta + np.arccos(np.clip(u, -1, 1))
        for _ in range(iters):
            hb = 1.0 + self.fd(beta, 0)
            h1 = self.fd(beta, 1)
            G = hb * np.cos(beta - theta) - h1 * np.sin(beta - theta) - u
            Gp = -(hb + self.fd(beta, 2)) * np.sin(beta - theta)
            step = G / Gp
            beta = beta - step
            if np.max(np.abs(step)) < 1e-16:
                break
        return beta

    def b(self, theta, u):
        be = self.beta_plus(theta, u)
        S = np.sin(be - theta); C = np.cos(be - theta)
        return (1.0 + self.fd(be, 0)) * S + self.fd(be, 1) * C


GL_X, GL_W = np.polynomial.legendre.leggauss(48)

def Phi(body, theta, lam):
    """Phi_lambda(theta) = (1/(2 lam)) int_0^{lam h(theta)} ell(theta,u) du."""
    theta = np.asarray(theta, dtype=float)
    u1 = lam * body.h(theta)
    tot = np.zeros_like(theta)
    for x, w in zip(GL_X, GL_W):
        u = 0.5 * u1 * (x + 1)
        ell = body.b(theta, u) + body.b(theta, -u)
        tot += w * ell
    return tot * 0.5 * u1 / (2 * lam)

def Phi_disc(lam):
    b0 = np.arcsin(lam)
    return (lam * np.cos(b0) + b0) / (2 * lam)

def mult(k, lam):
    b0 = np.arcsin(lam)
    ik = 1.0 if (int(round(k)) % 4 == 0) else -1.0
    return np.cos(b0) + ik * np.sin(k * b0) / (k * lam)

def Lf(body, theta, lam):
    out = np.zeros_like(np.asarray(theta, dtype=float))
    for k, c, s in zip(body.ks, body.cs, body.ss):
        m = mult(k, lam)
        out += m * (c * np.cos(k * theta) + s * np.sin(k * theta))
    return out

def N(body, theta, lam):
    return Phi(body, theta, lam) - Phi_disc(lam) - Lf(body, theta, lam)

def chord_data(body, theta, lam, eps):
    """Quantities at (theta, eps*u1)."""
    u1 = lam * body.h(theta)
    tau = body.beta_plus(theta, eps * u1)
    S = np.sin(tau - theta); C = np.cos(tau - theta)
    F0, F1, F2, F3 = (body.fd(tau, j) for j in range(4))
    P = 1 + F0 + F2
    P1 = F1 + F3
    U = F1 * C - F2 * S
    V = F2 * C + F1 * S
    b = (1 + F0) * S + F1 * C
    return dict(tau=tau, S=S, C=C, F0=F0, F1=F1, F2=F2, F3=F3, P=P, P1=P1, U=U, V=V, b=b, u1=u1)

def Nprime_R1(body, theta, lam):
    """N' from the identity R1(c): Phi' = (1/2) ell(u1) h' + (1/(4 lam)) [R(tau+) - R(tau-)]."""
    b0 = np.arcsin(lam)
    f1 = body.fd(theta, 1)
    L = np.zeros_like(theta)
    acc = np.zeros_like(theta)
    for eps in (+1, -1):
        cd = chord_data(body, theta, lam, eps)
        L += cd['b']
        R = (1 + cd['F0']) ** 2 + cd['F1'] ** 2
        tau0 = theta + np.pi / 2 - eps * b0
        acc += (-eps) * (R - 2 * body.fd(tau0, 0))
    return 0.5 * (L - 2 * np.cos(b0)) * f1 + acc / (4 * lam)

def Phiprime_R1(body, theta, lam):
    f1 = body.fd(theta, 1)
    L = np.zeros_like(theta); acc = np.zeros_like(theta)
    for eps in (+1, -1):
        cd = chord_data(body, theta, lam, eps)
        L += cd['b']
        R = (1 + cd['F0']) ** 2 + cd['F1'] ** 2
        acc += (-eps) * R
    return 0.5 * L * f1 + acc / (4 * lam)

def N3_exact(body, theta, lam, parts=False):
    """Exact pointwise formula for N''' (derived in R2)."""
    b0 = np.arcsin(lam)
    f1 = body.fd(theta, 1); f2 = body.fd(theta, 2); f3 = body.fd(theta, 3)
    L = np.zeros_like(theta); sb1 = np.zeros_like(theta); sb2 = np.zeros_like(theta)
    Qsum = np.zeros_like(theta)
    for eps in (+1, -1):
        cd = chord_data(body, theta, lam, eps)
        S, C, P, U, V = cd['S'], cd['C'], cd['P'], cd['U'], cd['V']
        X = U - eps * lam * f1
        taup = 1 + X / (P * S)
        L += cd['b']
        sb1 += V + X * C / S
        sb2 += -U + (V - eps * lam * f2) * C / S - X ** 2 / (P * S ** 3)
        tau0 = theta + np.pi / 2 - eps * b0
        Q2 = 2 * (cd['F2'] * P * taup ** 2 - body.fd(tau0, 2)) \
            + 2 * cd['F1'] * ((V - eps * lam * f2) / S - C * X ** 2 / (P * S ** 3))
        Qsum += (-eps) * Q2
    T1 = 0.5 * (f1 * sb2 + 2 * f2 * sb1 + (L - 2 * np.cos(b0)) * f3)
    Qpart = Qsum / (4 * lam)
    if parts:
        return T1 + Qpart, T1, Qpart
    return T1 + Qpart

def spec_deriv(vals, order, kcut=None):
    """Spectral derivative of samples on a uniform grid of [0, 2pi)."""
    M = len(vals)
    F = np.fft.rfft(vals)
    k = np.arange(len(F))
    if kcut is not None:
        F[k > kcut] = 0
    F = F * (1j * k) ** order
    return np.fft.irfft(F, n=M)
