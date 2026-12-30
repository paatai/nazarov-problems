# Curated by Paata Ivanisvili
# Elementary verification of (3.1) without the black boxes, d = 2, k = 2..5 (own derivation, Section 3 of the audit):
# phi(mu) = int_{U(k)} e^{i tr(M U X U*)} dU = prod j! det(e^{i mu_i x_j}) / (Delta(i mu) Delta(x)) (HCIZ).
# On the weight space <e_a x e_b, e_b x e_a> the operator C(X) is the 2x2 matrix built from first and second derivatives of phi
# (derivatives of a spectral function); its eigenvector does not depend on X, and the eigenvalues are prod j! det f_i(x_j)/Delta(x).
import mpmath as mp, random, itertools
mp.mp.dps = 40; random.seed(3)

def vdm(z):
    r = mp.mpc(1)
    for i in range(len(z)):
        for j in range(i+1, len(z)): r *= z[j]-z[i]
    return r

def pf(k): return mp.fprod(mp.factorial(j) for j in range(k))

def phi(mu, x):
    k = len(mu); A = mp.matrix(k, k)
    for i in range(k):
        for j in range(k): A[i, j] = mp.expj(mu[i]*x[j])
    return pf(k)*mp.det(A)/(vdm([1j*m for m in mu])*vdm(x))

for k in (2, 3, 4, 5):
    mu = [mp.mpf(random.gauss(0, 1.3))+j for j in range(k)]; x = [mp.mpf(random.gauss(0, 1)) for _ in range(k)]
    t1, t2 = mp.mpc(random.gauss(0, 1), random.gauss(0, 1)), mp.mpc(random.gauss(0, 1), random.gauss(0, 1)); a, b = 0, k-1
    def F(u, w):
        m = list(mu); m[a] += u; m[b] += w; return phi(m, x)
    p0 = F(0, 0); pa = mp.diff(F, (0, 0), (1, 0)); pb = mp.diff(F, (0, 0), (0, 1)); pab = mp.diff(F, (0, 0), (1, 1))
    Daa = -pab+1j*t2*pa+1j*t1*pb+t1*t2*p0; Dbb = -pab+1j*t2*pb+1j*t1*pa+t1*t2*p0; off = -(pa-pb)/(mu[a]-mu[b])
    ev = mp.eig(mp.matrix([[Daa, off], [off, Dbb]]), left=False, right=False)
    g = mp.sqrt(-(t2-t1)**2/4+1/(mu[a]-mu[b])**2); out = []
    for sg in (1, -1):
        be = (t1+t2)/2-sg*1j*g; al = (t1+t2)/2+sg*1j*g
        L = lambda c: sum(1/(mu[c]-mu[j]) for j in range(k) if j != c)
        f = [ (lambda z, i=i: ((z+1j*L(a)-al) if i == a else (z+1j*L(b)-be) if i == b else 1)*mp.expj(mu[i]*z)) for i in range(k)]
        A = mp.matrix(k, k)
        for i in range(k):
            for j in range(k): A[i, j] = f[i](x[j])
        val = pf(k)*mp.det(A)/(vdm(x)*vdm([1j*m for m in mu]))
        # Wronskian of the f_i at t1 and t2 must vanish; normalised at another point it must be (z-t1)(z-t2)e^{i sum mu z}
        def W(z):
            M = mp.matrix(k, k)
            for i in range(k):
                c = (1j*L(a)-al) if i == a else (1j*L(b)-be) if i == b else None
                for r in range(k):
                    e = mp.expj(mu[i]*z)
                    M[r, i] = (1j*mu[i])**r*e if c is None else ((z+c)*(1j*mu[i])**r+r*(1j*mu[i])**(r-1 if r else 0)*(1 if r else 0))*e
            return mp.det(M)/vdm([1j*m for m in mu])
        z0 = mp.mpc(0.3, 0.2)
        out.append((mp.nstr(min(abs(val-e) for e in ev), 3), mp.nstr(max(abs(W(t1)), abs(W(t2))), 3), mp.nstr(abs(W(z0)-(z0-t1)*(z0-t2)*mp.expj(sum(mu)*z0)), 3)))
    print("k", k, "| eigenvalue of C(X) minus determinant, Wronskian at t1,t2, Wronskian minus target:", out)
