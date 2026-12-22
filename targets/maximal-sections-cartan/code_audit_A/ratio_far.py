# Curated by Paata Ivanisvili
# Exact invariant bodies, near and far from the ball (evidence only).  E = int (P_K - M_K) dsigma, U = -l_m(M_K - A_K).  If P_K = c_2 and M_K = c_1, then E = U = c_2 - c_1 (Theorem 2),
# so a counterexample in the class needs U/E = 1.  Section 7 of constructor_A.md: near the ball U/E <= Theta_m + o(1).  Here U/E is computed for given bodies and then maximized by a random search over
# h_K = 1 + sum_{j<=6} b_j s^j with radii of curvature >= rmin.   F(cos a u + sin a w) = c^3 a0 + c^2 s a1 + c s^2 a2 + s^3 a3 on each fibre, so the fibre maxima and sections are found by Newton's method.
import sys, time, numpy as np
from math import pi
from bodies import Sphere, ell_geg, sph
from scipy.special import eval_gegenbauer
TT=np.linspace(-1,1,20001); tg=np.linspace(1e-3,pi/3-1e-3,300)
class Class:
    def __init__(s,m,cf,N):
        s.m=m; s.n=3*m+1; s.SP=Sphere(m,*cf); s.N=N; s.sv=np.cos(pi*(np.arange(N)+.5)/(2*N)); L=m/2; B=np.array([eval_gegenbauer(2*i,L,s.sv) for i in range(N)]).T; s.nr=abs(B).max(0); s.Bi=np.linalg.inv(B/s.nr)
        s.el=np.array([float(ell_geg(m,i)) for i in range(N)])/s.nr; s.co=[]; s.w=s.SP.w
        for x in s.sv:
            t=np.arccos(x)/3; ang=[0.4,1.0,1.7,2.5]; M=np.array([[np.cos(a)**3,np.cos(a)**2*np.sin(a),np.cos(a)*np.sin(a)**2,np.sin(a)**3] for a in ang]); s.co.append(np.linalg.solve(M,np.array([s.SP.F(t,a)*np.ones_like(s.w) for a in ang])))
    def radii(s,c):
        P=np.polynomial.Polynomial(c); P1=P.deriv(); P2=P1.deriv(); x=np.cos(3*tg); y=np.sin(3*tg); h=P(x); h1=-3*y*P1(x); h2=9*y*y*P2(x)-9*x*P1(x); r=[h+h2]+[h+h1/np.tan(tg-k*pi/3) for k in range(3)]
        return min(v.min() for v in r),max(v.max() for v in r)
    def table(s,c):
        P=np.polynomial.Polynomial(c); P1=P.deriv(); D=200; al=np.linspace(0,pi/3,1201); a=np.zeros(1201); b=np.full(1201,pi/3); h=lambda t:P(np.cos(3*t)); h1=lambda t:-3*np.sin(3*t)*P1(np.cos(3*t))
        for _ in range(45):
            q=(a+b)/2; g=q+np.arctan2(h1(q),h(q))-al; a=np.where(g<0,q,a); b=np.where(g<0,b,q)
        from scipy.interpolate import CubicSpline
        cs=CubicSpline(al,np.hypot(h(q),h1(q)),bc_type='clamped'); th=np.arccos(TT)/3; R=cs(th); sn=np.sin(3*th); R1=np.where(sn>1e-6,-cs(th,1)/(3*np.maximum(sn,1e-6)),0); R1[0]=R1[1]; R1[-1]=R1[-2]; return R,R1
    def ratio(s,c):
        R,R1=s.table(c); n=s.n; kap=sph(n-1); PK=[];MK=[];AK=[]
        for a0,a1,a2,a3 in s.co:
            def rf(al):
                C,S=np.cos(al),np.sin(al); F=C*C*C*a0+C*C*S*a1+C*S*S*a2+S*S*S*a3; dF=-3*C*C*S*a0+(C*C*C-2*C*S*S)*a1+(2*C*C*S-S*S*S)*a2+3*S*S*C*a3; r=np.interp(F,TT,R); return r,np.interp(F,TT,R1)*dF,C,S
            al=np.full(s.w.size,pi/2)                                 # max of rho sin(al): zero of g = rho' sin + rho cos
            lo=np.full(s.w.size,0.02); hi=np.full(s.w.size,pi-0.02)
            for _ in range(12):
                r,dr,C,S=rf(al); g=dr*S+r*C; lo=np.where(g>0,al,lo); hi=np.where(g>0,hi,al); al=(lo+hi)/2
            for _ in range(4):                                            # secant steps with a numerical derivative
                e=1e-3; r,dr,C,S=rf(al); g=dr*S+r*C; r2,d2,C2,S2=rf(al+e); g2=d2*S2+r2*C2; al=al-np.clip(g*e/np.where(g2-g<0,g2-g,-1e-3),-1e-3,1e-3)
            r,_,C,S=rf(al); PK.append(kap/n*(s.w*(r*S)**n).sum())
            def A(t,al):
                for _ in range(25):
                    r,dr,C,S=rf(al); st=np.clip(-(r*C-t)/(dr*C-r*S),-.2,.2); al=al+st
                    if abs(st).max()<1e-11: break
                r,_,C,S=rf(al); return kap/n*(s.w*(r*S)**n).sum(),al
            x0=np.full(s.w.size,pi/2); f0,x0=A(0.0,x0); t=0.0; x=x0; d=0.02
            for _ in range(8):
                fm,_=A(t-d,x); fc,x=A(t,x); fp,_=A(t+d,x); st=np.clip(-(fp-fm)/2/min(fp-2*fc+fm,-1e-12)*d,-.15,.15); t+=st
                if abs(st)<1e-7: break
            fc,x=A(t,x); MK.append(max(fc,f0)); AK.append(f0)
        PK,MK,AK=map(np.array,(PK,MK,AK)); e=(s.Bi@(PK-MK))/s.nr; E=e[0]; q=s.Bi@(MK-AK); U=-(s.el*q).sum(); z=(s.el*(s.Bi@(PK-AK))).sum(); return U/E,E,U,z,(PK-MK).min(),(PK-MK).max()
if __name__=='__main__':
    m=int(sys.argv[1]); tm=float(sys.argv[2]); rng=np.random.default_rng(3); cf={1:((22,16,16,2),14),2:((18,12,12,8),13),4:((16,12,12,8),12),8:((16,11,11,7),12)}[m]; K=Class(m,*cf); print('m=%d, (m+2)/(3m+4) = %.4f'%(m,(m+2)/(3*m+4)))
    for c in ([1,.001],[1,.01],[1,.03],[1,.06],[1,.09],[1,.05,0,-.02],[1,.02,.0,.02],[1,.03,.03],[1,.03,-.03],[1,0,.03]):
        mn,mx=K.radii(c)
        if mn>0.01: r=K.ratio(c); print('  h: %-20s radii %.2f..%.2f U/E = %.4f, E = %.2e, l_m(P-A) = %.0e, P-M in [%.1e,%.1e]'%(c,mn,mx,r[0],r[1],r[3],r[4],r[5]),flush=True)
    cs={1:((14,10,10,2),9),2:((12,8,8,6),9),4:((11,8,8,6),9),8:((11,8,8,6),9)}[m]; K=Class(m,*cs)          # coarser grid for the search
    for rmin in (0.7,0.3,0.05):
        t0=time.time(); best=-1; bc=None; cnt=0
        while time.time()-t0<tm:
            if bc is None or rng.random()<0.15: c=np.concatenate([[1.0],rng.normal(size=6)*np.array([.06,.03,.04,.02,.02,.01])*rng.uniform(.2,1.5)])
            else: c=bc.copy(); c[1:]+=rng.normal(size=6)*np.array([.02,.01,.02,.01,.01,.01])*rng.uniform(.05,1)
            if K.radii(c)[0]<rmin: continue
            try: r=K.ratio(c)
            except Exception: continue
            cnt+=1
            if r[1]>1e-6 and abs(r[3])<2e-2*r[1] and r[0]>best: best=r[0]; bc=c; rb=r
        print('  search, radii of curvature >= %.2f: %d bodies, largest U/E = %.4f at h = %s (E = %.1e, l_m(P-A) = %.0e, radii %.2f..%.2f)'%(rmin,cnt,best,np.round(bc,4).tolist(),rb[1],rb[3],*K.radii(bc)),flush=True)
