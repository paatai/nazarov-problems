"""Independent re-evaluation of the stored optimal polynomials (Horner evaluation, midpoint rule in r^2 and theta, no FFT)."""
import json, numpy as np
for deg in (5,10,20,90):
    B=json.load(open("polymin_%d.json"%deg)); eps=np.deg2rad(deg)
    for n in ("8","64"):
        v,c=B[n]; a=np.array([x+1j*y for x,y in c]); M=700; N=6000
        r=np.sqrt((np.arange(M)+0.5)/M); e=np.exp(2j*np.pi*(np.arange(N)+0.37)/N); S=T=0.0
        for ri in r:
            z=ri*e; f=np.zeros(N,complex)
            for ak in a[::-1]: f=(f+ak)*z
            m=abs(f); T+=m.sum(); S+=m[abs(np.angle(f))<eps].sum()
        print("eps=%d n=%s stored %.6f  recomputed %.6f  /(eps/pi) = %.4f"%(deg,n,v,S/T,S/T/(eps/np.pi)),flush=True)
