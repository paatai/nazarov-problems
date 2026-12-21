"""Independent check (m = 1) that the shift of Lemma 8.4 costs ~ Psi_beta(R) and that this is the capacity order.

q_beta(x) = (1+x^2)^(-beta/2), F = q_beta * W, covariance k = q_beta * q_beta.
cap(B(0,R)) = min{ ||Phi||^2 : q*Phi >= 1 on [-R,R] } (FFM26's capacity, RKHS norm <= L^2 norm of Phi).
  c_up  = ||Phi_R||^2 / theta^2 for the shift Phi_R = 1_{B(0,2R)} of Lemma 8.4 (H = 1), theta = min_{|x|<=R} q*Phi_R
          (an upper bound for cap);
  c_low = 1 / E(nu), nu uniform on [-R,R], E(nu) = int int k(x-y) dnu dnu
          = (1/(pi R)) int_0^inf (sin u/u)^2 |q^(u/R)|^2 du   (weak duality: a lower bound for cap).
Prediction: c_low <= c_up, both of order Psi_beta(R) = R^(2beta-1) (beta<1), R/log^2 R (beta=1); for the
short-range control beta = 1.5 both are of order R (volume speed).  Also checks Lemma 8.4(i) (h_R >= theta(R) on
[-R,R], theta(R) = int_{-R}^{R} q) and (ii) (|h_R'| + |h_R''| <= C R^(m-1-beta) on [-R,R]), and k(t) ~ c t^-(2beta-1).
Run: OMP_NUM_THREADS=2 nice -n 10 python3 capacity_check.py
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma, hyp2f1, kv


def q(x, b):
    return (1.0 + x * x) ** (-b / 2)


def dq(x, b):
    return -b * x * (1.0 + x * x) ** (-b / 2 - 1)


def Q(y, b):  # int_0^y q_beta
    return y * hyp2f1(0.5, b / 2, 1.5, -y * y)


def qhat(lam, b):  # int e^{-i lam x} q_beta(x) dx
    nu = (b - 1) / 2
    z = np.abs(lam)
    return 2 * np.sqrt(np.pi) / gamma(b / 2) * (z / 2) ** nu * kv(nu, z)


def energy_uniform(R, b):
    f = lambda u: (np.sinc(u / np.pi)) ** 2 * qhat(u / R, b) ** 2
    pts = [1e-12, 1e-3, 0.1, 1, 3, 10, 30, 100, 300, 1000, 3000]
    s = sum(quad(f, pts[i], pts[i + 1], limit=400)[0] for i in range(len(pts) - 1))
    s += quad(lambda u: 0.5 * qhat(u / R, b) ** 2 / u ** 2, 3000, np.inf, limit=200)[0]
    return s / (np.pi * R)


def psi(R, b):
    return R / np.log(R) ** 2 if b == 1 else R ** (2 * b - 1)


def cov(t, b):
    g = lambda s: q(s, b) * q(t - s, b)
    pts = [-np.inf, -2 * t - 10, -t, 0, t / 2, t, 2 * t + 10, np.inf]
    return sum(quad(g, pts[i], pts[i + 1], limit=400)[0] for i in range(len(pts) - 1))


if __name__ == "__main__":
    print("Sanity: qhat at beta=2 equals pi e^{-|lam|}:", float(qhat(1.3, 2.0)), float(np.pi * np.exp(-1.3)))
    print(f"{'beta':>5} {'R':>6} {'c_low/Psi':>10} {'c_up/Psi':>9} {'c_up/c_low':>10} {'min h_R/theta':>13} {'(|h|+|h''|)R^b':>14}")
    for b in (0.6, 0.75, 0.9, 1.0, 1.5):
        for R in (10, 30, 100, 300, 1000, 3000):
            E = energy_uniform(R, b)
            c_low = 1 / E
            xs = np.linspace(-R, R, 2001)
            hR = Q(xs + 2 * R, b) - Q(xs - 2 * R, b)
            theta_num = hR.min()
            c_up = 4 * R / theta_num ** 2
            theta_84 = 2 * Q(R, b)
            d1 = np.abs(q(xs + 2 * R, b) - q(xs - 2 * R, b))
            d2 = np.abs(dq(xs + 2 * R, b) - dq(xs - 2 * R, b))
            grad = (d1 + d2).max() * R ** b
            P = psi(R, b) if b <= 1 else R
            print(f"{b:5.2f} {R:6d} {c_low/P:10.4f} {c_up/P:9.4f} {c_up/c_low:10.3f} {theta_num/theta_84:13.4f} {grad:14.4f}")
    print("\n(for beta = 1.5 the columns c_low/Psi and c_up/Psi are divided by R, the volume order)")
    print("\nNegative control: c_low and c_up divided by the persistence order Psi*log R (wrong speed) must decay:")
    for b in (0.75, 1.0):
        row = []
        for R in (10, 100, 1000):
            row.append(f"R={R}: {4*R/(Q(3*R,b)+Q(R,b))**2/(psi(R,b)*np.log(R)):7.4f}")
        print(f"  beta={b:4.2f}  " + "  ".join(row))
    print("\nCovariance asymptotics k(t) t^(2beta-1) (beta<1) and k(t) t / log t (beta=1):")
    for b in (0.6, 0.75, 0.9, 1.0):
        row = []
        for t in (10.0, 100.0, 1000.0, 10000.0):
            k = cov(t, b)
            row.append(f"t={t:g}: {k*t/np.log(t) if b == 1 else k*t**(2*b-1):8.4f}")
        print(f"  beta={b:4.2f}  " + "  ".join(row))
