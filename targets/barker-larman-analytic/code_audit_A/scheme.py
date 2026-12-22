# Curated by Paata Ivanisvili
# Hostile audit A, test 1: the whole scheme of Sections 4-6 (written from the text only, own code).
# Two approximate loops y_+, y_- are corrected at the same time by ONE function phi. The corrections of phi have poles on the two
# arcs of Section 5.1: arc of y_+ at Re x=0, height -h, arc of y_- at Re x=1/delta, height -(h+D). Everything is done on horizontal
# lines Im x = -height in complex time, 80-bit arithmetic. At the end the body K is built and its chords are measured.
# usage: python3 scheme.py N p delta steps
import sys, numpy as np, scipy.fft as sf
LD, CLD = np.longdouble, np.clongdouble
N, p, delta, J = int(sys.argv[1]), int(sys.argv[2]), LD(sys.argv[3]), int(sys.argv[4])
PI = LD('3.14159265358979323846264338327950288'); beta = PI*p/N; tb = np.tan(beta); per = 2*PI/N
kap = 2*np.arcsinh(delta); X, M, Mp, K = int(np.ceil(30/float(kap))), 32, 32, 12
s = np.arange(-X*M, X*M+1)/LD(M); n = len(s); right = s >= 0
d = LD('0.3')
H0 = LD('3.6'); tau = H0*delta
b0 = 8*tb/(3*N); D = b0*delta*LD('1.3')          # D plays the role of the constant called d (sans serif) in 5.1
Gam = lambda t, sg: 2*np.tan(t/2)/(1-sg*tb*np.tan(t/2))
dGam = lambda t, sg: 1/(np.cos(t/2)-sg*tb*np.sin(t/2))**2
pp = lambda T: LD(4)/N*np.arctan(np.exp(-2*T))
class Line:
    """values of one loop on Im x=-h: y, v=varpi-y (both with relative precision), y'"""
    def __init__(L, sg, h):
        L.sg, L.h = sg, h; x = L.x = s.astype(CLD)-1j*h
        q = kap*x/2; T = q-LD(sg)/3*delta*tb*(pp(q)-per/2); dT = kap/2*(1+LD(sg)/3*delta*tb*4/N/np.cosh(kap*x))
        L.y, L.v = pp(T), LD(4)/N*np.arctan(np.exp(2*T)); L.dy = -LD(4)/N/np.cosh(2*T)*dT
    def u(L): return np.where(right, L.y, -L.v)         # y modulo varpi, with relative precision at both ends
    def Del(L):                                         # y(x+1)-y(x)
        r = np.zeros(n, CLD); r[:-M] = np.where(right[:-M], L.y[M:]-L.y[:-M], L.v[:-M]-L.v[M:]); return r
    def eps(L, phi):
        G = Gam(L.Del(), L.sg); e = np.zeros(n, CLD); e[M:-M] = G[M:-M]-G[:-2*M]; e -= phi(L.u()); e[:M] = 0; e[-M:] = 0; return e
class Corr:
    """V_1(u) = sum w K(u,c) + conjugate part; value and derivative"""
    def __init__(C, c, w): C.c, C.w = np.concatenate([c, c.conj()]), np.concatenate([w, w.conj()])
    def both(C, u):
        A = N*u/2; sA, cA = np.sin(A), np.cos(A); V, dV = np.zeros(len(u), CLD), np.zeros(len(u), CLD)
        for c, w in zip(C.c, C.w):
            sB, cB = np.sin(N*c/2), np.cos(N*c/2); den = sA*cB-cA*sB; cot = (cA*cB+sA*sB)/den; f = LD(N)/2/sB**4*w
            V += f*sA**4*cot; dV += f*LD(N)/2*(4*sA**3*cA*cot-sA**4/den**2)
        return V, dV
heights = [H0-2*d*j for j in range(J+1)]                 # E-line of step j; poles at height-d
lines = {}
for sg in (1, -1):
    off = LD(0) if sg > 0 else D
    for a in heights: lines[sg, 'E', len([1 for k in lines if k[0] == sg and k[1] == 'E'])] = Line(sg, a+off); lines[sg, 'P', len([1 for k in lines if k[0] == sg and k[1] == 'P'])] = Line(sg, a-d+off)
    lines[sg, 'R', 0] = Line(sg, LD(0))
phi0 = lambda u: 4*delta**2/N*np.sin(N*u); corr = []
phi = lambda u: phi0(u)+sum(C.both(u)[1] for C in corr)
om = 1/np.cosh(kap*s); ks = np.arange(1, K+1); F = np.exp(-2j*PI*np.outer(ks, s))/M
start = {1: X*M, -1: X*M+int(np.rint(1/float(delta)))*M}
nrm = lambda e: float(np.abs(e/om**2)[om > LD('1e-5')].max())     # rounding errors make smaller values of omega meaningless
print('N=%d p=%d delta=%s  tan(beta)=%.4f  H0*delta=%.3f  offset D=%.4f  (b0*delta*h_pole: %s)' % (N, p, sys.argv[3], tb, tau, D, ' '.join('%.3f' % float(b0*delta*(a-d)) for a in heights[:J])))
for j in range(J+1):
    E = {sg: lines[sg, 'E', j].eps(phi) for sg in (1, -1)}
    print('step %d: sup|eps|/omega^2 on the E-lines: + %.2e  - %.2e ; on the real axis: + %.2e  - %.2e' % (j, nrm(E[1]), nrm(E[-1]), nrm(lines[1, 'R', 0].eps(phi)), nrm(lines[-1, 'R', 0].eps(phi))), flush=True)
    if j == J: break
    P = {sg: lines[sg, 'P', j] for sg in (1, -1)}; idx = {sg: start[sg]+np.arange(Mp)*(M//Mp) for sg in (1, -1)}
    c = {sg: P[sg].y[idx[sg]] for sg in P}; dc = {sg: P[sg].dy[idx[sg]] for sg in P}; ph = {sg: np.exp(2j*PI*np.outer(ks, s[idx[sg]]))/Mp for sg in P}
    A, Bm, rhs = np.zeros((2*K, 2*K), CLD), np.zeros((2*K, 2*K), CLD), np.zeros(2*K, CLD); mean = []
    for a, sg in enumerate((1, -1)):
        LE, h = lines[sg, 'E', j], P[sg].h; Ee = LE.dy*E[sg]; mean.append(abs(Ee.sum()/M)/np.abs(Ee).max())
        rhs[a*K:(a+1)*K] = np.exp(2*PI*ks*(h-LE.h))/(2j*PI*ks)*(F@Ee)
        LT = lines[sg, 'E', j+1]; uT = LT.u(); sA, cA = np.sin(N*uT/2), np.cos(N*uT/2)
        for b, tq in enumerate((1, -1)):
            for conj in (0, 1):
                cc = c[tq].conj() if conj else c[tq]; dd = dc[tq].conj() if conj else dc[tq]; G = np.zeros((K, Mp), CLD)
                for m in range(Mp):
                    sB, cB = np.sin(N*cc[m]/2), np.cos(N*cc[m]/2); G[:, m] = F@(LD(N)/2*(sA/sB)**4*(cA*cB+sA*sB)/(sA*cB-cA*sB)*dd[m])
                blk = np.exp(2*PI*ks*(h-LT.h))[:, None]*(G@(ph[tq].conj() if conj else ph[tq]).T)
                (Bm if conj else A)[a*K:(a+1)*K, b*K:(b+1)*K] = blk
    Q = A/(-2j*PI); big = np.block([[A, Bm], [Bm.conj(), A.conj()]]).astype(complex); g = np.linalg.solve(big, np.concatenate([rhs, rhs.conj()]).astype(complex)).astype(CLD)
    for _ in range(3): res = np.concatenate([rhs, rhs.conj()])-np.block([[A, Bm], [Bm.conj(), A.conj()]])@g; g = g+np.linalg.solve(big, res.astype(complex)).astype(CLD)
    print('   matrix G/(-2 pi i): |diag-1| %.1e ; off-diagonal k=1,2,3: (+,-) %s  (-,+) %s ; max other %.1e ; conj part %.1e ; relative mean of E %.1e %.1e' % (float(np.abs(np.diag(Q)-1).max()), np.array2string(np.abs(np.diag(Q[:K, K:]))[:3].astype(float), precision=3), np.array2string(np.abs(np.diag(Q[K:, :K]))[:3].astype(float), precision=3),
          float(max(np.abs(Q[i, l]) for i in range(2*K) for l in range(2*K) if i % K != l % K)), float(np.abs(Bm).max()/(2*PI)), *map(float, mean)), flush=True)
    g = {1: g[:K], -1: g[K:2*K]}; C = Corr(np.concatenate([c[1], c[-1]]), np.concatenate([(ph[sg].T@g[sg])*dc[sg] for sg in (1, -1)]))
    for key, L in lines.items():
        if key[1] != 'R' and key[2] <= j: continue
        ep = L.eps(phi); V, nu = C.both(L.u()); r = L.dy*(nu-ep); r[:M] = 0; r[-M:] = 0; m = r[:n-1].reshape(-1, M)          # rows: integer shifts
        up = np.zeros_like(m); up[1:] = np.cumsum(m[::-1], 0)[:-1]; q1 = -up[::-1]; q2 = np.cumsum(m, 0); q = np.where(right[:n-1].reshape(-1, M), q1, q2)
        De = L.Del(); Pf = (dGam(De, L.sg)*L.dy); Pf[:-M] *= L.dy[M:]; Pm = Pf[:n-1].reshape(-1, M); ratio = np.zeros_like(q); ratio[:-1] = q[:-1]/Pm[:-1]
        z = -np.cumsum(ratio[::-1], 0)[::-1]; y1 = np.zeros(n, CLD); y1[:n-1] = L.dy[:n-1]*z.reshape(-1); y1[-1] = 0
        sech, th = 1/np.cosh(kap*L.x), np.tanh(kap*L.x)       # derivative with relative precision in the tails: y1 = sech*w, w = c0*(1-th)/2 + decaying part
        w = y1/sech; c0 = w[2*M]; w[:2*M] = c0; w[-2*M:] = 0; wt = w-c0*(1-th)/2; fr = sf.fftfreq(n, 1/float(M)).astype(LD)
        dw = sf.ifft(2j*PI*fr*sf.fft(wt))-c0*kap*sech**2/2; L.dy = L.dy+sech*(dw-kap*th*w); L.y = L.y+y1; L.v = L.v-y1
    corr.append(C)
R1, R2 = lines[-1, 'R', 0], lines[1, 'R', 0]
print('imaginary parts on the real axis: %.1e %.1e ; min of -y\' /omega/delta: %.3f %.3f' % (float(np.abs(R1.y.imag).max()), float(np.abs(R2.y.imag).max()), float((-R1.dy.real/om)[M:-M].min()/delta), float((-R2.dy.real/om)[M:-M].min()/delta)))
print('poles of phi: smallest |Im u| = %.4f ; sup of the total correction of phi on R divided by delta^2: %.2e' % (min(float(np.abs(C.c.imag).min()) for C in corr), float(np.abs(phi(np.linspace(0, float(per), 2001).astype(LD).astype(CLD))-phi0(np.linspace(0, float(per), 2001).astype(LD))).max()/delta**2)))
np.savez('/tmp/audana/loops_%d_%d_%s.npz' % (N, p, sys.argv[3]), s=s.astype(float), ym=R1.y.real.astype(float), yp=R2.y.real.astype(float), Um=np.concatenate([np.zeros(M), -Gam(R1.Del(), -1)[:-M].real.astype(float)]), Lp=Gam(R2.Del(), 1).real.astype(float))
