# Curated by Paata Ivanisvili
# Symbolic checks for constructor_A2.md, Section 2: the operators L_x, L_y, L_z, E on functions of (P,Q,R).
import sympy as sp
P, Q, R = sp.symbols('P Q R', positive=True)
f = sp.Function('f')(P, Q, R)
def Lx(g): return P*sp.diff(g, P) - Q*sp.diff(g, Q) + (P - Q)*sp.diff(g, R)
def Ly(g): return R*sp.diff(g, R) - P*sp.diff(g, P) + (R - P)*sp.diff(g, Q)   # cyclic image P->R->Q->P
def Lz(g): return Q*sp.diff(g, Q) - R*sp.diff(g, R) + (Q - R)*sp.diff(g, P)
def E(g):  return P*sp.diff(g, P) + Q*sp.diff(g, Q) + R*sp.diff(g, R)
def Dy(g): return 2*P*sp.diff(g, P) + (P - Q + R)*sp.diff(g, R)               # scaling y about x
def Dz(g): return 2*Q*sp.diff(g, Q) + (Q - P + R)*sp.diff(g, R)               # scaling z about x
comm = lambda A, B: sp.simplify(A(B(f)) - B(A(f)))
print("[Lx,Ly]-(Lx+Ly) =", sp.simplify(comm(Lx, Ly) - Lx(f) - Ly(f)))
print("[Ly,Lz]-(Ly+Lz) =", sp.simplify(comm(Ly, Lz) - Ly(f) - Lz(f)))
print("[Lz,Lx]-(Lz+Lx) =", sp.simplify(comm(Lz, Lx) - Lz(f) - Lx(f)))
print("[E,Lx] =", comm(E, Lx), " [Dy,Dz] =", comm(Dy, Dz))
print("Dy+Dz-2E =", sp.simplify(Dy(f) + Dz(f) - 2*E(f)), "  Dy-Dz-2Lx =", sp.simplify(Dy(f) - Dz(f) - 2*Lx(f)))
A2 = (2*P*Q + 2*Q*R + 2*R*P - P**2 - Q**2 - R**2)
print("Lx(Area^2), Ly, Lz:", sp.simplify(Lx(A2)), sp.simplify(Ly(A2)), sp.simplify(Lz(A2)), "  E(Area^2)-2Area^2:", sp.simplify(E(A2) - 2*A2))
print("R Lx + Q Ly + P Lz =", sp.simplify(R*Lx(f) + Q*Ly(f) + P*Lz(f)))
# divergence of the vector fields w.r.t. dP dQ dR
div = lambda a, b, c: sp.simplify(sp.diff(a, P) + sp.diff(b, Q) + sp.diff(c, R))
print("div Lx, Ly, Lz, E:", div(P, -Q, P - Q), div(-P, R - P, R), div(Q - R, Q, -R), div(P, Q, R))
# (Dy+s)(Dz+s) = (E+s)^2 - Lx^2
s = sp.symbols('s')
lhs = Dy(Dz(f)) + s*Dy(f) + s*Dz(f) + s**2*f
rhs = E(E(f)) + 2*s*E(f) + s**2*f - Lx(Lx(f))
print("(Dy+s)(Dz+s) - ((E+s)^2-Lx^2) =", sp.simplify(lhs - rhs))
# s = 1: the vertex sum of B and the explicit series in constructor_A.md are not re-checked here.
