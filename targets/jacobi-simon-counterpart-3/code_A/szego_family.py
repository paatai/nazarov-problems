"""Real Verblunsky coefficients alpha_n = 2c cos(theta_0 n + tau) (one real harmonic, period 2N for theta_0 = pi l0/N),
their image J under the Szego map (Geronimus relations; J is N-periodic), and the gaps of J.
Prints for every gap/edge of J the power of c and the coefficient: Lukic's conditions only see the harmonic,
so every gap at a noncritical energy of order c^k with k <= 3 is an obstruction for a zero of multiplicity 6."""
import mpmath as mp
from gaps_periodic import spectrum_edges
mp.mp.dps = 50


def geronimus(alpha):
    """alpha: list of length 2N (periodic); returns N-periodic p, q with p[n] = J_{n-1,n}, q[n] = J_{n,n}"""
    L = len(alpha)
    N = L // 2
    a = lambda k: alpha[k % L]
    # Simon, OPUC, Section 13.1: site n (0-based) has diagonal b_{n+1}, the bond (n-1, n) has a_n
    p = [mp.sqrt((1 - a(2 * n - 3)) * (1 - a(2 * n - 2) ** 2) * (1 + a(2 * n - 1))) for n in range(N)]
    q = [(1 - a(2 * n - 1)) * a(2 * n) - (1 + a(2 * n - 1)) * a(2 * n - 2) for n in range(N)]
    return p, q


def run(N, l0, tau, ks=range(6, 10)):
    th = mp.pi * l0 / N
    rows = []
    for k in ks:
        c = mp.mpf(2) ** -k
        alpha = [2 * c * mp.cos(th * n + tau) for n in range(2 * N)]
        p, q = geronimus(alpha)
        e = spectrum_edges(p, q)
        rows.append((c, [e[0] + 2] + [e[2 * i] - e[2 * i - 1] for i in range(1, N)] + [e[-1] - 2]))
    out = []
    for i in range(N + 1):
        v = [r[1][i] for r in rows]
        if v[-1] == 0 or v[-2] == 0 or abs(v[-1]) < mp.mpf(10) ** -40:
            pw, co = float('inf'), 0.0
        else:
            pw = float(mp.log(abs(v[-2] / v[-1])) / mp.log(2))
            co = float(v[-1] / rows[-1][0] ** round(pw))
        E = -2.0 if i == 0 else (2.0 if i == N else float(2 * mp.cos(mp.pi * (N - i) / N)))
        tag = ''
        if i not in (0, N):
            ang = mp.pi * (N - i) / N            # gap at 2cos(ang); compare with theta_0 and 3 theta_0
            if abs(mp.cos(ang) - mp.cos(th)) < 1e-30:
                tag = 'x0'
            elif abs(mp.cos(ang) - mp.cos(3 * th)) < 1e-30:
                tag = '3th'
        else:
            if abs(mp.cos(3 * th) - (1 if i == N else -1)) < 1e-30:
                tag = '3th'
        out.append(f'{E:+.3f}{tag:>3}: c^{pw:4.2f} x {co:+.4e}')
    print(f'N={N} l0={l0} theta0={float(th):.4f} x0={float(2 * mp.cos(th)):+.4f} tau={float(tau):.2f}', flush=True)
    for o in out:
        print('     ' + o)


if __name__ == '__main__':
    for N, l0 in ((2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (6, 1), (7, 2), (8, 3)):
        run(N, l0, mp.mpf('0.3'))
