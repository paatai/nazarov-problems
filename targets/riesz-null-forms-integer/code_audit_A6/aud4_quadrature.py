"""Formula-free tests by quadrature of the kernels themselves:
 b_l(tau) = |S^{d-2}| int dt cos(tau t) int (1-c^2)^{(d-3)/2} P_l(c) B(e^t,e^-t,2cosh t-2c) dc,  c = tanh z, trapezoidal rule in z and t,
B evaluated from its monomials in ball arithmetic (arb, 2600 bits).
(1) B = VL for the seven forms in dimension 60 and for (49,65), (61,76): against formula (2.2) with the polynomial P.
(2) Duality used in Theorem 13(i): B' = Box^k B, Box = d_P d_Q + d_Q d_R + d_R d_P, order s' = 60-s = s+2k: vertex sum c p_{s'}, and
    b_l[B'] = |Gamma((s'+l)/2+i tau/2)/Gamma((s+l)/2+i tau/2)|^2 b_l[B]."""
from flint import arb, acb, ctx as fc
from lib6 import *
fc.prec = 2600
def table(B, tstep, nt, cs):
    ex = {}
    for (a, b, c), x in B.items(): ex.setdefault(c, []).append((a-b, arb(q(x))))
    lo, hi = min(ex), max(ex); tab = []
    for i in range(nt):
        t = tstep*i; R0 = t.exp()+(-t).exp(); K = {c: sum((x*(t*m).exp() for m, x in lst), arb(0)) for c, lst in ex.items()}
        row = []
        for c in cs:
            R = R0-2*c; s = arb(0)
            for m in range(hi, lo-1, -1): s = s*R+K.get(m, arb(0))
            row.append(s*R**lo)
        tab.append(row)
    return tab
def geg(l, d, c):
    a, b = arb(1), c
    if l == 0: return a
    for n in range(1, l): a, b = b, ((2*n+d-2)*c*b-n*a)/(n+d-2)
    return b
def quad(tab, cs, zs, zstep, tstep, d, l, tau):
    w = [(1/z.cosh())**(d-1)*geg(l, d, c)*zstep for z, c in zip(zs, cs)]; tot = arb(0)
    for i, row in enumerate(tab):
        tot += (tau*i*tstep).cos()*tstep*(1 if i == 0 else 2)*sum((x*y for x, y in zip(w, row)), arb(0))
    return tot*2*arb.pi()**(arb(d-1)/2)/(arb(d-1)/2).gamma()
def formula(H, K, d, l, tau, ce):
    eta = tau/2; x = arb(l-1)/2; h = arb(d)/2; P_ = arb(0); e_ = eta*eta
    for c in reversed(ce): P_ = P_*e_+c(q(Xl(l, d)))
    g = abs(acb(x-K, eta).gamma()/acb(x+h+1+K, -eta).gamma())**2
    return 2*arb.pi()**h*(h+1-H).gamma()/arb(H-1).gamma()*tau*eta*g*P_
def box(B):
    G = {}
    for (a, b, c), x in B.items(): add(G, (a-1, b-1, c), a*b*x); add(G, (a, b-1, c-1), b*c*x); add(G, (a-1, b, c-1), a*c*x)
    return G
PTS = ((0, arb(1)/2), (0, arb(6)), (1, arb(1)), (2, arb(2)), (3, arb(1)/2), (5, arb(4)))
def grids(nz, h): return [arb(i)/nz for i in range(-3*nz, 3*nz+1)], arb(1)/nz, arb(1)/h
if __name__ == '__main__':
    print('(1) relative difference between quadrature and formula (2.2) at (l,tau) = (0,.5),(0,6),(1,1),(2,2),(3,.5),(5,4)')
    for f in list(forms6())+[f for f in forms3() if f['s'] in (49, 61)]:
        s, d, K = f['s'], f['d'], f['K']; H = (s+1)//2; ce = as_e(calP(f['beta'], H, K, d)); fine = d > 60
        zs, dz, dt = grids(24 if fine else 16, 40 if fine else 12); cs = [z.tanh() for z in zs]
        tab = table(V(L_dict(f['beta'], H)), dt, 1000 if fine else 300, cs)
        val = [(quad(tab, cs, zs, dz, dt, d, l, t), formula(H, K, d, l, t, ce)) for l, t in PTS]
        print('   (%d,%d): all values positive: %s ; differences %s' % (s, d, all(a > 0 and b > 0 for a, b in val), ' '.join('%.0e' % float(abs(a/b-1).mid()) for a, b in val)), flush=True)
    print('(2) duality in dimension 60, relative difference at the same points')
    for f in forms6():
        s = f['s']
        if s not in (17, 21, 25, 27): continue
        k = (60-2*s)//2; H = (s+1)//2; B = V(L_dict(f['beta'], H)); B1 = B
        for _ in range(k): B1 = box(B1)
        c = vertex_constant(B1, H+k); zs, dz, dt = grids(24, 40); cs = [z.tanh() for z in zs]; tab = table(B1, dt, 1000, cs); ce = as_e(calP(f['beta'], H, 2, 60)); out = []
        for l, t in PTS[:4]:
            g = abs(acb(arb(60-s+l)/2, t/2).gamma()/acb(arb(s+l)/2, t/2).gamma())**2
            a, b = quad(tab, cs, zs, dz, dt, 60, l, t), g*formula(H, 2, 60, l, t, ce); out.append('%.0e' % float(abs(a/b-1).mid())); assert a > 0
        print('   Box^%d of the form of order %d: order %d, %d monomials, vertex sum %s p_%d with constant > 0: %s ; differences %s' % (k, s, 60-s, len(B1), 'c', 60-s, c > 0, ' '.join(out)), flush=True)
