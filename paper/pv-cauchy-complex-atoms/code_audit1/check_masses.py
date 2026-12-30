# Curated by Paata Ivanisvili
import numpy as np
rng=np.random.default_rng(7)
fld=lambda z,m: np.array([sum(m[k]/(z[j]-z[k]) for k in range(len(z)) if k!=j) for j in range(len(z))])
w=np.exp(2j*np.pi/3); a=np.array([1,w,w*w])
# Theorem 1.3(c): three masses, four masses with sigma({1,2,3})=0
mx=0
for _ in range(200):
    m1,m2=rng.normal(size=2)+1j*rng.normal(size=2); m=[m1,m2,-m1*m2/(m1+m2)]; mx=max(mx,abs(fld(np.array([0,1,m1/(m1+m2)]),m)).max()/abs(np.array(m)).max())
    d=rng.normal()+1j*rng.normal(); z=np.append(1/(a-d),0); mx=max(mx,abs(fld(z,np.append(a,d))).max()/ (1+abs(d))**2)
print('Theorem 1.3(c): largest relative field',mx)
# Theorem 1.3(a): one after the other, random complex masses, summable; N steps
def place(N,seed):
    r=np.random.default_rng(seed); Nm=200000; ph=np.exp(2j*np.pi*r.random(Nm)); mass=ph*0.5/np.arange(1,Nm+1)**2.0
    used=np.zeros(Nm,bool); W=[];M=[]; low=0; order=[]; q=[]
    for n in range(1,N+1):
        def nxt():
            nonlocal low
            while used[low]: low+=1
            return low
        if n%2==0 and n>=4:
            if not q: q=list(range(max(1,n//6)))   # every index comes back again and again
            i=q.pop(0); e=sum(M[l]/(W[i]-W[l]) for l in range(n-1) if l!=i)
            if e!=0:
                mind=min(abs(W[l]-W[k]) for l in range(n-1) for k in range(l)); lim=min(abs(e)*2.0**-3*mind,2.0**-4*min(abs(W[l]-W[i]) for l in range(n-1) if l!=i))
                idx=np.where((~used)&(abs(mass)<=lim))[0]
                if len(idx)==0: break
                j=idx[0]; used[j]=True; W.append(W[i]+mass[j]/e); M.append(mass[j]); order.append(('c',i)); continue
        j=nxt(); used[j]=True; R=1+max([abs(x) for x in W],default=0)+8*abs(mass[j]); W.append(R*np.exp(2j*np.pi*r.random())); M.append(mass[j]); order.append(('o',None))
    return np.array(W),np.array(M),order
W,M,o=place(26,3); n=len(W); print('steps',n,'corrections',[(k,x[1]) for k,x in enumerate(o) if x[0]=='c'])
for k,x in enumerate(o):
    if x[0]=='c':
        i=x[1]; e=sum(M[l]/(W[i]-W[l]) for l in range(k+1) if l!=i); assert abs(e)<1e-9*max(abs(M[l]/(W[i]-W[l])) for l in range(k+1) if l!=i)+1e-12
print('after every correction of i the field at w_i is 0: ok (constants 2^-3, 2^-4 in place of 2^-n)')
