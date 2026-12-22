# Curated by Paata Ivanisvili
# Audit A: do the choices of Section 7.1 satisfy all inequalities of Sections 7 and 8 at once?  Everything in logarithms.
# G_j = log H_j.  R_j is only known up to the bounds (7.13); both extreme cases and random cases are tested.
import math,random
log=math.log
def run(c2,C2,lc,K9,A9,afrac,G1exp,case,seed=0,verbose=False):
    rnd=random.Random(seed)
    tau=1/(4+4*lc); K1=14/c2; C1=C2*K1+1; C3=100+10*C1; C4=4*(C1+C3)
    w=min(.1,1/(4*K9*K1)); N=2+math.ceil(log(3)/log(1+w)); lOm=(N+2)*log(16)
    al0=w/(200*C4); ep=w/(100*C4); al=afrac*al0
    G1=10.0**G1exp; Cc=5.0    # Cc: constant in "C N" of (7.13)
    J=3*N+40            # so about 2N strips are inserted after t=0
    G=[None]+[G1*(1+w)**(j-1) for j in range(1,J+2)]
    L=[None]+[K1*w*g for g in G[1:]]
    lf=lc
    bad=[]
    def chk(name,ok,j):
        if not ok: bad.append((name,j))
    logS=lambda j: log(2*tau)+12*log(L[1]) if j==1 else log(8*G[j]/lf)+12*log(L[j])
    chk('T<=1',logS(1)-G[1]<=0,1)
    inn=[None]; ptr=0
    for j in range(1,J+1):
        while ptr+1<j and G[ptr+1]<=.5*G[j]: ptr+=1
        inn.append(max(ptr,1))
    lR=[None]; lw=[None]; ldT=[None]     # log R_j, log w_j, log delta_j(T)
    for j in range(1,J+1):
        i=inn[j]
        if j==1: r=0.0
        else:
            lo=c2*K1*(G[j]-G[i])-Cc*N; hi=C2*K1*(G[j]-G[i])+Cc*N
            r={'lo':lo,'hi':hi,'rnd':rnd.uniform(lo,hi)}[case]
        lR.append(r)
        lw.append(-C3*G[1] if j==1 else ldT[j-1]-C3*G[j])
        ldT.append(lw[j]-r)
        # (7.1),(7.2)
        chk('S_j<=L^14-1',logS(j)<=14*log(L[j])-1e-9,j)
        if j>=2:
            chk('S_j>=2tauL^12+1',logS(j)>=log(2*tau)+12*log(L[j])+1e-9,j)
            chk('H ratio',G[j]-G[j-1]>=(200+2*A9)*log(L[j]),j)
            chk("I'_j in I_{j-1}",log(2)+12*log(L[j])-G[j]<=12*log(L[j-1])-G[j-1],j)
            chk('2S_j/H_j in I_{j-1}',log(2)+logS(j)-G[j]<=log(tau)+12*log(L[j-1])-G[j-1],j)
        chk('G_j<=2.2G_i',G[j]<=2.2*G[i],j); chk('j-i<=N',j-i<=N,j)
        if j>=2: chk('i(j)<=j-2 or 1',i<=max(1,j-2),j)
        # (7.8)
        chk('R<=H^C1',r<=C1*G[j],j)
        if i>=2: chk('R>=H^6',r>=6*G[j],j)
        # (7.10): worst case g=Omega R
        lgmax=lOm+r
        chk('delta^-2a',2*al*(lgmax-lw[j])<=lOm+G[j]/100,j); chk('delta^-eps',ep*(lgmax-lw[j])<=lOm+G[j]/100,j)
        chk('int diss',log(2)+lOm+G[j]/100+log(2*tau)+12*log(L[i])-G[i]<=-.4*G[j],j)
        lcR=log(4)+4*lOm+16*G[j]+lw[j]+r
        chk('calR<=H^-80',lcR<=-80*G[j],j)
        chk('d_*<=exp(-K9 L)',-.4*G[j]<=-K9*L[j],j)
        chk('d_j',log(4)+lOm+G[j]/100-G[j]<=-.4*G[j],j)
        if j>=2:
            chk('B_j',log(4*C2)+lOm+G[j-1]-G[j]<=-A9*log(L[j])-1,j)
            chk('R/g-1',log(2*C2)+logS(j)+G[j-1]-G[j]<=-(A9+2)*log(L[j]),j)
            chk('L^-100 in (7.14)',log(12*C2)+lOm+G[j-1]-G[j]<=-100*log(L[j])-log(2),j)
            # (8.2) and Section 8
            q=lcR-ldT[j-1]; p=lcR-ldT[j]
            chk('(8.2a)',p<=(17+2*C1)*G[j],j); chk('(8.2b)',q<=(-83-9*C1)*G[j],j)
            old=6*lOm+G[j-1]+2*q+p+G[j]+G[j]/100
            chk('8.3',old<=-2.5*G[j],j)
            for k in range(max(1,j-3),j):   # younger strip j on older strip k
                chk('8.4',4*lOm+G[j]+G[k]+(q+ldT[j-1]-ldT[k])+G[j]/100<=-2.5*G[j],j)
        chk('8.2 bracket',lOm+G[j]+log(G[j]*30)+log(C1)-8*G[j]<=-6*G[j],j)
        chk('8.2 end',2*lOm+G[j]+G[j]/100-5*G[j]<=-3*G[j],j)
        if i>=2: chk('insertion',2*G[j]-r+ep*(-lw[j])<=-3*G[j],j)
        # critical norm C^{1-2 alpha} must blow up (consistency with regularity theory)
        chk('critical norm',G[j]+2*al*ldT[j]>=.9*G[j],j)
    if verbose: print('  varpi=%.3g N=%d log10Omega=%.3g alpha0=%.3g eps=%.3g C1=%.3g C3=%.3g strips=%d in datum=%d'%(w,N,lOm/log(10),al0,ep,C1,C3,J,sum(1 for x in inn[1:] if x==1)))
    return bad
if __name__=='__main__':
    for (c2,C2,lc,K9,A9) in [(.5,2,.65,5,20),(.2,4,.62,20,30),(.05,10,.65,50,50)]:
        print('c2,C2,lambda_c,K9,A9 =',c2,C2,lc,K9,A9)
        for e in range(3,16):
            if run(c2,C2,lc,K9,A9,.99,e,'lo'): last=sorted({b[0] for b in run(c2,C2,lc,K9,A9,.99,e,'lo')}); continue
            res=[run(c2,C2,lc,K9,A9,f,e,case,s) for f in (1e-3,.99) for case,s in (('lo',0),('hi',0),('rnd',1),('rnd',2))]
            if not any(res):
                run(c2,C2,lc,K9,A9,.5,e,'rnd',3,verbose=True); print('  all inequalities hold from Gamma_1 = 1e%d on (also at 1e%d, 1e%d):'%(e,e+1,e+3),not any(run(c2,C2,lc,K9,A9,.99,e+k,'rnd',4) for k in (1,3))); break
            else: last=sorted({b[0] for r in res for b in r})
        else: print('  FAILS:',last)
