# Curated by Paata Ivanisvili
# Paper audit 1 (N100), remark in issue 3: f_{n+1} = f_n + e_n f_n(1-f_n) cos(2 pi N_n x), f_0 = 1/2: int f_n(1-f_n) -> 0 (the limit is an indicator function),
# while the second differences of the primitive stay small at every scale. Finite stage, evidence only (the proof is elementary, see the report).
import numpy as np
M=2**21; x=(np.arange(M)+.5)/M; f=np.full(M,.5); out=[]
e=[0.9/np.sqrt(np.sqrt(n+1)) for n in range(6)]; Ns=[2,16,256,4096,65536]
for n,N in enumerate(Ns):
    f=f+e[n]*f*(1-f)*np.cos(2*np.pi*N*x); out.append(float((f*(1-f)).mean()))
print("mean of f_n(1-f_n):",[round(v,4) for v in out]," min f %.4f max f %.4f"%(f.min(),f.max()))
P=np.concatenate([[0],np.cumsum(f)])/M
for k in (3,5,7,9,11,13,15,17):
    h=M>>k; d=np.abs(P[2*h:]-2*P[h:-h]+P[:-2*h]).max()/(h/M); print("scale 2^-%d: max |second difference|/h = %.3f"%(k,d))
