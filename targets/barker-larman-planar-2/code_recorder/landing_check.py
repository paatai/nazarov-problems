"""Curated by Paata Ivanisvili
N116, recorder's test of the first proof on the sheet (blind reconstruction): two families of orbits, one kick function,
landing at a flat point while the displacement is halved.  Own code.  Evidence only.

t_+(x) = 2 cos^2(b) tan(b+x/2), t_-(x) = -t_+(-x), b = pi p/N (the sheet: N=4, p=1; other discs: remark in AUDIT.md, Section 3).
Upper family: g(s) = s+D(s).  Lower family: t_-(d_n) = t_-(d_{n-1}) + w(u_n), w = t_+(D) - t_+(D o g^{-1}).
Reported per stage r: max|E_r|/a_r^2 (E_r = Q_-(d)-Q_+(a_r), as a function of the label), its mean value (must be 0), with and
without the corrections of Step 5.
"""
import numpy as np, sys
L = np.longdouble; pi = L(np.pi)+L(1.2246467991473531772e-16)
def S(t):                                   # smooth step 0 -> 1 on [0,1]
    t = np.asarray(t, dtype=L); r = np.where(t >= 1, L(1), L(0)); i = (t > 0) & (t < 1); x = t[i]
    e = np.clip(1/x-1/(1-x), -11000, 11000); r[i] = 1/(1+np.exp(e)); return r
Delta = lambda z: 1-S((z-L('0.25'))*2)/2
chi = lambda v: S(v-2)-S(v-3)
eta = lambda x: S(2-2*np.abs(np.asarray(x, dtype=L)))   # 1 on [-1/2,1/2], 0 outside (-1,1)

def run(N, p, a0, stages, correct=True, M=256, W0='0.4'):
    b = pi*p/N; cb = np.cos(b); c2 = 2*cb*cb
    tp = lambda x: c2*np.tan(b+x/2)
    tm = lambda x: -tp(-x)
    tpi = lambda v: 2*(np.arctan(v/c2)-b)
    tmi = lambda v: -tpi(-v)
    Tp = lambda x: -2*c2*np.log(np.cos(b+x/2)/cb)                     # primitive of t_+
    Qp = lambda x: x*tp(x)-Tp(x)
    Qm = lambda x: x*tm(x)-Tp(-x)
    def B(a):
        x = a
        for _ in range(40): x = x-(Qm(x)-Qp(a))/a
        return x
    a = [L(a0)/2**r for r in range(stages+2)]; bb = [B(x) for x in a]; nu = [None]*(stages+2)
    W = [L(W0)/(r+1)**2 for r in range(stages+1)]; z = [L(0)]
    for r in range(stages+1): z.append(z[-1]+9*bb[r]+W[r])       # plateau of length 6 b_r for the correction, then the transition, then a free interval of length 3 b_r;
    # so a_r/W_r need not be as small as in the proof
    def nuval(r, v):
        if nu[r] is None: return np.zeros_like(v)
        j, co = nu[r]; ph = 2*pi*np.outer(v, j); return 2*(np.cos(ph)@co.real-np.sin(ph)@co.imag)
    def TD(s):                                                         # t_+(D(s))
        s = np.asarray(s, dtype=L); out = np.full_like(s, tp(a[0]))
        for r in range(stages+1):
            i = (s >= z[r]) & (s < z[r+1])
            if not i.any(): continue
            x = s[i]; v = (x-z[r])/bb[r]; val = tp(a[r]*Delta((x-z[r]-6*bb[r])/W[r])); k = (v > 2) & (v < 4)
            if k.any(): val[k] = tp(a[r])+chi(v[k])*nuval(r, v[k])
            out[i] = val
        i = s >= z[stages+1]; out[i] = tp(a[stages+1]); return out
    def w(s):
        g = s-a[0]/2
        for _ in range(60): g = s-tpi(TD(g))
        return TD(s)-TD(g)
    y = np.arange(M, dtype=L)/M; d = np.full(M, bb[0]); u = z[0]+y*bb[0]; res = []; k = np.fft.fftfreq(M, 1/M)
    for r in range(stages+1):
        while u.min() < z[r]+6*bb[r]+L('0.75')*W[r]+a[r+1]:
            d = tmi(tm(d)+w(u)); u = u+d
            if not (np.all(np.diff(u) > 0) and u[-1] < u[0]+tmi(tm(d[0])+w(u[:1])[0])): return res+["orbits not ordered in stage %d" % r]
        ar = a[r+1]; E = Qm(d)-Qp(ar); Y = (u-z[r+1])/d
        q = np.asarray(Y-y, dtype=float); Yp = 1+np.real(np.fft.ifft(2j*np.pi*k*np.fft.fft(q-q.mean())*(np.abs(k) < M/3)))
        mean = float((E*Yp).mean()); res.append((r+1, float(np.abs(E).max()/ar**2), mean/float(ar**2), float(ar/W[r])))
        if correct:
            J = np.arange(1, 65); kap = 1-ar/bb[r+1]; Mm = np.floor(1/(2*kap)); co = []
            for j in J:
                ph = 2*pi*j*Y; Ej = complex(float((E*np.cos(ph)*Yp).mean()), -float((E*np.sin(ph)*Yp).mean()))
                den = complex(float(1-np.cos(2*pi*j*kap)), -float(np.sin(2*pi*j*kap)))
                co.append(-float(eta([j/Mm])[0])*Ej/(float(bb[r+1])*den) if j < Mm else 0)
            nu[r+1] = (J.astype(L), np.array(co))
    return res

# one correction alone: defect a^2 amp (cos 2 pi y + sin(4 pi y)/2)
def single(N, p, a, amp, sign=1, M=256):
    b_ = pi*p/N; cb = np.cos(b_); c2 = 2*cb*cb; a = L(a); amp = L(amp)
    tp = lambda x: c2*np.tan(b_+x/2); tm = lambda x: -tp(-x); tpi = lambda v: 2*(np.arctan(v/c2)-b_); tmi = lambda v: -tpi(-v)
    Tp = lambda x: -2*c2*np.log(np.cos(b_+x/2)/cb); Qp = lambda x: x*tp(x)-Tp(x); Qm = lambda x: x*tm(x)-Tp(-x)
    def inv(q, x):
        for _ in range(60): x = x-(Qm(x)-q)/x
        return x
    b = inv(Qp(a), a); kap = 1-a/b; y = np.arange(M, dtype=L)/M; E = amp*a**2*(np.cos(2*pi*y)+np.sin(4*pi*y)/2)
    def nu(v):
        t = np.zeros_like(v)
        for j, cj in ((1, 0.5), (2, -0.25j)):
            c = -sign*complex(cj)*float(amp*a**2)/(float(b)*complex(float(1-np.cos(2*pi*j*kap)), -float(np.sin(2*pi*j*kap))))
            t = t+2*(np.cos(2*pi*j*v)*c.real-np.sin(2*pi*j*v)*c.imag)
        return t
    TD = lambda s: tp(a)+np.where((s/b > 2) & (s/b < 4), chi(s/b)*nu(s/b), 0)
    def w(s):
        g = s-a
        for _ in range(50): g = s-tpi(TD(g))
        return TD(s)-TD(g)
    d = inv(Qp(a)+E, b*np.ones(M, dtype=L)); u = y*d
    for n in range(9): d = tmi(tm(d)+w(u)); u = u+d
    return float(abs(E).max()/a**2), float(abs(Qm(d)-Qp(a)).max()/a**2)
print("one correction, max|E|/a^2 before -> after (a=0.01); last column: wrong sign on purpose")
for (N, p) in [(4, 1), (6, 1), (8, 3)]:
    print(f"  N={N} p={p}: " + "   ".join("%.1e -> %.1e" % single(N, p, '0.01', amp) for amp in ('1e-4', '1e-5', '1e-6')) + "   |  %.1e -> %.1e" % single(N, p, '0.01', '1e-6', -1))
for (N, p, a0) in [(4, 1, '0.01'), (4, 1, '0.02'), (6, 1, '0.01'), (8, 3, '0.01')]:
    for corr in (True, False):
        R = run(N, p, a0, 8, corr)
        print(f"N={N} p={p} a0={a0} {'with corrections   ' if corr else 'without corrections'}  max|E_r|/a_r^2:", "  ".join(x if isinstance(x, str) else "%.1e" % x[1] for x in R))
        if corr: print("      mean of E_r/a_r^2:", "  ".join("%.0e" % x[2] for x in R if not isinstance(x, str)), "   a_r/W_r:", " ".join("%.2f" % x[3] for x in R if not isinstance(x, str)))
        sys.stdout.flush()
