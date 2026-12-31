# Curated by Paata Ivanisvili
# complete verification of a certificate file: python3 verify_all.py certificate.json k0 part[=all]
import sys,time,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from v1 import *
import v2,v3
fn=sys.argv[1]; k0=Fr(sys.argv[2]); part=sys.argv[3] if len(sys.argv)>3 else 'all'; ctx.prec=360
T=load(fn); t=time.time(); na=algebra(T); im={e[1] for x in T for e in x[:3]}; assert im<= {Fr(0),k0,-k0}; print("terms %d; exact check of (E1),(E2),(E3): OK (%d unordered triples of exponents, side conditions at exponents %s)"%(len(T),na[0],na[1]),flush=True)
F=Form(T); print("different exponents %d, max|lam| %.2e"%(F.n,max(abs(complex(float(x[3][0]),float(x[3][1]))) for x in T)),flush=True)
E0=float(sys.argv[4]) if len(sys.argv)>4 else 4e-7; t1=float(sys.argv[5]) if len(sys.argv)>5 else 100.
if part in ('all','1'):
    r=region1(F,30,E0,verbose=False); assert all(r.values()) and sorted(r)==list(range(45)),r; print("region (i): E_n(eta) >= %.1e eta^2/|z| for n=0..44, |z|<=30, and E_1(0)>0: VERIFIED (%.0fs)"%(E0,time.time()-t),flush=True)
if part in ('all','0'):
    r=v2.region0(F,29.0,float(np.exp(10.1)),1.5*E0); assert r is not None; print("n=0, 29<=eta<=exp(10.1): G >= %.1e: VERIFIED, smallest certified G-e0 %.2e, %d intervals (%.0fs)"%(1.5*E0,r[0],r[1],time.time()-t),flush=True)
if part in ('all','3'):
    per=2*np.pi/float(k0); w=v3.omega(F,T,t1-per-1e-6); print("region (iii): omega(exp(t1-2pi/k0)) = %.2e, need 2 omega <= E0/2 = %.1e : %s"%(w,E0/2,"VERIFIED" if 2*w<=E0/2 else "FAILED"),flush=True); assert 2*w<=E0/2
if part in ('all','2'):
    r=v2.region2(F,3.40,t1,1.5*E0); assert r is not None; print("region (ii): G >= %.1e sin(theta) for 3.40<=log|z|<=%.1f, y>=8 (all theta<=pi/2 for log|z|>=10): VERIFIED; smallest certified G-e0 = %.2e, cells %d (%.0fs)"%(1.5*E0,t1,r[0],r[1],time.time()-t),flush=True)
