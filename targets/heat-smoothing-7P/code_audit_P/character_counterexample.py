# Curated by Paata Ivanisvili
"""f = W_[m] = x1...xm (a tail function of level m, ||f||_p = 1), u = 1-cos(theta*(x1+...+xm)) >= 0, v = +-1, 0 < alpha < 1.
P_s u = 1 - r^m cos(phi*(x1+...+xm)), r e^{i phi} = cos(theta)+i rho sin(theta), rho = e^{-s}.
If M_f were convex (or if (C1'), (MID) held) then  Lam := log( |E f (P_s u)^alpha| / ||u||_2^alpha ) + m s <= 0  for all s.
Exact sums over the number of minus signs, 80 digits.  Proved lower bound (m = 0 mod 4):
 |E f (P_s u)^alpha| >= (1/4)|binom(alpha,3)| (2 rho/sqrt(3+rho^2))^m  at sin(theta)^2 = 1/(3+rho^2), and ||u||_2^2 <= 2."""
import mpmath as mp
mp.mp.dps=80
def Lam(m,al,rho,th):
    c,s=mp.cos(th),mp.sin(th); z=mp.mpc(c,rho*s); r,phi=abs(z),mp.arg(z)
    S=mp.mpf(0); Q=mp.mpf(0)
    for k in range(m+1):
        b=mp.binomial(m,k)/mp.mpf(2)**m
        S+=b*(-1)**k*(1-r**m*mp.cos(phi*(m-2*k)))**al; Q+=b*(1-mp.cos(th*(m-2*k)))**2
    return mp.log(abs(S))-al/2*mp.log(Q)-m*mp.log(rho), S, Q
def bound(m,al,rho):
    return mp.log(al*(1-al)*(2-al)/24)+m*mp.log(2/mp.sqrt(3+rho**2))-al/2*mp.log(2)
if __name__=="__main__":
    for p,m,rho in ((4,32,'0.05'),(4,48,'0.05'),(4,100,'0.5'),(4,400,'0.9'),(3,32,'0.05'),(2.2,40,'0.05'),(20,44,'0.05'),(20,100,'0.3')):
        al=1-mp.mpf(2)/mp.mpf(str(p)); rho=mp.mpf(rho); th=mp.asin(1/mp.sqrt(3+rho**2))
        L,S,Q=Lam(m,al,rho,th)
        best=max(((Lam(m,al,rho,mp.mpf(t)/200)[0],t/200) for t in range(4,200,6)),key=lambda q:q[0])
        print("p=%s m=%d rho=%s : Lam = %s (proved lower bound %s), ||u||^2=%s ; best over theta: %s at theta=%.3f"%(p,m,mp.nstr(rho,3),mp.nstr(L,6),mp.nstr(bound(m,al,rho),6),mp.nstr(Q,5),mp.nstr(best[0],6),best[1]))
    print("smallest m (multiple of 4) with Lam>0 for rho=0.01, best theta:")
    for p in (2.2,3,4,8,20):
        al=1-mp.mpf(2)/mp.mpf(str(p))
        for m in range(4,80,4):
            b=max(Lam(m,al,mp.mpf('0.01'),mp.mpf(t)/100)[0] for t in range(4,150,4))
            if b>0: print("  p=%s: m=%d (Lam=%s)"%(p,m,mp.nstr(b,5))); break
