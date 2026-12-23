# Constants of section 7.1 (c close to 1), interval arithmetic (mpmath.iv).
from mpmath import iv, mpf
iv.dps = 30
I = iv.mpf
def up(x): return I(x.b)
def root(A, B, C):            # positive root of A y^2 = B y + C, upper bound
    return up((B+iv.sqrt(B*B+4*A*C))/(2*A))
print("elementary inequality b=1/5 at t=2.05:", (1/iv.sqrt(I('2.05'))-(1-I('1.05')/2+I('1.05')**2/5)).a > 0)
# ---------------- claim 1
e2 = I('2e-5'); e = up(iv.sqrt(e2)); M1 = up(iv.sqrt(I('1.5'))); M = up(M1*e); g2 = up(1/(1-M)**2-1); mu = up(g2/(1-M**2+g2))
Pmin = (1-M)**2-2*M*(1+M)*mu; Pmax = up((1+M)**2+2*M*(1+M)*mu); b = I(1)/5
y1 = root(2*b*Pmin, 2*M1+4*b*Pmax*e, Pmax); eta = up(y1*e+2*e2); b2 = I(3)/8-I(5)/16*eta; C = 2*b2*Pmin; rhs = Pmax*(1+4*b2*y1*e)
q = C-(4*C-2+2*mu)**2/(4*(4*C-2-4*mu)); z = up(iv.sqrt(rhs/q)); X = up(z+2*e); fin = (2*iv.log(2)-1)*X**2/(1-M)**6
print("claim 1: M<=%s gamma^2<=%s mu<=%s |s|<=%s eps, b=%s, X<=%s eps, final ratio %s" % tuple(iv.nstr(v, 6) for v in (M, g2, mu, y1, b2, X, fin)), fin.b < 1)
# ---------------- claim 2
e2 = I('1.17e-5'); e = up(iv.sqrt(e2)); M = I('0.0212'); g2 = up(M/(1-M))
k = (1-g2/4)/2*I('0.81')*2/4; print("  c-1 >= k M^2/log(40/M), k =", iv.nstr(k, 6), k.a > mpf('0.2'))
K = I('0.131'); print("  M^2 <= 0.131 eps:", (I('0.2')*K**2-M**2*iv.log(40/M)).a > 0, "; M<0.0212 consistent:", (I('0.2')*M**2/iv.log(40/M)-e2).a > 0)
s0 = g2/(1-M)**2                                             # bound of g^2/a_+-^2
u1 = up((1+s0)**I('2.5')); d = up(I('2.5')*(1+s0)**I('1.5')*4/(1-M**2)**2*1/(1-M))   # |U_+/h_+^2-U_-/h_-^2| <= d M^2, by |s_+-s_-| = 4|w|g^2/(1-w^2)^2, g^2<=M/(1-M)
b = I(1)/5; t = up(1+(1+M+2*e2)/(1-M)); print("  range of t:", iv.nstr(t, 6), t.b < mpf('2.05'))
B = d*K/2; h2 = 1-M
def q2(b, y=None): return root(2*b, B+4*b*e/h2, u1)
y1 = q2(b); eta = up((y1*e+2*e2)/h2); b2 = I(3)/8-I(5)/16*eta; y2 = q2(b2); X = up(y2+2*e); fin = (2*iv.log(2)-1)/2*X**2/((1-M)**3*(1-M**2))
print("claim 2: g^2<=%s first pass %s second pass %s X<=%s eps, final ratio %s" % tuple(iv.nstr(v, 6) for v in (g2, y1, y2, X, fin)), fin.b < 1)
