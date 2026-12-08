"""Independent sanity check (not part of the proof): re-evaluate sampled inequalities of Parts B-D
with mpmath at 30 digits and compare with the certified bounds of cert_tubes.py."""
import numpy as np, mpmath as mp
import cert_tubes as T

mp.mp.dps = 30
CO = [mp.mpf(float(c)) for c in T.C]          # exact binary64 coefficients


def fields_mp(z):
    z = mp.mpc(z)
    g = g1 = g2 = g3 = mp.mpc(0)
    for c in reversed(CO):                    # c_0 + c_1 z + ... : coefficient k multiplies z^k
        g3 = g3 * z + g2
        g2 = g2 * z + g1
        g1 = g1 * z + g
        g = g * z + c
    g2 = 2 * g2; g3 = 6 * g3
    L = g1 / g; w = g2 / g - L * L
    Y = mp.conj(L) - z
    return Y, w


T.OUT.clear()
T.cert_maxdisk('m', 2.7868700578102015, 0.04)
T.cert_maxdisk('v', 5.0551603342778373, 0.04)
T.cert_maxdisk('u', 8.0928925915121841 + 1.9832333245825802j, 0.03)
T.cert_saddle('s1', 5.2940194067993511 + 0.65976417117929786j, 0.01, 0.5)
T.cert_saddle('s3', 6.15809436416703 + 0.78568649622118214j, 0.02, 0.5)
T.cert_saddle('s5', 6.972121046665877 + 0j, 0.02, 0.5)
plan = [('s1+1', 's1', 1, 'm'), ('s1-1', 's1', -1, 'v'), ('s3+1', 's3', 1, 'u'), ('s3-1', 's3', -1, 'm'), ('s5-1', 's5', -1, 'u')]
for nm, sad, side, dest in plan:
    assert T.build_and_cert_chain(nm, sad, side, dest)

# sanity of the polynomial evaluation: compare with numpy float evaluation at one point
z0 = 5.0 + 0.3j
Y0, w0 = fields_mp(z0)
print('mp vs float Y at 5+0.3i: %s vs %s' % (complex(Y0), T.Yf(z0)))

rng = np.random.default_rng(1)
worst = np.inf; nviol = 0; nseg = 0; ratio = []
for nm in T.CHAINS:
    ch = T.CHAINS[nm]; Ap, Am = ch['Ap'], ch['Am']; sg = 1j * ch['sig']
    segP = np.concatenate([Am, Ap[:-1], Am[1:]])
    segQ = np.concatenate([Ap, Ap[1:], Am[:-1]])
    segN = np.concatenate([sg * (Ap - Am), sg * (Ap[1:] - Ap[:-1]), sg * (Am[:-1] - Am[1:])])
    idx = rng.choice(len(segP), 80, replace=False)
    ok, Ku, mg = T.seg_check(segP[idx], segQ[idx], segN[idx])
    for j, i in enumerate(idx):
        P, Q, N = mp.mpc(segP[i]), mp.mpc(segQ[i]), mp.mpc(segN[i])
        vals = []
        for t in np.linspace(0, 1, 9):
            Y, _ = fields_mp(P + (Q - P) * mp.mpf(t))
            vals.append(mp.re(Y * mp.conj(N)))
        tmin = min(vals); nseg += 1
        if tmin <= 0 or tmin < mg[j]:
            nviol += 1
        ratio.append(float(mg[j] / tmin))
        worst = min(worst, float(tmin))
print('segments sampled %d; violations (true min <= 0 or < certified margin) %d; min true value %.3e; '
      'certified margin / sampled min in [%.3f, %.3f]' % (nseg, nviol, worst, min(ratio), max(ratio)))

# max disks: <Y, z - c> at 2000 points of each circle
for nm, (c, rm) in T.MAXD.items():
    th = np.linspace(0, 2 * np.pi, 2000, endpoint=False)
    mx = max(float(mp.re(fields_mp(c + rm * np.exp(1j * t))[0] * mp.conj(mp.mpc(rm * np.exp(1j * t))))) for t in th)
    print('max disk %s: sampled max <Y, z-c> = %.4e (certified upper bound in the output file)' % (nm, mx))

# saddle boxes: omega = w h_u^2/|h_u|^2 sampled on a 30x30 grid
for nm, S in T.SAD.items():
    hu = S['hu']; h2 = hu * hu / abs(hu) ** 2
    pmin, qmax = np.inf, 0.0
    for a in np.linspace(-S['r'], S['r'], 30):
        for b in np.linspace(-S['rhoN'], S['rhoN'], 30):
            _, w = fields_mp(S['V'](a, b))
            om = complex(w) * h2
            pmin = min(pmin, om.real); qmax = max(qmax, abs(om.imag))
    print('saddle box %s: sampled min Re(omega) %.4f, max |Im omega| %.4f' % (nm, pmin, qmax))
