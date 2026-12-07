"""Exact |R'| at the symmetric critical points of the Platonic configurations (zeros at the vertices).
Chart: stereographic projection from the north pole; the configuration is rotated so that the point of
interest is z = 0 and no vertex is the north pole.  R = p'/(N p - z p'), R'(0) computed in closed form."""
import sympy as sp
import itertools

def verts(name):
    s5 = sp.sqrt(5); ph = (1 + s5) / 2
    if name == 'tetra':
        V = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    elif name == 'octa':
        V = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    elif name == 'icosa':
        V = []
        for a, b in itertools.product((1, -1), repeat=2):
            V += [(0, a, b * ph), (a, b * ph, 0), (b * ph, 0, a)]
    elif name == 'cube':
        V = list(itertools.product((1, -1), repeat=3))
    V = [sp.Matrix(v) for v in V]
    return [v / sp.sqrt(v.dot(v)) for v in V]

def rot_to_south(c):
    """exact rotation sending unit vector c to (0,0,-1) (Rodrigues)."""
    s = sp.Matrix([0, 0, -1])
    v = c.cross(s); cth = c.dot(s)
    vx = sp.Matrix([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return sp.eye(3) + vx + vx * vx / (1 + cth)

def Rprime_at(Vs, c):
    Q = rot_to_south(c)
    z = sp.symbols('z')
    pts = [sp.nsimplify(sp.simplify(Q * v)) for v in Vs]
    al = [sp.simplify((w[0] + sp.I * w[1]) / (1 - w[2])) for w in pts]
    N = len(al)
    p = sp.expand(sp.prod([z - a for a in al]))
    R = sp.diff(p, z) / (N * p - z * sp.diff(p, z))
    R0 = sp.simplify(R.subs(z, 0))
    Rp0 = sp.simplify(sp.diff(R, z).subs(z, 0))
    return sp.nsimplify(sp.simplify(R0)), sp.simplify(sp.Abs(Rp0))

for name in ['tetra', 'octa', 'icosa', 'cube']:
    Vs = verts(name)
    # edge midpoint: two closest vertices
    d = [(sp.simplify((Vs[0] - Vs[j]).dot(Vs[0] - Vs[j])), j) for j in range(1, len(Vs))]
    dmin = min(x for x, _ in d)
    j = [jj for x, jj in d if sp.simplify(x - dmin) == 0][0]
    m = Vs[0] + Vs[j]; m = m / sp.sqrt(m.dot(m))
    R0, a = Rprime_at(Vs, m)
    print(name, 'edge midpoint: R(0)=', R0, ' |R\'(0)| =', a, '=', sp.N(a, 20))
