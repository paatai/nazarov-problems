# Own proof of Lemma 6 (constructor_A.md, Section 6): two-dimensional branch and bound in (x,r), outward rounding, no monotonicity argument.
# F(x,r)=0.78 d(x,r)-k(x) on {sqrt(3/5)<=r<=0.9351, r<=x<=sqrt(10/3) r}; also k<=4.96.  A second run replaces 0.78 by the true factor used at the end.
import sys, heapq
from ival import I, sqrt
q=lambda a,b: I(a)/I(b)
def P(x): return I(1)+x*(I(1)+x*(I(1)+x*(I(1)+x)))
def parts(x,r):
    S=I(2)/(sqrt(I(1)+x/r)+sqrt(I(1)+I(1)/r)); p=P(x)
    d=I(20)*S.sq()-q(36,100)-I(14)*(S-p/I(24)).sq()
    k=q(2,3)*(x+q(1,2))+q(328,100)*(q(9,64)*(x+I(1)).sq()+q(7,64)*(x+I(1)-p/I(6)).sq())
    return d,k
r0=sqrt(q(3,5)); R=(r0.lo,0.9351); X=(0.7745,1.7073); c=sqrt(q(10,3)).hi
def run(target):
    """returns number of boxes and the smallest certified lower bound when every box has F>=target"""
    st=[(X[0],X[1],R[0],R[1])]; n=0; low=1e9; kmax=-1e9
    while st:
        x0,x1,s0,s1=st.pop()
        if x1<s0 or x0>(I(c)*I(s1)).hi: continue   # outside the region
        d,k=parts(I(x0,x1),I(s0,s1)); F=q(78,100)*d-k; n+=1
        if F.lo>=target and k.hi<=4.96: low=min(low,F.lo); kmax=max(kmax,k.hi); continue
        assert max(x1-x0,s1-s0)>1e-5,('not certified',x0,x1,s0,s1,F.lo,k.hi)
        if x1-x0>=s1-s0: m=(x0+x1)/2; st+= [(x0,m,s0,s1),(m,x1,s0,s1)]
        else: m=(s0+s1)/2; st+= [(x0,x1,s0,m),(x0,x1,m,s1)]
    return n,low,kmax
for target in (0.29,0.6,0.8,0.83): print('F >=',target,': certified; boxes, smallest lower bound, largest upper bound of k:',run(target))
# the 13 rows of the constructor's table, recomputed with the reduction of the text (s, m, qhat) but in this interval arithmetic
rows=[(77,90),(90,100),(100,110),(110,120),(120,130),(130,140),(140,145),(145,150),(150,155),(155,160),(160,165),(165,168),(168,171)]
claimed=[(.6702,.5382,1.3716,3.565,3.274,.291),(.6606,.4901,1.3176,3.906,3.468,.438),(.6515,.4434,1.2668,4.197,3.677,.520),(.6429,.3888,1.1826,4.520,3.868,.652),(.6348,.3249,1.0598,4.855,4.043,.812),(.6270,.2504,.8929,5.170,4.210,.960),(.6233,.1674,.6258,5.475,4.210,1.265),(.6244,.1237,.4965,5.636,4.305,1.331),(.6272,.0780,.3522,5.792,4.411,1.381),(.6300,.0288,.1920,5.903,4.532,1.371),(.6326,.0873,.2795,5.880,4.701,1.179),(.6364,.1224,.3851,5.875,4.820,1.055),(.6378,.1615,.5175,5.782,4.957,.825)]
absm=lambda u,v: max(abs(u.lo),abs(u.hi),abs(v.lo),abs(v.hi))
allok=True
for (a,b),cl in zip(rows,claimed):
    A,B=q(a,100),q(b,100); rr=max((r0,sqrt(q(3,10))*A),key=lambda t:t.lo); s=I(2)*sqrt(rr)/(sqrt(rr+B)+sqrt(rr+I(1)))
    m=absm(s-P(A)/I(24),s-P(B)/I(24)); qh=absm(B+I(1)-P(A)/I(6),A+I(1)-P(B)/I(6))
    d=q(78,100)*(I(20)*s.sq()-q(36,100)-I(14)*I(m).sq()); k=q(2,3)*(B+q(1,2))+q(328,100)*(q(9,64)*(B+I(1)).sq()+q(7,64)*I(qh).sq())
    good=s.lo>=cl[0] and m<=cl[1] and qh<=cl[2] and d.lo>=cl[3] and k.hi<=cl[4] and (d-k).lo>=cl[5]; allok&=good
    print(f'[{a/100:.2f},{b/100:.2f}] s>={s.lo:.6f} m<={m:.6f} q<={qh:.6f} 0.78d>={d.lo:.5f} k<={k.hi:.5f} diff>={(d-k).lo:.5f}','row of the text OK' if good else 'ROW OF THE TEXT WRONG')
print('all 13 rows of the text confirmed:',allok,'; intervals cover [0.77,1.71] without gaps:',all(rows[i][1]==rows[i+1][0] for i in range(12)))
