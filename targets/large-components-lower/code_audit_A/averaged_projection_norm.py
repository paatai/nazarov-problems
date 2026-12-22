# Audit of Lemma 3.5 (ii) and of the facts (a), (b): numerical evidence, not a proof.
# T_mu = average over z in B(o,l) (uniform area) of pi(g_z) P_M pi(g_z)^{-1} on H_n.
# T_mu commutes with the rotations about o, so it is diagonal in the order m:
#   t_m = (1/|B|) int_B sum_{|k|<=M} d^n_{km}(theta)^2 dz .
# d^n(theta) = exp(-i theta J_y) from the spectral decomposition of J_y.
import numpy as np
def wigner_setup(n):
    m=np.arange(-n,n+1); c=np.sqrt(n*(n+1)-m[:-1]*(m[:-1]+1.0))
    J=np.zeros((2*n+1,2*n+1),complex)
    for i in range(2*n):
        J[i+1,i]=c[i]/(2j); J[i,i+1]=-c[i]/(2j)
    w,V=np.linalg.eigh(J); return np.round(w),V
def norm(n,M,l,w,V,q):
    x,wt=np.polynomial.legendre.leggauss(q); th=(x+1)*l/2; wt=wt*l/2*np.sin(th)
    t=np.zeros(2*n+1)
    lo,hi=n-M,n+M+1
    for a,b in zip(th,wt):
        d=(V[lo:hi]*np.exp(-1j*a*w))@V.conj().T
        t+=b*np.sum(np.abs(d)**2,axis=0)
    return t/(1-np.cos(l))
def main():
    worst=0
    for n in (60,150,300):
        w,V=wigner_setup(n)
        for l in (1/20,1/40,1/80):
            if n*l<1: continue
            for M in (1,2,4,8,16,32):
                if M>n*l*2 or M>n: continue
                q=max(24,int(n*l)+16)
                t=norm(n,M,l,w,V,q); r=t.max()*n*l/M; worst=max(worst,r)
                print("n=%d l=%.4f n*l=%.2f M=%d  norm=%.4f  norm*n*l/M=%.3f  argmax m=%d  trace/(2M+1)=%.6f"%(n,l,n*l,M,t.max(),r,abs(int(np.argmax(t))-n),t.sum()/(2*M+1)))
    print("largest value of norm*n*l/M:",worst)
if __name__=="__main__": main()
