# Curated by Paata Ivanisvili
# Proposition 3.1: the tree of the proof built literally; constants of (3.1), (3.2) and ||Vf||^2/||f||^2 for the f of the proof
# (positions t_eta only through relative positions, so there is no cancellation).
import math
def build(M,beta):
    lam=2**(1+beta); D={M:0}; u={M:1}; N={}
    for t in range(M-1,-1,-1):
        d=1+D[t+1]; N[t]=math.ceil(2**(beta*d)-1e-12); D[t]=N[t]+D[t+1]; u[t]=N[t]*u[t+1]
    # leaves of a region R_t as (relative position rho=(t_eta-tau)/h, depth below the top of R_t, multiplicity, list of path data)
    KN=0; KLT=0
    # recursive enumeration with memo per t: returns list of leaves (rho, depth, y) with y=sum of X over cubes of generations >=t on the full path inside R_t
    def region(t):
        nonlocal KN,KLT
        if t==M: 
            KLT=max(KLT,(2.0**-M)**2/4.0**-M); return [(0.0,0,2.0**-M,1.0*0)]
        ch=region(t+1); nt=N[t]; sig=4.0**-t*u[t]; pt=.75*sig; chs=4.0**(-t-1)*u[t+1]
        out=[]
        # leaves of R^{k'}: theta=rho'/8, X(P_k)=2^{-t-1} lam^{-(k'-k)}(1+theta); z^{P_k}=y'+sum_{i=k..k'} X(P_i)
        S=[0.0]*(nt+2)
        for (rho,dep,y,V) in ch:
            th=rho/8
            for kp in range(1,nt+1):
                acc=y
                for k in range(kp,0,-1):
                    X=2.0**(-t-1)*lam**(-(kp-k))*(1+th); acc+=X
                    S[k]+=acc*acc
                    # for (3.1)
                    W[t][k]=W[t].get(k,0)+2**(beta*((kp-k)+1+dep))*X*X
                # Vf: f=2^t at z_t; average over P_k >= 3/4*... exact: (mass of point*2^t + contributions of deeper points)/sigma(P_k)
                v=V+sum(2.0**(-t-1)*lam**(-(kp-k))*(1+th)*avg[t][k] for k in range(1,kp+1))
                out.append((lam**-kp*(1+th),kp+dep,acc,v))
        for k in range(1,nt+1):
            sk=pt+(nt-k+1)*chs
            KLT=max(KLT,S[k]/sk); KN=max(KN,W[t][k]/sk)
        return out
    W={t:{} for t in range(M)}
    # integral of f over one copy of R_t:  I_t = 2^t*pt + N_t*I_{t+1}
    I={M:0.0}; avg={}
    for t in range(M-1,-1,-1):
        sig=4.0**-t*u[t]; pt=.75*sig; chs=4.0**(-t-1)*u[t+1]
        I[t]=2.0**t*pt+N[t]*I[t+1]
        avg[t]={k:(2.0**t*pt+(N[t]-k+1)*I[t+1])/(pt+(N[t]-k+1)*chs) for k in range(1,N[t]+1)}
    L=region(0); nv=sum(v*v for _,_,_,v in L); nf=.75*M*u[0]
    return u[0],KN,KLT,nv/nf
for beta in (0.1,0.5,1.0,2.5):
    for M in range(1,8):
        lam=0; D=0;uu=1;ok=True
        for t in range(M):
            n=math.ceil(2**(beta*(1+D))-1e-12); D+=n; uu*=n
            if uu*D>4e6: ok=False;break
        if not ok: break
        u0,KN,KLT,q=build(M,beta); print('beta=%.1f M=%d leaves %d: K(3.1)=%.3f K(3.2)=%.3f |Vf|^2/|f|^2=%.3f (>= 3M/16=%.3f)'%(beta,M,u0,KN,KLT,q,3*M/16))
