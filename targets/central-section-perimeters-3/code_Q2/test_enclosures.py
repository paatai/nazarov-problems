# Curated by Paata Ivanisvili
"""Test of the enclosures in qcheck.cpp (no part of the proof): the script takes the source of qcheck.cpp up to "main", adds a driver that prints the enclosures of one
v-cell (JM=5), and compares them with 30-digit arithmetic at random points: the hats of the basic functions at v1, v2, on the cell, their v- and phi-derivatives, the means,
and the bounds M on the two complex domains."""
import subprocess, mpmath as mp, random, os, sys
here = os.path.dirname(os.path.abspath(__file__)); tmp = os.environ.get('TMPDIR', '/tmp'); src = open(os.path.join(here, 'qcheck.cpp')).read(); head = src[:src.index('static double readnum(FILE *f)')]
drv = r'''
int main(int ac,char**av){ JM=5; fesetround(FE_UPWARD); Trig a(NS),b(NF); TS=&a; TF=&b; double v1=atof(av[1]),v2=atof(av[2]); static VCell D; build(D,v1,v2); printf("L %d %d %d %d %d %d %d %d\n",BP,BQ,BC,BS,BM,NE,BO,NB);
 for(int k=0;k<NF;k+=17) for(int c=0;c<NB;c++){ if(!used(c)||(c>=BM&&c<NE)) continue; printf("H %d %d",k,c);
  I g[7]={D.V[0][c][k],D.V[1][c][k],hull(D.C0[c][k],D.C0[c][k+1])+pm(D.r0[c]),hull(D.C1[c][k],D.C1[c][k+1])+pm(D.r1[c]),hull(D.C2[c][k],D.C2[c][k+1])+pm(D.r2[c]),hull(D.P1[c][k],D.P1[c][k+1])+pm(D.rp1[c]),hull(D.P2[c][k],D.P2[c][k+1])+pm(D.rp2[c])};
  for(auto&x:g) printf(" %.15g %.15g",lo(x),hi(x)); printf("\n"); }
 for(int c=0;c<NE;c++) if(used(c)) printf("M %d %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g\n",c,lo(D.mean[0][c]),hi(D.mean[0][c]),lo(D.mean[1][c]),hi(D.mean[1][c]),lo(D.meanc[c].f),hi(D.meanc[c].f),lo(D.meanc[c].d),hi(D.meanc[c].d),lo(D.meanc[c].e),hi(D.meanc[c].e));
 double M1[NB]={0},M2[NB]={0}; supbasic(.5*(v1+v2),.3,1.0251,.2251,M1); supbasic(.5*(v1+v2),.02,1.25,.75,M2); for(int c=0;c<NB;c++) if(used(c)) printf("S %d %.10g %.10g\n",c,M1[c],M2[c]); }
'''
open(tmp + '/tdrv.cpp', 'w').write(head + drv); subprocess.run(['g++', '-O2', '-march=native', '-frounding-math', '-ffp-contract=off', '-w', '-o', tmp + '/tdrv', tmp + '/tdrv.cpp'], check=True)
mp.mp.dps = 30; random.seed(5); NF = 256; N = 96; J = 5
def bas(v, p):                                                             # by the definitions of NOTE_A4, Section 4
    E = mp.exp(v); X = E - 1; c = mp.cos(p); s = mp.sin(p); C2 = 1 + X * c * c; C = mp.sqrt(C2); xi2 = X * c * c; r = {}
    r[0] = s * s / C; r[1] = c * c / (1 + C); r[2] = X * s * s * c * c; r[3] = c * c * (1 + X * s * s); r[4] = s * s / C ** 3; r[5] = 2 * s * s * c * c + c ** 4 / 2; r[6] = s * s * c * c; r[7] = c * c * (1 + C + C2) / (C ** 3 * (1 + C))
    for j in range(1, J + 1):
        g = c * c * xi2 ** (j - 1) * ((2 * j + 1) * C2 ** (-j) - 2 * j * xi2 * C2 ** (-j - 1)); r[BP + j] = c * c * xi2 ** j * C2 ** (-j); r[BQ + j] = g * C2; r[BC + j] = g * c * c; r[BS + j] = g * s * s; r[BO + j] = g * s * c
    r[BM] = c * c * (C + 2) / (C * (1 + C) ** 2); r[BM + 1] = 2 / (C * (1 + C)); r[BM + 2] = c * c * (2 * C + 1) / (C ** 3 * (1 + C) ** 2); r[NE] = s * c / C ** 3; r[NE + 1] = 2 * s * c * (c * c - s * s) - c ** 3 * s; return r
def coef(v):
    smp = [bas(v, mp.pi * k / N) for k in range(N)]
    return {b: [sum(smp[k][b] * (mp.sin if b >= NE else mp.cos)(2 * m * mp.pi * k / N) for k in range(N)) * (2 if m else 1) / N for m in range(34)] for b in smp[0]}
bad = tot = 0; wid = [0] * 7; ratio = [0, 0]
for v1, v2 in [(0., 1 / 32), (.5, .53125), (1.0, 1.015625), (1.5, 1.53125)]:
    H, Mn, Sb = {}, {}, {}
    for l in subprocess.run([tmp + '/tdrv', repr(v1), repr(v2)], capture_output=True, text=True).stdout.split('\n'):
        t = l.split()
        if not t: continue
        if t[0] == 'L': BP, BQ, BC, BS, BM, NE, BO, NB = map(int, t[1:])
        elif t[0] == 'H': H[int(t[1]), int(t[2])] = [mp.mpf(z) for z in t[3:]]
        else: (Mn if t[0] == 'M' else Sb)[int(t[1])] = [mp.mpf(z) for z in t[2:]]
    e = mp.mpf(10) ** -6; A1, A2 = coef(v1), coef(v2)
    for rep in range(2):
        v = mp.mpf(random.choice([v1, v2, random.uniform(v1, v2)])); A0, Ap, Am = coef(v), coef(v + e), coef(v - e)
        for (k, b), I in H.items():
            if random.random() > .2: continue
            f = (mp.sin, mp.cos) if b >= NE else (mp.cos, lambda t: -mp.sin(t)); ph = mp.pi * (k + random.choice([0, 1, random.random()])) / (2 * NF); ph0 = mp.pi * k / (2 * NF); hat = lambda A, q: sum(m * A[b][m] * f[0](2 * m * q) for m in range(1, 34))
            val = [hat(A1, ph0), hat(A2, ph0), hat(A0, ph), (hat(Ap, ph) - hat(Am, ph)) / (2 * e), (hat(Ap, ph) + hat(Am, ph) - 2 * hat(A0, ph)) / e ** 2, sum(2 * m * m * A0[b][m] * f[1](2 * m * ph) for m in range(1, 34)), -sum(4 * m ** 3 * A0[b][m] * f[0](2 * m * ph) for m in range(1, 34))]
            for q in range(7): tot += 1; tol = mp.mpf(10) ** (-9 if q >= 2 else -11); bad += not (I[2 * q] - tol <= val[q] <= I[2 * q + 1] + tol); wid[q] = max(wid[q], float(I[2 * q + 1] - I[2 * q]))
        for b, I in Mn.items():
            val = [A1[b][0], A2[b][0], A0[b][0], (Ap[b][0] - Am[b][0]) / (2 * e), (Ap[b][0] + Am[b][0] - 2 * A0[b][0]) / e ** 2]
            for q in range(5): tot += 1; bad += not (I[2 * q] - mp.mpf(10) ** -9 <= val[q] <= I[2 * q + 1] + mp.mpf(10) ** -9)
    for which, (R, eta) in enumerate(((.3, mp.log(1.25)), (.02, mp.log(2)))):
        for t in range(500):
            r = bas((v1 + v2) / 2 + R * mp.expj(random.uniform(0, 6.2832)) * random.choice([1, 1, random.random()]), (random.uniform(0, 6.2832) + 1j * eta * random.choice([1, -1, random.uniform(-1, 1)])) / 2)
            for b in Sb: q = abs(r[b]) / Sb[b][which]; ratio[which] = max(ratio[which], float(q)); tot += 1; bad += q > 1
print('comparisons', tot, ' violations', bad, ' largest widths of the enclosures (v1, v2, cell, d/dv, d2/dv2, d/dphi, d2/dphi2):', ' '.join('%.2g' % w for w in wid), ' largest |b|/M on the two domains: %.3f %.3f' % tuple(ratio))
