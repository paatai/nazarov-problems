# Curated by Paata Ivanisvili
import numpy as np, sys, time
from scipy.optimize import linprog
from conf import *
def gen(N,seed,ymax=1e4):
    rng=np.random.default_rng(seed); L=[]
    while len(L)<N:
        c=normalize(config(*rand_conf(rng)))
        if not np.isfinite(c['P']) or c['P']>ymax: continue
        L.append(c)
    out={}
    out['P']=np.array([c['P'] for c in L]); out['V']=np.array([c['V'] for c in L]); out['D']=np.array([c['D'] for c in L])
    A=np.zeros((N,4,4)); A[:,0,0]=[c['Pt'] for c in L]; dxP=np.array([c['dxP'] for c in L]); A[:,0,1:]=dxP; A[:,1:,0]=dxP; A[:,1:,1:]=np.array([c['DV'] for c in L])
    out['A']=A
    du=np.zeros((N,4)); du[:,0]=[c['ut'] for c in L]; du[:,1:]=np.array([c['dxu'] for c in L]); out['du']=du
    return out
def J(terms,c):
    """terms: list of partial derivative arrays of Phi(u,P,R) at u=1: Pu,PP_,PR,uu,uP,uR,PP,PRm,RR ; returns the integrand"""
    P,V,D,A,du=c['P'],c['V'],c['D'],c['A'],c['du']
    fP,fR,fuu,fuP,fuR,fPP,fPR,fRR=terms
    dP=A[:,:,0]                     # grad of P  (d_a F_0)
    dR=2*np.einsum('naj,nj->na',A[:,:,1:],V)  # grad R, a=0..3
    dV2=(A[:,:,1:]**2).sum((1,2))
    q=fuu*(du**2).sum(1)+2*fuP*(du*dP).sum(1)+2*fuR*(du*dR).sum(1)+fPP*(dP**2).sum(1)+2*fPR*(dP*dR).sum(1)+fRR*(dR**2).sum(1)+2*fR*dV2
    # divergence of Phi_F: d_t(Phi_P)+div_x(2 V Phi_R)
    divx=2*fR*np.trace(A[:,1:,1:],axis1=1,axis2=2)+2*( V*(fuR[:,None]*du[:,1:]+fPR[:,None]*dP[:,1:]+fRR[:,None]*dR[:,1:]) ).sum(1)
    dt=fuP*du[:,0]+fPP*dP[:,0]+fPR*dR[:,0]
    return q+D*(fP+dt+divx)
def pw(al,be,ga,k1,k2,c,log=False):
    """Phi=P^al u^be W^ga, W=k1 P^2+k2 u^4+R (u=1). log: times log W/u^4"""
    P=c['P']; R=(c['V']**2).sum(1); u=1.0
    W=k1*P**2+k2+R
    Lu=be+ga*4*k2/W; LP=al/P+ga*2*k1*P/W; LR=ga/W
    Luu=-be+ga*(12*k2/W-16*k2**2/W**2); LuP=-ga*4*k2*2*k1*P/W**2; LuR=-ga*4*k2/W**2
    LPP=-al/P**2+ga*(2*k1/W-4*k1**2*P**2/W**2); LPR=-ga*2*k1*P/W**2; LRR=-ga/W**2
    G=P**al*W**ga
    f=dict(u=Lu,P=LP,R=LR); 
    H={'uu':Luu+Lu*Lu,'uP':LuP+Lu*LP,'uR':LuR+Lu*LR,'PP':LPP+LP*LP,'PR':LPR+LP*LR,'RR':LRR+LR*LR}
    if not log:
        t=(G*LP,G*LR,G*H['uu'],G*H['uP'],G*H['uR'],G*H['PP'],G*H['PR'],G*H['RR'])
    else:
        l=np.log(W); lu=4*k2/W-4; lP=2*k1*P/W; lR=1/W
        luu=12*k2/W-16*k2**2/W**2+4; luP=-4*k2*2*k1*P/W**2; luR=-4*k2/W**2; lPP=2*k1/W-4*k1**2*P**2/W**2; lPR=-2*k1*P/W**2; lRR=-1/W**2
        # product G*l
        t=(G*(LP*l+lP),G*(LR*l+lR),G*(H['uu']*l+2*Lu*lu+luu),G*(H['uP']*l+Lu*lP+LP*lu+luP),G*(H['uR']*l+Lu*lR+LR*lu+luR),G*(H['PP']*l+2*LP*lP+lPP),G*(H['PR']*l+LP*lR+LR*lP+lPR),G*(H['RR']*l+2*LR*lR+lRR))
    return J(t,c)
def Nb(c):
    P,V,D,A=c['P'],c['V'],c['D'],c['A']
    B=np.einsum('nab,nbc->nac',A,A)+D[:,None,None]*A
    return P**(-1.5)*(B[:,0,0]+1.5*np.einsum('nj,nj->n',V,B[:,0,1:])/P-np.trace(B[:,1:,1:],axis1=1,axis2=2))
def quantities(c):
    P=c['P']
    return (c['du']**2).sum(1), P**(-1.5)*(c['A']**2).sum((1,2)), P**(-0.5)*c['D']
def basis_list():
    B=[]
    for k in [1,4,16,64,256]:
        for al in [0,0.5,1,1.5]:
            for ga in [0.25,0,-0.25,-0.5]:
                B.append((al,1-2*al-4*ga,ga,0,k*k,False)); 
                if ga!=0: B.append((al,1-2*al-4*ga,ga,k*k,0,False))
        B.append((0,1,0,0,k*k,True)); B.append((0.5,0,0,0,k*k,True)); B.append((1,-1,0,0,k*k,True)); B.append((0,1,0,k*k,0,True))
    for al in [-0.5,2,3]: B.append((al,1-2*al,0,0,1,False))
    # unique
    seen=[];out=[]
    for b in B:
        key=b if b[2]!=0 or b[5] else (b[0],b[1],0,0,1,False)
        if key not in seen: seen.append(key); out.append(key)
    return out
if __name__=='__main__':
    N=int(sys.argv[1]); t0=time.time()
    c=gen(N,5); print('samples',N,time.time()-t0,flush=True)
    m,E1,E2=quantities(c)
    BL=basis_list(); print('basis',len(BL))
    X=np.array([pw(*b[:5],c,log=b[5]) for b in BL]+[Nb(c)])
    sc=m+E1+E2
    X=X/sc
    np.savez('/tmp/a6/samp.npz',X=X,sc=sc,m=m,E1=E1,E2=E2,P=c['P'],V=c['V'],D=c['D'],A=c['A'],du=c['du'])
    C21,C22=float(sys.argv[2]),float(sys.argv[3]); Cmax=float(sys.argv[4])
    nb=X.shape[0]
    norm=np.abs(X).max(1)+1e-12; Xn=X/norm[:,None]
    A=np.concatenate([-Xn.T,-(E1/sc)[:,None],-(E2/sc)[:,None]],1); b=-(m/sc)
    cc=np.zeros(nb+2); cc[-2]=C21; cc[-1]=C22
    act=list(range(0,N,max(1,N//400)))
    for it in range(100):
        r=linprog(cc,A_ub=A[act],b_ub=b[act],bounds=[(-Cmax*n,Cmax*n) for n in norm]+[(0,None)]*2,method='highs')
        if r.status!=0: print(r.message); break
        viol=A @ r.x-b; j=np.argsort(-viol)[:200]; j=[i for i in j if viol[i]>1e-6]
        if it%5==0 or not j: print(it,'obj',r.fun,'nu1,nu2',r.x[-2:],'maxviol',viol.max(),'n',len(act),flush=True)
        if not j: break
        act=list(set(act)|set(j))
    np.save('/tmp/a6/sol.npy',np.concatenate([r.x[:-2]/norm,r.x[-2:]]))
    for bb,co in zip(BL+['Nb'],r.x[:-2]/norm):
        if abs(co)>1e-5: print(bb,round(co,5))
