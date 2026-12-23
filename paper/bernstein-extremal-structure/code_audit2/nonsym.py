# Numerical experiment on open question 3 (evidence only, not a proof): p = 1, L = 1/2.
# cosh psi(z) = (Q(z) + i z)/L with a REAL polynomial Q of degree 2m, Q(0) = L. For every real x the equation
# L sin v sinh u = x then holds exactly. The critical values at z_k (k = 1..m-1) in the upper half-plane are (-1)^k.
# Q even is family II; here Q'(0) = h is prescribed, so h != 0 gives a non-symmetric solution.
import mpmath as mp
from families import setup, solve_family
setup(110)
L = mp.mpf(1)/2
def solve(m, hs):
    n = 2*m
    a, M, t, sh = solve_family('1', m, 2, L/n)
    b = [mp.mpf(0)]*(2*m+1)
    for j in range(m+1): b[2*j] = (-1)**j*a[j]*n
    ze = [mp.mpc(0, mp.sqrt(t[k])) for k in range(1, m)]
    out = []; prev = None
    for h in hs:
        cur = (list(b), list(ze))
        if prev is not None:
            b = [2*x-y for x, y in zip(b, prev[0])]; ze = [2*x-y for x, y in zip(ze, prev[1])]
        prev = cur if out else None
        for it in range(40):
            N = 4*m-2; J = mp.matrix(N, N); F = mp.matrix(N, 1); row = 0
            for k, z in enumerate(ze, 1):
                pw = [mp.mpc(1)]
                for j in range(2*m): pw.append(pw[-1]*z)
                Q0 = sum(b[j]*pw[j] for j in range(2*m+1)); Q1 = sum(j*b[j]*pw[j-1] for j in range(1, 2*m+1))
                Q2 = sum(j*(j-1)*b[j]*pw[j-2] for j in range(2, 2*m+1))
                f = (Q0+1j*n*z)/L-(-1)**k; g = Q1+1j*n; c = 2*m+2*(k-1)
                for j in range(1, 2*m+1):
                    d = pw[j]/L; e = j*pw[j-1]
                    J[row, j-1] = d.real; J[row+1, j-1] = d.imag; J[row+2, j-1] = e.real; J[row+3, j-1] = e.imag
                for r0, D in ((row, g/L), (row+2, Q2)):
                    J[r0, c] = D.real; J[r0, c+1] = -D.imag; J[r0+1, c] = D.imag; J[r0+1, c+1] = D.real
                F[row], F[row+1], F[row+2], F[row+3] = f.real, f.imag, g.real, g.imag; row += 4
            for j in range(2, 2*m+1, 2): J[row, j-1] = mp.mpf((-1)**(j//2))/L
            F[row] = (sum(b[j]*(-1)**(j//2) for j in range(0, 2*m+1, 2))-n)/L-(-1)**m
            J[row+1, 0] = mp.mpf(1)/n; F[row+1] = b[1]/n-h
            col = [max(abs(J[i, j]) for i in range(N)) for j in range(N)]
            for j in range(N):
                for i in range(N): J[i, j] /= col[j]
            for i in range(N):
                rw = max(abs(J[i, j]) for j in range(N)); F[i] /= rw
                for j in range(N): J[i, j] /= rw
            s = mp.lu_solve(J, F); s = [s[j]/col[j] for j in range(N)]
            for j in range(1, 2*m+1): b[j] -= s[j-1]
            ze = [z-mp.mpc(s[2*m+2*k], s[2*m+2*k+1]) for k, z in enumerate(ze)]
            if max(abs(s[2*m+q]) for q in range(2*m-2)) < mp.mpf(10)**(-40): break
        out.append((h, list(b), list(ze), it))
    return n, out
def psi(b, n, x):
    x = mp.mpf(x); C = (mp.polyval(b[::-1], x/n)+1j*x)/L
    w = mp.acosh(C if x > 0 else mp.conj(C)); return mp.mpc(mp.sign(x)*w.real, w.imag)
hs = [mp.mpf(k)/200 for k in range(0, 21)]
for m in (8, 11, 14, 17):
    n, out = solve(m, hs)
    for h, b, ze, it in (out[0], out[10], out[20]):
        vals = [psi(b, n, x) for x in (-8, -4, -1, 1, 4, 8)]
        print('m=%d h=%s Newton steps %d | psi(x), x=-8,-4,-1,1,4,8:' % (m, mp.nstr(h, 3), it), '  '.join('%s%+.4fi' % (mp.nstr(v.real, 6), float(v.imag)) for v in vals), '| z_1..z_3 =', [mp.nstr(z*n, 5) for z in ze[:3]])
