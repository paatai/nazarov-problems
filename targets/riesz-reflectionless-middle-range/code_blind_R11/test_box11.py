# Curated by Paata Ivanisvili
# usage: test_box11.py datafile terms11.txt.exact   (needs ./dump11 and terms11.txt)
# Containment test: exact scaled entries (60 digits) at random points of random boxes must lie in the Taylor forms.
import sys, random, subprocess, mpmath as mp
import check_def11 as K
mp.mp.dps=200   # r = exp(-140) needs more than 60 digits in (P^e-1)/r
random.seed(17); names=['I','0','inf']; B=[]
for n in range(90):
    c=n%3; tail=1 if n%9>=6 else 0
    if tail: tb=[-80,-80,-150][c]; ta=tb-1
    else:
        hi=[-.693,0,0][c]; tb=hi-random.choice([random.uniform(0,3),random.uniform(0,3),random.uniform(0,60)]); ta=tb-random.choice([.02,.1,.4])
    pa=random.uniform(0,2.9); pb=min(3.1415926535897936,pa+random.choice([.02,.1,.3]))
    if c>0 and tb>-1.2 and pa<1.1: pa+=1.1; pb+=1.1
    za=random.choice([-1,random.uniform(-1,.5)]); zb=min(1,za+random.choice([.05,.25,.5]))
    B.append((c,ta,tb,pa,pb,za,zb,tail))
out=subprocess.run(['./dump11','terms11.txt','110'],input='\n'.join(' '.join(repr(v) for v in b) for b in B),capture_output=True,text=True).stdout.split('\n')
pos=0; cnt=bad=0; H=lambda t: mp.mpf(float.fromhex(t))
for b in B:
    c,ta,tb,pa,pb,za,zb,tail=b; hd=out[pos].split(); pos+=1
    if hd[0]=='invalid': print('invalid',b); continue
    tc,h1,pc,h2,zc,hz=[H(v) for v in hd[1:]]; co={}
    while pos<len(out) and out[pos] and out[pos][0]!='b' and out[pos][0]!='i':
        v=out[pos].split(); pos+=1; co.setdefault((int(v[0]),int(v[1])),[]).append((int(v[2]),int(v[3]),int(v[4]),H(v[5]),H(v[6])))
    for q in range(4):
        t=mp.mpf(random.choice([ta,tb,random.uniform(ta,tb)])) if not tail else mp.mpf(tb-random.choice([0,.5,3,20,60])); a=mp.mpf(random.choice([pa,pb,random.uniform(pa,pb)])); z=mp.mpf(random.choice([za,zb,random.uniform(za,zb)]))
        S=mp.exp(t); cs,si=mp.cos(a),mp.sin(a)
        if c==0: r=S; P=mp.sqrt(1+2*r*cs+r*r)
        else:
            P=S if c==1 else 1/S; r=mp.sqrt(1-2*P*cs+P*P)
        R=K.scaled(names[c],z,S,cs,si,r,P); xi=(t-tc)/h1 if not tail else mp.mpf(0); et=(a-pc)/h2; sg=(z-zc)/hz
        for ik,v in R.items():
            lo=hi=mp.mpf(0)
            for (i1,i2,i3,l,h) in co[ik]:
                m=xi**i1*et**i2*sg**i3; u=(l*m,h*m); lo+=min(u); hi+=max(u)
            cnt+=1; ok=lo<=v<=hi; bad+=not ok
            if not ok: print('violation',names[c],ik,'strip' if tail else '',mp.nstr(t,6),mp.nstr(a,6),mp.nstr(z,6),mp.nstr(lo-v,3),mp.nstr(hi-v,3),mp.nstr(v,5))
print('containment tests',cnt,'violations',bad)
