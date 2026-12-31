# Curated by Paata Ivanisvili : test of Lemmas 3.2, 3.4 and 8.1 on the surface M = torus, iota = -1, X = sphere (four cone points), Z = Weierstrass function (audit 1 of N054, Paper II)
import numpy as np, cmath, math
from collections import defaultdict
rng=np.random.default_rng(5); om=(1.0,0.31+0.93j); al=0.4142; rot=cmath.exp(-1j*al); L=[rot*(a*om[0]+b*om[1]) for a in range(-9,10) for b in range(-9,10)]
La=np.array([a*om[0]+b*om[1] for a in range(-14,15) for b in range(-14,15) if (a,b)!=(0,0)])
def wp(w):                                               # w in rotated coordinates; z = w/rot is the point of the torus; sum with the leading correction by symmetry
    z=np.asarray(w,complex)/rot; a=np.array([[1,om[1].real],[0,om[1].imag]]); c=np.linalg.solve(a,np.array([z.real.ravel(),z.imag.ravel()])); z=z-(np.round(c[0])*om[0]+np.round(c[1])*om[1]).reshape(z.shape)
    s=1/z**2
    for l in La: s=s+(1/(z-l)**2-1/l**2)
    return s
def graph(P,l):                                          # P: rotated coordinates of x_1..x_n; crossings: (i,s,j,t,eps) with p_i+s = eps(p_j+it)+lattice
    n=len(P); cr=[]
    for i in range(n):
        for j in range(n):
            for e in (1,-1):
                for lam in L:
                    d=e*P[j]+lam-P[i]; s=d.real; t=-d.imag*e
                    if abs(s)<=l and abs(t)<=l: cr.append((i,s,j,t,e))
    return cr
def path_edges(cr,n,l):
    on=defaultdict(list)
    for k,(i,s,j,t,e) in enumerate(cr): on[('H',i)].append((s,k)); on[('V',j)].append((t,k))
    adj=defaultdict(list)
    for seg,v in on.items():
        v.sort()
        for (a,k),(b,m) in zip(v,v[1:]): adj[k].append((m,seg,a,b)); adj[m].append((k,seg,b,a))
    return adj
def walk(adj,a,b):                                       # shortest path of edges from vertex a to vertex b, random order
    from collections import deque
    prev={a:None}; dq=deque([a])
    while dq:
        k=dq.popleft()
        if k==b: break
        nb=adj[k][:]; rng.shuffle(nb)
        for q in nb:
            m=int(q[0])
            if m not in prev: prev[m]=(k,(m,(q[1][0],int(q[1][1])) if not isinstance(q[1],np.ndarray) else (str(q[1][0]),int(q[1][1])),float(q[2]),float(q[3]))); dq.append(m)
    if b not in prev: return None
    out=[]; k=b
    while prev[k] is not None: out.append(prev[k][1]); k=prev[k][0]
    return out[::-1]
def crossing(gam,Lam,cr):                                # sum of the signs, by the table in Section 3.2
    ed=defaultdict(list)
    for (m,seg,a,b) in Lam: ed[seg].append((a,b))
    tot=0
    for (m,seg,a,b) in gam:
        for (i,s,j,t,e) in cr:
            if seg==('H',i) and min(a,b)<s<max(a,b):
                for (c,d) in ed.get(('V',j),[]):
                    if min(c,d)<t<max(c,d): dg=1 if b>a else -1; dl=(1 if d>c else -1)*e; tot+=1 if dg*dl<0 else -1      # (east,south) = +1
            if seg==('V',j) and min(a,b)<t<max(a,b):
                for (c,d) in ed.get(('H',i),[]):
                    if min(c,d)<s<max(c,d): dg=(1 if b>a else -1)*e; dl=1 if d>c else -1; tot+=1 if dg*dl>0 else -1      # (north,east) = +1
    return tot
def image(Lam,P,h=2e-3):
    pts=[]
    for (m,seg,a,b) in Lam:
        N=max(3,int(abs(b-a)/h)); u=np.linspace(a,b,N); p=P[seg[1]]; pts.append(p+u if seg[0]=='H' else p+1j*u)
    return wp(np.concatenate(pts))
def wind(c,p): c=np.append(c,c[0]); d=np.angle((c[1:]-p)/(c[:-1]-p)); return d.sum()/2/np.pi
ok=bad=zero=nz=0
for tr in range(4000):
    n1,n2=3,3; P=[complex(rot*(rng.random()*om[0]+rng.random()*om[1])) for _ in range(n1+n2)]; l=1.6; cr=graph(P,l)
    A=[c for c in cr if c[0]<n1 and c[2]<n1]; B=[(i-n1,s,j-n1,t,e) for (i,s,j,t,e) in cr if i>=n1 and j>=n1]; adA,adB=path_edges(A,n1,l),path_edges(B,n2,l); X=[c for c in cr if (c[0]<n1)!=(c[2]<n1)]
    kA=[k for k in adA]; 
    if len(kA)<4: continue
    a,b=rng.choice(kA,2,replace=False); w1,w2=walk(adA,int(a),int(b)),walk(adA,int(b),int(a)); c=int(rng.choice(kA)); w3=walk(adA,int(b),c); w4=walk(adA,c,int(a))
    if None in (w1,w2,w3,w4): continue
    Lam=w1+(w3+w4 if rng.random()<.7 else w2)
    base=[next(k for k,q in enumerate(B) if q[0]==i and q[2]==i and abs(q[1])<1e-9 and abs(q[3])<1e-9) for i in range(n2)]; g=walk(adB,base[0],base[1])
    if g is None: continue
    sh=lambda E:[(m,(sg[0],sg[1]+n1),x,y) for (m,sg,x,y) in E]; nn=crossing(sh(g),Lam,X); im=image(Lam,P); wi=wind(im,wp(np.array([P[n1+1]]))[0])-wind(im,wp(np.array([P[n1]]))[0])
    if abs(nn-wi)<1e-3: ok+=1
    else: bad+=1; print('difference',nn,wi)
    nz+=nn!=0
print('pairs (closed polygon, path):',ok+bad,' crossing number = winding number of the images:',ok,' different:',bad,'  with a number different from 0:',nz)
