# Curated by Paata Ivanisvili
# Case I of the Main Theorem (Section 9.9): 1/20<=k<=1/4, 0<q<=1/4, one level. Boxes in (q,k). Boxes on which Theorem 2 applies (Y(k) <= 1/2+2q) are skipped.
# n <= nu*q, H_N >= h*q, R=h/nu. Verified: (alpha) 2 nu q M1(R-1) >= k  or  (beta) 2 M1(R-1)/(1+k) >= (R-1/nu)/(1-q) and, if nu<1, v(d) >= d on a subdivision of [d_N,k/(1+k)].
from ivlib import *
from cert_III import closed
def Y(k): return (2/PI)*(arb(1)/2+k)*(PI*k/(2+4*k)).cot().log()
def check(q1,q2,k1,k2):
    k=iv(k1,k2); q=iv(q1,q2)
    if hi(Y(arb(k1)))<=.5+2*q1-1e-12: return 'T2',9      # Y is decreasing in k (checked below)
    sb,nu,T,cb=closed(q/k,k.sqrt())
    if nu is None: return None
    nu=hi(nu/sb)
    if q2<=.06: y=sb*T/cb; y2=y*y; h=lo(PI/4*(cb/T)/sb/(1-y2/3+y2*y2/5)*(1-arb('1.022')*q/(1-q)))
    else: h=HNlow(q1,hi(((arb(q2)+arb(k2))/(1+arb(k2))).sqrt()))/q2 if q1>0 else 0      # (q+k)/(1+k) increases in q and k
    R=h/nu*(1-1e-15); z=R-1; M=M1(z); kk=k2*(1+1e-15)
    if 2*nu*q1*M>kk: return 'N',2*nu*q1*M/kk
    r=(2*M/(1+kk))/((R-(1-1e-15)/nu)/(1-q2))
    if nu<1 and r>1+1e-9:      # then v(d)/d need not increase: subdivide d = q*y, y >= yN = 2 nu M/(1+k); z(y) = (1+(1-q)y)/nu-1, v(d)/d = (2/(1+k)) (M1(z)/z) ((1-q)+(1-nu)/y)
        y=2*nu*M/(1+kk)*(1-1e-12)
        while q1==0 or y<kk/((1+k1)*q1):
            zy=((1+(1-q2)*y)/nu-1)*(1-1e-14); g=2/(1+kk)*M1(zy)/zy
            if g*(1-q2)>1+1e-9: break
            y2=y*1.05; v=g*((1-q2)+(1-nu)/y2); r=min(r,v); y=y2
            if v<=1: break
    return ('B',r) if r>1+1e-9 else None
if __name__=='__main__':
    for i in range(400): k1,k2=.05+.2*i/400,.05+.2*(i+1)/400; k=iv(k1,k2); s=PI*k/(2+4*k); assert ((2/PI)*(s.cot().log())-(PI/(2+4*k)**2)*2*(1+2*k)/PI*(1/(s.sin()*s.cos())))<0   # Y' < 0
    st=[(.25*i/25,.25*(i+1)/25,.05+.2*j/20,.05+.2*(j+1)/20) for i in range(25) for j in range(20)]; n=0; mb=9; cnt={'N':0,'B':0,'T2':0}
    while st:
        b=st.pop(); r=check(*b); n+=1
        if r: cnt[r[0]]+=1; mb=min(mb,r[1]) if r[0]=='B' else mb; continue
        q1,q2,k1,k2=b; assert q2-q1>1e-6,(b,)
        if (q2-q1)*1.5>(k2-k1): m=(q1+q2)/2; st+=[(q1,m,k1,k2),(m,q2,k1,k2)]
        else: m=(k1+k2)/2; st+=[(q1,q2,k1,m),(q1,q2,m,k2)]
    print('Case I verified on',n,'boxes',cnt,'smallest ratio in (beta) %.4f'%mb)
    for i in range(200): k=.05+.2*i/200; assert float(Y(arb(k)).upper())<1.0-1e-3 or k<.06,k
    print('Theorem 2 covers q>=1/4 for k>=1/20:', float(Y(arb('0.05')).upper()),'<= 1')
