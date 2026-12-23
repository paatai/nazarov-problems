# Curated by Paata Ivanisvili
"""Ball arithmetic (python-flint) for Proposition 4 (iii) of constructor_A.md:  Delta_d > c_d/2 for every d >= 5.

Q in R^2 x [0,1]: the section at height y <= h = sqrt(3)/2 is (1-s)P + s*disc(1/2), s = y/h, P the regular triangle with circumradius 1;
for y >= h it is the disc of radius sqrt(1-y^2).  I(p) = int y^p |section| dy.
r_d = I(d-2)/I(d-3);  Delta_d >= r_d/sqrt(3).   r_d is nondecreasing in d (Cauchy-Schwarz).
c_d < g  is shown by the sign of  X(h) = n d int_0^{arccos h} cos^{d-2}a (cos a - h) da - h^d  at h = (d+1)g/d  (X decreases in h, X = 0 at (d+1)c_d/d).
"""
from flint import arb, ctx

ctx.prec = 120
S3 = arb(3).sqrt()
H = S3 / 2


def beta(p, q):
    return arb(p).gamma() * arb(q).gamma() / arb(p + q).gamma()


def I(p):
    area, per = 3 * S3 / 4, 3 * S3                                  # |P|, perimeter of P
    low = H ** (p + 1) * (area * beta(p + 1, 3) + per / 2 * beta(p + 2, 2) + arb.pi() / 4 * beta(p + 3, 1))
    top = arb.pi() * ((1 - H ** (p + 1)) / (p + 1) - (1 - H ** (p + 3)) / (p + 3))
    return low + top


def C(m, a):
    x, y = a.sin(), a.cos()
    return x * y ** (m + 1) * (x * x).hypgeom_2f1(arb(1), arb(m + 2) / 2, arb(3) / 2)


def X(d, h):
    a0 = h.acos()
    return (d - 1) * d * (C(d - 1, a0) - h * C(d - 2, a0)) - h ** d


def main():
    for d in range(5, 21):
        r = I(d - 2) / I(d - 3)
        g = 2 * r / S3                                                # claim: c_d < g
        h = (d + 1) * g / d
        if h < 1:
            assert X(d, h) < 0, d
            how = "X(h) < 0"
        else:
            assert h > 1, d
            how = "g > d/(d+1) > c_d"
        print("d = %2d: lower bound for Delta_d: %s   (%s)" % (d, (r / S3).str(8), how))
    r = I(18) / I(17)
    assert r > S3 / 2
    print("r_20 =", r.str(8), "> sqrt(3)/2; so Delta_d >= r_20/sqrt(3) > 1/2 > c_d/2 for d >= 20. ALL VERIFIED")


if __name__ == "__main__":
    main()
