"""Exact final check (rational arithmetic) of the output of window.c and ordinary.c (reader A, N038):
coverage of 1 <= u <= 3/2 without gaps; rate^4 < 16/9 on the ordinary cells; M < 1 on the window cells, where, for Q = r = q,
M < 1  <=>  rho*sigma*theta^(-2q)*(theta+/theta)^(2(q-1)) < (24/11)^(q-1)   (this needs (theta+/theta)^2 < 24/11)."""
from fractions import Fraction as F
import math, os
Q=2**34
def rows(fn): return [l.split() for l in open(fn) if l.strip() and l[0].isdigit()]
def ordinary(fn,pos):
    n=0; worst=F(0)
    for r in rows(fn):
        a,b,_,rate=map(int,r[:4]); assert a==pos and b>a; pos=b; n+=1; x=F(rate,10**6); assert x**4<F(16,9); worst=max(worst,x)
    return pos,n,float(worst)
def window(fn,q,pos):
    m=0.0; n=0
    for r in rows(fn):
        a,b,rho,th,tp,sg=map(int,r[:6]); assert a==pos and b>a; pos=b; n+=1
        rho,th,tp,sg=[F(x,10**6) for x in (rho,th,tp,sg)]
        assert rho>=1 and sg>=1 and 0<th<=1<=tp and (tp/th)**2<F(24,11)
        assert rho*sg/th**(2*q)*(tp/th)**(2*(q-1))<F(24,11)**(q-1)
        m=max(m,(1+math.log(rho*sg/th**(2*q))/(math.log(24/11)-2*math.log(tp/th)))/q)
    return pos,n,m
pos=Q; total=0
for name,f,args in (("ordinary 1",ordinary,("out_ordinary_1.txt",)),("window t=3/4, Q=r=3",window,("out_window_t34_Q3.txt",3)),("ordinary 2",ordinary,("out_ordinary_2.txt",)),("window t=1, Q=r=4",window,("out_window_t1_Q4.txt",4))):
    start=pos; pos,n,v=f(*args,pos); total+=n; print(f"{name}: u from {start/Q} to {pos/Q}, cells {n}, largest certified value {v:.6f}")
assert pos==3*Q//2; print("coverage of [1,3/2] complete; cells in total",total)
if os.path.exists("out_window_t1_Q3.txt"):
    e,n,v=window("out_window_t1_Q3.txt",3,25702694912); assert e==3*Q//2; print(f"second certificate for the window t=1, Q=r=3: cells {n}, largest M {v:.6f}")
