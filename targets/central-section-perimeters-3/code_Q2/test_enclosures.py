# Curated by Paata Ivanisvili
# test of the enclosures of the basic functions, their hats, v- and phi-derivatives, and of the sup bounds on complex domains (mpmath, 30 digits)
import subprocess, mpmath as mp, random, sys
mp.mp.dps=30; random.seed(5); NF=256
def bas(v,p):
    E=mp.exp(v); X=E-1; c=mp.cos(p); s=mp.sin(p); C2=1+X*c*c; C=mp.sqrt(C2); W=X*c*c/C2; r=[0]*33
    r[0]=s*s/C; r[1]=c*c/(1+C); r[2]=X*s*s*c*c; r[3]=c*c*(1+X*s*s)
    for j in range(1,5):
        g=c*c*(X*c*c)**(j-1)*((2*j+1)*C2**(-j)-2*j*X*c*c*C2**(-j-1)) if (j>1 or True) else 0
        r[3+j]=c*c*W**j; r[7+j]=g*C2; r[11+j]=g*c*c; r[15+j]=g*s*s; r[28+j]=g*s*c
    r[20]=s*s/C**3; r[21]=2*s*s*c*c+c**4/2; r[22]=s*s*c*c; r[23]=c*c*(1+C+C2)/(C**3*(1+C)); r[24]=c*c*(C+2)/(C*(1+C)**2); r[25]=2/(C*(1+C)); r[26]=c*c*(2*C+1)/(C**3*(1+C)**2)
    r[27]=s*c/C**3; r[28]=2*s*c*(c*c-s*s)-c**3*s; return r
N=96
def coef(v):
    smp=[bas(v,mp.pi*k/N) for k in range(N)]; A=[]
    for b in range(33):
        odd=b>=27; f=mp.sin if odd else mp.cos
        A.append([sum(smp[k][b]*f(2*m*mp.pi*k/N) for k in range(N))*(2 if m else 1)/N for m in range(0,34)])
    return A
bad=0; tot=0; tight=[0]*7
for v1,v2 in [(0.,1/32),(.5,.53125),(1.0,1.015625),(1.5,1.53125)]:
    out=subprocess.run(['./tdrv',repr(v1),repr(v2)],capture_output=True,text=True).stdout.split('\n')
    H={}; Mn={}; Sb={}
    for l in out:
        t=l.split()
        if not t: continue
        if t[0]=='H': H[(int(t[1]),int(t[2]))]=[mp.mpf(z) for z in t[3:]]
        elif t[0]=='M': Mn[int(t[1])]=[mp.mpf(z) for z in t[2:]]
        else: Sb[int(t[1])]=[mp.mpf(z) for z in t[2:]]
    e=mp.mpf(10)**-6
    A1,A2=coef(v1),coef(v2)
    for rep in range(2):
        v=mp.mpf(random.choice([v1,v2,random.uniform(v1,v2)])); A0=coef(v); Ap=coef(v+e); Am=coef(v-e)
        for (k,b),I in H.items():
            if random.random()>.25: continue
            f=(mp.sin,mp.cos) if b>=27 else (mp.cos,lambda t:-mp.sin(t))
            ph=mp.pi*(k+random.choice([0,1,random.random()]))/(2*NF); ph0=mp.pi*k/(2*NF)
            hat=lambda A,q: sum(m*A[b][m]*f[0](2*m*q) for m in range(1,34))
            val=[hat(A1,ph0),hat(A2,ph0),hat(A0,ph),(hat(Ap,ph)-hat(Am,ph))/(2*e),(hat(Ap,ph)+hat(Am,ph)-2*hat(A0,ph))/e**2,sum(2*m*m*A0[b][m]*f[1](2*m*ph) for m in range(1,34)),-sum(4*m**3*A0[b][m]*f[0](2*m*ph) for m in range(1,34))]
            for q in range(7):
                tot+=1; tol=mp.mpf(10)**-9 if q>=2 else mp.mpf(10)**-11
                if not (I[2*q]-tol<=val[q]<=I[2*q+1]+tol): bad+=1; print('BAD',v1,k,b,q,I[2*q],val[q],I[2*q+1])
                if q>=2: tight[q]=max(tight[q],float(I[2*q+1]-I[2*q]))
        for b,I in Mn.items():
            val=[A1[b][0],A2[b][0],A0[b][0],(Ap[b][0]-Am[b][0])/(2*e),(Ap[b][0]+Am[b][0]-2*A0[b][0])/e**2]
            for q in range(5):
                tot+=1
                if not (I[2*q]-mp.mpf(10)**-9<=val[q]<=I[2*q+1]+mp.mpf(10)**-9): bad+=1; print('BADM',v1,b,q)
    vc=(v1+v2)/2; mxr=[0,0]
    for which,(R,eta) in enumerate(((.3,mp.log(1.25)),(.02,mp.log(2)))):
        for t in range(500):
            d=R*mp.expj(random.uniform(0,6.2832))*random.choice([1,1,random.random()]); p=(random.uniform(0,6.2832)+1j*eta*random.choice([1,-1,random.uniform(-1,1)]))/2; r=bas(vc+d,p)
            for b in range(33):
                q=abs(r[b])/Sb[b][which]; mxr[which]=max(mxr[which],float(q)); tot+=1
                if q>1: bad+=1; print('BADS',vc,b,which,q)
    print('v-cell',v1,v2,' largest |basic|/bound on the two complex domains:',mxr)
print('tests',tot,'violations',bad,' largest widths of the enclosures (value,v,vv,phi,phiphi):',[round(t,4) for t in tight[2:]])
