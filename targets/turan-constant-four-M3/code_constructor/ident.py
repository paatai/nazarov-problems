# Curated by Paata Ivanisvili
# exact identities for q in H_Lambda with m zeros T (finite m): (1) sum_k R_k = q'/q - i lam ; (2) -i sum_j d/dlam_j log q = x + const ; (3) scaling derivative ; (4) energy identity for one zero point
import mpmath as mp, random
mp.mp.dps=60
def q(lam,T,x):   # det normalised: I(Lambda; T,x) prod(x-t)
    n=len(lam); X=list(T)+[x]; M=mp.matrix(n,n)
    for j in range(n):
        for k in range(n): M[j,k]=mp.expj(lam[j]*X[k])
    d=mp.det(M)
    for i in range(n):
        for j in range(i+1,n): d/=(lam[j]-lam[i])
    for i in range(n-1):
        for j in range(i+1,n-1): d/=(X[j]-X[i])
    return d
random.seed(5); m=4; lam=[mp.mpf(random.random())*6 for _ in range(m+1)]; T=[mp.mpf(random.random()) for _ in range(m)]; h=mp.mpf(10)**-20
lq=lambda lam,T,x: mp.log(q(lam,T,x))
def ratio(l1,T1,l2,T2,x,y): return mp.log((q(l1,T1,x)/q(l2,T2,x))/(q(l1,T1,y)/q(l2,T2,y)))   # log of double ratio
x,y=mp.mpf('-0.3'),mp.mpf('1.7')
s=mp.mpf(0)
for j in range(m+1):
    l=lam[:]; l[j]+=h; s+=-1j*ratio(l,T,lam,T,x,y)/h
print('(2) sum_j -i d_lam_j [log q(x)-log q(y)] =',mp.nstr(s,12),' x-y =',mp.nstr(x-y,12))
def R(k,lamr,x):  # residue function: remove lam index lamr and zero k
    l=[a for i,a in enumerate(lam) if i!=lamr]; TT=[t for i,t in enumerate(T) if i!=k]
    f=lambda z: q(l,TT,z)/q(lam,T,z)
    e=mp.mpf(10)**-25; c=f(T[k]+e)*e
    return f(x)/c
top=max(range(m+1),key=lambda i:lam[i])
S1=sum(R(k,top,x) for k in range(m)); qp=(lq(lam,T,x+h)-lq(lam,T,x-h))/(2*h)
print('(1)',mp.nstr(S1,12),mp.nstr(qp-1j*lam[top],12))
th=[(1+h)*a for a in lam]
lhs=ratio(th,T,lam,T,x,y)/h; f=lambda z: sum((z-T[k])*R(k,top,z) for k in range(m))
print('(3) Re',mp.nstr(mp.re(lhs),12),mp.nstr(mp.re(f(x)-f(y)),12))
# (4)
def psi(lams,y): # contour residues: sum e^{i l y}/prod(i l - i l')
    return sum(mp.expj(a*y)/mp.fprod(mp.mpc(0,1)*(a-b) for i,b in enumerate(lams) if i!=j) for j,a in enumerate(lams))
def u(j,yy): # (d-i lam_j)u=psi, u(0)=0
    return mp.quad(lambda t: mp.expj(lam[j]*(yy-t))*psi(lam,t),[0,yy])
Y=mp.mpf('1.3'); A=sum(abs(u(j,Y))**2 for j in range(m+1)); B=mp.quad(lambda t:2*t*abs(psi(lam,t))**2,[0,Y]); print('(4)',mp.nstr(A,12),mp.nstr(B,12),' sum u =',mp.nstr(sum(u(j,Y) for j in range(m+1)),10),' Y psi =',mp.nstr(Y*psi(lam,Y),10))
