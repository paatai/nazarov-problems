# Curated by Paata Ivanisvili
# Test for constructor_A3.md, d=4, L=C1+C2 (direct sum): the action of Pi^2 on one additional vector w (first order in its mass),
# G(w)=(4/3)^4 * 9 * int^8 Phi(T(w;v_2..v_9)) dN0^8 ; compare with c_L*Phi(w), c_L=16|L|^2.
import numpy as np, itertools
rng=np.random.default_rng(2)
def star(a,b,c):        # x.star(a,b,c)=det(x,a,b,c), arrays (k,4)
    M=np.stack([a,b,c],1); out=[]
    for i in range(4):
        J=[j for j in range(4) if j!=i]; out.append((-1)**i*np.linalg.det(M[:,:,J]))
    return np.stack(out,-1)
def test(ph1,ph2,name,ws=None):
    g=[[.5*np.cos(p),.5*np.sin(p),0,0] for p in ph1]+[[0,0,.5*np.cos(p),.5*np.sin(p)] for p in ph2]; g=np.array(g)*2; n=len(g)   # h=sum|x.g|, N=sum delta_g (mod sign)
    g1,g2=g[:len(ph1),:2],g[len(ph1):,2:]
    cr=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]
    H1=lambda p:sum(abs(cr(p,u)) for u in g1); H2=lambda p:sum(abs(cr(p,u)) for u in g2)
    Z1=sum(abs(cr(u,v)) for u in g1 for v in g1); Z2=sum(abs(cr(u,v)) for u in g2 for v in g2)
    vol=2*Z1*2*Z2; cL=16*vol**2
    Phi=lambda v:np.minimum(H1(v[...,:2]),H2(v[...,2:]))
    # pairs for the normal n1 (contains w), triples for n2,n3
    P=np.array(list(itertools.product(range(n),repeat=2))); Q=np.array(list(itertools.product(range(n),repeat=3)))
    n2=star(g[Q[:,0]],g[Q[:,1]],g[Q[:,2]]); key=np.abs(n2).sum(1)>1e-12; n2=n2[key]
    # merge equal directions
    res=[]
    for w in (ws if ws is not None else rng.normal(size=(4,4))*np.array([1,1,.7,.7])):
        w=np.array(w,float); n1=star(np.repeat(w[None],len(P),0),g[P[:,0]],g[P[:,1]]); n1=n1[np.abs(n1).sum(1)>1e-12]
        tot=0.
        A=n1; m=len(n2)
        I,J=np.meshgrid(range(m),range(m),indexing='ij'); a,b=n2[I.ravel()],n2[J.ravel()]
        for x in A:
            tot+=Phi(star(np.repeat(x[None],len(a),0),a,b)).sum()
        res.append((4/3)**4*9*tot/(cL*Phi(w)))
    print(name,'G(w)/(c_L Phi(w)) =',np.round(res,4))
hexa=[0,np.pi/3,2*np.pi/3]; sq=[0,np.pi/2]
test(sq,sq,'parallelogram+parallelogram, w generic:')
test(sq,sq,'parallelogram+parallelogram, w=e1+l*e3 :',[[1,0,.3,0],[1,0,2.,0]])
test(hexa,sq,'hexagon+parallelogram,       w generic:')
test(hexa,sq,'hexagon+parallelogram,       w=e1+l*e3 :',[[1,0,.3,0],[1,0,2.,0]])
test(hexa,hexa,'hexagon+hexagon,             w generic:')
test(hexa,hexa,'hexagon+hexagon,             w=e1+l*e3 :',[[1,0,.3,0],[1,0,1.,0]])
# (2) limit law, Section 4: a new vector T near P1 has the P2-component F*lnew*T1, lnew from two independent interpolations
F=1e-6; err=0
for _ in range(200):
    a=lambda: np.concatenate([rng.normal(size=2),F*rng.normal(size=2)])      # vector near P1: (u,F t)
    b=lambda: np.concatenate([F*rng.normal(size=2),rng.normal(size=2)])      # vector near P2: (F s,w)
    t1=[a(),a(),b()]; t2=[a(),a(),b()]; t3=[a(),b(),b()]
    n=[star(*[x[None] for x in t])[0] for t in (t1,t2,t3)]
    T=star(*[x[None] for x in n])[0]
    ls=[np.linalg.solve(np.array([t[0][:2],t[1][:2]]),np.array([t[0][2:],t[1][2:]])/F).T for t in (t1,t2)]   # l^(i) u_l = t(v_l)
    w=[t1[2][2:],t2[2][2:]]; J=np.array([[0,1],[-1,0]]);  row=lambda x:x@J                                   # [w,z]=w J z
    lnew=np.linalg.solve(np.array([row(w[0]),row(w[1])]),np.array([row(w[0])@ls[0],row(w[1])@ls[1]]))
    err=max(err,np.abs(T[2:]/F-lnew@T[:2]).max()/np.abs(lnew@T[:2]).max())
print('(2) largest relative error of T2/F = lnew*T1 for F=1e-6:',err)
