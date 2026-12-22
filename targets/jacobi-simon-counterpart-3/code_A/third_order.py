"""Third-order gaps for N-periodic Jacobi matrices whose interlaced sequence x solves
   x = c-wave - (noncritical part of Q(x))   (version 'full': the condition b(S)(x+Q(x)) in l^2 for power-law amplitudes)
   x = c-wave - (noncritical part of Q(c-wave))   (version 'crit': Q applied to the critical part only).
Prints (gap length)/c^3 at the energies 2cos(3 theta_0), and all gaps with their powers."""
import mpmath as mp
from gaps_periodic import spectrum_edges, second_order_Q


def fourier(x):
    L = len(x)
    w = [mp.expjpi(mp.mpf(2) * k / L) for k in range(L)]
    return [mp.fsum(x[j] * mp.conj(w[(j * k) % L]) for j in range(L)) / L for k in range(L)], w


def noncritical(Q, crit):
    L = len(Q)
    X, w = fourier(Q)
    for k in crit:
        X[k % L] = mp.mpf(0)
    return [mp.re(mp.fsum(X[k] * w[(j * k) % L] for k in range(L))) for j in range(L)]


def sequence(N, l0, c, phase, version):
    L = 2 * N
    th = mp.pi * l0 / N
    wave = [2 * mp.re(c * mp.expj(phase) * mp.expj(th * j)) for j in range(L)]
    crit = (l0, L - l0)
    x = wave[:]
    for _ in range(1 if version == 'crit' else 6):
        Q = second_order_Q(wave if version == 'crit' else x)
        nc = noncritical(Q, crit)
        x = [wave[j] - nc[j] for j in range(L)]
    p = [1 + x[2 * n % L] / 2 for n in range(N)]
    q = [x[(2 * n + 1) % L] for n in range(N)]
    return p, q


if __name__ == '__main__':
    ks = range(5, 9)
    for N, l0 in ((4, 1), (5, 2), (7, 1), (7, 2), (7, 3), (9, 2), (11, 3)):
        th = mp.pi * l0 / N
        i3 = (3 * l0) % N                       # gap index of 3 theta_0 (energies +-2cos)
        tgt = {i3: '2cos3th', (N - i3) % N: '-2cos3th'}
        for version in ('full', 'crit'):
            rows = []
            for k in ks:
                c = mp.mpf(2) ** -k
                e = spectrum_edges(*sequence(N, l0, c, mp.mpf('0.3'), version))
                g = [e[0] + 2] + [e[2 * i] - e[2 * i - 1] for i in range(1, N)] + [e[-1] - 2]
                rows.append((c, g))
            out = []
            for i in range(N + 1):
                v = [r[1][i] for r in rows]
                pw = float(mp.log(abs(v[-2] / v[-1])) / mp.log(2)) if v[-1] != 0 and v[-2] != 0 else float('inf')
                E = -2 if i == 0 else (2 if i == N else float(2 * mp.cos(mp.pi * (N - i) / N)))
                mark = '*' if (i not in (0, N) and (N - i) in tgt) else ' '
                out.append(f'{E:+.2f}{mark}:p{pw:4.2f}/{float(v[-1] / rows[-1][0] ** round(pw)) if pw < 9 else 0:+.4f}')
            print(f'N={N} l0={l0} x0={float(2 * mp.cos(th)):+.3f} {version}: ' + '  '.join(out), flush=True)
