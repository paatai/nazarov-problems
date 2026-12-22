# Section 4.7: the part |y|<=sqrt(h) of the cross, and |y|>=sqrt(h) on the curve U_x=0 (complement of cross_check.py). Evidence only.
import numpy as np
exec(open('cross_check.py').read().split("R=12.0")[0]); R=12.0
for kap in (1e-3,1e-4,1e-6):
  for h in (1.0,2.0,3.0):
    n,beta,grad=setup(kap,h); bad1=bad2=0; lo=9
    # 10 kappa <= |y| <= sqrt(h): U_y != 0 (points towards the real axis) on the whole width of the cross
    for y in np.linspace(10*kap,np.sqrt(h),400):
        for s in (1,-1):
            x=np.linspace(-1,1,801)*min(R,beta/y); Uy=s*grad(x+1j*s*y)[1]; bad1+=np.sum(Uy>=0); lo=min(lo,np.min(-Uy)/y)
    # |y|>=sqrt(h): where |U_x| is small, sgn(y)U_y<0
    for y in np.linspace(np.sqrt(h),R,1500):
        for s in (1,-1):
            xb=beta/y; f=lambda x:float(grad(x+1j*s*y)[0])
            if f(-xb)*f(xb)>=0: bad2+=1; continue
            x=brentq(f,-xb,xb,xtol=1e-15); bad2+= s*float(grad(x+1j*s*y)[1])>=0
    print(f"kappa={kap:g} h={h}: |y|<sqrt h: wrong signs {bad1}, min(-sgn(y)U_y/|y|)={lo:.3f};  |y|>=sqrt h: wrong {bad2}")
