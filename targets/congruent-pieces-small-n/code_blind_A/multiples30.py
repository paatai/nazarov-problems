# Curated by Paata Ivanisvili
# Quadrilaterals with angles (30,90,120,120), (30,120,90,120), (60,60,90,150), (60,90,60,150) in this cyclic order.
# Closing condition gives a two-dimensional space of side vectors; with chi(u) = u^3 on directions (multiples of 30),
# l = sum chi(u_j) s_j.  We print a basis of closed side vectors, l on it, the area form and L^2*(sqrt3/4)/n.
import sympy as sp

s = sp.symbols('s1:5', real=True)


def shape(angles):
    d = [0]
    for j in range(1, 4):
        d.append(d[-1] + 180 - angles[j])
    dirs = [sp.Integer(x) for x in d]
    z = sum(si * sp.exp(sp.I * sp.pi * di / 180) for si, di in zip(s, dirs))
    re, im = sp.simplify(sp.re(sp.expand_complex(z))), sp.simplify(sp.im(sp.expand_complex(z)))
    sol = sp.solve([re, im], [s[0], s[1]], dict=True)[0]
    v = [sp.simplify(sol.get(si, si)) for si in s]
    chi = [sp.simplify(sp.exp(sp.I * sp.pi * 3 * di / 180)) for di in dirs]
    l = sp.simplify(sum(c * x for c, x in zip(chi, v)))
    # area by the shoelace formula
    P = [sp.Integer(0)]
    for x, di in zip(v, dirs):
        P.append(P[-1] + x * sp.exp(sp.I * sp.pi * di / 180))
    area = sum(sp.im(sp.expand_complex(sp.conjugate(P[i]) * P[i + 1])) for i in range(4)) / 2
    return dirs, v, sp.simplify(sp.re(sp.expand_complex(l))), sp.simplify(sp.im(sp.expand_complex(l))), sp.expand(sp.simplify(area * 4 / sp.sqrt(3)))


for a in ((30, 90, 120, 120), (30, 120, 90, 120), (60, 60, 90, 150), (60, 90, 60, 150)):
    dirs, v, re, im, ar = shape(a)
    print(a, 'directions', dirs)
    print('  sides', v)
    print('  Re l =', re, '  Im l =', im)
    print('  4 area/sqrt3 = L^2/n =', ar)

# Check of the consequence for odd n: r = -Im l/Re l must be rational, r != 0, and 3L = q Re l with q rational.
# Insert the general rational r into L^2 = n*A(s) and compare rational and sqrt3 parts.
r, q, n = sp.symbols('r q n', positive=True)
s3, s4 = s[2], s[3]
for a in ((30, 90, 120, 120), (30, 120, 90, 120), (60, 60, 90, 150), (60, 90, 60, 150)):
    dirs, v, re, im, ar = shape(a)
    if a == (30, 90, 120, 120):
        sub = {s3: 1 - r / sp.sqrt(3), s4: 1 + r / sp.sqrt(3)}
    elif a == (30, 120, 90, 120):
        sub = {s3: 1, s4: 1 + sp.sqrt(3) * r}
    elif a == (60, 60, 90, 150):
        sub = {s3: 1, s4: (1 / r - sp.sqrt(3)) / 3}
    else:
        sub = {s3: 1, s4: (sp.sqrt(3) - r) / (sp.sqrt(3) * r - 1)}
    assert sp.simplify(-im.subs(sub) / re.subs(sub) - r) == 0
    lhs = sp.radsimp(sp.expand(sp.simplify((q * re.subs(sub) / 3) ** 2)))
    rhs = sp.radsimp(sp.expand(sp.simplify(n * ar.subs(sub))))
    d = sp.together(sp.simplify(lhs - rhs))
    num = sp.expand(sp.numer(d))
    irr = sp.factor(num.coeff(sp.sqrt(3)))
    print(a, ': numerator of L^2 - n A = rational part + sqrt3 * (', irr, ')')
