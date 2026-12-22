"""N-periodic two-sided Jacobi matrices with the interlaced sequence x_{2n} = 2(p_n-1), x_{2n+1} = q_n.
x = first harmonic c at theta_0 = pi l0/N, optionally plus the quadratic correction Q(x) of the second order
(the correction that is right for a zero of multiplicity 4), computed exactly on the periodic sequence.
Prints the displacements of the band edges and all gap lengths for c = 2^-k, and the observed powers of c."""
import sys
import mpmath as mp
mp.mp.dps = 60


def spectrum_edges(p, q):
    """p[0..N-1], q[0..N-1] with J_{n-1,n} = p_n (n mod N); returns sorted eigenvalues of the periodic and antiperiodic problems"""
    N = len(p)
    ev = []
    for s in (1, -1):
        M = mp.zeros(N)
        for n in range(N):
            M[n, n] += q[n]
            m = (n + 1) % N
            w = p[(n + 1) % N] * (1 if n + 1 < N else s)
            if N == 1:
                M[0, 0] += 2 * w
            else:
                M[n, m] += w
                M[m, n] += w
        ev += [mp.re(e) for e in mp.eigsy(M, eigvals_only=True)]
    return sorted(ev)


def second_order_Q(x):
    """Q(x) = (1/8)[ ((S+1)(S-1)^{-1} x)^2 + (-1)^j ((S-1)(S+1)^{-1} x)^2 ] on a periodic sequence of even length L,
    with the convention that the multiplier is 0 at the frequencies 0 and pi (the pole or the zero of the multiplier)."""
    L = len(x)
    w = [mp.expjpi(mp.mpf(2) * k / L) for k in range(L)]
    X = [mp.fsum(x[j] * mp.conj(w[(j * k) % L]) for j in range(L)) / L for k in range(L)]
    def mult(f):
        Y = [X[k] * f(k) for k in range(L)]
        return [mp.re(mp.fsum(Y[k] * w[(j * k) % L] for k in range(L))) for j in range(L)]
    a = mult(lambda k: 0 if k == 0 else (w[k] + 1) / (w[k] - 1))
    b = mult(lambda k: 0 if 2 * k == L else (w[k] - 1) / (w[k] + 1))
    return [(a[j] ** 2 + (-1) ** j * b[j] ** 2) / 8 for j in range(L)]


def coefficients(N, l0, c, phase, corr):
    L = 2 * N
    th = mp.pi * l0 / N
    x = [2 * mp.re(c * mp.expj(phase) * mp.expj(th * j)) for j in range(L)]
    if corr:
        Q = second_order_Q(x)
        # noncritical part of Q only: remove its component at +-theta_0 (it is of third order for one harmonic, zero here)
        x = [x[j] - Q[j] for j in range(L)]
    p = [1 + x[2 * n % L] / 2 for n in range(N)]
    q = [x[(2 * n + 1) % L] for n in range(N)]
    return p, q


def report(N, l0, phase, corr):
    print(f'N = {N}, x_0 = 2 cos({l0} pi/{N}), phase {float(phase):.3f}, ' + ('with' if corr else 'without') + ' quadratic correction')
    rows = []
    for k in range(4, 9):
        c = mp.mpf(2) ** -k
        p, q = coefficients(N, l0, c, phase, corr)
        e = spectrum_edges(p, q)
        rows.append([e[0] + 2] + [e[2 * i] - e[2 * i - 1] for i in range(1, N)] + [e[-1] - 2])
    names = ['E_- + 2'] + ['gap at %.3f' % float(2 * mp.cos(mp.pi * (N - i) / N)) for i in range(1, N)] + ['E_+ - 2']
    for i, nm in enumerate(names):
        v = [r[i] for r in rows]
        pw = [float(mp.log(abs(v[j] / v[j + 1])) / mp.log(2)) if v[j + 1] != 0 and v[j] != 0 else float('inf') for j in range(len(v) - 1)]
        print('   %-14s' % nm, ' '.join('%11.3e' % float(t) for t in v), '  powers', ' '.join('%5.2f' % t for t in pw))
    sys.stdout.flush()


if __name__ == '__main__':
    report(2, 1, mp.mpf('0.4'), False)
    report(2, 1, mp.mpf('0.4'), True)
    for N, l0 in ((3, 1), (4, 1), (5, 1), (5, 2), (7, 2)):
        report(N, l0, mp.mpf('0.3'), True)
