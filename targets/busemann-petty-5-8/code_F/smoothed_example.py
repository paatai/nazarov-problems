"""n = 5 (nu = 3/2): a piecewise-constant phi with S^-(phi) = 2 whose Psi = I^{3/2} phi has
S^-(Psi|(0,1)) = 2 and Psi(1) = 0 (evidence that sign counting alone cannot exclude m = 2).

phi = c_j / w on [tau_j, tau_j + w), j = 1,2,3 (zero elsewhere); c_3 is re-solved so that Psi(1) = 0.
Psi is explicit: Gamma(5/2) Psi(t) = sum_j (c_j/w) [ (t-tau_j)_+^{3/2} - (t-tau_j-w)_+^{3/2} ].
Evaluated in 50-digit arithmetic on a grid of 40000 points plus a refinement near each sign change.
"""
import mpmath as mp

mp.mp.dps = 50
nu = mp.mpf(3) / 2
tau = [mp.mpf("0.0111"), mp.mpf("0.0155"), mp.mpf("0.9933")]
c12 = [mp.mpf("48841.13911"), mp.mpf("-48951.90949")]


def G(t, a, b):
    f = lambda x: (x if x > 0 else mp.mpf(0)) ** (nu)
    return f(t - a) - f(t - b)


def build(w):
    w = mp.mpf(w)
    A = sum(c12[j] / w * G(mp.mpf(1), tau[j], tau[j] + w) for j in range(2))
    B = G(mp.mpf(1), tau[2], tau[2] + w) / w
    c3 = -A / B
    c = c12 + [c3]
    return c, (lambda t: sum(c[j] / w * G(t, tau[j], tau[j] + w) for j in range(3)))


def count(P, N=40000):
    ts = [mp.mpf(i) / N for i in range(1, N)]
    vals = [P(t) for t in ts]
    s = [(ts[i], mp.sign(v)) for i, v in enumerate(vals) if v != 0]
    ch = [(s[i - 1][0], s[i][0]) for i in range(1, len(s)) if s[i][1] != s[i - 1][1]]
    return ch


if __name__ == "__main__":
    for w in ["1e-6", "1e-5", "1e-4"]:
        c, P = build(w)
        ch = count(P)
        roots = []
        for (a, b) in ch:
            try:
                roots.append(mp.findroot(P, (a, b), solver="bisect"))
            except Exception:
                roots.append((a + b) / 2)
        print(f"w={w}: c3={mp.nstr(c[2], 8)} (>0: {c[2] > 0}); Psi(1)={mp.nstr(P(mp.mpf(1)), 3)}; "
              f"S^-(Psi|(0,1))={len(ch)}; sign changes at {[mp.nstr(r, 6) for r in roots]}; "
              f"signs of Psi at 0.5, 0.9925, 0.999: {[int(mp.sign(P(mp.mpf(x)))) for x in ('0.5','0.9925','0.999')]}")
