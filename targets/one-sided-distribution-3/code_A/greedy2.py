# Curated by Paata Ivanisvili
# N130, discrete model on Z_N: positions x_j=(j-N/2+1/2)h, frequencies xi_k likewise, h = 1/sqrt(N).
# A = 1_{x<0, x not in E} + 1_{xi<0, xi not in Sigma}(D) + e^{-2M}; level L = (1/2) log <A^{-1} phi, phi>, phi a Gaussian at (-d,-d).
# Greedy choice of cells of E and Sigma that increase L most; compared with intervals.
import numpy as np, sys, time
N=int(sys.argv[1]); M=float(sys.argv[2]); d=float(sys.argv[3]); target=float(sys.argv[4])
h=N**-0.5; j=np.arange(N)-N/2+0.5; x=j*h
F=np.exp(-2j*np.pi*np.outer(j,j)/N)/np.sqrt(N)
delta=np.exp(-2*M)
phi=np.exp(-np.pi*(x+d)**2+2j*np.pi*x*(-d)); phi/=np.linalg.norm(phi)
neg=np.where(x<0)[0]
def Bof(E,S):
    dx=np.where(x<0,1.0,0.0); dx[E]=0
    dk=np.where(x<0,1.0,0.0); dk[S]=0
    A=np.diag(dx+delta).astype(complex)+(F.conj().T*dk) @ F
    A=(A+A.conj().T)/2
    return np.linalg.inv(A)
def level(B): return 0.5*np.log(np.real(np.vdot(phi,B @ phi)))
B0=Bof([],[]); print("N",N,"M",M,"d",d,"baseline L",round(level(B0),3),flush=True)
# intervals
print("intervals [-a,0): a*b, L")
for n in [0.5,1,1.5,2,2.5,3,3.5,4]:
    m=int(round(n/h)); E=neg[-m:]; print("  a=b=%.3f ab=%.3f L=%.3f"%(m*h,(m*h)**2,level(Bof(E,E))),flush=True)
# greedy
B=B0.copy(); Bh=F @ B @ F.conj().T
E=[];S=[];goodx=set(neg.tolist());goodk=set(neg.tolist())
u=B @ phi; t0=time.time(); step=0
while True:
    L=level(B)
    if L>target*M or step>6*N**0.5*4 or time.time()-t0>1200: break
    u=B @ phi; uh=F @ u
    gx=np.full(N,-1.0); ix=np.array(sorted(goodx)); gx[ix]=np.abs(u[ix])**2/np.maximum(1-np.real(np.diag(B))[ix],delta/4)
    gk=np.full(N,-1.0); ik=np.array(sorted(goodk)); gk[ik]=np.abs(uh[ik])**2/np.maximum(1-np.real(np.diag(Bh))[ik],delta/4)
    # keep the two sets balanced
    if len(E)<=len(S): c=int(np.argmax(gx)); v=B[:,c].copy(); s=max(1-np.real(B[c,c]),delta/4); E.append(c); goodx.discard(c)
    else:
        c=int(np.argmax(gk)); g=F[c,:].conj(); v=B @ g; s=max(1-np.real(Bh[c,c]),delta/4); S.append(c); goodk.discard(c)
    B=B+np.outer(v,v.conj())/s; vh=F @ v; Bh=Bh+np.outer(vh,vh.conj())/s
    step+=1
    if True:
        B=Bof(E,S); Bh=F @ B @ F.conj().T
        if step%10==0: print("  step %d a=%.3f b=%.3f ab=%.3f L=%.3f"%(step,len(E)*h,len(S)*h,len(E)*len(S)/N,level(B)),flush=True)
B=Bof(E,S); print("final a=%.3f b=%.3f ab=%.3f L=%.3f L/M=%.3f"%(len(E)*h,len(S)*h,len(E)*len(S)/N,level(B),level(B)/M))
print("E:",np.round(np.sort(x[E]),3).tolist()); print("S:",np.round(np.sort(x[S]),3).tolist())
