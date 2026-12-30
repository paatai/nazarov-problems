# Curated by Paata Ivanisvili
# N091, hostile audit of constructor_S.md: small checks. (1) coupling in Theorem 4, Step 2: n^2 max|P~^k - J_k| with N=n+1/2; (2) radial determinant psi2 psi3'-psi3 psi2' ~ r^4;
# (3) exponents of Lemma 1 (powers of n) and Lemma 9 (powers of theta); (4) size of the shift in (c3): l*s/eta against K*s and against T=s/eta^2; (5) moves of a critical point: size C s/eta.
import mpmath as mp, numpy as np
mp.mp.dps=40
def Pt(n,k,r):
    N=mp.mpf(n)+mp.mpf(1)/2; th=r/N; x=mp.sin(th/2)**2                      # P_n^k(cos th)=(n+k)!/(n-k)!/k! (tan(th/2))^k 2F1(-n,n+1;k+1;sin^2(th/2)) up to sign
    return mp.sqrt(mp.factorial(n+k)/mp.factorial(n-k))/mp.factorial(k)*mp.tan(th/2)**k*mp.hyp2f1(-n,n+1,k+1,x)
for n in (50,100,200,400): print("(1) n=%d  n^2 max|P~^k-J_k|, r<=9: "%n,["k=%d: %.4f"%(k,max(abs(Pt(n,k,mp.mpf(r)/2)-mp.besselj(k,mp.mpf(r)/2)) for r in range(1,19))*n*n) for k in (0,1,3,6)])
for r in (1,.3,.1,.03): r=mp.mpf(r); print("(2) r=%.2f  (J2 J3'-J3 J2')/r^4 = %.6f"%(r,(mp.besselj(2,r)*mp.besselj(3,r,1)-mp.besselj(3,r)*mp.besselj(2,r,1))/r**4))
s,a,b,eta,rho=-1.99,-2.19,-.9,-.06,-.07
print("(3) Lemma 1, exponents of n: (2) %.2f; (1) %.2f; (3a) %.2f; (3b) %.2f+log^2; (4) %.2f+log^2; (5) %.2f+log"%(2+s+4*eta,2*(2+s)-.4,2+1+4*b,2+s+1.6-2*s+s+2*s,2+a,2+s+.4+a))
S,E,Rh,R1,B=100,10,11,-6,39
print("    Lemma 9 (i), exponents of theta relative to n^2 s: (c1) %d; (c2) %d; (c3) with K s: %d, with T=s/eta^2: %d; (c4) %d; all must be >= 20"%(4*E,min(2*R1,-3*Rh)+S,-1+S,-1+S-2*E,min(-2,-3*Rh)+4*B-S))
print("(4),(5) exponents of theta: K s: %d; shift at the circle l s/eta: %d (larger than K s); T: %d (larger than the shift)"%(S,S-E,S-2*E))
