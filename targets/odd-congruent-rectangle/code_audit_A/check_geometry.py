# Curated by Paata Ivanisvili
# Random test of the two geometric statements in Section 6 (Steps 3 and 8); angles in units of 180 degrees; evidence only.
import random, cmath, math
random.seed(3)
def ang(a,b,c):   # angle at b between a and c
    return abs(cmath.phase((a-b)/(c-b)))/math.pi
n=n8=0; m3=9; m8=9
while n<400000:
    q,r,p=random.random(),random.random(),random.random()
    s3,s4=random.random()**2+1e-3,random.random()**2+1e-3; s5=s3+s4
    # V_z=0, side 3 along the real axis, counterclockwise
    Vz=0; Vq=s3; d=cmath.exp(1j*math.pi*(1-q)); Vr=Vq+s4*d; d*=cmath.exp(1j*math.pi*(1-r)); Vy=Vr+s5*d
    # convexity of Vz Vq Vr Vy: left turns at Vy and Vz
    def left(a,b,c): return ((b-a).conjugate()*(c-b)).imag>1e-9
    if not(left(Vr,Vy,Vz) and left(Vy,Vz,Vq) and left(Vz,Vq,Vr) and left(Vq,Vr,Vy)): continue
    b=(1-p)/2                                   # base angles of the triangle Vy Vp Vz
    z=ang(Vy,Vz,Vq)+b; y=ang(Vz,Vy,Vr)+b
    if z>=1 or y>=1: continue
    assert abs(p+q+r+y+z-3)<1e-9
    n+=1; m3=min(m3,z-y)
    if q+r<=1: n8+=1; m8=min(m8,z-(2-q-(p+r)/2))
print('pentagons',n,'min(z-y) =',m3,'; with q+r<=1:',n8,'min(z-2+q+(p+r)/2) =',m8)
