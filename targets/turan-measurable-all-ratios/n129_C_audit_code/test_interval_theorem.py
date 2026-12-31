# Curated by Paata Ivanisvili
# Hostile audit of N129-C: the quoted interval theorem (1.1): max |p(0)|^2 / ((1/(b-a)) int_a^b |p|^2) <= sum_{k<n}(2k+1)P_k(2r-1)^2,
# r=b/(b-a), for random real frequencies. The left side is e(0)^* G^{-1} e(0) (Gram matrix, 40 digits). Also Koebe test of (6.3).
import mpmath as mp, random
mp.mp.dps=40; random.seed(4)
def lhs(lam,a,b):
    n=len(lam); G=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):
            d=lam[j]-lam[i]; G[i,j]=mp.mpf(1) if d==0 else (mp.expj(d*b)-mp.expj(d*a))/(1j*d*(b-a))
    x=mp.lu_solve(G,mp.matrix([1]*n)); return mp.re(mp.fsum(x[i] for i in range(n)))
worst=0
for it in range(1500):
    n=random.randint(2,7); a=mp.mpf(random.random())*random.choice([.1,1,4]); b=a+1; r=b/(b-a); s=random.choice([.3,2,8,40])
    lam=[mp.mpf(random.uniform(0,s*n)) for _ in range(n)]
    rhs=mp.fsum((2*k+1)*mp.legendre(k,2*r-1)**2 for k in range(n)); q=lhs(lam,a,b)/rhs; worst=max(worst,q)
print("interval theorem (1.1): largest ratio left/right =",mp.nstr(worst,12),"(claim <= 1)")
w=0
for it in range(4000):   # (6.3) for rotated Koebe functions and random points of the disc
    P=[mp.mpc(*[random.uniform(-.7,.7) for _ in range(2)]) for _ in range(4)]; a,b,c,d=P; e=mp.expj(random.uniform(0,6.3))
    L=lambda z,y:mp.log(1-e*e*z*y)      # one-variable terms cancel
    l=abs(L(a,c)-L(a,d)-L(b,c)+L(b,d)); n=lambda u,v:-mp.log((1-abs(u)**2)*(1-abs(v)**2)/abs(1-mp.conj(u)*v)**2)
    w=max(w,l/mp.sqrt(n(a,b)*n(c,d)))
print("Goluzin (6.3), rotated Koebe functions: largest quotient =",mp.nstr(w,8),"(claim <= 1)")
