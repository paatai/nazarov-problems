"""Check (mpmath, 50 digits) the closed form of the remainder Gram matrix G = I - X^*X via the discrete Bessel kernel
S(p,q) = sum_{a>=0} J_{p+a} J_{q+a} = (Lam/2)(J_{p-1}J_q - J_p J_{q-1})/(p-q)  (p != q),
G[l',l] = i^{l'-l} S(n-l, n-l') - i^{-l-l'-2} S(n-l, n+l'+2) - i^{l+l'+2} S(n+l+2, n-l') + i^{l-l'} S(n+l+2, n+l'+2).
Infinite sums are truncated at order K, where J_K(Lam) < 1e-60."""
import os
import mpmath as mp
mp.mp.dps = 50
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_bessel_kernel.txt"), "w")
def say(s):
    print(s, flush=True); out.write(s + "\n")
for (n, D) in [(5, 7.3), (8, 20.0), (12, 40.0), (16, 31.7), (24, 72.0)]:
    Lam = mp.mpf(3) * mp.mpf(D) / 2
    K = int(Lam + 12 * float(Lam) ** (1 / 3.) + 4 * n + 120)
    J = [mp.besselj(k, Lam) for k in range(K + 1)]
    def Jz(k):
        return J[k] if k >= 0 else (-1) ** (-k) * J[-k]
    def S_closed(p, q):
        if p == q:
            return mp.fsum(J[p + a] ** 2 for a in range(K - p + 1))
        return (Lam / 2) * (Jz(p - 1) * Jz(q) - Jz(p) * Jz(q - 1)) / (p - q)
    def S_sum(p, q):
        return mp.fsum(J[p + a] * J[q + a] for a in range(K - max(p, q) + 1))
    errS = max(abs(S_closed(p, q) - S_sum(p, q)) for p in range(1, 2 * n + 3) for q in range(1, 2 * n + 3) if p != q)
    ipow = lambda m: [1, 1j, -1, -1j][m % 4]
    c = lambda m: ipow(m) * Jz(m)
    X = [[c(k - l) - c(k + l + 2) for l in range(n)] for k in range(n)]
    errG = 0
    for l in range(n):
        for lp in range(n):
            G = (1 if l == lp else 0) - mp.fsum(mp.conj(X[k][lp]) * X[k][l] for k in range(n))
            Gc = (ipow(lp - l) * S_closed(n - l, n - lp) - ipow(-l - lp - 2) * S_closed(n - l, n + lp + 2)
                  - ipow(l + lp + 2) * S_closed(n + l + 2, n - lp) + ipow(l - lp) * S_closed(n + l + 2, n + lp + 2))
            errG = max(errG, abs(G - Gc))
    say(f"n={n} D={D}: max |S_closed - S_sum| = {mp.nstr(errS, 3)}, max |G - G_closed| = {mp.nstr(errG, 3)}")
out.close()
