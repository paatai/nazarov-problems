# Curated by Paata Ivanisvili
# own test of Part 2 of constructor_C2.md with the true exponents (rho = 2(L r^3)^(1/2), e = r^10, beta = r^(5/4)) and nested scales; exact sums over zeros and charges
import sys; sys.set_int_max_str_digits(0)
import mpmath as mp
mp.mp.dps=22000
def ns(v,n=4):      # short print of numbers with extreme exponents
    v=mp.mpc(v); v=v.real if abs(v.imag)<=abs(v.real) else v.imag
    if v==0: return '0'
    e=int(mp.floor(mp.log10(abs(v)))); mp.mp.dps,k=50,mp.mp.dps; m=v/M(10)**e; r='%.*fe%d'%(n-1,float(m),e); mp.mp.dps=k; return r
M=mp.mpf
class Node:
    def __init__(s,name,par,r,K):
        s.name=name; s.par=par; s.xu=par.x if par else M(0); Lu=par.L if par else M(1)
        s.r=M(r); s.K=M(K); s.rho=2*mp.sqrt(Lu*s.r**3); s.d=s.K*s.rho; s.L=1/(4*s.K**3*s.rho); s.rp=s.rho/s.K; s.e=s.r**10; s.beta=s.r**M('1.25')
        s.h=s.xu+s.r; s.x=s.h+s.d; s.w=s.x+s.d; s.q=M('0.65')
    def zeros_P(s): m=2*s.xu; return [s.h-2*s.rho,s.w-2*s.rp,m-s.h+2*s.rho,m-s.w+2*s.rp]
    def ints_P(s): m=2*s.xu; return [(s.h-s.rho,s.h+s.rho),(s.w-s.rp,s.w+s.rp),(m-s.h-s.rho,m-s.h+s.rho),(m-s.w-s.rp,m-s.w+s.rp)]
    def zeros_Q(s): return [s.x-s.e,s.x+s.q*s.e]
    def ints_Q(s): return [(s.x+s.e*7/4,s.x+s.e*9/4)]
o=Node('o',None,'1e-8',64); a=Node('1',o,'1e-100',128); b=Node('2',o,'1e-200',256); c=Node('11',a,'1e-1100',512); T=[o,a,b,c]
def ld(z,Z,I,A): return sum(1/(z-w) for w in Z)-sum((1/(z-p)+1/(z-q))/2 for p,q in I)-sum(1/(z-x) for x in A)      # logarithmic derivative
def bs(s):      # sum of the logarithmic derivatives of all factors except (z-x_s)^-1 and P_t, t child of s
    x=s.x if s else M(0); r=ld(x,[M(-3)/5],[(M(-3),M(-1))],[] if s is None else [M(0)])
    for t in T:
        if not (t.par is s): r+=ld(x,t.zeros_P(),t.ints_P(),[])
        r+=ld(x,t.zeros_Q(),t.ints_Q(),[] if t is s else [t.x])
    return r
for it in range(12):
    new=[1/(1/t.q+t.e*bs(t)) for t in T]
    for t,q in zip(T,new): t.q=q
print('q_t - 63/95:',[ns(t.q-M(63)/95,5) for t in T]); print('e_s b_s:',[ns(t.e*bs(t),3) for t in T],' b_*-1 =',ns(bs(None)-1,5))
Z=[M(-3)/5]+[z for t in T for z in t.zeros_P()+t.zeros_Q()]; I=[(M(-3),M(-1))]+[i for t in T for i in t.ints_P()+t.ints_Q()]; A=[M(0)]+[t.x for t in T]
ev=sorted([(z,-1) for z in Z]+[(e,M(1)/2) for i in I for e in i]+[(x,1) for x in A],key=lambda p:-p[0]); xi=M(0); vals=set(); ok=True
for k,(p,j) in enumerate(ev):
    right=xi; xi+=j; vals.add(float(xi))
    if p in A: ok&=(right==0 and xi==1)
inside=[sum((1 for x in A if x>m))+sum(M(1)/2 for i in I for e in i if e>m)-sum(1 for z in Z if z>m) for m in [(i[0]+i[1])/2 for i in I]]
print('values of xi:',sorted(vals),' right 0 / left 1 at every atom:',ok,' xi on the intervals:',set(map(float,inside)),' number of charges',len(I)+len(A),' zeros',len(Z))
def absF(x): return mp.fabs(mp.fprod(x-z for z in Z)/mp.fprod(x-y for y in A)/mp.sqrt(mp.fabs(mp.fprod((x-p)*(x-q) for p,q in I))))
for t in (a,b,c):
    m=0
    for cc,rr in ((t.h,t.rho),(t.w,t.rp)):
        for f in ('-0.99','-0.5','0.1','0.7','0.999'):
            x=cc+M(f)*rr; m=max(m,mp.fabs(mp.log(absF(x)/absF(2*t.xu-x))))
    print('2.5, node',t.name,': largest |log ratio| =',ns(m,4),' r_t^2 =',ns(t.r**2,4))
def F(z): return mp.fprod(z-w for w in Z)/mp.fprod(z-y for y in A)/mp.fprod(mp.sqrt(z-p)*mp.sqrt(z-q) for p,q in I)
mu={None:mp.sqrt(3)/5}
for t in T: mu[t]=mu[t.par]/t.r*t.q*t.e*mp.sqrt(M(16)/63)
for t in T:
    th=max(mp.fabs(F(t.x+t.e/100*mp.expj(k))*(t.e/100*mp.expj(k))/mu[t]-1) for k in range(1,7)); u=t.par; xu=t.xu
    th2=max(mp.fabs(F(t.x+4*t.d*mp.expj(k))*(t.x+4*t.d*mp.expj(k)-xu)/mu[u]-1) for k in range(1,7))
    th3=max(mp.fabs(absF(t.h+M(f)*t.rho)/(mu[u]/t.r*(M(f)+2)/mp.sqrt(1-M(f)**2))-1) for f in ('-0.9','0.2','0.9')); th4=max(mp.fabs(absF(t.w+M(f)*t.rp)/(mu[u]/t.r*(M(f)+2)/mp.sqrt(1-M(f)**2))-1) for f in ('-0.9','0.2','0.9'))
    print('node',t.name,': theta in the formula for mu and (2.2) on |z-x_t|=e_t/100:',ns(th,3),'; (2.2) at x_u on |z-x_t|=4d_t:',ns(th2,3),'; (2.4) on H_t, W_t:',ns(th3,3),ns(th4,3))
