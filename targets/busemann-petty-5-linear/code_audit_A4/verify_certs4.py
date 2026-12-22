# Curated by Paata Ivanisvili
# Independent verification of the certificates of part A4: ../code_audit_A3/verify_certs3.py with two changes.
# (1) More candidates for the numbers theta = 2 b vt and theta_2 = Z b^2 ze on each box.  Every choice with vt, ze >= 0 is allowed by condition (P); no influence on the rigour.
# (2) For odd n another test of the high degrees in (S), see spectral4.
#   usage: python3 verify_certs4.py ../code_A4/certs_n9.txt [part parts]
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_audit_A3'))
import verify_certs3 as W
class Seg4(W.Seg3):
    hw = 0.
    def bound(s, a, b, D1, D2, c1, c2): s.hw = .5*(b-a+D2-D1); return super().bound(a, b, D1, D2, c1, c2)
    def choose(s, dat, D, c):
        m, kap, Ky0, A2, Gs, Fs = dat[2], dat[3], dat[4], dat[5], dat[7], dat[8]
        b = c*(1-D)/m; Ky = Ky0+sum(u*D**k-v*D**(k-1)*(1-D) for k, u, v in Fs); kp = kap-sum(g*D**i for i, g in Gs)/(2*c); Zb = s.Zf*b*b
        B2 = max((s.Rf*(1-D)/m)**2-1, 0.)+2.2*s.hw; best = None; zs = [0.]      # B2: about the largest value of R^2/h^2-1 on the box
        if B2 > 0:
            z = [abs(kp)*math.sqrt(A2/B2)/(s.Zf*b)*f for f in (1., .5, .25, .1)]
            if Ky < 0: z += [kp*kp/(-Ky*s.Zf)*1.0001, -Ky*D*D/B2**2/Zb, -.5*Ky*D*D/B2**2/Zb]
            if D*D > .3*A2*B2: z += [1.3, 2., 4., 11., 41.]
            zs += [x-1 for x in z if 1 < x < 1e12]
        for ze in zs:
            Zz = s.Zf*(1+ze)
            for vt in (kp+Zz*b*D/A2, kp+math.sqrt(max(0., -Ky*Zz)), kp, 0.):
                vt = max(vt, 0.); u = -2*b*vt*D+ze*Zb*B2+max(0., A2*(Ky+(vt-kp)**2/Zz))
                if best is None or u < best[0]: best = (u, vt, ze)
        return best[1], best[2]
W.Seg3 = Seg4

V1 = W.V1; arb, fmpq = W.arb, W.fmpq
def spectral4(C):
    """(S).  n even: exact polynomials in l, all degrees (as in the audits A2 and A3).  n odd: every even l <= L in ball arithmetic; for l > L a concavity argument:
       M(nu,lam) = A(nu)+lam B(nu),  A = T0+nu(e s^T+s e^T)+eta nu^2 e e^T,  B = T1+nu(e t^T+t e^T)-Z nu^2 e e^T.  If eta-Z lam_L <= 0, then B and M(.,lam_L) are concave
       functions of nu (in the order of symmetric matrices), so it is enough that they are positive definite at the two points nu = +-nu_L; and then
       M(nu_l,lam_l) = M(nu_l,lam_L)+(lam_l-lam_L)B(nu_l) > 0 for all l > L, because |nu_l| <= nu_L and lam_l >= lam_L."""
    n, k = C.n, C.k
    if n % 2 == 0:
        nr = C.near; C.near = 0
        try: return V1.spectral(C)
        finally: C.near = nr
    if not all(d > 0 for d in V1.minors(C.T0, list(range(1, k)))): return False, "l=0"
    A = lambda M: [[arb(x) for x in r] for r in M]
    T0, T1, s, t = A(C.T0), A(C.T1), [arb(x) for x in C.sig], [arb(x) for x in C.tau]; eta, Z = arb(C.eta), arb(C.Z); Om = arb(sum((o[2] for o in C.om), fmpq(0)))
    def pos(u, v, nu, extra=arb(0), skip=None):       # u*A(nu)+v*B(nu)+extra*e e^T > 0 ?
        M = [[u*T0[i][j]+v*T1[i][j] for j in range(k)] for i in range(k)]
        for j in range(k): e = nu*(u*s[j]+v*t[j]); M[0][j] = M[0][j]+e; M[j][0] = M[j][0]+e
        M[0][0] = M[0][0]+nu*nu*(u*eta-v*Z)+extra; idx = [i for i in range(k-1, -1, -1) if i != skip]
        return V1.ldl([[M[i][j] for j in idx] for i in idx])
    nu = arb(1); one = arb(1); nxt = 64
    for l in range(2, 200001, 2):
        nu = -nu*(l-1)/(n-3+l); lam = arb(l*(l+n-2))
        if not (pos(one, lam, nu, Om, 1) if l == 2 else pos(one, lam, nu)): return False, "l=%d" % l
        if l == nxt:
            nb = abs(nu).upper(); nxt *= 2
            if eta-Z*lam < 0 and all(pos(arb(0), one, x) and pos(one, lam, x) for x in (nb, -nb)): return True, "l<=%d one by one, l>%d by concavity" % (l, l)
    return False, "tail"
W.spectral3 = spectral4
if __name__ == "__main__": W.main()
