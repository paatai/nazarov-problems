# Curated by Paata Ivanisvili
# Hostile audit of the constant C(Q), N027: tests of Theorem 1 with my own lattice solution (solve.c), d = 1, Q = 2.
# usage: python3 tests.py lower.bin upper.bin Q K n B
import numpy as np, sys
fl,fu,Q,K,n,B=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]); e=B/n; M=n+1; N=2; lam=.5
Wl=np.memmap(fl,dtype='f8',mode='r',shape=(K+1,M,M)); Wu=np.memmap(fu,dtype='f8',mode='r',shape=(K+1,M,M)); p=1-np.arange(K+1)/K
rng=np.random.default_rng(11)
def U(a,b,s,W):                       # U(a,b,s)=min_k(W_k+p_k s), bilinear in (a,b); exact value s-|a-b|/2 if min(a,b)<=0
    a=np.asarray(a,float); b=np.asarray(b,float); s=np.broadcast_to(np.asarray(s,float),a.shape); r=s-abs(a-b)/2; k=(np.minimum(a,b)>0)&(np.maximum(a,b)<B-1e-9)
    if k.any():
        x=a[k]/e; y=b[k]/e; i=np.minimum(x.astype(int),n-1); j=np.minimum(y.astype(int),n-1); x=x-i; y=y-j
        w=W[:,i,j]*(1-x)*(1-y)+W[:,i+1,j]*x*(1-y)+W[:,i,j+1]*(1-x)*y+W[:,i+1,j+1]*x*y; r[k]=np.min(w+p[:,None]*s[k],axis=0)
    r[np.maximum(a,b)>=B-1e-9]=np.where(np.minimum(a,b)[np.maximum(a,b)>=B-1e-9]>0,np.nan,r[np.maximum(a,b)>=B-1e-9]); return r
Dl=np.array([Wl[K][i,i] for i in range(M)]); Du=np.array([Wu[K][i,i] for i in range(M)]); c=np.arange(M)*e; z0=c[np.argmax(Dl<=1e-7)]; C=4.56
print('largest upper-lower on the plane, p=0:',float(np.max(Wu[K]-Wl[K])),' C (lower recursion) about',z0)
bd=Q/2*(1-np.sqrt(np.minimum(c,C)/C))**2; k=c<=C; print('(1): min over c of D_lower - bound (C=4.56):',np.min((Dl-bd)[k]),' at c =',c[k][np.argmin((Dl-bd)[k])])
for t in (.25,.5,.8,.9,.95): i=int(round(t*C/e)); print('   c/C=%.3f D in [%.5f,%.5f] bound %.5f'%(c[i]/C,Dl[i],Du[i],bd[i]))
D=lambda x: np.interp(x,c,Dl)
# (8)
a=rng.uniform(0,9,200000); b=rng.uniform(0,9,200000); a,b=np.minimum(a,b),np.maximum(a,b); s=rng.uniform(1,Q,a.size); u=U(a,b,s,Wl)
print('(8) min slack:',np.min(u-(1-a/b)*(s-b/2)),np.min((u-s*(1-a/2/s)*(1-b/2/s))[b<=2*s]))
# Step 1, (4), (5), (6), (7), V<=L
m1=dict(step1=9,e4=9,e5=9,e6=9,e7=9,VL=9); cnt=dict.fromkeys(m1,0)
def upd(key,v):
    v=v[np.isfinite(v)]; cnt[key]+=v.size
    if v.size: m1[key]=min(m1[key],float(v.min()))
a=rng.uniform(0,9,200000); b=rng.uniform(0,9,200000); upd('step1',D(np.minimum(a,b))-U(a,b,Q,Wl))
for _ in range(400):
    c0=rng.uniform(.1,.97)*C; c1=c0+(C-c0)*rng.uniform(.02,.98); 
    if rng.random()<.4: c1=np.sqrt(C*c0)
    de=float(D(c0)); th=1-c0/c1; A=N*de/Q; nu=th/A; R=400
    near=rng.random()<.5; sc=rng.choice([.05,.3,1,3]); a=c1+np.minimum(rng.exponential(sc,R),6); b=np.where(rng.random(R)<.5,a+rng.exponential(sc,R),c1+rng.exponential(sc,R)); s=rng.uniform(1,Q,R); s[:R//2]=Q
    x=abs(a-b)/2; u=U(a,b,s,Wl); upd('e4',s/Q*de-th*x-u); L=A*U(nu*(a-c1),nu*(b-c1),s,Wl); upd('VL',L-u)
    bb=c1+rng.exponential(sc,R); ub=U(np.full(R,c1),bb,s,Wl); upd('e6',A*U(np.zeros(R),nu*(bb-c1),s,Wl)-ub)
    # splitting: root (z,s,1); children (w1,m1),(w2,m2), min m = 1, w1+w2=2s, along a coordinate line
    h=rng.exponential(sc*2,R)*rng.choice([-1,1],R); hor=rng.random(R)<.5; a1=np.where(hor,a+h,a); a2=np.where(hor,a-h,a); b1=np.where(hor,b,b+h); b2=np.where(hor,b,b-h)
    w2=1+(np.minimum(s,Q)-1)*rng.random(R); w1=2*s-w2; m=np.maximum(1,w1/Q)*(1+(np.minimum(w1,1e9)/np.maximum(1,w1/Q)-1)*rng.random(R)**3*(rng.random(R)<.5)); s1=np.clip(w1/m,1,Q)
    sw=rng.random(R)<.5; a1,a2,b1,b2=np.where(sw,a2,a1),np.where(sw,a1,a2),np.where(sw,b2,b1),np.where(sw,b1,b2)
    v=.5*(m*U(a1,b1,s1,Wl)+U(a2,b2,w2,Wl)); upd('e5',s/Q*de-th*.5*(abs(a1-b1)/2+abs(a2-b2)/2)-v)
    out=(np.minimum(np.minimum(a1,a2),np.minimum(b1,b2))<c1); upd('e7',(L-v)[out])
for q in m1: print(q,'min slack %.6f'%m1[q],' cases',cnt[q])
# (9), brute force in (xi, upsilon, lambda)
xi=np.concatenate([10**rng.uniform(-4,2,2000000),rng.uniform(0,2,2000000)]); up=np.concatenate([10**rng.uniform(-6,2,2000000),rng.uniform(0,2,2000000)]); la=2.0**-rng.integers(1,8,xi.size); S=xi+up
La=np.where(S<=2,np.maximum(up/S-up/2,(1-xi/2)*(1-S/2)),up/S-up/2); print('(9) min slack',np.min(La-(la-np.maximum(up/2,la*xi-(.5-la)*up))))
