"""Rigorous (Arb ball arithmetic via python-flint) verification for the triangular tiling, independent of
cert_tilings.py: a different representation of the potential (a quotient of theta functions instead of
Weierstrass sigma functions), different coordinates (maximum at the origin) and a different covering scheme.
Section 6.5 of the paper (Proposition 6.8).  Single-threaded.  Run: python3 cert_triangular_theta.py

Model.  T' = l'(Z + wZ), w = e^{i pi/3}, covolume 2pi/3;  T = (1+w)T' (index 3, covolume 2pi).
G(z) = theta1(k' z | w) e^{(3/4) z^2} / ( theta1(k0 r z | w) e^{(1/4) r^2 z^2} ),  r = e^{-i pi/6},
k' = pi/l',  k0 = pi/(sqrt3 l').  G is entire with simple zeros exactly at T' \\ T, and
U = log|G| - |z|^2/2 is T-periodic and D6-symmetric about 0.
Fundamental triangle D: vertices 0 (maximum), M = (1+w)l'/2 (edge midpoint), c = w l' (zero).

Checks (all rigorous):
 (V2) |w_U| < 1 on the circle |z| = RA        => (max principle) on the disk: U strictly concave there.
 (V3) Re(w_U e^{i pi/3}) > 1 on |z - M| = RB   => (min principle) on the disk: grad U injective there.
 (V4) sup_{|z-c|=RC} |L - 1/(z-c)| = MH with 1/RC - MH > |c| + RC  => no critical point in D(c,RC).
 (V1) grad U != 0 on every box of a cover of closed(D) minus the three open disks.
Here L = G'/G, w_U = L', grad U = conj(L) - z.
"""
import math
from flint import arb, acb, ctx

ctx.prec = 96
PI = arb.pi()
S3 = arb(3).sqrt()
W = acb(arb(1) / 2, S3 / 2)                 # e^{i pi/3} = tau
TAU = W
LP = (4 * PI / (3 * S3)).sqrt()              # l'
KP = PI / LP                                 # k'
K0 = PI / (S3 * LP)                          # k0
RHO = acb(S3 / 2, -arb(1) / 2)               # e^{-i pi/6}
M = (1 + W) * LP / 2
C = W * LP
ROT = acb(arb(1) / 2, S3 / 2)                # e^{i pi/3}, for U_ss along the edge direction pi/6

RA, RB, RC = 0.35, 0.16, 0.12


def thetas(v):
    t0 = v.modular_theta(TAU, 0)[0]
    t1 = v.modular_theta(TAU, 1)[0]
    t2 = v.modular_theta(TAU, 2)[0]
    return t0, t1, t2


def L_and_w(z):
    v1 = KP * z / PI
    v0 = K0 * RHO * z / PI
    a0, a1, a2 = thetas(v1)
    b0, b1, b2 = thetas(v0)
    la = a1 / a0
    lb = b1 / b0
    L = (KP / PI) * la + arb(3) / 2 * z - RHO * ((K0 / PI) * lb + RHO * z / 2)
    w = (KP / PI) ** 2 * (a2 / a0 - la * la) + arb(3) / 2 - RHO**2 * ((K0 / PI) ** 2 * (b2 / b0 - lb * lb) + arb(1) / 2)
    return L, w


def ball(x0, x1, y0, y1):
    """A complex ball containing the closed box [x0,x1]x[y0,y1] (radii inflated against float rounding)."""
    rx = (x1 - x0) / 2 * (1 + 1e-9) + 1e-14
    ry = (y1 - y0) / 2 * (1 + 1e-9) + 1e-14
    return acb(arb((x0 + x1) / 2, rx), arb((y0 + y1) / 2, ry))


def circle_boxes(cx, cy, R, n):
    """Boxes covering the circle |z-(cx+icy)| = R: one box per arc, enclosing the chord sagitta."""
    out = []
    for k in range(n):
        t0, t1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        xs = [cx + R * math.cos(t0 + (t1 - t0) * j / 8) for j in range(9)]
        ys = [cy + R * math.sin(t0 + (t1 - t0) * j / 8) for j in range(9)]
        pad = R * (t1 - t0) ** 2 + 1e-12
        out.append(ball(min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad))
    return out


def check_circle(name, cx, cy, R, test, n=720):
    worst = None
    for b in circle_boxes(cx, cy, R, n):
        ok, val = test(b)
        if not ok:
            print("FAIL", name, "at box", b, "value", val)
            return False
        worst = val if worst is None else min(worst, val)
    print("PASS", name, "(worst certified margin %.4g)" % worst)
    return True


ok = True
mx, my = float(M.real.mid()), float(M.imag.mid())
cx, cy = float(C.real.mid()), float(C.imag.mid())

# (V2)
def t_v2(b):
    _, w = L_and_w(b)
    up = float(abs(w).upper())
    return up < 1, 1 - up
ok &= check_circle("(V2) |w| < 1 on |z| = %.2f" % RA, 0.0, 0.0, RA, t_v2, n=8000)

# (V3)
def t_v3(b):
    _, w = L_and_w(b)
    lo = float((w * ROT).real.lower())
    return lo > 1, lo - 1
ok &= check_circle("(V3) Re(w e^{i pi/3}) > 1 on |z-M| = %.2f" % RB, mx, my, RB, t_v3)

# (V4)
MH = [0.0]
def t_v4(b):
    L, _ = L_and_w(b)
    up = float(abs(L - 1 / (b - C)).upper())
    MH[0] = max(MH[0], up)
    return True, -up
check_circle("(V4) bound for |L - 1/(z-c)| on |z-c| = %.2f" % RC, cx, cy, RC, t_v4)
lhs = 1 / arb(RC) - arb(MH[0])
rhs = abs(C) + arb(RC)
v4 = bool(lhs > rhs)
print(("PASS" if v4 else "FAIL"), "(V4) 1/RC - MH = %.4f > |c| + RC = %.4f  (MH <= %.4f)" % (float(lhs.mid()), float(rhs.mid()), MH[0]))
ok &= v4

# (V1)
tri = [(0.0, 0.0), (mx, my), (cx, cy)]


def dist_to_tri(px, py):
    def inside():
        (x1, y1), (x2, y2), (x3, y3) = tri
        d1 = (px - x2) * (y1 - y2) - (x1 - x2) * (py - y2)
        d2 = (px - x3) * (y2 - y3) - (x2 - x3) * (py - y3)
        d3 = (px - x1) * (y3 - y1) - (x3 - x1) * (py - y1)
        neg = d1 < 0 or d2 < 0 or d3 < 0
        pos = d1 > 0 or d2 > 0 or d3 > 0
        return not (neg and pos)
    if inside():
        return 0.0
    best = 1e9
    for i in range(3):
        (ax, ay), (bx, by) = tri[i], tri[(i + 1) % 3]
        dx, dy = bx - ax, by - ay
        t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
        best = min(best, math.hypot(px - ax - t * dx, py - ay - t * dy))
    return best


disks = [(0.0, 0.0, RA), (mx, my, RB), (cx, cy, RC)]


def inside_disk(x0, x1, y0, y1):
    for (dx, dy, r) in disks:
        far = max(math.hypot(x - dx, y - dy) for x in (x0, x1) for y in (y0, y1))
        if far < r - 1e-9:
            return True
    return False


def grad_excludes_zero(x0, x1, y0, y1):
    b = ball(x0, x1, y0, y1)
    L, _ = L_and_w(b)
    g = L.conjugate() - b
    return (not g.real.contains(0)) or (not g.imag.contains(0))


h0 = 0.05
nx, ny = int(math.ceil(mx / h0)) + 2, int(math.ceil(cy / h0)) + 2
stack = []
for i in range(-1, nx):
    for j in range(-1, ny):
        x0, y0 = i * h0, j * h0
        if dist_to_tri(x0 + h0 / 2, y0 + h0 / 2) <= h0 * 0.7072 + 1e-3:
            stack.append((x0, x0 + h0, y0, y0 + h0, 0))
nbox, nskip, fail = 0, 0, 0
while stack:
    x0, x1, y0, y1, d = stack.pop()
    if dist_to_tri((x0 + x1) / 2, (y0 + y1) / 2) > (x1 - x0) * 0.7072 + 1e-3:
        continue
    if inside_disk(x0, x1, y0, y1):
        nskip += 1
        continue
    if grad_excludes_zero(x0, x1, y0, y1):
        nbox += 1
        continue
    if d >= 9:
        fail += 1
        print("FAIL (V1) box", (x0, x1, y0, y1))
        continue
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    stack += [(x0, xm, y0, ym, d + 1), (xm, x1, y0, ym, d + 1), (x0, xm, ym, y1, d + 1), (xm, x1, ym, y1, d + 1)]
v1 = fail == 0
print(("PASS" if v1 else "FAIL"), "(V1) grad U != 0 on %d boxes covering closed(D) minus the disks (%d boxes inside disks skipped)" % (nbox, nskip))
ok &= v1
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
