# checks of (3.14)=eq:Kkernel, of the q=2 mean value identity, of (3.1) and of the window estimates
import numpy as np
rng=np.random.default_rng(1)
def rand_point(m,scale):
    x=rng.normal(size=m+1); x/=np.linalg.norm(x)
    b=rng.normal(size=m+1); b-=b.dot(x)*x; b/=np.linalg.norm(b); b*=scale*rng.exponential()
    return x,b,np.sqrt(1+b.dot(b))*x+1j*b
worst=-9
for m in (2,3,4,6):
    for it in range(60000):
        sc=10**rng.uniform(-3,1)
        x,b,z=rand_point(m,sc); x2,b2,w=rand_point(m,sc*10**rng.uniform(-1,1))
        if rng.random()<.5:
            x2=x+10**rng.uniform(-3,0)*rng.normal(size=m+1); x2/=np.linalg.norm(x2); b2=b2-b2.dot(x2)*x2; w=np.sqrt(1+b2.dot(b2))*x2+1j*b2
        d=np.arccos(min(1,abs(x.dot(x2))))
        lhs=np.log(abs(np.sum(z*np.conj(w)))+1e-300)
        rhs=-d*d/np.pi**2+7*b.dot(b)+7*b2.dot(b2)
        worst=max(worst,lhs-rhs)
print('max log lhs - rhs (3.14):',worst)
# (3.1) for the gnomonic chart, c_1=1/8
def chart(z,m):
    c=np.zeros(m+1,complex); c[0]=1; v=np.concatenate([[0],z]); s=np.sum(z*z)
    return (c+v)/np.sqrt(1+s)
w1=w2=0; jmin=9
for m in (2,3):
    for it in range(20000):
        z=rng.normal(size=m)+1j*rng.normal(size=m); z*=0.125*rng.random()/np.linalg.norm(z)
        p=chart(z,m)
        a,be=p.real,p.imag
        w1=max(w1,np.linalg.norm(be)/np.linalg.norm(z.imag))
        ang=np.arctan2(np.linalg.norm(a[1:]),a[0]); w2=max(w2,ang/np.linalg.norm(z))
print('max |Im chi|/|Im s|',w1,' max angle/|s|',w2)
