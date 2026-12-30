# Curated by Paata Ivanisvili
# Exact rational check for Statement 7 (own code). All quantities are Fractions; arctan and pi are enclosed
# by consecutive partial sums of alternating series.
from fractions import Fraction as F
def atan_iv(x,n=40):
    assert 0<x<1
    s=F(0);t=x
    for k in range(2*n): s+=(-1)**k*t/(2*k+1); t*=x*x
    return s,s+t/(4*n+1)                       # even number of terms: lower bound; one more: upper bound
a5,a239=atan_iv(F(1,5)),atan_iv(F(1,239))
PI=(16*a5[0]-4*a239[1],16*a5[1]-4*a239[0])      # Machin
assert F(314159265,10**8)<PI[0]<PI[1]<F(314159266,10**8)
def data(V):                                    # V: right half of the polygon, from (a,0) to the flat top
    A=M=F(0)
    for (x0,y0),(x1,y1) in zip(V[:-1],V[1:]):
        A+=(x0+x1)*(y1-y0); M+=(y1-y0)*(2*(x0*y0+x1*y1)+x0*y1+x1*y0)/3
    return V[0][0],V[-1][1],A,M
def g(V,p):
    a,H,A,M=data(V); return (p*a*H*H+3*M)/((p+3)*(A+p*a*H))
# (A) diameter: trapezoid
a,b,H=F(3,53),F(25,53),F(45,53); T=[(a,F(0)),(b,H)]
assert (a+b)**2+H*H==1 and 2*b<1 and (b-a)**2+H*H<1
d=atan_iv((b-a)/H); s=H*(F(1,2)+d[0]/PI[1]); m=data(T)
assert 3*m[3]>m[2]*m[1] and s>F(1,2)
print('(A) s >= %.6f, g_5 = %s = %.6f, s-g_5-3/8 >= %.6f'%(s,g(T,5),g(T,5),s-g(T,5)-F(3,8))); assert s-g(T,5)>F(3,8)
# (B) circumradius: hexagon inscribed in the unit circle, heights measured from the bottom edge
def circ(t): return 2*t/(1+t*t),(1-t*t)/(1+t*t)
(a,q),(x1,c1),(x2,c2)=circ(F(1,15)),circ(F(7,20)),circ(F(1,6)); y1,y2=c1+q,c2+q; X=[(a,F(0)),(x1,y1),(x2,y2)]
assert a<x1 and x2<x1 and y1<y2
d1=atan_iv((x1-a)/y1); d2=atan_iv((x1-x2)/(y2-y1)) if x1-x2<y2-y1 else None
if d2 is None:
    e=atan_iv((y2-y1)/(x1-x2)); d2=(PI[0]/2-e[1],PI[1]/2-e[0])
s=y2/2+(y1*d1[0]-(y2-y1)*d2[1])/PI[1] if y1*d1[0]-(y2-y1)*d2[1]>0 else None
m=data(X); assert 3*m[3]>m[2]*m[1] and s>1
print('(B) points',(a,-q),(x1,c1),(x2,c2)); print('    s >= %.6f, g_7 = %.6f, s-g_7-4/5 >= %.6f'%(s,g(X,7),s-g(X,7)-F(4,5))); assert s-g(X,7)>F(4,5)
print('all assertions hold')
