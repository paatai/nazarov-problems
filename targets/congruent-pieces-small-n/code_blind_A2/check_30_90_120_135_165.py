# Curated by Paata Ivanisvili
# Sanity check (floating point; not part of a proof) of the inequalities used for the pentagons with angles
# N=30, R=90, S=120, U=135, V=165 (Section 3 of blind_reconstruction_A2.md), for the ten cyclic orders of the proof,
# and of the inequality used for the angles 60,120,w,w,z with z=120/(2j-1), j odd.
import math, random
from check_geometry import polygon
random.seed(2)
ANG = dict(N=30, R=90, S=120, U=135, V=165)
def gen(order, N=3000):
    ang = [ANG[x] for x in order]; n = 0
    while n < N:
        sd = polygon(ang, [random.random()**2 for _ in range(3)])
        if min(sd) > 1e-9: n += 1; yield sd
tests = {  # sides v[0]=1->2, v[1]=2->3, ..., v[4]=5->1 for the order written below (corner 1 = N)
 "NRSVU": ("s>r2*p3", lambda v: v[0] > math.sqrt(2)*v[3]*(1-1e-9)),
 "NRSUV": ("s>p3+0.8t", lambda v: v[0] > 0.96*v[3] + 0.86*v[4]),
 "NRVSU": ("s,t>p2; s>p3", lambda v: v[0] > v[2] and v[4] > v[2] and v[0] > v[3]),
 "NRUSV": ("s>p1,p2; t<p1 => t<p3", lambda v: v[0] > v[1] and v[0] > v[2] and not (abs(v[4]-v[1]) < 1e-6 and v[4] > v[3])),
 "NRUVS": ("s1>s2,s4; s5>s4,s2", lambda v: v[0] > v[1] and v[0] > v[3] and v[4] > v[3] and v[4] > v[1]),
 "NRVUS": ("s1>s2,s4; s5>s4,s2", lambda v: v[0] > v[1] and v[0] > v[3] and v[4] > v[3] and v[4] > v[1]),
 "NSRVU": ("s>r2 p3; p2=p3 => t>1.5p3; s>t if p1<=p3=p2", lambda v: v[0] > math.sqrt(2)*v[3]*(1-1e-9)),
 "NSVRU": ("s>p1, t>1.7p1", lambda v: v[0] > v[1] and v[4] > 1.7*v[1]),
 "NSRUV": ("not (t=p3 and s<=p3): s+0.5t... ", lambda v: not (abs(v[4]-v[3]) < 1e-3*v[3] and v[0] <= v[3])),
 "NSURV": ("s>p1", lambda v: v[0] > v[1]),
}
for o, (name, f) in tests.items():
    L = list(gen(o)); print("  %-6s %-40s violations %d of %d" % (o, name, sum(not f(v) for v in L), len(L)))
# exact linear relations used: compare with formulas
def lin(o, i, coef):
    L = list(gen(o, 200)); return max(abs(v[i] - sum(c*v[j] for j, c in coef.items())) for v in L)
r2, r3 = math.sqrt(2), math.sqrt(3); s15 = math.sin(math.radians(15)); s75 = math.sin(math.radians(75))
print("  linear relations, largest error:")
print("   NRSVU t=2p1+p2+2sin15p3:", lin("NRSVU", 4, {1:2, 2:1, 3:2*s15}))
print("   NRSUV t=2p1+p2-2sin15p3:", lin("NRSUV", 4, {1:2, 2:1, 3:-2*s15}))
print("   NRVSU s=r3p1+1.9319p2+r2p3, t=2p1+2sin75p2+2sin15p3:", lin("NRVSU", 0, {1:r3, 2:2*s75, 3:r2}), lin("NRVSU", 4, {1:2, 2:2*s75, 3:2*s15}))
print("   NRUSV s=r3p1+1.9319p2+0.5176p3, t=2p1+r2p2-2sin15p3:", lin("NRUSV", 0, {1:r3, 2:2*s75, 3:2*s15}), lin("NRUSV", 4, {1:2, 2:r2, 3:-2*s15}))
print("   NRUVS s5=2s2+r2s3+s4, s1=r3s2+1.9319s3+r3s4:", lin("NRUVS", 4, {1:2, 2:r2, 3:1}), lin("NRUVS", 0, {1:r3, 2:2*s75, 3:r3}))
print("   NRVUS s5=2s2+1.9319s3+s4, s1=r3s2+1.9319s3+r3s4:", lin("NRVUS", 4, {1:2, 2:2*s75, 3:1}), lin("NRVUS", 0, {1:r3, 2:2*s75, 3:r3}))
print("   NSRVU s=p1+r3p2+r2p3, t=r3p1+p2+2sin15p3:", lin("NSRVU", 0, {1:1, 2:r3, 3:r2}), lin("NSRVU", 4, {1:r3, 2:1, 3:2*s15}))
print("   NSVRU s=p1+r2p2+r2p3, t=r3p1+2sin75p2+2sin15p3:", lin("NSVRU", 0, {1:1, 2:r2, 3:r2}), lin("NSVRU", 4, {1:r3, 2:2*s75, 3:2*s15}))
print("   NSRUV s=p1+r3p2+2sin15p3, t=r3p1+p2-2sin15p3:", lin("NSRUV", 0, {1:1, 2:r3, 3:2*s15}), lin("NSRUV", 4, {1:r3, 2:1, 3:-2*s15}))
print("   NSURV s=p1+2sin75p2+2sin15p3, t=r3p1+2sin75p2-2sin15p3:", lin("NSURV", 0, {1:1, 2:2*s75, 3:2*s15}), lin("NSURV", 4, {1:r3, 2:2*s75, 3:-2*s15}))
