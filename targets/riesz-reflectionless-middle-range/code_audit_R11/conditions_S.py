# Curated by Paata Ivanisvili
# Exact test (rational numbers) of all side conditions of Theorem 2 of NR1 and of Theorem R for ALL s in J = [1.333,1.4] (enlarged by 1e-9).
# Every condition has the form (convex piecewise linear function of s) < 0 or <= 0, every exponent is linear in s; so the two end points of J are enough.
# The identity for the leading coefficients of F_b is linear in s on both sides: two points are enough.
import sys
from fractions import Fraction as Fr
L=open(sys.argv[1]).read().strip().split('\n'); h=[int(x) for x in L[1].split()]; sref=Fr(h[0],1000); par=[(Fr(h[1+2*i],1000),Fr(h[2+2*i],1000)) for i in range(8)]
sm,hm,n=[int(x) for x in L[2].split()]; sm,hm=Fr(sm,10**6),Fr(hm,10**6); T=[]
for l in L[3:]:
    w=l.split(); T.append((w[0],int(w[1]),*[(Fr(int(w[2+2*i]),1000),Fr(int(w[3+2*i]),1000)) for i in range(3)],int(w[8]),Fr(int(w[9]),10**9),Fr(int(w[10]),10**9)))
assert len(T)==n and all(t[2][1]==-1 and t[3][1]==-1 and t[4][1]==2 for t in T), 'all functions are w^{-(s-sref)} times s-independent functions'
print('J =',float(sm-hm),float(sm+hm),' 4/3 in J:',sm-hm<Fr(4,3)<sm+hm,' 7/5 is the right end:',sm+hm==Fr(7,5)); d9=Fr(1,10**9)
for s in (sm-hm-d9,sm+hm+d9,sm):
    v=lambda p:p[0]+p[1]*(s-sref); s1,e,m,i0,j0,eta,eta1,eta2=[v(p) for p in par]; kap=s1-s; n0=1-kap/2; N=s1+1; jd=s+1-e-m; cz=-2*jd-2+j0; A=s+s1+2*e; tau1=max(e+j0,s+1-m); sig=(s+s1)/2; D=A/3
    c=[('2<s\'',2-s1),('s\'<4-s',s1-4+s),('s\'<3 (weight a_0<0)',s1-3),('sigma>s',s-sig),('sigma<2',sig-2),('D>s',s-D),('D<(2+2s)/3',D-(2+2*s)/3),('n0>0',-n0),('n0<1',n0-1),('i0<=s+1',i0-s-1),('i0>0',-i0),('j0>=0',-j0),
       ('tau1<1+e',tau1-1-e),('tau1<A-2s',tau1-A+2*s),('s\'-1+e>s',s-s1+1-e),('eta>0',-eta),('eta1>0',-eta1),('eta1<kappa',eta1-kap),('j0<s\'-1',j0-s1+1),('jd<s\'-1',jd-s1+1),('cz>-N',-N-cz),('eta2>0',-eta2),('i0-1<=s',i0-1-s),('e+j0<s+1',e+j0-s-1)]
    assert all(x<0 if nm not in ('i0<=s+1','j0>=0','i0-1<=s') else x<=0 for nm,x in c),[(nm,float(x)) for nm,x in c if x>=0]
    slack={}; lead=Fr(0); tau=(s-sm)/hm
    def req(ty,place,have,need):
        d=have-need; assert d>=0,(ty,place,float(have),float(need)); slack[ty+place]=min(slack.get(ty+place,9),d)
    for ty,cc,l,j,g,k,c0,c1 in T:
        l,j,g=v(l),v(j),v(g)
        if ty=='H': req('H','x',l,-i0); req('H','0',j,-j0); req('H','inf',-(l+j+g),m); assert k==0; continue
        x=l+k+(cc==1); o=j+(cc==0); i=-(l+j+g+2*k+1)
        if ty=='B' and cc==0 and l==-s-1 and k==0: lead+=c0+c1*tau
        req(ty,'x',x,{'A':-s-2+eta/2,'B':-s-1-eta1/2,'C':-s-eta1}[ty]); req(ty,'0',o,{'A':-j0-1,'B':-jd-1,'C':cz+1}[ty]); req(ty,'inf',i,{'A':m+1,'B':(N+m+eta2)/2,'C':N+eta2-1}[ty])
    assert lead==n0*e/2
    print('s=%.9f: all conditions hold; tightest numbers: '%float(s)+', '.join('%s %.4f'%(nm,-float(x)) for nm,x in sorted(c,key=lambda q:-q[1])[:9])+'; leading sum = n0 e/2 exactly; smallest slack of the orders',min(float(q) for q in slack.values()))
