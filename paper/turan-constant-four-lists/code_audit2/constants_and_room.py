# Curated by Paata Ivanisvili
# (1) Lemma 4.1: measure of X(A) for many positions of the t_s in [0,1] against 4*2^(-1/d)/A and (1-c0)*4/A.
# (2) Decimal constants of Sections 4-8. (3) The two numbers in Section 10. Evidence only.
import numpy as np, math
rng=np.random.default_rng(5)
def XA(t,b,A,G=200001):
    a=(np.arange(G)+.5)/G; s=np.zeros(G)
    for z in t: s+=np.log(np.maximum(1,np.abs(b-z)/np.maximum(np.abs(a-z),1e-300)))
    return np.mean(s>len(t)*math.log(A))
w=0; wb=0
for it in range(4000):
    d=int(rng.integers(1,40)); typ=rng.integers(0,4)
    if typ==0: t=rng.random(d)
    elif typ==1: t=np.where(rng.random(d)<rng.random(),rng.random(d)*.05,1-rng.random(d)*.05)
    elif typ==2: t=np.full(d,rng.random())+0j+1j*0
    else: t=(1-np.cos(np.pi*(np.arange(d)+.5)/d))/2*rng.uniform(.05,1); 
    t=np.abs(t); b=rng.choice([0,1,rng.random()]); A=10**rng.uniform(0.01,2.5); m=XA(t,b,A,20001)
    w=max(w,m/(4*2**(-1/d)/A)); wb=max(wb,m*A/4)
print('Lemma 4.1(a): largest |X(A)|/(4*2^(-1/d)/A) = %.4f;  (b): largest |X(A)|*A/4 = %.4f'%(w,wb))
# near-extremal: Chebyshev zeros on [0,L], b=1
for d in (5,20,80,320):
    best=max((XA((1-np.cos(np.pi*(np.arange(d)+.5)/d))/2*L,1.0,A)*A/4,L,A) for A in (8,20,60,200) for L in np.array([.5,.8,1,1.1])*4/A if L<1)
    print('  Chebyshev zeros at one end, d=%d: |X|*A/4 = %.4f (L=%.3f, A=%g); 2^(-1/d)=%.4f'%(d,*best,2**(-1/d)))
L=math.log
print('constants:', 0.0019*(3.58+L(1/0.0019))<=2/102, math.e**2/.0019<16**3, 0.136+0.1+math.e**.5/4<.65, (13/3*2*8/3)<=23.2, 2.5/L(2)+23.2<=26.9, 26.9*3.79<=102, L(44)<=3.79, 1+L(64)+L(400)<12,
 sum((math.e/(8*m))**m for m in range(1,60))<.371, math.exp(1/8)/.629<1.81, 64*math.pi*L(9)>=400, 32/(.999*.498)<=64.4, L(9)+2/math.e+1/math.e<=3.31, 16*math.pi*3.31<=166.5, 128.8*166.5<=21450, 21450+128.8*2/27<=21460, L(64)+2/math.e<=4.90, 8*math.pi/.4*4.9<=308, 64.4*4*math.pi/.4<=2024, 2024*(.4+308)/16<=39100, 39100<15**4, 4/math.e**.5<=2.43, 2.43*51**1.5<=886, math.e**2+16*math.e<=51, 2.5-2*math.pi/3>.4)
d=.2; print('log cot(pi d/4) = %.6f, log(4/d) = %.6f'%(L(1/math.tan(math.pi*d/4)),L(4/d)))
# Green function of two intervals [.2,.3],[.7,.8]: y=(x-.5)^2 maps E onto [.04,.09]; g_E(x) = g_{[.04,.09]}(y)/2
def g(x):
    y=(x-.5)**2; c=.065; h=.025; u=abs((y-c)/h); return 0 if u<=1 else L(u+math.sqrt(u*u-1))/2
print('max of the Green function on [0,1] = %.6f at x = %.3f'%max((g(x),x) for x in np.linspace(0,1,10001)))
