"""Evidence for Example S (constructor_A.md section 4), not proof.

Discretises Phi(L^-) = sum_i 2 * int_G cos(2 pi 2^{Mi} t) (theta_{Mi} * chi_G)(t) dt on [-1/2,1/2]
and compares each scale with the predicted main term (4/pi) E[m_i 1{S'_i = 0}] (Lemma 4.3).
Also checks the periodisation identity theta_j * P = 2 mean(P) for a 2^{-j}-periodic step function P.
"""
import itertools
import numpy as np

def bump(x):
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = np.exp(-1.0 / (1 - x[m] ** 2))
    return out

def make_g(h):
    """g = omega * 1_[3/4,7/4], omega supported in (-1/8,1/8), int omega = 1; sampled with step h."""
    s = np.arange(0, 2.0 + h, h)
    w_grid = np.arange(-0.125, 0.125 + h / 2, h)
    w = bump(w_grid / 0.125)
    w /= w.sum() * h
    ind = ((s >= 0.75) & (s < 1.75)).astype(float)
    g = np.convolve(ind, w, mode="same") * h
    return s, g

def digits_sign(t, pos):
    """s = +1 if binary digits (pos+1, pos+2) of frac(t) are 00 or 11, else -1."""
    f = np.mod(t * 2.0 ** pos, 1.0)
    q = np.floor(f * 4).astype(int)
    return np.where((q == 0) | (q == 3), 1.0, -1.0)

def main(k=3, M=5, P=21):
    n = 2 ** P
    h = 1.0 / n
    t = -0.5 + (np.arange(n) + 0.5) * h
    s_list = [digits_sign(t, M * i) for i in range(1, k + 1)]
    S = sum(s_list)
    chiG = (S > 0).astype(float)
    total = 0.0
    for i in range(1, k + 1):
        j = M * i
        # theta_j(s) = 2^j g(2^j |s|) sampled on the grid, support |s| <= 2^{1-j}
        L = int(np.ceil(2.0 ** (1 - j) / h)) + 1
        offs = np.arange(-L, L + 1) * h
        sg, g = make_g(h * 2.0 ** j)
        theta = 2.0 ** j * np.interp(np.abs(offs) * 2.0 ** j, sg, g, right=0.0)
        conv = np.convolve(chiG, theta, mode="same") * h
        term = np.sum(chiG * np.cos(2 * np.pi * 2.0 ** j * t) * conv) * h
        # prediction: (4/pi) E[m_i 1{S'_i = 0}] / 2 per "term" (Phi = sum 2*term)
        pred = 0.0
        for signs in itertools.product((1, -1), repeat=k):
            x_c = sum(signs[: i - 1])
            Sp = sum(signs) - signs[i - 1]
            if Sp != 0:
                continue
            rest = [sum(r) for r in itertools.product((1, -1), repeat=k - i + 1)]
            m_i = np.mean([1.0 if x_c + r > 0 else 0.0 for r in rest])
            pred += m_i * 2.0 ** (-k)
        pred *= 2.0 / np.pi
        print(f"scale i={i}: 2*term = {2*term:.5f}, predicted (4/pi)E[m_i 1(S'=0)] = {2*pred:.5f}")
        total += 2 * term
    print(f"Phi(L^-) (k={k}, M={M}) = {total:.5f}")
    # periodisation identity
    j = 6
    period = 2.0 ** (-j)
    Pfun = (np.mod(t, period) < 0.3 * period).astype(float) + 0.5 * (np.mod(t, period) > 0.8 * period)
    L = int(np.ceil(2.0 ** (1 - j) / h)) + 1
    offs = np.arange(-L, L + 1) * h
    sg, g = make_g(h * 2.0 ** j)
    theta = 2.0 ** j * np.interp(np.abs(offs) * 2.0 ** j, sg, g, right=0.0)
    conv = np.convolve(Pfun, theta, mode="same") * h
    mid = conv[n // 4: 3 * n // 4]
    print(f"periodisation: theta*P in [{mid.min():.5f}, {mid.max():.5f}], 2*mean(P) = {2*Pfun.mean():.5f}")

if __name__ == "__main__":
    main()
