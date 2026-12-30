# Curated by Paata Ivanisvili
# Same configuration (fixed seed), growing mu: does V/(N^{3-d/2} phi(z0)^2) - prediction tend to 0 like N^{-1/2}?
import io,re,contextlib,numpy as np
src=open('t7_laplace_d4_d5.py').read(); exec(src[:src.index("for d,t,mu in (")])
pat=re.compile(r"N=\s*(\d+) \|b\|=(\S+)\s+V:\s*(\S+?)i\s+predicted:\s*(\S+?)i")
def cplx(s): return complex(s+'j')
for d,t in ((4,0.3),(5,0.4)):
    for mu in (3e3,3e4,3e5,3e6):
        rng=np.random.default_rng(21); buf=io.StringIO()
        with contextlib.redirect_stdout(buf): run(d,t,mu)
        out=[]
        for N,b,v,p in pat.findall(buf.getvalue()): out.append((float(N),abs(cplx(v)-cplx(p))))
        print("d=%d t=%.1f N=%8.0f  |difference| for |b|=0,0.6,1:"%(d,t,out[0][0]),["%.4f"%x[1] for x in out],"  times sqrt(N):",["%.2f"%(x[1]*np.sqrt(x[0])) for x in out])
