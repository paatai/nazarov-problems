# Independent floating-point check of Proposition 4.4: all inequalities on dense grids, coded from the text of Section 4 (not from the paper's program).
import json,numpy as np
from math import factorial,comb,pi,sqrt,log,exp
C=json.load(open('../code/dimension_four.json'))['cells']; n=4
e=lambda p: factorial(p)/(2**p*factorial(p//2)*factorial(p//2+1)); bp=lambda p:1/(comb(n+p-1,p)*e(p)); M4=3*pi/(2*sqrt(10)); l2,l4=1/9,1/25
worst=9; cnt=0
for i,q in enumerate(C,1):
    t0,t1=map(float,q['tau']); r0=sqrt(t0/2); R1=sqrt(5*t1/2); x=np.unique(np.concatenate([np.linspace(r0,R1,200001),1+np.linspace(-1e-3,1e-3,2001)]))
    H=lambda name:(x**4*(t0/t1*bp(2)-(x/R1)**2) if name=='2-' else x**4*((x/R1)**int(name[:-1])-bp(int(name[:-1]))))
    def slack(f,m0,c): 
        assert all(float(z)>=0 for z in c['eta'].values()); return (m0+float(c['m1'])*(x**3-1)+sum(float(z)*H(k) for k,z in c['eta'].items())-f).min()
    if 'empty' in q: s=slack(0*x,-1,q['empty']); cnt+=1; worst=min(worst,s); print(i,'empty, slack %.2e'%s); continue
    w0=lambda y:sqrt(r0)*(np.sqrt(y*(y+r0))-r0*np.log(np.sqrt(y)+np.sqrt(y+r0))); w=w0(x)-w0(1.0); c,k,c1,k1=[float(q[z]) for z in ('c','k','c1','k1')]
    U=l4*(x**3-1)**2+(l2-l4)*(x**3-1-c1*(x**6-1)-k1)**2
    N,us,Bs=1+float(q['v']['m0']),float(q['U']['m0']),float(q['omega']['m0'])
    S=[slack(x**4-1,N-1,q['v']),slack(U,us,q['U']),slack(-w,Bs,q['omega'])]; a=M4*min(1,N/sqrt(t0)); Cs=(1+2*a+3*a*a+4*a**3)/4; T=.75*log(N)+Cs*us; cs=T/(exp(T)-1)
    first=i==1; l=w-sqrt(r0/(r0+1))/3*(x**3-1) if first else w
    F=cs*(24*(w*w+Bs*l)-16*(w-c*(x**6-1)-k)**2)-Cs*U-.75*(x**4-1)+(x**3-1); cnt+=4
    if first: z=(F-.5*(x-1)**2)[np.abs(x-1)>1e-4]/((x-1)**2)[np.abs(x-1)>1e-4]; S.append(z.min()); print('cell 1: c,c1',c,c1,'k,k1',k,k1,'N,u,B',N,us,Bs,'v-certificate',q['v'],' min of (F_1-(x-1)^2/2)/(x-1)^2: %.4f'%z.min())
    else: m=-float(q['F']['m0']); S.append(slack(-F,-m,q['F'])); assert m>.0006
    worst=min(worst,min(S))
print('inequalities:',cnt,' smallest slack on the grids: %.2e'%worst,' cells',len(C),' cover [1,2]:',C[0]['tau'][0],C[-1]['tau'][1],all(C[j]['tau'][1]==C[j+1]['tau'][0] for j in range(len(C)-1)))
print('M_4 =',M4,' b_2..b_40 =',[round(bp(p),6) for p in (2,6,8,12,20,40)],' names used:',sorted({k for q in C for f in ('v','U','omega','F','empty') if f in q for k in q[f]['eta']}))
