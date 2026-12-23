# Curated by Paata Ivanisvili
"""Checks at beta = 0 (deterministic heat equation) for the hostile audit A of N214.

At beta = 0 all partition functions are 1, so Theorem 1 says: if f has velocity b, then
   r(T) := u(y,T)/u(0,T)  ->  exp(-b*y),   u(z,T) = int p_T(z-x) f(x) dx.
All integrals are one dimensional (for beta = 0 the coordinates orthogonal to y play no role in these examples).
The integrals are computed with log-weights on a fine grid, so no overflow occurs.

(1) data exp(-b x - Psi) with sublinear Psi of several types, among them |x|/log(2+|x|), which is not O(|x|^s), s < 1;
(2) the rate: |Psi| <= c(1+|x|)^s, compared with T^{-(1-s)/2} (what Steps 1, 2, 5 of Proposition 6 give at beta = 0
    with delta instead of delta^{theta_1});
(3) one-sided condition for b = 0: Psi = x^2/50 for x>0 and -|x|^{1/2} for x<0 (only a lower bound on Psi);
(4) data that violate the hypothesis: Psi = -0.2|x| (linear growth), sum of two exponentials with |b1| = |b2|, |b1| > |b2|;
(5) Lemma 4(i): the largest ratio omega^z_{T,delta}/omega^0_{T+a,delta/2} over |z| <= r, against the constant of the proof.
"""
import numpy as np


def logint(logg, h):
    m = logg.max()
    if m == -np.inf:
        return -np.inf
    return m + np.log(np.exp(logg - m).sum() * h)


def heat(logf, z, T, L=14.0, n=400001, shift=0.0):
    """log of int p_T(z-x) f(x) dx; grid of half-width L*sqrt(T)+4|shift|T about shift*T."""
    half = L * np.sqrt(T) + 2.5 * abs(shift) * T + 50
    x = shift * T + np.linspace(-half, half, n)
    return logint(-(z - x) ** 2 / (2 * T) - 0.5 * np.log(2 * np.pi * T) + logf(x), x[1] - x[0])


def ratio(logf, y, T, shift=0.0):
    return np.exp(heat(logf, y, T, shift=shift) - heat(logf, 0.0, T, shift=shift))


def main():
    Ts = [1e1, 1e2, 1e3, 1e4, 1e5]
    y, b = 2.0, 0.7
    print("(1),(2) data exp(-b x - Psi), b = 0.7, y = 2: error u(y,T)/u(0,T)*exp(b y) - 1")
    fam = {
        "3|x|^0.5 sin(log(1+|x|))": (lambda x: 3 * np.abs(x) ** 0.5 * np.sin(np.log1p(np.abs(x))), 0.5),
        "2|x|^0.8": (lambda x: 2 * np.abs(x) ** 0.8, 0.8),
        "-2|x|^0.8": (lambda x: -2 * np.abs(x) ** 0.8, 0.8),
        "|x|/log(2+|x|)": (lambda x: np.abs(x) / np.log(2 + np.abs(x)), None),
        "-|x|/log(2+|x|)": (lambda x: -np.abs(x) / np.log(2 + np.abs(x)), None),
        "sign flips, |x|^0.5 sgn(sin x)": (lambda x: np.abs(x) ** 0.5 * np.sign(np.sin(x)), 0.5),
    }
    for name, (psi, s) in fam.items():
        err = [ratio(lambda x: -b * x - psi(x), y, T, shift=-b) * np.exp(b * y) - 1 for T in Ts]
        line = "  %-34s" % name + "".join(" %10.2e" % e for e in err)
        if s is not None:
            line += "   err*T^{(1-s)/2}: " + " ".join("%.2f" % (abs(e) * T ** ((1 - s) / 2)) for e, T in zip(err, Ts))
        print(line)
    print("(3) one-sided condition, b = 0, Psi = x^2/50 (x>0), -|x|^{1/2} (x<0): ratio - 1")
    lf = lambda x: np.where(x > 0, -x * x / 50, np.sqrt(np.abs(x)))
    print("  " + " ".join("%10.2e" % (ratio(lf, y, T) - 1) for T in Ts))
    print("(4) hypothesis violated; limits predicted by the Widder representation")
    lf = lambda x: 0.2 * np.abs(x)
    print("  f = exp(0.2|x|): ratio - 1 =", " ".join("%.4f" % (ratio(lf, y, T, shift=0.2) - 1) for T in Ts[:4]),
          "| predicted cosh(0.2 y) - 1 = %.4f" % (np.cosh(0.2 * y) - 1))
    lf = lambda x: np.logaddexp(-0.5 * x, 0.5 * x)
    print("  f = e^{x/2}+e^{-x/2}: ratio =", " ".join("%.4f" % ratio(lf, y, T, shift=0.5) for T in Ts[:4]),
          "| predicted cosh(y/2) = %.4f" % np.cosh(y / 2))
    lf = lambda x: np.logaddexp(-0.5 * x, 0.3 * x)
    print("  f = e^{-x/2}+e^{0.3x}: ratio =", " ".join("%.4f" % ratio(lf, y, T, shift=-0.5) for T in Ts[:4]),
          "| predicted e^{-y/2} = %.4f" % np.exp(-y / 2))
    print("(5) Lemma 4(i), a = 1, r = 2: max over |z|<=r of log(omega^z_{T,delta}/omega^0_{T+a,delta/2}) and log of the constant")
    a, r = 1.0, 2.0
    for psi_name in ["2|x|^0.8", "-2|x|^0.8", "|x|/log(2+|x|)"]:
        psi = fam[psi_name][0]
        lf = lambda x: -b * x - psi(x)
        worst = -np.inf
        for T in [10., 30., 100., 300., 1000.]:
            for delta in [0.3, 0.6, 1.0, 2.0]:
                if T < a * (1 + 2 * b / delta):
                    continue

                def om(z, TT, dd):
                    g = lambda x: np.where(np.abs(x + b * TT) > dd * TT, lf(x), -np.inf)
                    return heat(g, z, TT, shift=-b) - heat(lf, z, TT, shift=-b)
                if om(0.0, T + a, 1.0) > np.log(0.5):
                    continue
                d0 = om(0.0, T + a, delta / 2)
                if d0 == -np.inf:
                    continue
                worst = max(worst, max(om(z, T, delta) - d0 for z in np.linspace(-r, r, 5)))
        Lb = b + 1
        logC = 0.5 * np.log(2) + r * r / (2 * a) + np.log(2) + a * Lb ** 2 + 2 * Lb * r + r * r / (2 * a)
        print("  %-18s worst %.3f  <=  log C = %.3f" % (psi_name, worst, logC))


if __name__ == "__main__":
    main()
