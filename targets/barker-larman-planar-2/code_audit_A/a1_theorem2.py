"""Curated by Paata Ivanisvili
Hostile audit A, N116.  Independent test of Theorem 2 by pure geometry.

The body is given by a dense closed curve x(u) = (1+iR(u))e^{iu}.  Chords of the tangent lines are found by solving
<x(u), e_v> = 1 with a bracketing root finder (no use of the formula theta + 2 arctan R(theta) = v), and the radial
function is computed separately by solving arg x(u) = phi.  D[R] is computed from its definition.
"""
import numpy as np
from scipy.optimize import brentq
rng = np.random.default_rng(20261221)

def make_R(deg=7, size=0.08):
    # pi-periodic trigonometric polynomial: frequencies 2,4,...,2*deg ; scaled so that |R-1|,|R'|,|R''| <= size
    a = rng.normal(size=deg+1); b = rng.normal(size=deg+1); m = 2*np.arange(deg+1)
    a /= (1.0+m)**2; b /= (1.0+m)**2
    t = np.linspace(0, np.pi, 4001)
    f0 = lambda t: sum(a[k]*np.cos(m[k]*t)+b[k]*np.sin(m[k]*t) for k in range(deg+1))
    f1 = lambda t: sum(m[k]*(-a[k]*np.sin(m[k]*t)+b[k]*np.cos(m[k]*t)) for k in range(deg+1))
    f2 = lambda t: sum(-m[k]**2*(a[k]*np.cos(m[k]*t)+b[k]*np.sin(m[k]*t)) for k in range(deg+1))
    s = size/max(abs(f0(t)).max(), abs(f1(t)).max(), abs(f2(t)).max())
    return (lambda t: 1+s*f0(t)), (lambda t: s*f1(t)), (lambda t: s*f2(t))

def curve(R):
    return lambda u: (1+1j*R(u))*np.exp(1j*u)

def chord(xc, v):
    """length and both signed endpoints s (point = (1+is)e^{iv}) of the chord on the tangent line at angle v"""
    F = lambda u: (xc(u)*np.exp(-1j*v)).real-1.0
    us = v+np.linspace(-np.pi, np.pi, 721)
    vals = np.array([F(u) for u in us])
    roots = []
    for i in range(720):
        if vals[i] == 0: roots.append(us[i])
        elif vals[i]*vals[i+1] < 0: roots.append(brentq(F, us[i], us[i+1], xtol=1e-15, rtol=1e-15))
    s = [(xc(u)*np.exp(-1j*v)).imag for u in roots]
    return roots, s

worst = dict(formula=0, nroots=0, sp=0, sm=0, conv=9, rad=0, rot=0, sizeL=0, symm=0)
for trial in range(6):
    R, R1, R2 = make_R()
    xc = curve(R)
    u = np.linspace(0, 2*np.pi, 2001)
    # convexity: curvature sign from x', x''
    e = np.exp(1j*u)
    d1 = e*(-R(u)+1j*(1+R1(u)))
    h = 1e-5
    d2 = (np.exp(1j*(u+h))*(-R(u+h)+1j*(1+R1(u+h)))-np.exp(1j*(u-h))*(-R(u-h)+1j*(1+R1(u-h))))/(2*h)
    kappa = (np.conj(d1)*d2).imag/abs(d1)**3
    worst['conv'] = min(worst['conv'], kappa.min())
    worst['symm'] = max(worst['symm'], abs(xc(u+np.pi)+xc(u)).max())
    # D[R] from the definition
    g = lambda S: 2*np.arctan(S)-np.pi/2
    def D(Rf, u):
        th = brentq(lambda t: t+g(Rf(t))-u, u-1, u+1, xtol=1e-15, rtol=1e-15)
        return Rf(th)-Rf(u)
    Rstar = lambda t: R(t-np.pi/2)
    xs = curve(Rstar)
    for v in rng.uniform(0, 2*np.pi, 25):
        r1, s1 = chord(xc, v)
        r2, s2 = chord(xc, v+np.pi/2)
        r3, s3 = chord(xs, v)            # chord of the body of R(.-pi/2)
        worst['nroots'] = max(worst['nroots'], abs(len(s1)-2), abs(len(s2)-2), abs(len(s3)-2))
        L1 = max(s1)-min(s1); L2 = max(s2)-min(s2); L3 = max(s3)-min(s3)
        worst['formula'] = max(worst['formula'], abs((L2-L1)-(D(R, v)-D(Rstar, v))))
        worst['sizeL'] = max(worst['sizeL'], abs(L2-L1))
        # endpoint with s>0 is x(v), endpoint with s<0 is x(theta), theta = v - 2 arctan R(theta)
        worst['sp'] = max(worst['sp'], abs(max(s1)-R(v)))
        th = brentq(lambda t: t+2*np.arctan(R(t))-v, v-3, v, xtol=1e-15)
        worst['sm'] = max(worst['sm'], abs(min(s1)+R(th)))
        # body of R(.-pi/2) is the rotated body: ell_{Rot K}(v) = ell_K(v-pi/2)
        r4, s4 = chord(xc, v-np.pi/2)
        worst['rot'] = max(worst['rot'], abs(L3-(max(s4)-min(s4))), abs(xs(v)-1j*xc(v-np.pi/2)))
print("min curvature                         ", worst['conv'])
print("x(u+pi) = -x(u), max error            ", worst['symm'])
print("lines with a number of roots != 2     ", worst['nroots'])
print("endpoint s>0 equals R(v), error       ", worst['sp'])
print("endpoint s<0 equals -R(theta), error  ", worst['sm'])
print("body of R(.-pi/2) = Rot K, error      ", worst['rot'])
print("largest |ell(v+pi/2)-ell(v)| in sample", worst['sizeL'])
print("formula of Theorem 2, largest error   ", worst['formula'])
