# Curated by Paata Ivanisvili
"""Floating-point sanity test of the addition (not part of any proof).  For a pair (a,b) and a number s the 2^22 level intervals of C_a - s C_b must cover every
cell (s,x) of the set L of the box certificate.  Six random pairs in Q1 with random s, and the pair of Pisot numbers with 20 values of s, among them the ranges
where one set fits into the central gap of the other.  Control: the pair (1/4,1/3).
usage: python3 direct_test_addition.py DIR      (DIR: certificates.tar.xz unpacked)"""
import numpy as np, glob, os, random, sys
def load(fn):
    fh=open(fn); NU,NX,X0,HX=map(int,fh.readline().split()); S=np.array(fh.readline().split(),dtype=float)/2**30; n=int(fh.readline()); d=np.zeros((NU,NX),bool)
    for _ in range(n): i,j=map(int,fh.readline().split()); d[i,j]=True
    return NU,NX,X0,HX,S,d
def pts(c,n):
    p=np.zeros(1)
    for i in range(n): p=np.concatenate([p,p+(1-c)*c**i])
    return p
def test(a,b,fn,s):
    NU,NX,X0,HX,S,d=load(fn); i=np.searchsorted(S,s,side='right')-1; n=10; m=12; A=pts(a,n); B=pts(b,m); lo=(A[:,None]-s*(B+b**m)[None,:]).ravel(); lo.sort(); L=a**n+s*b**m
    gaps=np.nonzero(np.diff(lo)>L*(1+1e-9))[0]; bad=0; good=np.nonzero(~d[i])[0]; x=(X0+np.arange(NX+1))/2**HX; t=x*(1+s)-s
    for g in gaps:
        u,v=lo[g]+L,lo[g+1]
        for j in good[(t[good]<v)&(t[good+1]>u)]: bad+=1
    return len(gaps),bad,len(good)
D = sys.argv[1]
random.seed(1); g = sorted(glob.glob(D + '/Q1_*.txt'))
for k in range(6):
    f = random.choice(g); i, j = map(int, f[:-4].split('_')[-2:]); a = (i + 20 * random.random()) / 1e5; b = (j + 20 * random.random()) / 1e5; s = 0.42 * 10 ** random.random()
    print("Q1: a=%.7f b=%.7f s=%.5f: gaps of the level set %d; cells of L met by a gap: %d (cells of L in this row: %d)" % ((a, b, s) + test(a, b, f, s)), flush=True)
a, b = 0.280776406404415, 0.376085889442093
for s in [1.0] + [0.42 * 10 ** random.random() for k in range(5)] + [0.419, 0.4235, 0.428, 0.4325, 0.437, 2.99, 3.03, 3.06, 3.09, 3.13, 4.04, 4.1, 4.15, 4.2]:
    print("Pisot pair: s=%.5f: gaps of the level set %d; cells of L met by a gap: %d (cells of L in this row: %d)" % ((s,) + test(a, b, D + '/Q2.txt', s)), flush=True)
print("control (1/4,1/3), s=1: gaps of the level set %d; pairs (gap, cell of L that it meets): %d (cells of L in this row: %d)" % test(0.25, 1 / 3, D + '/Q2.txt', 1.0))
