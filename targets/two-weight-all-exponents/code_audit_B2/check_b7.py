# Curated by Paata Ivanisvili
# n017 B2, Proposition B7: builds the tree of the proof exactly as described and computes, for small M and beta,
# K_LT = max_S sum_{l in S}|y^S_l|^2/sigma(S), K_N = max_P sum_{l in P} 2^{beta d(l,P)} |X_l(P)|^2/sigma(P), the quotient |Vf|^2/|f|^2 for the f of the text,
# (t_l, tau_P are exact: integers times 2^-E; so X_l(P) has no rounding error from differences of nearby numbers)
# and the true norm |V|^2 (largest singular value; V as a matrix from L^2(sigma) to l^2(leaves)). Leaves have r=1.
import numpy as np, math, sys
def build(M,beta):
    # nodes: list of dicts; a region R_t is built recursively; returns arrays
    N=[0]*M; D=[0]*(M+1); u=[0]*(M+1); u[M]=1; D[M]=0
    for t in range(M-1,-1,-1):
        d=1+D[t+1]; N[t]=math.ceil(2**(beta*d)); u[t]=N[t]*u[t+1]; D[t]=N[t]+D[t+1]
    return N,D,u
E=6000
def run(M,beta):
    N,D,u=build(M,beta)
    if u[0]>6000: return N,u,D,None
    leaves=[]                       # each leaf: list of (cube id, depth) for its ancestors incl. own cube
    cubes=[]                        # cube: [depth, sigma mass, t, A, tau]
    pts=[]                          # point masses: (mass, list of cube ids containing it, value of f)
    def region(t,depth,anc,T,h):
        if t==M:
            c=len(cubes); cubes.append([depth,0.,M,None,None]); a=anc+[c]
            leaves.append((T,a)); pts.append((4.**-M,a,0.)); return
        cur=list(anc)
        for k in range(1,N[t]+1):
            c=len(cubes); cubes.append([depth+k-1,0.,t,(k-t-1+h),T]); cur=cur+[c]
            region(t+1,depth+k,cur,T+(1<<(E-h-k)),h+k+3)
        pts.append((.75*4.**-t*u[t],cur,2.**t))
    sys.setrecursionlimit(10000); region(0,0,[],0,0)
    for m,a,_ in pts:
        for c in a: cubes[c][1]+=m
    nc=len(cubes); L=len(leaves)
    sig=np.array([c[1] for c in cubes]); KLT=np.zeros(nc); KN=np.zeros(nc)
    fav=np.zeros(nc); f2=0.
    for m,a,v in pts:
        f2+=m*v*v
        for c in a: fav[c]+=m*v
    fav/=sig
    cid={}; rows=[]; Vf=np.zeros(L); minX=1e9
    W=np.zeros((L,nc))              # Vf(l)=sum_c W[l,c] f_c
    for i,(T,a) in enumerate(leaves):
        own=a[-1]; dep=cubes[own][0]; y=2.**-M; W[i,own]=2.**-M; KLT[own]+=y*y
        for c in reversed(a[:-1]):
            q=T-cubes[c][4]; e=cubes[c][3]-E; bl=q.bit_length(); X=math.ldexp((q>>max(bl-60,0)),e+max(bl-60,0)); minX=min(minX,X); W[i,c]=X; y+=X
            KLT[c]+=y*y; KN[c]+=2.**(beta*(dep-cubes[c][0])+2*math.log2(X))
    Vf=W @ fav
    P=np.zeros((nc,len(pts)))
    for j,(m,a,_) in enumerate(pts): P[a,j]=math.sqrt(m)
    P/=sig[:,None]
    B=W @ P                           # matrix of V on L^2(sigma), orthonormal basis of point masses
    nv=np.linalg.norm(B,2)**2
    chk=max(abs(sig[c]-4.**-cubes[c][2]*u[cubes[c][2]])/sig[c] for c in range(nc) if (cubes[c][2]==M))
    return N,u,D,((KLT/sig).max(),(KN/sig).max(),(Vf**2).sum()/f2,nv,minX,Vf.min(),chk,L,nc)
print('beta M  N_t                     leaves cubes  K_LT   K_N    |Vf|^2/|f|^2  3M/16   |V|^2   min X>0  min Vf  3M/8')
for beta,Ms in ((1.,(1,2)),(.5,(1,2,3,4)),(.3,(1,2,3,4,5)),(.1,(2,4,6,8,10,12)),(1.9,(1,2))):
    for M in Ms:
        N,u,D,r=run(M,beta)
        if r is None: print(beta,M,N,'leaves',u[0],'too large'); continue
        print('%4.1f %2d  %-24s %5d %5d  %5.2f  %5.2f  %8.3f     %6.3f  %7.3f  %s  %6.3f  %6.3f'%(beta,M,str(N)[:24],r[7],r[8],r[0],r[1],r[2],3*M/16,r[3],r[4]>0,r[5],3*M/8))
