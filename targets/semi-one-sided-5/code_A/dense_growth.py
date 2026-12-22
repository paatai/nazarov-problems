# Curated by Paata Ivanisvili
# Dense head K = {1,...,n}, one atom of mass M (mpmath, 60 digits): the minimizer has |v(zeta)|^2 = (sum E_q)^2 and |v|^2 = sum E_q^2, so
#   U = int |v|^2 dmubar / |v|^2 = (sum_{q<=n} E_q)^2 / sum_{q<=n} E_q^2,   R_n = cost({1..n})^2 / cost({1..n-1})^2 = 1 + E_n^2 / sum_{q<n} E_q^2.
# Printed for each n: sup over M = 2^i, -14 <= i <= 8, of U / (1 + (n/M)^{1/2}) and of R_n / (1 + M/n)^2.
import mpmath as mp
mp.mp.dps = 60

def E(M, n):
    e = [mp.mpf(1)]
    for q in range(1, n + 1): e.append(mp.fsum(j * e[q - j] for j in range(1, q + 1)) * 2 * M / q)
    return e

if __name__ == "__main__":
    print("dense head, one atom: sup over M = 2^i (-14 <= i <= 8)")
    for n in (4, 8, 16, 32, 64):
        b, bR = (0, None), (0, None)
        for i in range(-14, 9):
            M = mp.mpf(2) ** i; e = E(M, n); s1 = mp.fsum(e); s2 = mp.fsum(x * x for x in e)
            v = s1 ** 2 / s2 / (1 + mp.sqrt(n / M)); w = s2 / (s2 - e[-1] ** 2) / (1 + M / n) ** 2
            if v > b[0]: b = (v, M)
            if w > bR[0]: bR = (w, M)
        print("  n = %2d: U/(1+(n/M)^(1/2)) <= %.4f (at M = %s);  R_n/(1+M/n)^2 <= %.4f (at M = %s)" % (n, b[0], mp.nstr(b[1], 4), bR[0], mp.nstr(bR[1], 4)))
