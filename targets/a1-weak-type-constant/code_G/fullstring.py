# Curated by Paata Ivanisvili
# Constructor G, N027 (NUMERICAL): full-range taut string (constraint for all b <= E(q), the zero of the present line) on lattice lower bounds g, S of low2s.cpp;
# then comparison of F_phi with g and S on all of {a<=b}, separately in zone b and zone a; and for each kink: beta/B(a+).   usage: fullstring.py out.txt grid.txt Q [tol]
import numpy as np, sys
x=np.array([float(l) for l in open(sys.argv[2])]); n=len(x); Q=float(sys.argv[3]); tol=float(sys.argv[4]) if len(sys.argv)>4 else 1e-7
R=np.loadtxt(sys.argv[1]); i,j=R[:,0].astype(int),R[:,1].astype(int); G=np.empty((n,n)); S=np.empty((n,n)); G[i,j]=G[j,i]=R[:,2]; S[i,j]=S[j,i]=R[:,3]
t,ph,sg,q0,k=0.,np.sqrt(Q),.5,0.,0; K=[]
def viol(q,s):                                   # min over b in [x_s,E(q)] of line - g, and the b where it is attained
    h=x[s]-t; p=ph-q*h; sig=sg-q*q*h; E=t+ph/q; J=np.arange(s,min(n,np.searchsorted(x,E,'right'))); v=p*p-(x[J]-x[s])*sig-G[s,J]; m=int(np.argmin(v)); return v[m],J[m]
while True:
    hi=sg/ph; ok=lambda q: all(viol(q,s)[0]>=-tol for s in range(k+1,min(n,np.searchsorted(x,t+ph/q-1e-12))))
    if ok(hi): break
    lo=max(q0,1e-6)
    if not ok(lo): print('slope cannot be kept at t=',t); break
    for _ in range(45):
        m=(lo+hi)/2
        if ok(m): lo=m
        else: hi=m
    q=lo; c=[(viol(hi,s),s) for s in range(k+1,min(n,np.searchsorted(x,t+ph/hi-1e-12)))]; c=[(v,s) for v,s in c if v[0]<-tol]; s=max(s for v,s in c); be=x[[v[1] for v,s_ in c if s_==s][0]]
    h=x[s]-t; ph,sg,t,q0,k=ph-q*h,sg-q*q*h,x[s],q,s; K.append([t,q,be,ph,sg])
qn=sg/ph; c=t+ph/qn; T=np.array([0]+[r[0] for r in K]+[c]); q=np.array([r[1] for r in K]+[qn]); P=np.array([np.sqrt(Q)]+[r[3] for r in K]+[0]); Sg=np.array([.5]+[r[4] for r in K]+[0]); m=len(q); ci=np.append(np.inf,T[1:]+P[1:]/q)
print('Q',Q,'c = %.6f'%c,'kinks',len(K),' last t %.4f sigma/phi %.3f'%(t,qn)); r=[(ci[i+1+1]-K[i][2],K[i][0],K[i][2],ci[i+2]) for i in range(len(K))]; w=min(r); print('smallest c_{i+1}-beta_i: %.4f at t=%.4f beta %.4f c_{i+1} %.4f'%w,'; anchors not valid:',sum(v[0]<0 for v in r))
def F(a,b):
    f=np.empty_like(b); k=np.clip(np.searchsorted(T,a,'right')-1,0,m-1); pa=np.interp(a,T,P); sa=Sg[k]-q[k]**2*(a-T[k]) if a<c else 0.
    z=b<=ci[k+1]; f[z]=pa*pa-(b[z]-a)*sa
    for u in np.flatnonzero(~z): i=int(np.searchsorted(-ci,-b[u],'right'))-1; f[u]=-(Sg[i]-P[i]**2/(b[u]-T[i]))*(b[u]-a)
    return f,z
mg=[(-9,)]*2; ms=[(-9,)]*2
for i in range(1,n-1):
    if x[i]>c*1.3: break
    J=np.arange(i,n-1); f,z=F(x[i],x[J])
    for d,(sel) in enumerate((z,~z)):
        if sel.any(): e=(G[i,J]-f)[sel]; u=int(np.argmax(e)); mg[d]=max(mg[d],(e[u],x[i],x[J][sel][u])); e=(S[i,J]-f)[sel]; u=int(np.argmax(e)); ms[d]=max(ms[d],(e[u],x[i],x[J][sel][u]))
print('max g-F: zone b %.2e at (%.3f,%.3f); zone a %.2e at (%.3f,%.3f)'%(mg[0]+mg[1])); print('max S-F: zone b %.2e at (%.3f,%.3f); zone a %.2e at (%.3f,%.3f)'%(ms[0]+ms[1]))
np.savez('string_%g.npz'%Q,T=T,q=q,P=P,Sg=Sg,ci=ci,K=np.array(K))
