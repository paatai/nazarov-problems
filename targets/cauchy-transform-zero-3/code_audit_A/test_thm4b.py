# Curated by Paata Ivanisvili
# Independent test of Theorem 4(b) for E in R and two atoms with masses (1, 2i) (no purely atomic equilibrium exists for them).
import numpy as np
from mpmath import mp, mpf, mpc, quad, sqrt, exp, log, pi, sinh, cosh, matrix, lu_solve
mp.dps=30
m=[mpc(1),mpc(0,2)]; z=[mpf(0),mpf(1)]
def run(eta,r):
    A=[(zj+r*mpf('1.2'),zj+r*mpf('1.2')+eta*r) for zj in z]      # A_j inside r<|w-z_j|<2r, length eta*r
    b=lambda w: sum(log((w-a)/(w-c)) for a,c in A)
    db=lambda w: sum(1/(w-a)-1/(w-c) for a,c in A)
    bj=[b(zj) for zj in z]
    J=len(z); M=matrix(J,J); R=matrix(J,1)
    for j in range(J):
        for i in range(J):
            if i==j: M[j,j]=db(z[j])/2
            else:
                u=(bj[j]-bj[i])/2; M[j,i]=sinh(u)/(z[j]-z[i]); R[j]-=m[i]*cosh(u)/(z[j]-z[i])
    x=lu_solve(M,R)
    a=[(m[j]+x[j])/2 for j in range(J)]; c=[(m[j]-x[j])/2 for j in range(J)]
    Rp=lambda w: sum(a[j]*exp(-bj[j]/2)/(w-z[j]) for j in range(J)); Rm=lambda w: sum(c[j]*exp(bj[j]/2)/(w-z[j]) for j in range(J))
    H=lambda w: exp(b(w)/2)*Rp(w)+exp(-b(w)/2)*Rm(w)
    # density of beta: (i/pi) H_+ , boundary value from above: log((t-a)/(t-c)) = log|..| - i pi on A
    def dens(t,k,lr):          # lr = log((t-a_k)/(c_k-t))
        s=lr-1j*pi
        for q,(al,cc) in enumerate(A):
            if q!=k: s+= log((t-al)/(t-cc))
        return 1j/pi*(exp(s/2)*Rp(t)+exp(-s/2)*Rm(t))
    def integ(f):
        tot=0
        for k,(al,cc) in enumerate(A):
            L=cc-al
            g=lambda th: f(al+L*mp.sin(th/2)**2,k,2*log(mp.tan(th/2)))*L*mp.sin(th)/2     # removes the end point singularities
            tot+=quad(g,[0,pi/2,pi])
        return tot
    norm=integ(lambda t,k,lr: abs(dens(t,k,lr)))
    test=[]
    for w in [mpc(2,1),mpc('0.5','-0.7'),mpc(-1,'0.3')]:
        Cnu=sum(m[j]/(w-z[j]) for j in range(J))+integ(lambda t,k,lr: dens(t,k,lr)/(w-t))
        test.append(abs(Cnu-H(w))/abs(H(w)))
    at=[sum(m[i]/(z[j]-z[i]) for i in range(J) if i!=j)+integ(lambda t,k,lr: dens(t,k,lr)/(z[j]-t)) for j in range(J)]
    print('eta',mp.nstr(eta,3),'r',mp.nstr(r,3),'|x|',mp.nstr(sum(abs(v) for v in x),3),'||beta||',mp.nstr(norm,5),'max rel |C nu-H|',mp.nstr(max(test),2),'max |C(nu)(z_j)|',mp.nstr(max(abs(v) for v in at),2),flush=True)
for eta,r in [(mpf('0.1'),mpf('1e-4')),(mpf('0.01'),mpf('1e-6')),(mpf('0.001'),mpf('1e-8'))]: run(eta,r)
