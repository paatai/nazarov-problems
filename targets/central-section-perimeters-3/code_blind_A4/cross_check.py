"""Floating-point cross-check of certificate_check.cpp (not used in the proof): F(w,X,Q;A) computed here directly from the formulas of Section 4 (kernels, operator J by FFT) is compared with
c0+c_ee Q_ee+c_ex Q_ex+c_22 Q_22+c_det det Q from the C++ program, at random points and for a test function A(phi)."""
import numpy as np, subprocess, sys
PI=np.pi; rng=np.random.default_rng(1); n=40; w=np.r_[rng.uniform(-.42,.21,n),1e-3,-2e-3]; X=np.r_[rng.uniform(0,2.8,n),2e-3,.5]; n=len(w)
np.savetxt('/tmp/n114c_points.txt',np.c_[w,X],fmt='%.17g'); out=subprocess.run([sys.argv[1],'certificate.txt','.003','1','0','0','1','/tmp/n114c_points.txt'],capture_output=True,text=True).stdout
D=np.array([[float(x) for x in l.split()] for l in out.splitlines() if len(l.split())==12]); assert len(D)==n
NP=128; phi=np.arange(NP)*PI/NP; c,s=np.cos(phi),np.sin(phi); A=np.cos(2*phi-.3)+.4*np.cos(4*phi+1)-.2*np.sin(6*phi); jj=np.abs(np.fft.fftfreq(NP,1/NP)); J=lambda h: np.fft.ifft(np.fft.fft(h)*jj).real/(2*PI)
cert=[(l.split()[0],int(l.split()[1]),int(l.split()[2]),float(l.split()[3])) for l in open('certificate.txt') if l[0]!='#']
def F(w,X,Qee,Qex,Q22):
    rho=1+w; x=np.sqrt(X); q=x*c; p=-x*s; Z=1+q*q; det=Qee*Q22-Qex**2; Qtt=Qee*c*c+2*Qex*c*s+Q22*s*s; Quu=Qee*s*s-2*Qex*c*s+Q22*c*c; Qtu=-Qee*c*s+Qex*(c*c-s*s)+Q22*c*s
    pair=lambda h: h.mean()*w+(J(h)*A).sum()*2*PI/NP; m=lambda i:(w**i,(i*w**(i-1) if i else 0.)*rho)
    dd=1+X-Qee-(1+X)*Q22+det
    Phi=lambda F_,Fy,FX: Fy*X+2*FX*(X+X*X-X*Qee)+F_*(2+X-Qee-Q22); Psi=lambda F_,Fy,FX: (2*F_+2*X*FX)*dd-F_*X+Fy*X*(1-Q22)
    tot=pair(-rho*(Z**.5-Z**-1.5*det+3*p*p*Qtt*Z**-2.5)); g=w+w*w; gy=(1+2*w)*rho; tot+=Phi(g,gy,0)+Psi(-g/2,-gy/2,0)
    for nm,i,k,co in cert:
        a,a1=m(i)
        if nm=='lam1': t=pair(rho*Z**.5)-w
        elif nm=='fs':
            a2=((i*(i-1)*w**(i-2) if i>1 else 0.)*rho+(i*w**(i-1) if i else 0.))*rho; kf=2*a*(-Z+Z*Quu+(1+p*p)*Qtt-2*q*p*Qtu-det)+a2*q*q*p*p+4*a1*q*p*(q*p-Qtu)-a1*q*q*(1+p*p-Quu)+2*a*q*q; b,b1=m(i+1); t=a*X*(rho*(1-Q22)+w)-pair(kf)+Psi(-b,-b1,0)
        elif nm in 'GH':
            tt=q*q/Z
            if nm=='G': G=q*tt**k; Gq=tt**k*(1+2*k/Z); Gp=0*q
            else: r=k+1; G=q*p*p*Z**-r; Gq=p*p*(Z**-r-2*r*q*q*Z**(-r-1.)); Gp=2*q*p*Z**-r
            t=pair(a1*G*q+a*Gq*(Z-Qtt)+a*Gp*(q*p-Qtu))
        elif nm=='kd': b,b1=m(i+2); t=Phi(-b,-b1,0)+Psi(b/2,b1/2,0)
        elif nm=='kc': b,b1=m(i+2); t=Phi(-b,-b1,0)
        else: u=X/(1+X); tr=(a*u**k,a1*u**k,a*k*u**(k-1)/(1+X)**2); t=Phi(*tr) if nm=='Phi' else Psi(*tr)
        tot+=co*t
    return tot
e=0
for r in D:
    Qee,Qex,Q22=rng.normal(size=3); co=r[2::2]+r[3::2]; v=co@np.array([1,Qee,Qex,Q22,Qee*Q22-Qex**2]); u=F(r[0],r[1],Qee,Qex,Q22); e=max(e,abs(u-v)/(1+abs(u)))
print('points',len(D),'largest relative difference between the two implementations: %.1e'%e)
