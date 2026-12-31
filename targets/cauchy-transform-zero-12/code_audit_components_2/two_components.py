# Curated by Paata Ivanisvili
# Audit of constructor_B_components: inequality (4.1)/(4.2) of Theorem H6 for M = two unit discs X_0, X_1, one end at the centre of each (y_0, y_1), natural coordinates = zeta, omega,
# and the inequality (0.2) of Theorem H3 (free disc).  On the disc S_n = zeta^-n, K_n = zeta^n, ||zeta^n||^2 = pi n; so (4.1) for all z, y says
#   sum_{n<=N} n|a_n|^2 + sum_{k<=N} k|J_{1,k}|^2 <= sum_{n<=N} n|s_n|^2   for all J, deg J <= N.
# rho = largest quotient (left/right).  Both maps are injective in all examples; only the position of the images changes.
import numpy as np
from scipy.linalg import eigh
def ser(f,R,N,L=512): t=2*np.pi*(np.arange(L)+.5)/L; z=R*np.exp(1j*t); return lambda g,k:(g(f(z))*np.exp(-1j*k*t)).mean()/R**k
def rho(pole,other,N,free=None):                                             # pole: map with 1/zeta at 0 on its disc; other: maps of the other discs (finite); free: (centre, radius) of a free disc
    S=np.zeros((N,N),complex); A=S.copy(); Cs=[S.copy() for _ in other]; F=np.zeros((N,N),complex); c=ser(pole,.8,N); cs=[ser(g,.8,N) for g in other]
    for d in range(1,N+1):
        J=lambda w,d=d:w**d
        for n in range(1,N+1): S[n-1,d-1]=c(J,-n); A[n-1,d-1]=c(J,n)
        for C,cc in zip(Cs,cs):
            for k in range(1,N+1): C[k-1,d-1]=cc(J,k)
        if free:
            from math import comb
            for k in range(1,d+1): F[k-1,d-1]=comb(d,k)*free[0]**(d-k)*free[1]**k
    D=np.diag(np.arange(1,N+1.)); L=A.conj().T @ D @ A+sum(C.conj().T @ D @ C for C in Cs)+F.conj().T @ D @ F; return eigh((L+L.conj().T)/2,S.conj().T @ D @ S,eigvals_only=True)[-1]
if __name__=='__main__':
    lam=.5; t0=lambda z:1/z+lam*z                                            # image: outside of the ellipse with half axes 1+lam, 1-lam
    kb=lambda w,c,r:c+r*(w+.3*w*w)                                            # injective on the unit disc, |t1-c| <= 1.3 r
    print('i = 0 (pole on X_0): t_0 = 1/z+0.5z omits the ellipse with half axes 1.5, 0.5; t_1 = c+r(w+0.3w^2)')
    for c,r,txt in ((0,.3,'inside'),(.8,.3,'inside'),(0,.38,'inside, nearly touching'),(0,.45,'overlap (0.45*1.3 > 0.5)'),(1.2,.3,'overlap'),(1.6j,.2,'disjoint from the ellipse: total overlap')):
        w=np.exp(1j*np.linspace(0,2*np.pi,4001)); b=kb(w,c,r); m=((b.real/1.5)**2+(b.imag/.5)**2).max()
        print('   c=%s r=%.2f %-40s max of the ellipse function on the image %.3f; rho_N, N=1,2,3,4,6,8,10:'%(c,r,txt,m),' '.join('%.4f'%rho(t0,[lambda z:kb(z,c,r)],N) for N in (1,2,3,4,6,8,10)))
    print('i = 1 (pole on X_1): w_1 = b_{1,1}/(t-b_{1,0}), same positions')
    for c,r in ((0,.3),(.8,.3),(0,.38),(0,.45),(1.2,.3)):
        w1=lambda z:r/(kb(z,c,r)-c); w0=lambda z:r/(t0(z)-c); print('   c=%s r=%.2f:'%(c,r),' '.join('%.4f'%rho(w1,[w0],N) for N in (1,2,3,4,6,8,10)))
    print('free disc (0.2): t_0 as above, B = {|w-w_0|<del}; quotient (||g_J||^2+B_del(J))/||K_J||^2')
    for w_0,de in ((0,.45),(0,.499),(0,.55),(.9,.35),(.9,.45),(.6+.2j,.2),(.6+.2j,.3)):
        q=np.exp(1j*np.linspace(0,2*np.pi,4001))*de+w_0; m=((q.real/1.5)**2+(q.imag/.5)**2).max(); print('   w_0=%s del=%.3f (free: %s):'%(w_0,de,m<=1),' '.join('%.4f'%rho(t0,[],N,(w_0,de)) for N in (1,2,3,4,6,8,10)))
