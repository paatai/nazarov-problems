# Curated by Paata Ivanisvili
# obstacle problems for |D| on a graded grid (exploration)
import numpy as np, scipy.linalg as sl
def grid(S,B,h0,ratio=1.06):
    """cell edges: fine (h0) near ends of S, growing geometrically; S list of intervals; domain [-B,B]"""
    ends=sorted(x for ab in S for x in ab)
    pts=set()
    allp=[-B]+ends+[B]
    E=[-B]
    for k in range(len(allp)-1):
        a,b=allp[k],allp[k+1]
        # graded from both ends (except at +-B)
        left=[a];right=[b];h=h0
        gl=(k>0); gr=(k<len(allp)-2)
        hl=h0 if gl else None; hr=h0 if gr else None
        x,y=a,b
        if not gl:
            seq=[b];h=h0
            while seq[-1]-h>a: seq.append(seq[-1]-h);h*=ratio
            seq.append(a); seg=seq[::-1]
        elif not gr:
            seq=[a];h=h0
            while seq[-1]+h<b: seq.append(seq[-1]+h);h*=ratio
            seq.append(b); seg=seq
        else:
            l=[a];rr=[b];h=h0;hmax=(b-a)/40
            while l[-1]+2*h<rr[-1]:
                l.append(l[-1]+h); rr.append(rr[-1]-h); h=min(h*ratio,hmax)
            seg=l+rr[::-1]
        E+= [z for z in seg if z>E[-1]+1e-13]
    E=np.array(E); return E
def opD(E):
    x=(E[1:]+E[:-1])/2; n=len(x)
    A=np.zeros((n,n))
    a=E[:-1];b=E[1:]
    with np.errstate(divide='ignore'):
        A=-(1/np.pi)*(1/(a[None,:]-x[:,None])-1/(b[None,:]-x[:,None]))
    np.fill_diagonal(A,0)
    tail=(1/np.pi)*(1/(x-E[0])+1/(E[-1]-x))
    # local correction: second difference with weight h/(2 pi) (psi'' term)
    h=b-a
    D=np.zeros((n,n))
    for i in range(1,n-1):
        hl=x[i]-x[i-1];hr=x[i+1]-x[i];c=h[i]/(2*np.pi)
        # -psi'' * c... int_cell (psi(x)-psi(y))/(x-y)^2 dy = -psi''/2 * h
        A[i,i-1]-=c*2/(hl*(hl+hr)); A[i,i+1]-=c*2/(hr*(hl+hr))
    np.fill_diagonal(A,-A.sum(1)+tail)
    return x,h,A
def lcp(A,f,O,it=200):
    """smallest psi>=O with A psi>=f ; policy iteration"""
    n=len(f); act=np.ones(n,bool) # act: equation active (non contact)
    act=(O<=-1e17)|True
    psi=None
    act=np.zeros(n,bool)
    for k in range(it):
        M=np.where(act[:,None],A,np.eye(n)); rhs=np.where(act,f,O)
        psi=np.linalg.solve(M,rhs)
        res=A @ psi-f
        new=np.where(act, psi>O-1e-12, res<0)   # nonneg: contact cells with A psi<f become active
        new=np.where(act,psi>=O-1e-12,res<-1e-12)
        if (new==act).all(): break
        act=new
    return psi,act
def u_of(A,inS):
    n=len(inS); idx=np.where(inS)[0]; u=np.zeros(n); u[idx]=np.linalg.solve(A[np.ix_(idx,idx)],np.ones(len(idx))); return u
def ext(A,inS,phi):
    """harmonic extension into S of phi given off S"""
    idx=np.where(inS)[0];o=np.where(~inS)[0]
    v=phi.copy(); v[idx]=np.linalg.solve(A[np.ix_(idx,idx)],-A[np.ix_(idx,o)] @ phi[o]); return v
if __name__=="__main__":
    S=[(-1,1)]
    for g,s in ((.5,1.),(.1,1.),(.05,1.)):
        T=s+g; b=1/np.sin(np.pi*g/(2*T)); E=grid(S,6*b,2e-3); x,h,A=opD(E); inS=(np.abs(x)<1)
        psi,act=lcp(A,np.where(inS,s,-g),np.zeros(len(x)))
        print(len(x),'psi max',psi.max(),'exact',2*T/np.pi*np.log(1/np.tan(np.pi*g/(4*T))),'support',x[act].max(),b, 'u max',u_of(A,inS).max())
