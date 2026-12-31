# Curated by Paata Ivanisvili
# usage: test_box12.py termsfile [n]   (needs ./dump12 and termsfile.exact)
# Containment test: the integrand lam*b_1^(s'-1)*Jacobian (exact expansion, 230 digits; Jacobian by numerical differentiation of the cell maps) must lie in the Taylor models.
import sys, random, subprocess, mpmath as mp
import check_def12 as K
mp.mp.dps=230
fn=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 90; LI=K.Lists(fn+'.exact'); random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 23); l2=mp.log(2); half=mp.mpf(1)/2
# decay exponents used in the limit strips (computed as in epsS)
def epsS(ch):
    m=None
    for (c,i,k,t,kz,tm) in LI.IT:
        cl=(i>=3)+(k>=3)
        if c!=ch or cl==0: continue
        for (e,_) in tm:
            q=(e[0]-1600*abs(t[0]))//cl; m=q if m is None else min(m,q)
    return mp.mpf(m)/10**5
EPS=[epsS('I'),epsS('0'),epsS('inf')]; print('strip exponents',[mp.nstr(x,6) for x in EPS])
LST=['I','0','inf','0','inf','inf','inf','0','0']
def cell(k,u,v):
    if k in (0,1,3): R=mp.exp(u)
    elif k in (2,4): R=mp.exp(-u)
    if k==0: return 1+R*mp.cos(v),R*mp.sin(v)
    if k<=4: return R*mp.cos(v),R*mp.sin(v)
    if k==5: L=-mp.cos(v)+mp.sqrt(mp.cos(v)**2+3); r=mp.exp(-l2+u*mp.log(2*L)); return 1+r*mp.cos(v),r*mp.sin(v)
    if k==6: return v,mp.exp(u*mp.log(4-v*v)/2)
    b=mp.sin(v)/2*(1-u)+u; a=mp.cos(v)/2; return (a if k==7 else 1-a),b
B=[]
for m in range(n):
    k=m%9; st=1 if (k<3 and m%27>=18) else 0; w=random.choice([.01,.03,.1]); za=random.uniform(-1,.8); zb=za+random.choice([.05,.25])
    if k<=2:
        ub=-random.choice([.7,random.uniform(.7,3),random.uniform(.7,3),random.uniform(3,40)]); ua=ub-w*random.choice([1,2,.5])*(6 if ub<-8 else 1); va=random.choice([0,random.uniform(0,3),random.uniform(0,3)]); vb=va+w
        if vb>3.14: va,vb=3.14159265-w,99
        if random.random()<.15: va,vb=3.0,99
        if st: ua=ub=0; 
    elif k<=4: ub=-random.uniform(0,.6); ua=ub-w; va=random.uniform(1.58,3.0); vb=va+w; 
    elif k==5: ua=random.uniform(0,.9); ub=ua+w; va=random.choice([0,random.uniform(0,1.45)]); vb=va+w
    elif k==6: ua=random.uniform(0,.9); ub=ua+w; va=random.uniform(0,.9); vb=va+w
    else: ua=random.choice([0,random.uniform(0,.9)]); ub=ua+w; va=random.choice([0,random.uniform(0,1.45)]); vb=va+w
    B.append((k,ua,ub,va,vb,za,zb,st))
out=subprocess.run(['./dump12',fn],input='\n'.join(' '.join(repr(x) for x in b) for b in B),capture_output=True,text=True).stdout.split('\n')
H=lambda t: mp.mpf(float.fromhex(t)); pos=0; cnt=bad=nomod=0; ratio=0
for b in B:
    k,ua,ub,va,vb,za,zb,st=b; assert out[pos].startswith('box'); uc,h1,vc,h2=[H(x) for x in out[pos].split()[1:]]; pos+=1
    if not out[pos].startswith('model'):
        nomod+=1
        while not out[pos].startswith('end'): pos+=1
        pos+=1; continue
    w=out[pos].split(); pos+=1; side,alt=int(w[3]),int(w[4]); loss,zc,hz,rem=[H(x) for x in w[5:9]]; co=[]
    while not out[pos].startswith('end'): v=out[pos].split(); pos+=1; co.append((int(v[0]),int(v[1]),int(v[2]),H(v[3]),H(v[4])))
    pos+=1
    for q in range(4):
        xi,et,sg=[mp.mpf(random.choice([-1,1,random.uniform(-1,1)])) for _ in range(3)]; z=zc+hz*sg; v=vc+h2*et; u=uc+h1*xi
        if v<=0: v=mp.mpf(10)**-20
        if v>=mp.pi: v=mp.pi-mp.mpf(10)**-20
        if st: u=-mp.mpf([100,100,150][k])*(1+random.choice([0,random.random()]))
        a1,b1=cell(k,u,v)
        if b1<=0: continue
        hh=mp.mpf(10)**-60; J=abs(sum(s_*(cell(k,u+hh*(d==0),v+hh*(d==1))[c]-cell(k,u-hh*(d==0),v-hh*(d==1))[c])*(cell(k,u+hh*(d==1),v+hh*(d==0))[1-c]-cell(k,u-hh*(d==1),v-hh*(d==0))[1-c]) for (c,d,s_) in ((0,0,1),(0,1,-1)))/(4*hh*hh))
        P=mp.sqrt(a1**2+b1**2); r=mp.sqrt((a1-1)**2+b1**2); ch=LST[k]
        if ch=='I': S,cs,si=r,(a1-1)/r,b1/r
        elif ch=='0': S,cs,si=P,a1/P,b1/P
        else: S,cs,si=1/P,a1/P,b1/P
        l=LI.lam(ch,z,S,cs,si)[0]; W=LI.W[ch][3]; w3=W[0]+W[1]*LI.hm*z; lam=l*S**(-w3) if ch!='inf' else l*S**w3
        f=lam*b1**(LI.s1-1)*J
        if side: f/=(v if side>0 else mp.pi-v)**(LI.s1-1)
        if st: # model of S^(-2 eps) * scaled integrand ; eps as printed by the program
            f/=S**(2*EPS[k]) if ch=='inf' else S**(2*EPS[k]-LI.hm*z)
        lo=hi=mp.mpf(0)
        for (i,j,m_,c1,c2) in co:
            t=xi**i*et**j*sg**m_; x=(c1*t,c2*t); lo+=min(x); hi+=max(x)
        cnt+=1; ok=(lo-rem<=f if alt else lo-rem<=f<=hi+rem) and (not alt or f<=hi+rem+loss); bad+=not ok; ratio=max(ratio,abs(f-(lo+hi)/2)/rem)
        if not ok: print('violation',b,mp.nstr(f,8),mp.nstr(lo-rem,8),mp.nstr(hi+rem,8),'alt',alt)
    if False: pass
print(fn,'containment tests',cnt,'violations',bad,'boxes without model (too large)',nomod,'largest |f-model|/remainder',mp.nstr(ratio,3))
