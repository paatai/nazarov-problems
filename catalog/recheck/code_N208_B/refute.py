import mpmath as mp, re
mp.mp.dps=50
w=mp.mpf(29)/32
Phi=lambda t: mp.erfc(-t/mp.sqrt(2))/2
phi=lambda t: mp.exp(-t*t/2)/mp.sqrt(2*mp.pi)
def Pinv(q): return -mp.sqrt(2)*mp.erfinv(1-2*q) if q>mp.mpf(10)**-20 else mp.findroot(lambda t: mp.log(mp.erfc(-t/mp.sqrt(2))/2)-mp.log(q),-mp.sqrt(2*mp.log(1/q)))
I=lambda q: mp.mpf(0) if q in(0,1) else phi(Pinv(q))
I0=I(1/(2*w))
J=lambda x: I((1-x)/w)/(2*I0)
L=lambda x: mp.mpf(0) if x==0 else x*mp.sqrt(mp.log(1/x)/mp.log(2))
s2=mp.sqrt(2)
Q=lambda x: mp.mpf(2)/3*x*(1-x)*(4*s2-3+4*(3-2*s2)*x)
def B(x):
    x=mp.mpf(x)
    return L(x) if x<=.25 else Q(x) if x<=.5 else J(x)
# 1. exhaustive minima versus B_w
mn=mp.mpf(10); bad=0; n=None
for line in open('exhaust.out'):
    if line.startswith('n='): n=line.strip()
    m=re.match(r'\s+k=\s*(\d+) \|A\|=([\d.]+) min E sqrt h_A=([\d.]+)',line)
    if m:
        a=float(m.group(2)); v=mp.mpf(m.group(3)); d=v-B(a)
        if d< -1e-9: bad+=1; print("VIOLATION",n,a,v,B(a))
        if 0<a<1 and d<1e-9: print("  equality",n,"|A| =",a)
        if a==.5: print("  ",n,"|A|=1/2: min E sqrt h_A =",v)
print("violations of E sqrt h_A >= B_w(|A|) for n<=5:",bad)
# 2. Hamming balls {|x|<=k}: E sqrt h = C(n,k) 2^-n sqrt(n-k)
bad=0; best=mp.mpf(10); 
mp.mp.dps=30
for n in list(range(1,60))+[100,200,400,1000]:
    N=mp.mpf(2)**n; cum=0
    for k in range(0,n):
        c=mp.binomial(n,k); cum+=c; a=cum/N
        if n>60 and (a<mp.mpf(10)**-25 or 1-a<mp.mpf(10)**-25): continue
        v=c/N*mp.sqrt(n-k); b=B(a) if a<1 else 0
        if v<b-mp.mpf(10)**-20: bad+=1; print("VIOLATION ball",n,k)
        if b>0 and v/b<best and not (k==0): best=v/b; arg=(n,k,float(a))
print("Hamming balls: violations",bad,"smallest ratio E sqrt h / B_w (k>=1)",mp.nstr(best,8),arg)
# 3. limit of balls: B_w(x) <= sqrt2 I(x) is necessary
wr=max((B(1-mp.mpf(10)**(-mp.mpf(j)/20))/(s2*I(mp.mpf(10)**(-mp.mpf(j)/20))),j) for j in range(7,400))
print("max of B_w/(sqrt2 I) on [1/2,1):",mp.nstr(wr[0],10),"at 1-|A| = 10^-%g"%(wr[1]/20))
print("limit ratio as |A|->1:",mp.nstr(s2/(2*w*I0)/2,10))
