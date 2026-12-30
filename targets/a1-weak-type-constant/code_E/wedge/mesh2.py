# Curated by Paata Ivanisvili
# grid with step about a*sqrt(r), r = distance to the corner region: python3 mesh2.py a hc C0 c B Bh [mult r0 r1]: steps are powers of 2 (h while r >= (h/a)^2/2); optional: divide the step by mult for r0<r<r1
import sys,math
a,hc,C0,c,B=[float(v) for v in sys.argv[1:6]]; mult,r0,r1=([float(v) for v in sys.argv[6:9]] if len(sys.argv)>8 else [1,0,0])
x=0.0; seg=[]
def add(end,h):
    global x
    n=max(0,round((end-x)/h)); 
    if n: x+=n*h; seg.append((x,h))
h=2.0**round(math.log2(a*math.sqrt(C0)))
pts=[]
while h>hc:
    r=(h/a)**2/2; pts.append((C0-r,h)); h/=2
for e,h in pts:
    if e<=x+1e-12: continue
    if mult>1:
        for lo,hi in [(C0-r1,C0-r0)]:
            if lo>x and lo<e: add(math.floor(lo/h)*h,h)
            if x>=lo-h and x<hi: add(min(e,math.ceil(hi/h)*h),h/mult)
    e2=x+math.floor((e-x)/h+1e-9)*h; add(e2,h)
add(c,hc); seg[-1]=(c,hc); x=c; h=hc; add(c+8*hc,hc)
while h<0.25:
    h*=2; n=8 if h<0.125 else (6 if h<0.25 else max(1,int((B-x-2*h)/h))); add(x+n*h,h)
while h>hc: h/=2; add(x+(2*h if h>hc else h),h)
print(" ".join(f"{p:.12g} {q:.12g}" for p,q in seg))
