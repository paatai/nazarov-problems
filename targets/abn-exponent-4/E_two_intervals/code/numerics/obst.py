# Curated by Paata Ivanisvili
# limit problem for Sigma = [-g/2-sig,-g/2] u [g/2,g/2+sig] (symmetric), S arbitrary; units of pi. M = max height on R:
#   S^c: M >= 0;  S: M >= H/2 + sig u_S, H = E_x M(X_tau_S);  Lambda M >= -g, equality off the contact set.  th_0 = H + 2 sig u_S - M on S.
# (PW) <=> N = M - H >= 0 on S.   Lambda = |d/dx| = generator of the Cauchy process, piecewise constant (cells), exact cell integrals
import numpy as np
def cells(S,R,n,far=6,grade=2.0):
    """graded cells: refined at the end points of S; region [-R,R] and geometric tail"""
    pts=sorted(set([-R,R]+[e for p in S for e in p])); out=[]
    for a,b in zip(pts[:-1],pts[1:]):
        k=max(8,int(n*min(1,((b-a)/(2*R))**.35))); t=np.linspace(0,1,k+1); s=np.where(t<.5,.5*(2*t)**grade,1-.5*(2-2*t)**grade); out+=list(a+(b-a)*s[:-1])
    out.append(R); e=np.array(out); L=e[-1]-e[0]; tail=np.cumsum((e[-1]-e[-2])*1.25**np.arange(1,60)); tail=tail[tail<far*L]; return np.concatenate([e[0]-tail[::-1],e,e[-1]+tail])
def Lam(ed):
    """matrix of |D| on cell averages: (L m)_i = (1/|I_i|) int_{I_i} (1/pi) int (m(x)-m(y))/(x-y)^2 (regularized: exact for cell averages, self energy via log)"""
    a=ed[:-1]; b=ed[1:]; h=b-a; n=len(h)
    F=lambda t: np.where(t>0,np.log(np.maximum(t,1e-300)),0.)
    # J_ij = int_{I_i}int_{I_j} dxdy/(x-y)^2 = log[(a_j-a_i)(b_j-b_i)/((a_j-b_i)(b_j-a_i))] for separated cells; neighbours: midpoint-type regularization
    A=np.subtract.outer; aa=np.abs(A(a,a)); bb=np.abs(A(b,b)); ab=np.abs(A(b,a)); ba=np.abs(A(a,b)); J=np.zeros((n,n)); iu=np.abs(A(np.arange(n),np.arange(n)))>1
    J[iu]=np.log(aa[iu]*bb[iu]/(ab[iu]*ba[iu]))
    c=(a+b)/2
    for i in range(n-1):  # neighbours: finite effective conductance so that quadratic functions are treated to second order: h_i h_j/(c_i-c_j)^2 * correction
        J[i,i+1]=J[i+1,i]=h[i]*h[i+1]/(c[i+1]-c[i])**2+ 0.0
    # local second-derivative correction for the self cell: (1/pi) int_{|t|<h/2} -m'' t^2/2 /t^2 = -(h/2pi) m''
    M=np.diag(J.sum(1))-J; M=M/np.pi
    for i in range(1,n-1):
        hl=c[i]-c[i-1]; hr=c[i+1]-c[i]; k=h[i]/(2*np.pi)*h[i]; M[i,i-1]-=k*2/(hl*(hl+hr)); M[i,i+1]-=k*2/(hr*(hl+hr)); M[i,i]+=k*2/(hl*hr)
    # mass outside the grid (function 0 there)
    M+=np.diag((h/np.pi)*(1/(ed[-1]-c)+1/(c-ed[0]))); return c,h,M/h[:,None]
def solve(S,sig,g,R,n=240,it=60):
    ed=cells(S,R,n); x,h,L=Lam(ed); m=len(x); s=np.zeros(m,bool)
    for l,r in S: s|=(x>l)&(x<r)
    I=np.where(s)[0]; O=np.where(~s)[0]; LI=L[np.ix_(I,I)]; u=np.zeros(m); u[I]=np.linalg.solve(LI,np.ones(len(I))); E=np.zeros((m,m)); E[np.ix_(I,O)]=np.linalg.solve(LI,-L[np.ix_(I,O)]); E[O,O]=1
    B=np.eye(m); B[I]-=0.5*E[I]; f=np.where(s,sig*u,0.); C=np.ones(m,bool)            # contact: B M = f ; else L M = -g
    for k in range(it):
        A=np.where(C[:,None],B,L); M=np.linalg.solve(A,np.where(C,f,-g)); r1=B @ M-f; r2=L @ M+g; Cn=r1<=r2*1.0
        if (Cn==C).all(): break
        C=Cn
    H=E @ M; return dict(x=x,h=h,M=M,H=H,u=u,s=s,C=C,N=M-H,it=k,th=H+2*sig*u-M,LH=L @ H)
if __name__=='__main__':
    from lamH import setup, ghost
    for al in (.1,.2):
        R=setup(al,1.)[1]; _,xe,Pe=ghost(al)
        for n in (120,240,480):
            r=solve([(-1.,1.)],1-al,2*al,1.6*R,n); q=[1.05,1.3,1.6]; print('al',al,'n',n,'cells',len(r['x']),'it',r['it'],'P num',np.round(np.interp(q,r['x'],r['M']),4),'exact',np.round(np.interp(q,xe,Pe),4),'max th_0 %.4f'%r['th'].max(),'|Sig||S|/2',2*(1-al),'min N on S %.4f'%r['N'][r['s']].min())
