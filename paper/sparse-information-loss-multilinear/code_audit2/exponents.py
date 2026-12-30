# Curated by Paata Ivanisvili
# exact checks of the exponent identities and inequalities used in the paper (audit 2)
from fractions import Fraction as F
import random
bad=0
def ck(c,msg):
    global bad
    if not c: bad+=1; print("FAIL",msg)
random.seed(1)
ps=[F(a,b) for b in range(1,13) for a in range(b+1,8*b+1)]
for m in range(2,9):
  for p in ps:
    r=m*p; rp=r/(r-1); pp=p/(p-1)
    ck(r/rp==r-1,"r/r'"); ck((r-1)*rp==r,"(r-1)r'"); ck(rp*(r-1)/p==m,"L2.3")
    # Prop 4.2(b),(c)
    a=1/(1+m*(p-1)); ck(r/pp==m*(p-1),"r/p'"); ck((1-1/p)*a==1/(m*p+pp),"D_a,p<2"); ck((p-1)*a==1/(m-1+pp),"(p-1)alpha")
    # Theorem 2(a)
    if p>=2:
      ck(2*m*p-2>=m*p+2,"2mp-2>=mp+2"); ck(p/(2*m*p-2)<=F(1,m+1),"p(m-1)>=2")
    if p>2:
      # crossing of 2^{a/(mp+2)} and (N^p 2^{-a})^{1/(p-2)}:  2^a=N^x
      x=(p/(p-2))/(1/(m*p+2)+1/(p-2)); ck(x==(m*p+2)/F(m+1),"cross p>2"); ck(x/(m*p+2)==F(1,m+1),"value p>2")
    if p<2:
      x=(2/(2-p)-1)/(1/(2*r-2)+1/(2-p)); ck(x==2*p*(r-1)/(2*r-p),"cross p<2"); ck(x/(2*r-2)==F(1,2*m-1),"value p<2")
      up=max(1/(m*p+pp),1/(2*m*p-2)); lo=max(1/(m*p+pp),1/(2*m*p+p-2)); ck(lo<=up,"lo<=up")
      ub=max(1/(m-1+pp),F(1,2*m-1)); lb=max(1/(m-1+pp),F(1,2*m)); ck(lb<=ub,"lb<=ub")
      if m*p>=2+pp: ck(up==1/(m*p+pp) and ub==1/(m-1+pp),"agree")
      g1=1/(m*p+min(1,p-1)); ck(up<g1,"n=1: Thm 2 better than Thm 1 (gamma)"); ck(ub<F(1,m),"n=1 (beta)")
      ck(p*max(up,0)>=0,"")
    # Prop 6.1, Theorem 1
    vt=p/(2*(r-1)); th=p/(m*p+p-1); ck(vt<F(1,m),"vartheta<1/m"); ck(vt<=th,"vartheta<=theta")
    ck(p/r*th+p*(m+1)/F(m)*(1-th)==p,"theta"); ck(th/p==1/(m*p+p-1),"theta/p")
    s=(p-1)/(p*(m-1)); ck(p*s+p==r*s+1==(r-1)/(m-1),"b_T")
    # Section 7: masses
    # case (b) sparse: 2-(1-r)/p-1/p'
    ck(2-(1-r)/p-1/pp==m+1,"7.4(b)"); ck((r+p+1-1)/p==m+1,"7.4(a)")
    ck(F(1,m)+(m-1)*(1+F(1,m))==m,"7.3(a) P_l"); ck(-1+m*(1+F(1,m))==m,"7.3(a) P_0")
    # Section 8.3 powers of J and L (chi=J^{1/s})
    s_=max(F(2),pp); c=1/s_
    N=(1+(m-1)*c,1/p); A=(1+m*c,1/p); W=(1+m*p*c,F(1))
    # square function
    if p>=2: ck(F(1,2)-1/p+1/p+m*c==N[0],"M p>=2")
    else: ck(1/p+m*c==N[0],"M p<2")
    ck(A[0]-N[0]==c==W[0]*1/(m*p+s_),"8.3 ratio"); ck(A[0]/N[0]==1+1/(m-1+s_),"8.3 power")
    ck(m*c<=N[0],"chi^m<=N*")
    ck(W[0]<=p*N[0],"[w]<=N^p in example (c)")
    if p<=2:
      Wd=(r-1+p/2,r-1); Nd=(F(m),F(m)); Ad=(m+F(1,2),m-1/p)
      ck((Ad[0]-Nd[0])/Wd[0]==1/(2*m*p+p-2),"8.4 ratio"); ck(Ad[0]/Nd[0]==1+F(1,2*m),"8.4 power"); ck(Wd[0]<=p*Nd[0],"[w]<=N^p (d)")
      ck(r-1-p/rp-p*(m-1)==-(1-F(1,m)),"8.4 (1) powers of 2^k")
    # open question
    AA=2*m*p+p-2; ck(1/p+2/AA*(1/p-m)==1/AA,"9.1")
print("checked",7*len(ps),"pairs; failures:",bad)
