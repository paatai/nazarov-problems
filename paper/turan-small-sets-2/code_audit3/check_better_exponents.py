# Curated by Paata Ivanisvili
# Paper audit 3, addition A3 (Remark 5.2). Own program, written from the text of the remark.
# Part 1: all numerical inequalities of the remark on a grid of the parameters (n, |E|, tau) that is dense near the extreme cases |E| = v^4, tau = v^6, v = 1/16.
# Part 2: the three expectations for random unions E of intervals, computed exactly in sigma (Fraction): E#J_sigma <= 2+4N|E|/r for N >= 8n (also N = 8n, 8n+1),
#         E|E n V^+-| <= 4 l |E|/r; the outermost lattice points lie in V^+-; and the measure of the good sigma is positive.
from fractions import Fraction as Fr
import math, random
random.seed(3); C24=2.0**-24; worst={}
def rec(name,q):                                       # q = left side / right side, must be <= 1
    assert q<=1+1e-12,(name,q); worst[name]=max(worst.get(name,0),q)
cnt=0
for _ in range(400000):
    n=int(math.exp(random.uniform(math.log(2),math.log(1e9)))); lo=2/(math.pi**2*n*n)
    if lo>=C24: continue
    mode=random.randrange(4); E=math.exp(random.uniform(math.log(lo),math.log(C24))) if mode!=1 else C24*(1-1e-9); E=max(E,lo*(1+1e-9))
    tau=0.0 if mode==0 and random.random()<.1 else (C24*(1-1e-12) if mode==2 else (E**1.5*random.uniform(.5,1.5) if mode==3 else math.exp(random.uniform(math.log(1e-40),math.log(C24))))); tau=min(tau,C24)
    v=max(E**.25,tau**(1/6)); r=v*v; Q=n*tau/(E*v**3); N=max(8*n,math.ceil(Q)); l=8*n*r/N; al=32*E/r; LamE=n*tau/E; cnt+=1
    rec('v <= 1/16',16*v); rec('l <= r',l/r); rec('sqrt(alpha) <= 6v',math.sqrt(al)/(6*v)); rec('alpha <= 1/8',8*al)
    a3=LamE/E*l*al/(n-1)                               # Lambda l alpha/(n-1), Lambda = n tau/|E|^2
    if tau>0: rec('identity Lambda l alpha/(n-1) = 256 n Lambda|E|/((n-1)N)',abs(a3/(256*n*LamE/((n-1)*N))-1)*1e9); rec('cube root <= 8v',a3**(1/3)/(8*v))
    u=max(math.sqrt(al),a3**(1/3)); rec('u <= 1/2',2*u); rec('7.2 u (n-1) <= 58 v n',7.2*u*(n-1)/(58*v*n))
    rec('N <= 9n+n tau/(|E|v^3)',N/(9*n+Q)); rec('N <= 10n/|E|',N*E/(10*n)); rec('N|E|/r <= 9n|E|/v^2+n tau/v^5',(N*E/r)/(9*n*E/v**2+n*tau/v**5)); rec('N|E|/r <= 2nv',N*E/r/(2*n*v))
    rec('2(8+16N|E|/r) <= 16+64nv',2*(8+16*N*E/r)/(16+64*n*v)); rec('|E|^(-1/2) <= pi n/sqrt2',E**-.5/(math.pi*n/math.sqrt(2)))
print('Part 1: %d parameter triples; largest quotient left/right:'%cnt)
for k,q in worst.items(): print('   %-62s %.6f'%(k,q if 'identity' not in k else q*1e-9))
def meas(iv):
    iv=sorted(iv); s=Fr(0); e=None
    for a,b in iv:
        if b<=a: continue
        if e is None or a>e: s+=b-a; e=b
        elif b>e: s+=b-e; e=b
    return s
def inter(A,B): return [(max(a,c),min(b,d)) for a,b in A for c,d in B if min(b,d)>max(a,c)]
S0,S1=Fr(3,4),Fr(1); q1=q2=Fr(0); gmin=Fr(1); tests=0
for t in range(120):
    n=random.randint(1,5); N=random.choice((8*n,8*n+1,8*n+2,12*n,16*n,random.randint(8*n,40*n))); s=Fr(1,2); r=Fr(random.randint(20,250),1000); K=random.randint(1,6)
    kind=random.randrange(3); E=[]
    for _ in range(K):
        L=r*Fr(random.randint(1,60),1000*K); c=s+random.choice((1,-1))*r*(Fr(random.randint(0,1000),1000) if kind==0 else (Fr(random.randint(740,1000),1000) if kind==1 else Fr(random.randint(1,N),N)*Fr(random.randint(750,1000),1000)))
        E.append((c-L/2,c+L/2))
    mE=meas(E); sig=[]                                  # for each k: {sigma in [3/4,1]: s+r sigma k/N in E or s-r sigma k/N in E}
    for k in range(1,N+1):
        c=r*Fr(k,N); iv=[((a-s)/c,(b-s)/c) for a,b in E]+[((s-b)/c,(s-a)/c) for a,b in E]; sig.append(inter(iv,[(S0,S1)]))
    EJ=4*sum(meas(iv) for iv in sig); xi=mE/r; assert EJ<=2+4*N*xi; q1=max(q1,EJ/(2+4*N*xi)); l=8*n*r/N; assert l<=r
    # E|E n V+| = 4 int_E |{sigma: (y-s)/r <= sigma <= (y-s+l)/r}| dy : integrate the piecewise linear function exactly by breakpoints
    def expV(sgn):
        tot=Fr(0)
        for a,b in union_list(E):
            f=lambda y:max(Fr(0),min(S1,(sgn*(y-s)+l)/r)-max(S0,sgn*(y-s)/r)); br=sorted({a,b}|{p for q in (S0,S1) for p in (s+sgn*r*q,s+sgn*(r*q-l)) if a<p<b})
            tot+=sum((f(u)+f(w))/2*(w-u) for u,w in zip(br,br[1:]))
        return 4*tot
    def union_list(E):
        out=[]
        for a,b in sorted(E):
            if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
            else: out.append([a,b])
        return [tuple(u) for u in out]
    for sgn in (1,-1):
        e=expV(sgn); assert e<=4*l*mE/r; q2=max(q2,e/(4*l*mE/r))
    al=32*mE/r; good=0; G=400
    for g in range(G):                                 # grid of sigma: all three events avoided, and position of the outermost points
        sg=S0+Fr(2*g+1,8*G); J=[k for k in range(1,N+1) if any(a<=sg<=b for a,b in sig[k-1])]; Vp=(s+r*sg-l,s+r*sg); Vm=(s-r*sg,s-r*sg+l); assert s-r<=Vp[0] and Vp[1]<=s+r and s-r<=Vm[0] and Vm[1]<=s+r
        for k in range(max(1,N-8*n+3),N+1): assert Vp[0]<=s+r*sg*k/N<=Vp[1] and Vm[0]<=s-r*sg*k/N<=Vm[1]
        if len(J)<=8+16*N*mE/r and all(meas(inter(E,[V]))<=al*l for V in (Vp,Vm)): good+=1
    gmin=min(gmin,Fr(good,G)); assert good>=G/2-2; tests+=1
print('Part 2: %d configurations (n <= 5, 8n <= N <= 40n): largest E#J/(2+4N|E|/r) = %.4f, largest E|E n V|/(4l|E|/r) = %.4f, smallest share of good sigma = %.3f (>= 1/2 proved)'%(tests,q1,q2,gmin))
