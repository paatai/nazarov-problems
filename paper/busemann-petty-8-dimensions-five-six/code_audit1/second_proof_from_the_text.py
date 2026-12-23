# Curated by Paata Ivanisvili
# Section 7.5 evaluated from the text on grids (floating point, own code): (7.1), certificates, F of (7.3), (7.4), covering.  Usage of the file fields only.
import json, numpy as np, math
import os
z = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code', 'second_n6_certificates.json'))); K = z['K']; PS = [1, 3, 4, 6, 8, 12, 20]
kap = lambda k: math.pi**(k/2)/math.gamma(k/2+1); ph6 = kap(5)/kap(6)/math.sqrt(8); Y6 = 1/math.sqrt(12)/ph6; M6 = 6/math.sqrt(2*7*8)/ph6
th = np.linspace(0, 1, 20001); t = 1-th; I0 = sum(t**i for i in range(6))/6; I2 = (((((21*t+15)*t+10)*t+6)*t+3)*t+1)/168; phi = np.sqrt(I2/I0)/(2*I0); chi = np.sqrt(I0/I2)
assert np.diff(phi).min() > -1e-14 and np.diff(chi).min() > 0; phi = np.maximum.accumulate(phi)
def chis(v): return np.where(ph6*v >= phi[0], np.interp(ph6*v, phi, chi), math.sqrt(3))
capV = lambda b: (12*b-8*np.sin(2*b)+np.sin(4*b))/(12*math.pi)
bb = np.linspace(0, math.pi, 200001); cv = capV(bb); beta = lambda mu: np.interp(mu, cv, bb); Lam = lambda mu, th_: capV(min(math.pi, beta(mu)+th_))
nu4, nu2 = 9/1225, 1/25; bad = []; mF = mB = mH = mC = 9; n0 = 0
for r in z['cells']:
    la, lb, Na, Nb = r['l1'], r['l2'], r['N1'], r['N2']; sa, sb = Na**(1/6), Nb**(1/6); lo, hi = math.sqrt(3*la/8), math.sqrt(3.5*lb); smin = max(1, math.sqrt(la)/Nb); smax = math.sqrt(lb)/Na
    x = np.unique(np.concatenate([np.linspace(lo, hi, 40001)]+[[v-1e-12, v, v+1e-12] for v in ([r[k] for k in ('x1', 'x2') if k in r]+r.get('lev', []))])); x = x[(x >= lo) & (x <= hi)]
    y = x**5-1; Q = x**8-1; H = [x**8-lb*x**6, la*x**6-x**8, x**6-Nb, Na-x**6]
    for p, i in zip(PS, r['ki']):
        a, l = K[str(p)][i]; H.append((x**(6+p)-(a+l*smax)*lb**(p/2)*x**6)/hi**p if p > 2 else (a-l*smax)*math.sqrt(la)*x**6-x**7)
    S = lambda c: c[0]*y+sum(e*h for e, h in zip(c[1:], H)); ck = lambda c, f: (c[0]+S(c[1:])-f).min()
    if r['kind'] == 'empty': m = S(r['E']).min(); mF = min(mF, m); bad += [] if m > 0 else ['E']; continue
    ball = r['kind'] == 'ball'; de, be, C = (0, 0, r['C']) if ball else r['g']; c_ = r['k'] if ball else r['F'][0]; k0 = 1 if ball else r['F'][1]; d0 = 0 if ball else r['F'][2]; mu = 0 if ball else r['F'][3]; cp = r['dd']; ep, ey = r['ep'], r['ey']
    # (7.1)
    v = np.linspace(Y6/smax, M6/smin, 6001); hh = math.sqrt(la/8)*chis(smin*v)/sb; lev = [0]+r['z']; g = [0]+r['gl']; yv = np.array([1.0]*len(v)); f = lambda X, b: b*(1/X-X)+(1-X**-6)/3
    L, U = np.full_like(v, .2), np.full_like(v, 5.); b = v**7
    for _ in range(80): m_ = (L+U)/2; w = b*(m_**5+m_**7) < 2; L = np.where(w, m_, L); U = np.where(w, U, m_)
    for yi, gi in zip(lev, g): X = np.maximum(np.maximum(hh, yi), (L+U)/2); mH = min(mH, (de+be*(v-1)+C*(v-1)**2-gi-f(X, b)).min())
    # certificates for the numbers
    BQ, BG = max(0, r['cX'][0]), max(0, r['cY'][0]); Qh = np.minimum(x, r['x1'])**8-1; Qt = Q-Qh; G = y-cp*Q; Gh = (np.minimum(x, r['x2'])**5-1)-cp*(np.minimum(x, r['x2'])**8-1); Gt = G-Gh
    mm = [ck(r['cX'], Qt), ck(r['cY'], np.abs(Gt)), ck(r['cd'], -x**2)]+[ck(c, 1.0*(x > X)) for c, X in zip(r['cM'], r['lev'])]
    if not ball: mm.append(ck(r['cu'], x**2)); m, eta = r['w0'], r['hh']; mm += [m+eta-r['cu'][0]+1e-12, r['cd'][0]*-1-(m-eta)+1e-12]
    mC = min(mC, min(mm))
    Br = np.zeros_like(x); dl = np.diff(g)
    for X, om, c in zip(r['lev'], r['om'], r['cM']): Br += om*sum(d*Lam(min(1, c[0]), math.acos(sb*yi/X)) for d, yi in zip(dl, r['z']) if X > sb*yi and d > 0)/min(1, c[0])*(x > X)
    E1 = (1+ep)*(x**2-c_*Qh-k0)**2+20*(1+1/ep)*c_**2*BQ*Qt; E2 = (1+ey)*(Gh-d0)**2+20*(1+1/ey)*BG*np.abs(Gt)
    if ball:
        m1 = -r['cd'][0]; F1 = x**4+8*(x**4-(1+m1)*x**2+m1)-5*E1-1-2/3*(x**6-1)-Nb**(2/3)*C*(nu4*y**2+(nu2-nu4)*E2)+Na**(2/3)*Br
        q = (F1-3.2*(1-m1)*y)/np.maximum((x-1)**2, 1e-6); mB = min(mB, q[np.abs(x-1) > 2e-3].min())
    else:
        N0 = r['Nh']; F = x**4+8*(x**2-m)**2-8*eta**2-5*E1-N0**(2/3)-2/3*N0**(-1/3)*(x**6-N0)-Nb**(2/3)*(de+C*(nu4*y**2+(nu2-nu4)*E2))+Na**(2/3)*Br
        mF = min(mF, (F-mu*y+sum(e*h for e, h in zip(r['b'], H))).min())
    n0 += 1
print('cells', n0, 'smallest F + sum eta H - m_1 y:', mF, '; smallest (7.4) quotient (must be >= 0.5):', mB, '; smallest slack in (7.1):', mH, '; smallest slack of the certificates:', mC, bad)

# numbers N_-, N_+ for the 44 intervals of lambda, covering, conditions on the weights
mS = 9; cov = True; S = z['strips']; cov &= S[0]['l1'] == 1 and S[-1]['l2'] >= 8/3 and all(a['l2'] == b['l1'] for a, b in zip(S, S[1:]))
for s in S:
    la, lb = s['l1'], s['l2']; lo, hi = math.sqrt(3*la/8), math.sqrt(3.5*lb); x = np.linspace(lo, hi, 60001); y = x**5-1; smax = math.sqrt(lb)
    H = [x**8-lb*x**6, la*x**6-x**8, x**6-math.sqrt(lb), 1-x**6]
    for p, i in zip(PS, s['ki']): a, l = K[str(p)][i]; H.append((x**(6+p)-(a+l*smax)*lb**(p/2)*x**6)/hi**p if p > 2 else (a-l*smax)*math.sqrt(la)*x**6-x**7)
    for c, f in ((s['lo'], -x**6), (s['hi'], x**6)): mS = min(mS, (c[0]+c[1]*y+sum(e*h for e, h in zip(c[2:], H))-f).min()); cov &= min(c[2:]) >= 0
    c = sorted((r['N1'], r['N2']) for r in z['cells'] if (r['l1'], r['l2']) == (la, lb)); cov &= c[0][0] <= max(1, -s['lo'][0]) and c[-1][1] >= s['hi'][0] and all(a[1] >= b[0] for a, b in zip(c, c[1:]))
print('intervals of lambda:', len(S), '; smallest slack of the certificates for N_-, N_+:', mS, '; covering of (lambda, N):', cov)
print('largest sum of the relative weights (must be <= 1):', max(sum(r['om']) for r in z['cells'] if 'om' in r), '; all weights and multipliers >= 0:', all(min(r['om']+[0]) >= 0 and min(r.get('b', [0])) >= 0 and all(min(c[2:]) >= 0 for c in r['cM']+[r[k] for k in ('cX', 'cY', 'cd', 'cu') if k in r]) for r in z['cells'] if r['kind'] != 'empty'))
