import time
from flint import arb, fmpq
from verify import Setup, iv
st=Setup(12,arb(fmpq(5,2)),arb(fmpq(1,80)))
def chk(l,s,t0,t1):
    S=arb(s); T=iv(t0,t1)
    g=st.G(l,S,T); gc=st.G(l,S,arb((t0+t1)/2)); n=abs(gc).mid()
    return float((g.real/n).lower()),float((g.real/n).upper())
t=time.time(); n=0
for (l,s,tau) in [(0,6.0,0.4),(0,6.0,1.5),(0,4.0,3.0),(0,6.0,10.0),(0,6.0,30.0),(3,6.0,0.4),(5,6.0,10.0),(20,6.0,20.0)]:
    row=[]
    for w in [0.5,0.2,0.1,0.05,0.02]:
        lo,hi=chk(l,s,max(tau-w/2,1e-3),tau+w/2); n+=1; row.append((w,round(lo,3),round(hi,3)))
    print(l,s,tau,row)
print('sec/box',(time.time()-t)/n)
