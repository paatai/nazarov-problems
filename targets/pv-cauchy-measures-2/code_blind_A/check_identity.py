# Curated by Paata Ivanisvili
# Tests of Part I on discrete measures: (1.1), the three special cases, (2.1), (2.3), Lemma 1, Lemma 2(a), Lemma 2(b).
import numpy as np
rng=np.random.default_rng(7)
def tables(z,Phi,phi):
    d=z[:,None]-z[None,:]; W=1/(np.abs(d)**2+np.outer(Phi,Phi)); k=np.conj(d)*W; np.fill_diagonal(k,0)
    Tx=np.real(k[:,:,None]*np.conj(k[:,None,:]))                      # Tx[x,y,z]
    Ty=np.transpose(Tx,(1,0,2)); Tz=np.transpose(Tx,(1,2,0))          # Ty[x,y,z]=Tx[y,x,z], Tz[x,y,z]=Tx[z,x,y]
    return d,W,k,Tx,Ty,Tz,Tx+Ty+Tz,phi[:,None,None]*Tx+phi[None,:,None]*Ty+phi[None,None,:]*Tz
def lipschitz(z,d):                                                    # a random d-Lipschitz positive function
    c=rng.normal(size=5)+1j*rng.normal(size=5); h=rng.uniform(0.02,1.5,5)
    return np.maximum(0.02,np.max(h[None,:]-d*np.abs(z[:,None]-c[None,:])*rng.uniform(0.5,1,5),axis=1))
worst=0; neg=[]; ratio=0
for trial in range(40):
    n=28; z=(rng.normal(size=n)+1j*rng.normal(size=n))*rng.choice([.1,1,10],n); m=rng.uniform(0,1,n); d=0.01
    Phi=lipschitz(z,d); phi=rng.uniform(0,1,n); f=np.exp(1j*rng.normal(size=n)*rng.choice([.02,1.5],n,p=[.9,.1]))
    D,W,k,Tx,Ty,Tz,S,Sp=tables(z,Phi,phi); mmm=m[:,None,None]*m[None,:,None]*m[None,None,:]
    form=lambda p,q,r: np.sum(Sp*mmm*p[:,None,None]*q[None,:,None]*r[None,None,:]); K=lambda p: k@(p*m); one=np.ones(n)
    u,ut,v=K(f),K(np.conj(f)),K(one)
    e=[abs(form(one,one,one)-3*np.sum(phi*abs(v)**2*m)),abs(form(f,f,f)-3*np.sum(phi*f*u*np.conj(ut)*m)),
       abs(form(one,f,np.conj(f))-(.5*np.sum(phi*(abs(u)**2+abs(ut)**2)*m)+np.real(np.sum(phi*f*v*np.conj(u)*m))+np.real(np.sum(phi*f*ut*np.conj(v)*m))))]
    p,q,r=[rng.normal(size=n)+1j*rng.normal(size=n) for _ in range(3)]; import itertools
    e.append(abs(form(p,q,r)-.5*sum(np.sum(phi*a*K(b)*np.conj(K(np.conj(c)))*m) for a,b,c in itertools.permutations([p,q,r]))))
    scale=np.sum(abs(Sp)*mmm); worst=max(worst,max(e)/scale)
    # (2.1)
    P=abs(D[:,:,None])**2*np.ones((1,1,n)); Q=abs(D[None,:,:])**2*np.ones((n,1,1)); R=abs(D[:,None,:])**2*np.ones((1,n,1))
    al,be,ga=[Phi[:,None,None],Phi[None,:,None],Phi[None,None,:]]; X,Y,Z=(P+R-Q)/2,(P+Q-R)/2,(Q+R-P)/2
    A2=X*Q+Y*R+Z*P; F=be*ga*X+al*ga*Y+al*be*Z; abc=1/((P+al*be)*(Q+be*ga)*(R+al*ga)); worst=max(worst,np.max(abs(S-abc*(A2+F)))/np.max(abs(S)))
    # Lemma 1
    S0=form(one,one,one).real; Dl=3*np.sum(abs(Sp)*mmm*abs(f-1)[:,None,None]); ratio=max(ratio,S0/(56*np.sum(phi*abs(u)**2*m)+3*Dl))
    # Lemma 2(a): F>=0 if the smallest side is at most M/(8d)
    sides=np.stack([P,Q,R]); j=np.argmin(sides,axis=0); s=np.sqrt(np.min(sides,axis=0)); M=np.choose(j,[np.maximum(al,be)*np.ones_like(P),np.maximum(be,ga)*np.ones_like(P),np.maximum(al,ga)*np.ones_like(P)])
    good=s<=M/(8*d); neg.append(np.min(F[good]/(1e-300+abs(F[good]).max())))
print('largest relative error of (1.1), of its special cases and of (2.1): %.2e'%worst)
print('largest quotient S_0/(56||Kf||^2+3D): %.3f (Lemma 1: at most 1)'%ratio)
print('smallest F/max|F| for smallest side <= M/(8d): %.2e (Lemma 2(a): nonnegative up to rounding)'%min(neg))
# Lemma 2(b),(c),(d): random triples with random d-Lipschitz values; largest quotients of S^- and |F|abc by the bounds in the proof
def rnd(n,d):
    z=np.exp(rng.uniform(-3,6,(3,n)))*np.exp(2j*np.pi*rng.uniform(size=(3,n))); p=np.exp(rng.uniform(-3,3,(3,n)))
    P=np.array([np.min([p[j]+d*abs(z[i]-z[j]) for j in range(3)],axis=0) for i in range(3)]); return z,P
q1=q2=q3=0; cnt=0
for rep in range(40):
    d=.01; z,Ph=rnd(100000,d); D=[abs(z[0]-z[1]),abs(z[1]-z[2]),abs(z[0]-z[2])]; j=np.argmin(D,axis=0)          # smallest side: (0,1),(1,2),(0,2)
    ix=np.choose(j,[0,1,0]); iz=np.choose(j,[1,2,2]); iy=3-ix-iz; r=np.arange(z.shape[1]); x,y,w=z[ix,r],z[iy,r],z[iz,r]; al,be,ga=Ph[ix,r],Ph[iy,r],Ph[iz,r]
    sw=ga>al; x,w=np.where(sw,w,x),np.where(sw,x,w); al,ga=np.where(sw,ga,al),np.where(sw,al,ga)
    pi,ka,si=abs(x-y),abs(y-w),abs(x-w); ip=lambda a,b: np.real(a*np.conj(b)); X,Y,Z=ip(x-y,x-w),ip(y-x,y-w),ip(w-x,w-y)
    abc=1/((pi**2+al*be)*(ka**2+be*ga)*(si**2+al*ga)); F=be*ga*X+al*ga*Y+al*be*Z; A28=X*ka**2+Y*si**2+Z*pi**2; S=abc*(A28+F); M=al
    II=si>M/(8*d); neg=np.maximum(-S,0); cnt+=np.sum(neg>1e-13*abs(abc*Y*al*ga)); q1=max(q1,np.max((neg*pi**2*ka*si/((M+2*d*pi)*M))[II])); q2=max(q2,np.max((neg/(abc*(al*ga*pi*ka)))[~II]))
    bI=np.where(pi<M,1/M**2,M**2/(pi**2*(si**2+M**2))+M/pi**3+d*M/pi**3+d*d/pi**2); bII=M**2/(pi**2*si**2)+(M+d*pi)*M/pi**4+(M+d*pi)*M/(pi**3*si); q3=max(q3,np.max(abs(F)*abc/np.where(II,bII,bI)))
print('triples with S<0: %d; largest quotient S^-/bound in Case II: %.3f, in Case I: %.1e (should be 0)'%(cnt,q1,q2)); print('largest quotient abc|F|/(sum of the bounds in the proof of Lemma 2): %.2f'%q3)
