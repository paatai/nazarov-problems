# Curated by Paata Ivanisvili
# own tests for Sections 7-9: two-sided random masses. (A) the limit does not depend on the window; (B) the map from the half-line measure to the
# two-sided one is convex (Proposition 7.1); (C) it becomes affine near a fixed label if the half-line begins further to the left (Theorem 8.1).
import numpy as np
src=open('t2.py').read().split('b=0.4')[0]; exec(src)
b=0.4; rng=np.random.default_rng(11); M=1300
w=np.exp(rng.normal(0,.9,2*M+1))                        # label j has the mass w[j+M]
def pos(lo,hi):                                          # trap equilibrium of the masses lo..hi, normalized by Q(0)=0, Q(1)=1; returns the gaps j -> j+1
    x=eq(w[lo+M:hi+M+1],b,theta=1.); x=(x-x[-lo])/(x[1-lo]-x[-lo]); return x
def gaps(lo,hi,a,c): x=pos(lo,hi); return np.diff(x)[a-lo:c-lo]
print('(A) normalized gaps -3..3 for different windows')
for lo,hi in ((-100,100),(-100,300),(-300,100),(-400,400),(-400,1200),(-1200,400),(-1200,1200)): print('   window [%5d,%5d]:'%(lo,hi),np.round(gaps(lo,hi,-3,4),4))
G=gaps(-1200,1200,-600,400)                             # gaps of the two-sided measure (approximation), labels -600..399
print('(B),(C) half-line from label -j: ratio of the gaps of the two-sided measure to those of the half-line measure')
for j in (5,20,80,320,600):
    H=gaps(-j,1200,-j,200); r=G[600-j:800]/H
    print('   j=%4d: smallest step of log(ratio) %+.2e ; ratio at labels -j, -3, 0, 3, 199: '%(j,np.diff(np.log(r)).min()),np.round(r[[0,j-3,j,j+3,-1]],4))
