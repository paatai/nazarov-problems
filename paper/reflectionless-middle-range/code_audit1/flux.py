# Curated by Paata Ivanisvili
# Conditions (4.1), (4.4), (4.5), (5.5) for every term of the data, exact rational arithmetic, end points of the interval of s (all exponents are affine in s).
from fractions import Fraction as Fr
L=[l.split() for l in open('/tmp/mr/run/cert_S_1333_1400.txt').read().split('\n')[1:] if l.strip()]; T=[(l[0],)+tuple(map(int,l[1:])) for l in L[2:]]
for s in (Fr(1333,1000),Fr(7,5),Fr(1401,1000),Fr(1402,1000)):
    d=s-Fr(7,5); sp,l,m=Fr(259,100),Fr(11,100),Fr(154,100); j0=s-Fr(86,100); jd=s+1-l-m; A=s+sp+2*l
    c41=2<sp<4-s and l>0 and 3*s<A<2+2*s; c45=0<=j0<1 and 0<=jd<sp and max(j0,jd)<l+sp-s and l+sp>s+1
    ok44=True; mar={'pole':9,'zero':9,'inf':9}
    for (t,q,a,a1,b,b1,e,e1,k,c0,c1) in T:
        lam,mu,nu=(Fr(a)+a1*d)/1000,(Fr(b)+b1*d)/1000,(Fr(e)+e1*d)/1000
        if t=='H':
            assert k==0; ok44&= lam>=-s-1 and mu>=-j0 and lam+mu+nu<=-m
            mu0=l-s-1-lam-mu-nu                              # H_0: rho^lam |p|^mu0 g^(nu/2); H-H_0 = O(rho^(lam+1))
            ok44&= lam+1>=-s
        else:
            w={'A':2,'B':1,'C':0}[t]; x=lam+k+(1 if q==1 else 0); z=mu+(1 if q==0 else 0); y=lam+mu+nu+2*k+1
            mar['pole']=min(mar['pole'],w+x+sp); mar['zero']=min(mar['zero'],z+sp); mar['inf']=min(mar['inf'],-sp-(y-w))
    print('s=%s (4.1) %s (4.5) %s (4.4) %s; margins of (5.5), must be > 0: %s'%(float(s),c41,c45,ok44,{k:float(v) for k,v in mar.items()}))
