# Curated by Paata Ivanisvili
# n = m = 2, q = 1/2: exact verification (rational arithmetic, Sturm sequences) of the certificate of constructor_A4.md, Section 4.
# On R = 1:  c = P/R in [0,1], s = sqrt(1-c^2) = |V|/R.  Phi = phi(c), C = xi(c), h = c*et(c), multipliers c*m1(c), c*m4(c).
# For X = R^d x(c):  X_P = R^(d-1)[d c x + (1-c^2) x'],  X_rho = R^(d-1) s [d x - c x'].
import sympy as sp
c, s = sp.symbols('c s')
q = sp.Rational(1, 2)
w = 1-c**2
phi = 1000+38*c+340*c**2-164*c**3
xi = 237+215*c-847*c**2+543*c**3
et = 382+269*c-360*c**2
m1 = 188-232*c+122*c**2
m4 = 178-373*c+196*c**2

def dP(x, d): return sp.expand(d*c*x+w*sp.diff(x, c))            # coefficient of R^(d-1)
def dr(x, d): return sp.expand(d*x-c*sp.diff(x, c))               # coefficient of R^(d-1) s

h = sp.expand(c*et)
FP = dP(phi, q); Frho = dr(phi, q)                                # Phi_P, Phi_rho/s
FPP = dP(FP, q-1)                                                 # Phi_PP
# homogeneity: P Phi_PP + rho Phi_Prho = (q-1) Phi_P,  P Phi_Prho + rho Phi_rhorho = (q-1) Phi_rho
FPr = dr(FP, q-1)                                                 # Phi_Prho / s
Frr = sp.expand((q-1)*Frho-c*FPr)                                 # Phi_rhorho  (division by rho = s)
A = sp.expand(FPP+Frr)
B = sp.expand(FPP+Frho)
e = sp.expand(FPr+dP(xi, q-2))                                    # (Phi_Prho + rho C_P)/s
b1 = sp.expand(2*xi+w*dr(xi, q-2))                                # 2C + rho C_rho
hP = dP(h, q-1); g = dr(h, q-1)                                   # h_P, h_rho/s
L = sp.expand(FP-h-4*c*m1-2*c*m4)

T, D11, D22, p1, p2, D12 = sp.symbols('T D11 D22 p1 p2 D12')
k = -T-D11-D22
M1 = et*p1**2/2-k*T*hP-k*p1*s*g+A*(p1**2-D11*T)-B*D22*T-s*e*p1*D22-b1*D11*D22+m1*k*(k-T)+m4*k*D11
M2 = et*p2**2/2+B*p2**2+s*e*p2*D12+b1*D12**2
v1 = (T, D11, D22, p1); v2 = (p2, D12)
H1 = sp.Matrix(4, 4, lambda i, j: sp.expand(sp.diff(sp.expand(M1), v1[i], v1[j])/2))
H2 = sp.Matrix(2, 2, lambda i, j: sp.expand(sp.diff(sp.expand(M2), v2[i], v2[j])/2))

def reduce_s(f):
    f = sp.expand(f); f = sp.expand(f.subs(s**4, w**2).subs(s**2, w))
    assert not f.has(s), f
    return sp.Poly(f, c)

if __name__ == '__main__':
    items = [('L', L), ('et', et), ('m1', m1), ('m4', m4), ('B', B), ('b1', b1)]
    items += [('minor%d of M1' % i, H1[:i, :i].det(method='berkowitz')) for i in range(1, 5)]
    items += [('minor%d of M2' % i, H2[:i, :i].det(method='berkowitz')) for i in range(1, 3)]
    allok = True
    for name, f in items:
        p = reduce_s(f); nr = p.count_roots(0, 1); a = p.eval(sp.Rational(1, 2))
        ok = (nr == 0 and a > 0); allok = allok and ok
        mn = min(p.eval(sp.Rational(i, 400)) for i in range(401))
        print('%-13s degree %2d, zeros in [0,1]: %d, value at 0: %.4g, at 1/2: %.4g, at 1: %.4g, minimum on a grid: %.4g  %s' % (name, p.degree(), nr, p.eval(0), a, p.eval(1), mn, 'positive' if ok else 'NOT POSITIVE'))
    print('certificate verified' if allok else 'FAILED')
