# Curated by Paata Ivanisvili
# Test W3 (Proposition 1): u_2 - v is a constant up to O(A h0^2 log(1/h0)) for a smooth profile G and h = h0 exp(phi(y)).
import numpy as np
gx, gw = np.polynomial.legendre.leggauss(16)
ph = lambda y: .5*np.sin(y)+.3*np.cos(2*y+.4)
G1 = lambda X: 15/8*(1-X*X)**2                     # G' on [0,1] (even), int_0^1 G' = 1, G = 1 for X >= 1
def comp(z, w=None):
    e = np.array(z); return (np.concatenate([.5*(b-a)*gx+.5*(a+b) for a, b in zip(e[:-1], e[1:])]), np.concatenate([.5*(b-a)*gw for a, b in zip(e[:-1], e[1:])]))
def diff(X, y, h0):                                # full minus reduced at (X*h(y), y), Theta(x,y)=G(x/h(y)), A=1
    h = h0*np.exp(ph(y)); x = X*h
    Xq, wq = comp(np.unique(np.concatenate([X-np.logspace(-9, 0.5, 60), X+np.logspace(-9, 0.5, 60), [-1, 1]]).clip(-1, 1)))
    dq = wq*G1(np.abs(Xq))
    s, ws = comp(np.concatenate([[0], np.logspace(-9, np.log10(80*np.pi), 260)])); tot = 0
    for sg in (1, -1):
        H = h0*np.exp(ph(y+sg*s)); tot = tot+(ws[None]*(1/np.sqrt((x-Xq[:, None]*H[None])**2+s[None]**2)-1/np.sqrt(1+s[None]**2))).sum(1)
    return (dq*tot).sum()/(2*np.pi)+(dq*np.log(np.abs(x-Xq*h))).sum()/np.pi
for h0 in (.2, .1, .05, .025, .0125):
    v = np.array([diff(X, y, h0) for X in (.05, .4, .9, 1.5) for y in (0., .9, 2., 3.1, 4.4)])
    print("h0=%.4f: oscillation of (u_2 - v) over 20 points = %.3e ; divided by h0^2 log(1/h0): %.3f" % (h0, np.ptp(v), np.ptp(v)/(h0**2*np.log(1/h0))))
