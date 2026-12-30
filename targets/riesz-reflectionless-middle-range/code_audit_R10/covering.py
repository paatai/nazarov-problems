# Curated by Paata Ivanisvili
# own test of the covering: cells reconstructed from the loops in main() of verify_M.cpp; random and special points of the half-plane b>=0
import math, random
du,dv,TX=.125,.0625,80.
ucells=[];u=-1.0-du
while True:
    end=(u-du<-TX); ucells.append((None,u+du) if end else (u-du,u+du))
    if end: break
    u-=2*du
vc=[];v=dv
while v-dv<3.1416: vc.append((v-dv,v+dv)); v+=2*dv
mid=set();h=dv;na=0;a=-2.75+h;tot=0
while a-h<2.75:
    b=h
    while b-h<2.75:
        amin=max(0,abs(a)-h);amax=abs(a)+h;bmin=max(0,b-h);bmax=b+h;x2=abs(a-1)+h;tot+=1
        if not(amax**2+bmax**2<=.3678**2 or x2**2+bmax**2<=.3678**2 or amin**2+bmin**2>=2.7183**2): mid.add((round((a-h)/(2*h)),round((b-h)/(2*h))))
        b+=2*h
    a+=2*h
print('u cells',len(ucells),'v cells',len(vc),'product',len(ucells)*len(vc),'middle',len(mid),'of',tot)
# cells are adjacent and reach the ends
assert ucells[0][1]==-1.0 and all(ucells[i][0]==ucells[i+1][1] for i in range(len(ucells)-1)) and vc[0][0]==0 and vc[-1][1]>math.pi and all(vc[i][1]==vc[i+1][0] for i in range(len(vc)-1))
def cov(a,b):
    r,R=math.hypot(a-1,b),math.hypot(a,b)
    if r<=math.exp(-1) or R<=math.exp(-1) or R>=math.e: return True
    i,j=math.floor(a/.125),math.floor(b/.125)
    return any((i+p,j+q) in mid for p in (0,-1) for q in (0,-1) if (i+p)*.125<=a<=(i+p+1)*.125 and (j+q)*.125<=b<=(j+q+1)*.125)
random.seed(1);bad=0
for _ in range(2000000):
    a,b=random.uniform(-2.8,2.8),random.uniform(0,2.8)
    bad+=not cov(a,b)
for k in range(200001):                    # points on both sides of the three circles
    t=math.pi*k/200000
    for c,R in((1,math.exp(-1)),(0,math.exp(-1)),(0,math.e)):
        for f in(1-1e-12,1,1+1e-12,1+1e-4,1-1e-4): bad+=not cov(c+R*f*math.cos(t),R*f*math.sin(t))
print('uncovered points',bad)
