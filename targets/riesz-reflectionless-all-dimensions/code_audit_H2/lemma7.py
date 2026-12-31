# Curated by Paata Ivanisvili
# numerical test of condition (M) for the new term Phi (Lemma 7) and, for comparison, for the G_5-term of [H1] with H=0: sup |Phi|/MM over random triples in R^3 with moduli and mutual distances over many scales
import numpy as np
rng=np.random.default_rng(3); L=np.longdouble
s=1.4;eta=.01;sp=4-s-eta;e=(3*s-4)/2+eta;Q=2-s;dl=2*Q-(sp-1);al=s+sp+2*dl-2*Q;sg=(s+sp)/2;A=s+sp+2*e;b=A-2*sg;n0=1-(sp-s)/2;H=[(.075,1.,4.)]
print('five conditions: 2Q=%.3f<sg=%.3f; e-dl=%.3f, al-2Q=%.3f < 3D-2s=%.3f; e-dl+2Q=%.3f, al=%.3f > s=%.1f'%(2*Q,sg,e-dl,al-2*Q,A-2*s,e-dl+2*Q,al,s))
nm=lambda v:np.sqrt((v*v).sum(-1))
def unit(n): v=rng.standard_normal((n,3)).astype(L); return v/nm(v)[:,None]
def sample(n,span):
    # base point at modulus 1, second at modulus 10^-u or near the first, third the same relative to one of them; random order
    P=[unit(n)]; 
    for k in (1,2):
        r=L(10)**(-rng.uniform(0,span,n)); far=(unit(n)*r[:,None]); base=np.where((rng.random(n)<.5)[:,None],P[0],P[-1]); near=base+unit(n)*(L(10)**(-rng.uniform(0,span,n)))[:,None]*nm(base)[:,None]; P.append(np.where((rng.random(n)<.5)[:,None],far,near))
    o=np.argsort(rng.random((n,3)),1); S=np.stack(P,1); return [S[np.arange(n),o[:,i]] for i in range(3)]
def k(x,y): X=nm(x)[:,None]; return sum(C*(nm(y/X-a*x/X)**2+t)**-L(Q) for C,a,t in H)
def Phi7(x,y,z): a=lambda u,v:nm(u)**-L(al)*nm(v)**L(dl-e)*k(u,v); return nm(z)**L(dl-e)*(a(x,y)*nm(y-z)**(-2*L(Q))-a(y,x)*nm(x-z)**(-2*L(Q)))
def Phi1(x,y,z): f=n0*nm(x-y)**-L(s+1); ph=lambda v:nm(v)**(1-L(sp))/(sp-1); return nm(z)**-L(e)*f*(nm(y)**-L(e)*ph(y-z)-nm(x)**-L(e)*ph(x-z))
def MM(x,y,z,et,e0,th,ta):
    S=np.stack([x,y,z],1); m=nm(S); o=np.argsort(m,1); S=S[np.arange(len(m))[:,None],o]; m=np.sort(m,1); m1,m2,R=m.T; d=np.sort(np.stack([nm(S[:,0]-S[:,1]),nm(S[:,1]-S[:,2]),nm(S[:,0]-S[:,2])],1),1); r1,r2=d[:,0],d[:,1]
    I=R**-L(b)*(r1*r2)**-L(sg)*(r1/r2)**L(et); IIa=R**-L(A)*(R/m1)**L(ta)*(R/nm(S[:,1]-S[:,2]))**L(e0); q=np.where(m1>=m2/8,(m2/nm(S[:,0]-S[:,1]))**L(e0),(m2/m1)**L(ta)); IIb=R**-L(th)*m2**L(th-A)*q
    return np.where(m2<R/8,IIb,np.where(m1<R/16,IIa,I))
for name,F,par in (('Phi of Lemma 7',Phi7,(min(1+sg,sg-2*Q),max(s,2*Q),min(e-dl+2*Q,al,e-dl+4*Q),max(e-dl,al-2*Q))),('G_5 of [H1], H=0',Phi1,(min((sp-s)/2,n0),max(s,sp-1),min(e+sp-1,s+1,e+sp-1+s+1-0),max(e,0)))):
    out=[]
    for span in (1,2,4,6): x,y,z=sample(400000,span); r=np.abs(F(x,y,z))/MM(x,y,z,*par); out.append('%.3g'%float(np.nanmax(r)))
    print(name,'exponents (eta,e0,theta,tau) = (%.3f,%.3f,%.3f,%.3f)'%par,'; sup of |Phi|/MM for scale ranges 10^1, 10^2, 10^4, 10^6:',', '.join(out))
