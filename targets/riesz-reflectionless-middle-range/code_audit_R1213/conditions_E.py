# Curated by Paata Ivanisvili
# Exact test (rational numbers), for ALL s of the closed interval J enlarged by 1e-9, of: the conditions of Theorem R / Theorem 2 of NR1 on s, s', e, H;
# the orders of every term of H, F_a, F_b, ghat, F at x, 0, infinity; the vanishing of all fluxes used in Theorem 5 and Theorem 7.
# All exponents are linear in s, all conditions are convex piecewise linear in s: the two ends of J decide.
import sys
from fractions import Fraction as Fr
def run(fn):
    L=open(fn).read().strip().split('\n'); w=[int(x) for x in L[1].split()]; DU=10**5 if w[0]>10**5 else 10**4; sref,s1,e=[Fr(x,DU) for x in w]; sm,hm,n=[int(x) for x in L[2].split()]; sm,hm=Fr(sm,10**6),Fr(hm,10**6); T=[]
    for l in L[3:]:
        q=l.split(); T.append((q[0],int(q[1]),Fr(int(q[2]),DU),Fr(int(q[3]),DU),Fr(int(q[4]),DU),int(q[5]),int(q[6]),int(q[7])))
    assert len(T)==n and sref==sm; print('== %s: J=[%s,%s], s\'=%s, e=%s, terms %d'%(fn,float(sm-hm),float(sm+hm),float(s1),float(e),n)); d9=Fr(1,10**9)
    for s in (sm-hm-d9,sm+hm+d9):
        ds=s-sref; ex=lambda t:(t[2]-ds,t[3]-ds,t[4]+2*ds)            # exponents of rho, |p|, G^{1/2} in the function itself (factor w^{-(s-sref)}, w=rho|p|/G)
        h=[ex(t) for t in T if t[0]=='H']; assert all(t[5]==0 for t in T if t[0] in 'HG')
        i0=max(-l for l,j,g in h); j0=max(max(-j for l,j,g in h),Fr(0)); m=min(-(l+j+g) for l,j,g in h)
        kap=s1-s; n0=1-kap/2; N=s1+1; A=s+s1+2*e; tau1=max(e+j0,s+1-m); jd=s+1-e-m; sig=(s+s1)/2; D=A/3
        c=[("s'>2",s1-2),("4-s-s'",4-s-s1),("2-sigma",2-sig),("D-s",D-s),("(2+2s)/3-D",(2+2*s)/3-D),("A-3s",A-3*s),("n0",n0),("1-n0",1-n0),("s+1-i0",s+1-i0),("min(1+e,A-2s)-tau1",min(1+e,A-2*s)-tau1),("s'-1+e-s",s1-1+e-s),
           ("s+1+e-tau1-s",1+e-tau1),("s'-1-j0",s1-1-j0),("s'-1-jd",s1-1-jd),("s-(i0-1)",s-(i0-1)),("s+1-e-j0",s+1-e-j0),("m",m),("e",e)]
        assert all(v>0 for k,v in c),[(k,float(v)) for k,v in c if v<=0]
        # orders of F_a, F_b, g=b^2 ghat, F at the three ends (growth exponents), for each term with its vector P or p
        o={}
        for t in T:
            if t[0]=='H': continue
            l,j,g=ex(t); k=t[5]
            if t[0]=='G': v=(l+2,j+2,-(l+j+g)-2); K='g'
            else: v=(l+k+(1 if t[1]==1 else 0),j+(1 if t[1]==0 else 0),-(l+j+g+2*k)-1); K={'A':'Fa','B':'Fb','F':'F'}[t[0]]
            q=o.setdefault(K,[Fr(99)]*3); o[K]=[min(a,b) for a,b in zip(q,v)]
        # fluxes: area delta^{s'}; W=O(rho),O(1),O(1/|p|) at x,0,infinity; grad U = O(1),O(1),O(|p|^{-s'}); positive number = tends to 0
        fl=[('Fa W^2',[s1+o['Fa'][0]+2,s1+o['Fa'][1],-s1+o['Fa'][2]+2]),('Fb W',[s1+o['Fb'][0]+1,s1+o['Fb'][1],-s1+o['Fb'][2]+1])]
        if 'g' in o: fl+=[('F W1',[s1+o['F'][0]+1,s1+o['F'][1],-s1+o['F'][2]+1]),('grad g W1',[s1+o['g'][0]-1+1,s1+o['g'][1]-1,-s1+o['g'][2]+1+1]),('g~ grad U',[s1+o['g'][0],s1+o['g'][1],-s1+o['g'][2]+s1])]
        assert all(x>0 for k,v in fl for x in v),fl
        print('s=%.9f i0=%.4f j0=%.4f m=%.4f | margins: %s'%(float(s),float(i0),float(j0),float(m),', '.join('%s %.4f'%(k,float(v)) for k,v in sorted(c,key=lambda q:q[1])[:7])))
        print('   orders at x, 0, infinity:',{k:[round(float(x),4) for x in v] for k,v in o.items()}); print('   flux exponents (>0):',{k:[round(float(x),3) for x in v] for k,v in fl})
for f in sys.argv[1:]: run(f)
