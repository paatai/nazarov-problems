import time
from flint import arb, fmpq
from verify import Setup, check_box, check_strip, iv
st=Setup(12,arb(fmpq(5,2)),arb(fmpq(1,80)))
t=time.time(); n=0
for (l,s,tau) in [(0,6.0,0.4),(0,6.0,1.5),(0,4.0,3.0),(0,6.0,10.0),(0,6.0,30.0),(3,6.0,0.4),(5,6.0,10.0),(20,6.0,20.0)]:
    row=[]
    for w in [0.5,0.2,0.1,0.05,0.02,0.01,0.005]:
        ok,lo,hi=check_box(st,l,s-w/2,s+w/2,max(tau-w/2,1e-3),tau+w/2); n+=1
        row.append((w,ok,round(lo,3),round(hi,3)))
    print(l,s,tau,row)
print('sec/box',(time.time()-t)/n)
for l,s in [(0,6.0),(0,5.4),(2,6.0),(3,6.0),(3,9.0)]:
    print('strip',l,s,[(w,check_strip(st,l,s-w/2,s+w/2,t1)) for w,t1 in [(0.1,0.05),(0.02,0.05),(0.02,0.02),(0.005,0.01)]])
