# Curated by Paata Ivanisvili
# exponents of k (Section 7) and J (Section 8, logs ignored): every bound of Sections 4-6 evaluated on the extremal examples
from fractions import Fraction as F
bad=0
def eq(a,b,s):
    global bad
    if a!=b: bad+=1; print("not equal",s,a,b)
def le(a,b,s):
    global bad
    if a>b: bad+=1; print("VIOLATED",s,a,b)
for m in range(2,7):
  for d in range(1,9):
    for a_ in range(d+1,6*d+1):
      p=F(a_,d); r=m*p; pp=p/(p-1)
      # ex 7(a): sigma core. N=m, A=m+1, 2^a=[w]=r+p-1, kappa_a=1 (k cubes of equal sigma-mass)
      N,A,W,ka=F(m),F(m+1),r+p-1,F(1)
      eq(W+ka,N*p*(m+1)/m,"(6.8) first bound"); eq(W*(1-1/r)+W/r+N*p/r,W+ka,"(6.8) second bound"); eq((W+ka)/p,A,"direct part = A")
      eq(A,N+W/(m*p+p-1),"Thm1(a) p<=2 type"); eq(A,N*(1+F(1,m)),"Thm1(b)"); le(W,N*p*(m+1)/m,"L2.3")
      if p<=2: eq(max(F(1)/(m*p+1),F(1)/(m*p+p-1)),F(1)/(m*p+p-1),"g1")
      # ex 7(b): w core. 2^a=r+1, kappa=0
      W=r+1; eq(N+W/(m*p+1),A,"Prop4.2(c)"); le((W+0)/p,A,"direct small"); eq(N+(W-N)/(1+m*(p-1)),A,"Prop4.2(b)")
      # ex 8.3
      s=max(F(2),pp); c=1/s; N=1+(m-1)*c; A=1+m*c; W=1+m*p*c
      le(W,p*N,"L5.1"); eq(A,N+W/(m*p+s),"Thm 2 first")
      if p>=2: eq(A,N+W/(m*p+2),"Prop5.4(a)"); eq(A,N*(1+F(1,m+1)),"Thm2(a) power")
      if p>2: le(A,N+(p*N-W)/(p-2),"Prop5.4(b)")
      if p<2: eq(A,N+(W-N)/(1+m*(p-1)),"Prop4.2(b), p<2")
      # ex 8.4 (p<=2): kappa_a=1
      if p<=2:
        N,A,W,ka=F(m),m+F(1,2),r-1+p/2,F(1)
        eq(W+ka,p*N+ka*p/2,"Prop5.3"); eq((W+ka)/p,A,"direct = A"); eq(ka,N/m,"(9.1) sharp"); le(W,p*N,"L5.1(d)"); le(A,N+W/(2*m*p-2),"(5.7)"); le(A,N*(1+F(1,2*m-1)),"2(b)")
print("failures:",bad)
