# Curated by Paata Ivanisvili
# E = {theta : binary digits omega_p = 0 for p in P}, Lambda_0 = {2^k : 1 <= k <= K}.
# lambda_min of the Gram matrix (int_E e_{n-m}) and -log(lambda_min/|E|) / L^2, L = log(2/|E|).
from mpmath import mp, mpf, mpc, matrix, eigsy, expjpi, pi, log, sin
mp.dps = 120

def hat(m, P, J):
    # Fourier coefficient int_E e(-m theta) dtheta, digits > J free (absorbed in the tail factor)
    if m == 0:
        return mpf(2) ** (-len(P))
    v = mpc(1)
    for j in range(1, J + 1):
        if j in P:
            v *= mpf(1) / 2
        else:
            v *= (1 + expjpi(-2 * mpf(m) / 2 ** j)) / 2
    # tail: average over the arc [0, 2^-J): int_0^{2^-J} e(-m t) dt * 2^J
    x = mpf(m) / 2 ** J
    v *= (1 - expjpi(-2 * x)) / (2j * pi * x)
    return v

def lam_min(P, K, J):
    n = [2 ** k for k in range(1, K + 1)]
    A = matrix(K, K)
    cache = {}
    for i in range(K):
        for j in range(K):
            d = n[j] - n[i]
            if d not in cache:
                cache[d] = hat(d, P, J)
            A[i, j] = cache[d]
    # A is Hermitian; use the real symmetric 2K x 2K form
    B = matrix(2 * K, 2 * K)
    for i in range(K):
        for j in range(K):
            B[i, j] = A[i, j].real; B[i + K, j + K] = A[i, j].real
            B[i, j + K] = -A[i, j].imag; B[i + K, j] = A[i, j].imag
    ev = eigsy(B, eigvals_only=True)
    return min(ev)

def report(name, P, K, J):
    m = len(P); L = log(mpf(2) ** (m + 1))
    lm = lam_min(P, K, J)
    r = -log(lm * 2 ** m) / L ** 2
    print(f"{name:34s} |P|={m:2d} K={K:2d}  log10(lmin/|E|)={mp.nstr(mp.log10(lm*2**m),6):>10s}  -log(lmin/|E|)/L^2={mp.nstr(r,5)}")

if __name__ == "__main__":
    for m in (2, 4, 6, 8):
        report(f"arc (digits 1..{m})", set(range(1, m + 1)), m + 4, 3 * m + 8)
        report(f"digits 5..{m+4} (fine periodic)", set(range(5, m + 5)), m + 8, 3 * m + 12)
        report(f"every second digit 1,3,..", set(range(1, 2 * m, 2)), 2 * m + 3, 4 * m + 8)
        report(f"two runs of {m//2}, gap 2", set(range(1, m // 2 + 1)) | set(range(m // 2 + 3, m + 3)), m + 6, 3 * m + 12)
