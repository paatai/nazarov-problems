# Curated by Paata Ivanisvili
# Sanity check of the statements about shapes used in blind_reconstruction_A2.md (floating point; nothing in the proofs depends on it).
# 1. Exact enumeration of all sums of angles equal to 60 or 180 (integer arithmetic).
# 2. For each cyclic order: random polygons with these angles; the formulas and inequalities of the report are tested.
import itertools, math, random
random.seed(1)
def sums(angles, S):
    out = set()
    def rec(i, rest, cur):
        if rest == 0: out.add(tuple(cur)); return
        for j in range(i, len(angles)):
            if angles[j] <= rest: rec(j, rest - angles[j], cur + [angles[j]])
    rec(0, S, []); return sorted(out)
def polygon(angles, free):
    """side lengths of a convex polygon with the given interior angles; 'free' gives all but two sides, the last two are solved"""
    k = len(angles); dirs = [0.0]
    for a in angles[1:]: dirs.append(dirs[-1] + 180 - a)
    e = [complex(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in dirs]
    # angles[i] is the angle at corner i, side i goes from corner i to corner i+1
    s = sum(free[i]*e[i] for i in range(k-2)); A, B = e[k-2], e[k-1]
    det = A.real*B.imag - A.imag*B.real
    x = (-s.real*B.imag + s.imag*B.real)/det; y = (-A.real*s.imag + A.imag*s.real)/det
    return list(free) + [x, y]
def samples(angles, N=4000):
    k = len(angles); n = 0
    while n < N:
        fr = [random.random()**2 for _ in range(k-2)]; sd = polygon(angles, fr)
        if min(sd) > 1e-9: n += 1; yield sd
def check(name, gen, test):
    bad = 0; n = 0
    for sd in gen: n += 1; bad += not test(sd)
    print("  %-58s %d polygons, violations: %d" % (name, n, bad))

if __name__ == '__main__':
    print("sums equal to 60 / 180:")
    for M in [(60,90,105,135,150),(40,60,100,160),(60,60,90,150),(60,75,90,135),(45,60,105,150),(60,72,96,132),(30,90,120,135,165)]:
        M2 = sorted(set(M)); print(" ", M, "60:", sums(M2,60), " 180:", sums(M2,180))
    s3 = math.sqrt(3); S = lambda t: math.sin(math.radians(t)); C = lambda t: math.cos(math.radians(t)); near = lambda x, y: abs(x-y) < 1e-9*(1+abs(x)+abs(y))
    print("shapes (corner order A,B,C,D,(E); sides a=AB, b=BC, c=CD, d=DE or DA, e=EA):")
    for x in (125, 140, 170, 110, 100):
        Cc = x; Dd = 240 - x
        if not (60 < Cc < 180 and 60 < Dd < 180): continue
        check("(i) 60,120,%d,%d,120: e=b+.., a=d+.., e>b, a>d" % (Cc, Dd), samples((60,120,Cc,Dd,120)),
              lambda v, Cc=Cc: near(v[4], v[1]+2/s3*v[2]*S(240-Cc)) and near(v[0], v[3]+2/s3*v[2]*S(Cc)) and v[4] > v[1] and v[0] > v[3])
    check("(ii) 60,120,120,120,120: a=c+d, e=b+c", samples((60,120,120,120,120)), lambda v: near(v[0], v[2]+v[3]) and near(v[4], v[1]+v[2]))
    check("(iii-1) 60,120,150,90,120: e=b+2c/r3, a=d+c/r3", samples((60,120,150,90,120)), lambda v: near(v[4], v[1]+2*v[2]/s3) and near(v[0], v[3]+v[2]/s3))
    check("(iii-2) 60,90,120,150,120: e=(2b+c)/r3, a=d+b/r3+2c/r3", samples((60,90,120,150,120)), lambda v: near(v[4], (2*v[1]+v[2])/s3) and near(v[0], v[3]+v[1]/s3+2*v[2]/s3))
    check("(iii-3) 60,90,150,120,120: e=c+2b/r3, a=d+c+b/r3", samples((60,90,150,120,120)), lambda v: near(v[4], v[2]+2*v[1]/s3) and near(v[0], v[3]+v[2]+v[1]/s3))
    for w in (125, 150, 170):
        # order A=60, B=60, C=w, D=300-w, E=120
        check("(iv) 60,60,%d,%d,120: formulas for a, e" % (w, 300-w), samples((60,60,w,300-w,120)),
              lambda v, w=w: near(v[4], v[1]+2/s3*v[2]*S(300-w)) and near(v[0], v[3]+(v[1]+v[4])/2+v[2]*abs(C(300-w))) and v[4] > v[1] and v[0] > v[3])
    for z, w in ((36,168),(40,160),(45,150),(90,140),(30,155),(20,170)):
        check("(v),5,6: 60,120,%d,%d,%d: formulas; e>b" % (w, 360-z-w, z), samples((60,120,w,360-z-w,z)),
              lambda v, w=w, z=z: near(v[4], v[0]/2+v[1]+v[2]*abs(C(w))+v[3]*C(z)) and near(s3/2*v[0], v[2]*S(w)+v[3]*S(z)) and v[4] > v[1])
        if z < 60: check("   e>d", samples((60,120,w,360-z-w,z)), lambda v: v[4] > v[3])
    check("6(a)(1) 60,40,160,100: a>b, a>c", samples((60,40,160,100)), lambda v: v[0] > v[1] and v[0] > v[2])
    check("6(a)(2) 60,60,150,90: d=b+c/r3, a=b+2c/r3", samples((60,60,150,90)), lambda v: near(v[3], v[1]+v[2]/s3) and near(v[0], v[1]+2*v[2]/s3))
    check("6(a)(3) 60,150,30,120: b=r3 d, a=c-d", samples((60,150,30,120)), lambda v: near(v[1], s3*v[3]) and near(v[0], v[2]-v[3]))
    for th in (40, 70, 110, 37.3):
        check("6(b) 60,%g,120,%g: u1*u-1 = 3(ps+qr)" % (th, 180-th), samples((60,th,120,180-th)),
              lambda v: near((v[0]+v[3])**2-(v[2]-v[1])**2, 3*(v[0]*v[3]+v[1]*v[2])))
