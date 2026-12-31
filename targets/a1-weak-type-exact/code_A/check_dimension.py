# Curated by Paata Ivanisvili
"""Random test of the supersolution in the proof of Theorem 8 of constructor_A.md (dyadic cubes in R^d, d >= 2, Q -> infinity), 110 digits.
Parameters are chosen by the rules (P1), (8.8)-(8.11). Tests: v^ is concave on admissible segments (midpoints), v^/sigma does not decrease,
v^(x,0,.) <= 0, and the splitting inequality  w s+ v^(P+,1) + (1-w) v^(P-,s') <= v^(P,1), w = 2^(-d), s+ = (1-(1-w)s')/w >= 1.
usage: python3 check_dimension.py d nsamples seed"""
import sys, random
import mpmath as mp
mp.mp.dps = 110; d, NS, rng = int(sys.argv[1]), int(sys.argv[2]), random.Random(int(sys.argv[3])); L = mp.log
w = mp.mpf(2)**(-d); q = 1/(1-w); thd = mp.findroot(lambda t: t/2*mp.exp(2/t-1)-q, 1.1 if d == 2 else 1.4)
the = min(thd+(2-thd)*mp.mpf('.35'), thd*mp.mpf('1.3')); th1 = thd+(the-thd)*mp.mpf('.45')
om0 = tau = min(mp.mpf('.02'), (th1-1)/3); e1 = min(mp.mpf('.04'), (mp.sqrt(the/th1)-1)/2)
raw = lambda s: th1*L(s+tau)-(s+tau); G0 = raw(mp.mpf(0)); G = lambda s: raw(s)-G0; Gst = G(1+om0); G1 = max(abs(s*(th1/(s+tau)-1)-G(s)) for s in mp.linspace(0, 1+om0, 200))
mu = the*L(q)-max((1+e1)*D+G(1-D)-G(1) for D in mp.linspace(0, 1, 2001))-mp.mpf('1e-4'); assert mu > 0
c = e1/8; b = c*w*om0/2; dl = e1/2; M1 = (1+e1)/dl; x0 = eta = r = mp.mpf('.01'); Q = mp.mpf(10)**40
while M1*x0 > mu/5 or (1+e1)**2*th1 > (1-r/2)*(the-2*M1*x0): x0 /= 2; r = min(r, mp.mpf('.02'))/mp.mpf('1.2')
while Gst*r/2 > mu/6: r /= 2
while 2*eta+2*c/Q+Gst*2*eta+2*the*eta*L(1/eta) > mu/2: eta /= 2
k1 = max(Gst, G1, (3*(1+1/eta)+Gst*(2+1/eta))/(w*om0)); C2 = max(2, 16*M1, 8*M1/b, 32/r, 8*Gst/r, 8/w*(4*M1+4*M1/b+3*Gst/r)); k = the*L(Q)+k1+C2+2/x0
al = lambda y: (1+e1)*y*y/(2*dl) if abs(y) <= dl else (1+e1)*(abs(y)-dl/2)
rho = lambda x: Q*x*x/(2*r) if abs(x) <= r/Q else abs(x)-r/(2*Q)
def Psi(x):
    x = abs(x); f = k1*x
    if x <= 1/Q: return f+C2*Q*x*x/2
    t = min(x, 3*x0); f += C2/(2*Q)+C2*(t-1/Q)+the*(t*L(Q*t)-t+1/Q)                  # Psi_0''=C2 Q, theta/x, 0
    return f+(x-t)*(C2+the*L(3*x0*Q)) if x > t else f
def v(x, y, s): return al(y)*(s-(c+b*s*s)/Q)+rho(x)*G(s)-Psi(x)
def vh(x, y, s): return min(s-k*abs(x), v(x, y, s))
def P2(a, bb): return mp.mpf(2)**rng.uniform(a, bb)
def rx(): return rng.choice([-1, 1])*rng.choice([P2(-150, 1), P2(-6, 6)/Q, P2(-12, 2)*x0, P2(-6, 4)*r/Q, mp.mpf(0)])
def ry(): return rng.choice([mp.mpf(rng.uniform(-1.3, 1.3)), rng.choice([-1, 1])*P2(-150, 0), dl*rng.uniform(-2, 2)])
def rs(top): return min(max(1/Q, rng.choice([mp.mpf(rng.random())*top, top-P2(-100, 0), P2(-130, 0)])), top)
bad = [0]*4; wm = [mp.inf]*4
def note(i, val, scale):
    scale += mp.mpf(10)**-60
    t = val/scale; wm[i] = min(wm[i], t)
    if val < -scale*mp.mpf(10)**-25: bad[i] += 1
for it in range(NS):
    x, y, X = rx(), ry(), rx(); Y = X*rng.choice([-1, 1, rng.uniform(-1, 1), 0]); s = rs(1+om0); D = rng.choice([0, 1, rng.random(), P2(-100, 0)])*min(s-1/Q, 1+om0-s)*rng.choice([-1, 1])
    note(0, 2*vh(x, y, s)-vh(x+X, y+Y, s+D)-vh(x-X, y-Y, s-D), abs(X)+abs(D)*(1+abs(x)))
    s2 = rs(s); note(1, vh(x, y, s)*s2-vh(x, y, s2)*s, s*s2*(1+k*abs(x))); note(2, -vh(x, mp.mpf(0), s), abs(x)+mp.mpf(10)**-60)
    z = x+X if rng.random() < .5 else x*rng.choice([0, eta*rng.uniform(-1.2, 1.2), P2(-20, 0)]); X = z-x; Y = X*rng.choice([-1, 1, rng.uniform(-1, 1), 0])
    s1 = rng.choice([1-(mp.mpf(rng.random())), 1-w*om0/(1-w)*rng.uniform(.5, 1.5), mp.mpf(rng.random())]); s1 = max(1/Q, min(s1, 1)); sp = (1-(1-w)*s1)/w
    note(3, vh(x, y, mp.mpf(1))-w*sp*vh(z, y+Y, mp.mpf(1))-(1-w)*vh((x-w*z)/(1-w), y-w*Y/(1-w), s1), abs(X)+mp.mpf(10)**-60)
print("d=%d theta_d=%s theta=%s theta'=%s mu=%s x0=%s r=%s eta=%s kappa_1=%s C_2=%s Q=1e40" % tuple([d]+[mp.nstr(t, 5) for t in (thd, the, th1, mu, x0, r, eta, k1, C2)]))
print("  samples per test: %d; violations [concavity, v^/s monotone, v^(x,0,s)<=0, splitting over w=Qm]: %s; smallest normalized margins: %s" % (NS, bad, [mp.nstr(t, 3) for t in wm]), flush=True)
