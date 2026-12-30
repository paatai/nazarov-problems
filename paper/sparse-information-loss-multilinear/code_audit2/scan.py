# Curated by Paata Ivanisvili
# examples 8.3 and 8.4 with free heights of the peaks: exponents of J (logs ignored); do they violate Theorem 2(a),(b)? are the printed choices optimal?
from fractions import Fraction as F
bad=0; notopt=0; cnt=0
for m in range(2,7):
  for d in range(1,7):
    for a in range(d+1,6*d+1):
      p=F(a,d); r=m*p; pp=p/(p-1); s=max(F(2),pp)
      g=1/(m*p+2) if p>=2 else max(1/(m*p+pp),1/(2*m*p-2)); b=1+F(1,m+1) if p>=2 else 1+max(1/(m-1+pp),F(1,2*m-1))
      # 8.3: chi=J^x ; N: background 1, errors 1+(m-1)x, martingale max(1/2,1/p)... , peaks m x
      best=(0,0)
      for i in range(0,61):
        x=F(i,30); mart=(F(1,2) if p>=2 else 1/p)+m*x; N=max(F(1),1+(m-1)*x,mart,m*x); A=1+m*x; W=1+m*p*x; cnt+=1
        if A>N*b or A>N+g*W: bad+=1; print("8.3 violates",m,p,x)
        best=(max(best[0],A/N),max(best[1],(A-N)/W))
      x=1/s; N=1+(m-1)*x; A=1+m*x
      if best[0]>A/N or best[1]>(A-N)/(1+m*p*x): notopt+=1
      # 8.4: 1/delta=J^y ; p-th powers: background r, zone term r-p+y (from J^{-p/r'+1/m'}=J^{1-p}), martingale r-1+y+max(0,1-p/2), errors r, peaks y
      best=(0,0)
      for i in range(0,91):
        y=F(i,30)*p/2; Np=max(r,r-p+y,r-1+y+max(F(0),1-p/2),y); A=(r+y)/p; N=Np/p; W=r-1+y; cnt+=1
        if A>N*b or A>N+g*W: bad+=1; print("8.4 violates",m,p,y)
        best=(max(best[0],A/N),max(best[1],(A-N)/W))
      if p<=2:
        if best[0]>1+F(1,2*m) or best[1]>1/(2*m*p+p-2): notopt+=1
print("checked",cnt,"violations",bad,"cases where another height is better",notopt)
