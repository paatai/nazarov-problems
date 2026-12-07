"""Scan: lattice with the real axis as a ridge (zeros at sqrt(pi)(k+i(j+1/2))), one zero added on R.
For each real saddle with vertical descent (w>1), trace the upper descending separatrix."""
import numpy as np, sys
from lattice_model import Model, SP
c = 0.5j*SP
def analyse(add, remove=(), R=3.2, verbose=True):
    m = Model(c=c, add=add, remove=remove)
    cps = m.critical_points(R)
    zeros = m.zeros_near(R+4)
    maxima = [p[0] for p in cps if p[1]=='max']
    saddles = [p[0] for p in cps if p[1]=='saddle']
    out = []
    for (s, typ, w) in cps:
        if typ!='saddle' or abs(s.imag)>1e-7: continue
        d, a = m.directions(s)
        if abs(d.imag) < abs(d.real):  # descending direction horizontal -> not our type
            continue
        z0 = s + 1e-4*(d if d.imag>0 else -d)
        hit, zend, path = m.trace(z0, sign=-1, zeros=zeros, saddles=[q for q in saddles if abs(q-s)>1e-6], smax=40)
        out.append((s, w, hit, zend))
        if verbose:
            print("  real saddle s=%.5f w=%.4f  upper desc sep ->" % (s.real, w.real), hit, " end=%.4f%+.4fi" % (zend.real, zend.imag))
    if verbose:
        rc = sorted([(p[0].real, p[1], abs(p[2])) for p in cps if abs(p[0].imag)<1e-7])
        print("  real critical points:", [(round(x,4), t, round(ww,3)) for x,t,ww in rc])
    return out
if __name__=="__main__":
    for t in [0.5, 0.4, 0.3, 0.2, 0.1]:
        a0 = t*SP
        print("add zero at %.4f (t=%.2f)" % (a0, t))
        analyse([a0])
