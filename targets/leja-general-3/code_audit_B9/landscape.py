# Curated by Paata Ivanisvili
# Lemmas 5, 6 with the formulas of the text (Psi, Y_c, H), drop 2 per layer, concrete p, P_0, M.  C2 is the smallest value for which (2.2) Psi-Pi-y >= 12+|k| holds
# on the test points; then D_max, s_1/s = 11 sqrt(D_max), s, rho_0 as in the text, and (a), (b), (2.4) are tested in V for random and greedy states.
import numpy as np
rng=np.random.default_rng(5)
def test(p,P0,M,nst=40):
    al=2/np.sqrt(p); X=1+P0/p; lX=np.log(X); q0=p*lX; r=X**(np.arange(M)-M*1.0); b=np.cos(al/2); t=2*np.arccos(b*np.cos(np.pi*(np.arange(p)+.5)/p)); E=np.exp(1j*t); S=r[:,None]*E[None,:]
    L=lambda z: np.log(1-z/r[0])/lX; Psi0=lambda z: (q0/2*(L(z)**2+L(z))-2*L(z)).real
    lam=lambda z: np.minimum(M,np.log(np.maximum(np.abs(z),r[0])/r[0])/lX); lP=lambda z,c: np.log(np.abs(1-z[:,None]/c[None,:])+1e-300)
    th=np.linspace(al,2*np.pi-al,6*p+1); Z=np.concatenate([(r[:,None]*np.exp(1j*th)[None,:]).ravel(),-np.linspace(1e-9,3,3000)+0j]); PL=[lP(Z,S[l]) for l in range(M)]; full=np.array([q.sum(1) for q in PL]); k0=lam(Z)
    states=[(l,np.array([],int)) for l in range(M)]
    for _ in range(nst): l=rng.integers(M); states.append((l,rng.permutation(p)[:rng.integers(0,p)]))
    for l in range(M):                                                                     # greedy order inside a layer
        u=np.zeros(p); left=list(range(p)); D=np.log(np.abs(1-E[:,None]/E[None,:])+np.eye(p))
        for q in range(p-1): j=max(left,key=lambda i:u[i]); left.remove(j); u+=D[:,j]; (q%max(1,p//8)==0 or q==p-2) and states.append((l,np.array([i for i in range(p) if i not in left])))
    Dl=np.log(np.abs(1-E[:,None]/E[None,:])+np.eye(p)); C2=-1e9; Y=[]; gains=[]
    for l,s in states:
        u=Dl[:,s].sum(1) if len(s) else np.zeros(p); R=np.setdiff1d(np.arange(p),s); mxu=u[R].max(); y=-2*l-mxu; Pi=full[:l].sum(0)+(PL[l][:,s].sum(1) if len(s) else 0); C2=max(C2,(12+np.abs(k0-l)-(Psi0(Z)-Pi-y)).max()); Y.append((l,s,R,y,Pi,mxu,u))
        if l<M-1: gains.append(mxu+min(lP(S[l2],S[l][R]).sum(1).min() for l2 in range(l+1,M)))
    beta=np.array([-2*l+sum(lP(S[l],S[i]).sum(1) for i in range(l)) if l else np.zeros(p) for l in range(M)]); Dc=np.array([C2+Psi0(S[l])-beta[l] for l in range(M)]); Dm=Dc.max()
    # s by the conditions of the text: discs B(c,4 s_1|c|) small against the separation, C_* s_1 <= 1/40, log(1/(2 s_1)) >= C_** (visited wells)
    sep=(np.abs(E[:,None]-E[None,:])+9*np.eye(p)).min(); vmin=1e9
    for l,s,R,y,Pi,mxu,u in Y:
        for l2 in range(l+1):
            I=np.arange(p) if l2<l else s
            if len(I)==0: continue
            pc=sum(lP(S[l2][I],S[i]).sum(1) for i in range(l) if i!=l2)+(Dl[I].sum(1) if l2<l else 0)+(lP(S[l2][I],S[l][s]).sum(1) if (len(s) and l2<l) else (Dl[np.ix_(I,s)].sum(1) if l2==l else 0)); vmin=min(vmin,(beta[l2][I]-pc-y).min())
    s1=min(.004*sep,.5*np.exp(-(8-vmin))); s_=s1/(11*np.sqrt(Dm)); rho=s_/(320*Dm); allc=S.ravel(); alD=Dc.ravel()
    def own_chi(eta,o): return (s_**2/(s_**2-(4-s_**2)*np.sinh(eta/2)**2)).real*alD[o]
    def chi(z): Q=4*s_**2*allc[None,:]*z[:,None]/(s_**2*(z[:,None]+allc[None,:])**2-4*(z[:,None]-allc[None,:])**2); return Q.real*alD[None,:]
    A=[];Bm=[];W=[];T24=0
    # points of V: near wells (|xi|<=rho, |theta|<=s1), and elsewhere on K_0
    for l,s,R,y,Pi,mxu,u in Y[::max(1,len(Y)//14)]:
        cs=[(l2,i) for l2 in range(M) for i in rng.choice(p,min(p,10),replace=False)]; 
        for l2,i in cs:
            c=S[l2,i]; eta=rng.uniform(-rho,rho,25)+1j*np.concatenate([[0],rng.uniform(-s1,s1,12),rng.uniform(-3*s_,3*s_,12)]); eta[0]=0; z=c*np.exp(eta); vis=(l2<l) or (l2==l and i in s); q=chi(z); own=l2*p+i; q[:,own]=own_chi(eta,own); T24=max(T24,(np.abs(q).sum(1)-np.abs(q[:,own])).max())
            V=np.concatenate([S[:l].ravel(),S[l][s]]) if (l>0 or len(s)) else np.array([1e99+0j]); lp=np.where(np.abs(z[:,None]-V[None,:])<1e-15,-700,np.log(np.abs(1-z[:,None]/V[None,:])+1e-300)); ell=C2+Psi0(z)-q.sum(1)-lp.sum(1)
            if l2==l and not vis: A.append(abs(ell[0]-y-mxu+u[i])); W.append((ell-ell[0]).min())
            elif vis: Bm.append((ell-y).min())
            else: Bm.append((ell-y).min())
        z=Z[rng.integers(0,len(Z),1500)]; keep=np.min(np.abs(z[:,None]-allc[None,:])/np.abs(allc)[None,:],axis=1)>s1; z=z[keep]; q=chi(z); T24=max(T24,np.abs(q).sum(1).max()); V=np.concatenate([S[:l].ravel(),S[l][s]]) if (l>0 or len(s)) else np.array([1e99+0j]); Bm.append((C2+Psi0(z)-q.sum(1)-np.log(np.abs(1-z[:,None]/V[None,:])).sum(1)-y).min())
    print("p=%d P0=%d M=%d X=%.3f: C2=%.0f D_c in [%.1f,%.0f] s1/s=%.0f s1=%.1e s=%.1e rho0=%.1e | gain min over states %.2f (text: >=10) | (2.4) sum D|Y| <= %.3f (text 0.1) | (a) |..| <= %.3f (text 0.2), well bottom: l-l(c) >= %.3f (text -1) | (b) l-y >= %.2f outside the open wells (text >= 5, needs gain>=10)"%(p,P0,M,X,C2,Dc.min(),Dm,11*np.sqrt(Dm),s1,s_,rho,min(gains) if gains else np.nan,T24,max(A),min(W),min(Bm)),flush=True)
for p,P0,M in [(36,36,5),(100,64,5),(100,100,4),(400,36,6),(400,400,4)]: test(p,P0,M)
