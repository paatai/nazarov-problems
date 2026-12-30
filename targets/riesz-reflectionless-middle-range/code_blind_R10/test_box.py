# Curated by Paata Ivanisvili
# Random boxes: the exact entries (60 digits, from terms.txt) must lie in the Taylor forms of cert.cpp at random points of the box.
import mpmath as mp, random, subprocess, math
mp.mp.dps=60
def q_(x):
    a=x.split('/'); return mp.mpf(int(a[0]))/(int(a[1]) if len(a)>1 else 1)
MM={}
f=open('terms.txt.exact').read().split('\n'); i=0
while i<len(f) and f[i]:
    w=f[i].split(); ch=w[1]; key=(int(w[2]),int(w[3])); n,k=int(w[4]),int(w[5]); i+=1; sp=[];tm=[]
    for _ in range(k): v=f[i].split(); sp.append((int(v[1]),q_(v[2]))); i+=1
    for _ in range(n): v=f[i].split(); tm.append((tuple(int(a) for a in v[:7]),q_(v[7]))); i+=1
    MM[ch,key]=(sp,tm)
e=mp.mpf(110)/1000
def entries(ch,t,a):
    S=mp.exp(t); co,si=mp.cos(a),mp.sin(a); R={}
    if ch=='I': r=S; P=mp.sqrt(1+2*r*co+r*r)
    elif ch=='0': P=S; r=mp.sqrt(1-2*P*co+P*P)
    else: P=1/S; r=mp.sqrt(1-2*P*co+P*P)
    C=(1+P*P)/2; X=(1+r*r)**(-mp.mpf(1)/2); Y=1/(1+mp.sqrt(1+r*r))
    if ch=='inf': r_,C_,X_,Y_=r/P,C/P**2,X*P,Y*P
    else: r_,C_,X_,Y_=r,C,X,Y
    for (c,ik),(sp,tm) in MM.items():
        if c!=ch: continue
        v=mp.mpf(0)
        for (E,cf) in sp: v+=cf*S**(mp.mpf(E)/1000)*(P**e-1)/r
        base=P if ch=='I' else r_
        for (k,cf) in tm: v+=cf*S**(mp.mpf(k[0])/1000)*base**(mp.mpf(k[1])/1000)*C_**(mp.mpf(k[2])/2000)*X_**k[5]*Y_**k[6]*co**k[3]*si**k[4]
        R[ik]=v
    return R
random.seed(11); bad=0; cnt=0; tight=0
names=['I','0','inf']
for n in range(60):
    c=n%3; ch=names[c]
    tail=(n%10==9)
    if tail: tb=[-80,-80,-150][c]; ta=tb-1
    else:
        hi=[-.693,0,0][c]; tb=hi-random.choice([random.uniform(0,3),random.uniform(0,3),random.uniform(0,60)]); ta=tb-random.choice([.02,.1,.4])
    pa=random.uniform(0,3.0); pb=min(3.1415926535897936,pa+random.choice([.02,.1,.3]))
    if ch!='I' and tb>-1 and pa<1.1: pa+=1.1; pb+=1.1; pb=min(pb,3.1415926535897936)
    out=subprocess.run(['cert','terms.txt','110','dump',str(c),repr(ta),repr(tb),repr(pa),repr(pb)]+(['tail'] if tail else []),capture_output=True,text=True).stdout.split('\n')
    if out[0]=='invalid': print('invalid',ch,ta,tb,pa,pb); continue
    tc,h1,pc,h2=[mp.mpf(float.fromhex(v)) for v in out[0].split()]
    co={}
    for l in out[1:]:
        if l:
            v=l.split(); co.setdefault((int(v[0]),int(v[1])),[]).append((int(v[2]),int(v[3]),mp.mpf(float.fromhex(v[4])),mp.mpf(float.fromhex(v[5]))))
    for q in range(4):
        t=mp.mpf(random.choice([ta,tb,random.uniform(ta,tb)])) if not tail else mp.mpf(tb-random.choice([0,1,5,30])); a=mp.mpf(random.choice([pa,pb,random.uniform(pa,pb)]))
        E=entries(ch,t,a); x=(t-tc)/h1 if not tail else mp.mpf(0); y=(a-pc)/h2
        for ik,v in E.items():
            lo=hi_=mp.mpf(0)
            for (i1,i2,l,h) in co[ik]:
                m=x**i1*y**i2; u=(l*m,h*m); lo+=min(u); hi_+=max(u)
            tol=mp.mpf(10)**-14*0
            cnt+=1; ok=lo-tol<=v<=hi_+tol; bad+=not ok
            if not ok: print('violation',ch,ik,tail,mp.nstr(t,8),mp.nstr(a,8),mp.nstr(lo-v,3),mp.nstr(hi_-v,3),mp.nstr(v,5))
print('containment tests',cnt,'violations',bad)
