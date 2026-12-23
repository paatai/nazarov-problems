# Curated by Paata Ivanisvili
"""Checks every numerical inequality used in the proofs of constructor_A.md (floating point; all margins are visible), and the comparison 3.5
S(Lambda) <= 2.1 + 17.5 sum_k qb_k on random irregular nondecreasing sequences lambda."""
from math import *
ok=lambda name,cond: print(("ok   " if cond else "FAIL ")+name)
ok("16/pi*sqrt2<8", 16/pi*sqrt(2)<8)
ok("log2<=0.14*5", log(2)<=0.14*5)
ok("9e^{-2.5}<1", 9*exp(-2.5)<1)
ok("9e^{-5}<=1 (ii)", 9*exp(-5)<=1)
ok("5sqrt2+e^{-2.5}<=9", 5*sqrt(2)+exp(-2.5)<=9)
ok("432e/3<400", 432*e/3<400)
ok("66*81<5400", 66*81<5400)
ok("log(4R)<=0.83R at R=3 and decreasing ratio", log(12)<=0.83*3 and all(log(4*R)<=0.83*R for R in [3+0.01*i for i in range(100000)]))
ok("16e*0.83<=37", 16*e*0.83<=37)
ok("16e*27*log12<2920", 16*e*27*log(12)<2920)
ok("log(5400/132)>3.7", log(5400/132)>3.7)
ok("(400/66)log(y)y^2/144<=y^3, y>=12", all((400/66)*log(y)*y*y/144<=y**3 for y in [12*1.1**i for i in range(400)]))
ok("1/log(4/3)<=3.48, 3/3.7<1", 1/log(4/3)<=3.48)
ok("1+5400pi+4<=17000", 1+5400*pi+4<=17000)
ok("8/0.86<=10", 8/0.86<=10)
ok("log4+.2<1.6<=7.5*.215", log(4)+.2<1.6<=7.5*.215)
ok("25/12<=2.1", 25/12<=2.1)
ok("2.1+17.5*17000<=3e5, 122.5<=123", 2.1+17.5*17000<=3e5)
ok("24pi<=76, 256pi<=805", 24*pi<=76 and 256*pi<=805)
ok("log(2/0.99)<=0.71<=log128", log(2/0.99)<=0.71<=log(128))
ok("1-e^{-5}>0.99", 1-exp(-5)>0.99)
ok("e(0.2+(3log49+4)/49)<1.42<pi/2", e*(0.2+(3*log(49)+4)/49)<1.42<pi/2)
ok("2log13>=5", 2*log(13)>=5)
ok("4/(2pi*50^2)<=1", 4/(2*pi*2500)<=1)
ok("1/pi-1e-6>=1/4", 1/pi-1e-6>=.25)
# brute-force check of 3.5 (S <= 2.1 + 17.5 sum qb_k) and of the levels on random nondecreasing sequences
import random
random.seed(3); worst=0
for trial in range(400):
    n0=random.choice([1,2,3,7,20,100]); Nmax=4000
    Lam=5*10**random.uniform(0,3); l=5*10**random.uniform(0,1.0); lam=[]
    for n in range(n0,Nmax):
        r=random.random()
        if r<0.01: l*=10**random.uniform(0,1.2)
        elif r<0.3: l+=random.uniform(0,2)
        lam.append(l)
    m=[min(x,Lam) for x in lam]; top=m[-1]
    S=sum(min(m[i],n0+i)/(n0+i)**2 for i in range(len(m)))+ (min(top,Nmax))*(1/(Nmax-1))   # tail: m const <= top; overestimate
    tot=0; k=0
    while 5*4**k<=top:
        N=next(n0+i for i,x in enumerate(m) if x>=5*4**k); tot+=min(.86*5*4**k/N,1); k+=1
    worst=max(worst,S/(2.1+17.5*tot))
print("max of S/(2.1+17.5 sum qb_k) on random sequences:",round(worst,3),"(must be <=1)")
