# Curated by Paata Ivanisvili
# checks the count of excluded steps t in section 4.2 of constructor_A2.md:
# an arc J=[x+y,x+y+s], s<=t_B/4, excludes a set of t in [t_B/2,t_B] (with x+lt in J for some 1<=l<=n) of measure <=2.4 s;
# and the total over random dust configurations is below 2.4*sum_j(2n t_B+3 d_j) eta_j
import random
def meas(iv):
    iv=sorted(iv); tot=0; e=-1
    for a,b in iv:
        a=max(a,e)
        if b>a: tot+=b-a; e=b
    return tot
rnd=random.Random(5)
worst=0
for trial in range(200000):
    n=rnd.randint(1,40); tB=1.0; s=rnd.uniform(1e-4,0.25)*tB
    y=rnd.uniform(0,1)**2*(n*tB) if rnd.random()<0.7 else rnd.uniform(0,2)*tB
    iv=[]
    for l in range(1,n+1):
        a=max(y/l,tB/2); b=min((y+s)/l,tB)
        if b>a: iv.append((a,b))
    m=meas(iv); worst=max(worst,m/s)
print("max excluded measure / s for one arc (claimed <= 2.4):",worst)
# dust: batch of scales d_a>d_b, x in a hole of scale b; holes near x
wt=0
for trial in range(3000):
    n=rnd.randint(8,30); A=1.0; C1=128
    da=1.0; tB=da/(C1*A*n); db=da/rnd.choice([32,256,4096])
    scales=[(da,rnd.uniform(0,1e-3)),(db,rnd.uniform(0,1e-3))]
    etas=[rho+ (db/da if d==da else 0) for d,rho in scales]
    # arcs near x: at most one per cell of each scale within distance n*tB (+margin)
    R=n*tB*1.05; iv=[]
    for (d,rho),eta in zip(scales,etas):
        k0=int(-R/d)-2; k1=int(R/d)+2; off=rnd.uniform(0,d)
        for k in range(k0,k1+1):
            c=k*d+off; ln=rnd.uniform(0,rho*d); p=c+rnd.uniform(0,d-ln)
            a=p-0.35*db; b=p+ln+0.35*db   # J' (0.35 d_B^+ replaced by 0.35 d_b for the test: larger arcs)
            if a<=0<=b: continue
            for sg in (1,-1):
                aa,bb=(a,b) if sg==1 else (-b,-a)
                if bb<=0: continue
                for l in range(1,n+1):
                    u=max(aa/l,tB/2); v=min(bb/l,tB)
                    if v>u: iv.append((u,v))
    bound=2.4*sum((2*n*tB+3*d)*(eta+0.7*db/d) for (d,rho),eta in zip(scales,etas))
    m=meas(iv); 
    if bound>0: wt=max(wt,m/bound)
print("max total excluded / claimed bound over random dust:",wt)
