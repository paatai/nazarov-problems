# Curated by Paata Ivanisvili
# (1) Upper bound p/(p-1): multi-scale functions F_J = theta^{-J} 1_{E_J} in dimension one; exact uncentered maximal function on a grid
#     (uncentered = max of the two one-sided maximal functions; one-sided ones by the convex hull of the primitive).
# (2) Upper bound C lambda^2 for the almost centred operator, balls in R^3, f = <x>^{-alpha}, 3/p < alpha < 1.
import numpy as np
def right_max(f,h):   # sup_{b>x} average over [x,b], x = left end of the cell (cells of length h, value f)
    N=len(f); F=np.concatenate([[0],np.cumsum(f)*h]); X=np.arange(N+1)*h; out=np.zeros(N); st=[N]
    for i in range(N-1,-1,-1):
        while len(st)>1 and (F[st[-1]]-F[i])*(X[st[-2]]-X[i]) <= (F[st[-2]]-F[i])*(X[st[-1]]-X[i]): st.pop()
        out[i]=(F[st[-1]]-F[i])/(X[st[-1]]-X[i]); st.append(i)
    return out
def M(f,h): return np.maximum(right_max(f,h), right_max(f[::-1],h)[::-1])
p=2.0
for (a,b,ratio) in [(1,2,24),(3,4,24),(4,5,25)]:
    th=a/b
    for J in [1,2,3]:
        n=ratio**J*b if J>0 else b
        cells=ratio**J*b//ratio if J>0 else b
        # E_j: digit structure; period of level j is 1/N_j with N_1=1? use N_j = ratio^{j-1}*... all multiples of b
        Ns=[(ratio//b*b if ratio%b==0 else b*(ratio//b))**j for j in range(1,J+1)]
        L=Ns[-1]*b; x=(np.arange(L)+0.5)/L; f=np.ones(L)
        for N in Ns: f*= ((x*N)%1<th)/th
        pad=6; g=np.concatenate([np.zeros(pad*L),f,np.zeros(pad*L)]); h=1.0/L
        m=M(g,h); tail=2*(1.0/(pad))  # crude tail for p=2: int_pad^inf 1/(d)^2
        r=(np.sum(m**p)*h+tail)/(np.sum(f**p)*h)
        G=th**(-(p-1)); bound=(2/(p-1)+(1-th)*th**(-p)*(G**J-1)/(G-1)+G**J)/G**J
        print("theta %.2f J %d  ratio %.3f   predicted limit value for this J %.3f ; J->inf: %.3f ; p/(p-1)=%.1f"%(th,J,r,bound,1+(1-th)/(th-th**p),p/(p-1)),flush=True)
