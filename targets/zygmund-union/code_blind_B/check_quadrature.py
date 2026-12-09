"""Independent convention check for R3(b): integrate |f|^2 over J = [-1/8, 1/8] by quadrature
(mpmath, 60 digits) for the bottom eigenvector f of M_S, and compare with v^T M_S v.  Not part of the
rigorous certificate (which is the Arb Rayleigh-quotient enclosure in certify_witness.py)."""
import mpmath
mpmath.mp.dps = 60
for label, S in [("J_A u J_B", [1,5,6,8,14,24,35,49,61] + [2,3,4,7,10,12,16,23,33,47,59]),
                 ("own 20-element", [0,1,4,6,13,21,31,50,64] + [-4,2,3,5,7,8,15,23,32,36,46])]:
    S = sorted(S); n = len(S)
    chi = lambda r: mpmath.mpf(1)/4 if r == 0 else mpmath.sin(mpmath.pi*r/4)/(mpmath.pi*r)
    M = mpmath.matrix(n, n)
    for a in range(n):
        for b in range(n):
            M[a, b] = chi(S[b] - S[a])
    E, Q = mpmath.eigsy(M)
    k = min(range(n), key=lambda i: E[i])
    v = [Q[a, k] for a in range(n)]
    f2 = lambda x: abs(mpmath.fsum(v[a]*mpmath.expjpi(2*S[a]*x) for a in range(n)))**2
    # split J into pieces so Gauss-Legendre is accurate for this degree-61 trigonometric polynomial
    pts = [mpmath.mpf(-1)/8 + mpmath.mpf(j)/64 for j in range(17)]
    I = mpmath.quad(f2, pts)
    print(label, " quadrature int_J|f|^2 =", mpmath.nstr(I, 15), "  eigenvalue =", mpmath.nstr(E[k], 15),
          "  ||f||^2 =", mpmath.nstr(mpmath.fsum(t*t for t in v), 15))
