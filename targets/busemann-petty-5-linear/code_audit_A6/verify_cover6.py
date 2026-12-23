# Curated by Paata Ivanisvili
# Independent covering for part A6: the adaptive subdivision of ../code_audit_A2/verify_cover.py (with the additional elementary bound of ../code_audit_A4/verify_cover4.py),
# where a certificate finishes a box only if in addition m3 v0 + m5 (1+w) v0^3 <= k0 on the whole box.  The numbers c1,c2,r,R,m3,m5,k0 are read from the certificate file itself
# (not from printed decimals); only certificates that verify_certs6.py has verified are used.
#   usage: python3 verify_cover6.py ../code_A6/certs_n13.txt verify_certs6_n13.txt
import sys, os, re, time, math
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', d) for d in ('code_audit_A2', 'code_audit_A4')]
import verify_cover4 as V4
import verify_certs6 as VC
from flint import arb
V = V4.V
def linear_ok(C, v1, v2, w1, w2):
    m3, m5, k0 = arb(C.m3), arb(C.m5), arb(C.k0); v = arb(v2 if C.m3 > 0 else v1); E = (1+arb(w2))*arb(v2)**3 if C.m5 > 0 else (1+arb(w1))*arb(v1)**3
    return m3*v+m5*E <= k0
def cover(n, certs, tol=2e-4, limit=4000000):
    G = V4.Geo4(n); ends = sorted(set([x.fl[0] for x in certs]+[x.fl[1] for x in certs])); cmax = math.sqrt((n+1)*(n+2)/6)*(1+1e-12); assert ends[0] == 1.0
    vmax = math.sqrt((n+2)/3)*(1+1e-12); wmax = (n-1)/3*(1+1e-12); grid = [e for e in ends if e < cmax]+[cmax]
    cnt = dict(boxes=0, cover=0, a=0, b=0, c=0, d=0, e=0, f=0); used = set(); bad = []; cneed = 1.0; onlylin = 0
    for c1, c2 in zip(grid[:-1], grid[1:]):
        st = [(c1, c2, 1.0, vmax, 0.0, wmax)]; S = [(i, x) for i, x in enumerate(certs) if x.fl[0] <= c1 and x.fl[1] >= c2]
        while st and len(bad) < 6:
            B = st.pop(); a1, a2, v1, v2, w1, w2 = B; cnt['boxes'] += 1; assert cnt['boxes'] < limit
            if arb(v1) > arb(a2)**n: cnt['a'] += 1; continue
            t = G.rR(*B)
            if t is None: cnt['b'] += 1; continue
            r, R = t
            if r > 1: cnt['c'] += 1; continue
            if R < a1: cnt['d'] += 1; continue
            if R < v1: cnt['f'] += 1; continue
            hits = [(i, x) for i, x in S if r >= x.fl[2] and R <= x.fl[3]]; hit = next((i for i, x in hits if linear_ok(x, v1, v2, w1, w2)), None)
            if hit is not None: cnt['cover'] += 1; used.add(hit); cneed = max(cneed, a2); continue
            onlylin += bool(hits); dv, dw, dc = v2-v1, w2-w1, a2-a1
            if dv < .05 and dw < .05:
                M = G.moment_max(R, v2)
                if M is not None and (1+arb(w1))*arb(v1)**3 > M: cnt['e'] += 1; continue
            if max(dv, dw, dc) < tol: bad.append((B, float(r), float(R))); continue
            j = max(range(3), key=lambda i: (dc*1.0, dv*1.5, dw*.5)[i]); l, h = B[2*j], B[2*j+1]; m = .5*(l+h); p, q = list(B), list(B); p[2*j+1] = m; q[2*j] = m; st += [tuple(p), tuple(q)]
    print("n=%d: c <= %.5f a priori; %s; boxes divided only because of the linear condition: %d; certificates used: %d of %d; largest c in a non-empty box: %.4f; %s" % (n, cmax, cnt, onlylin, len(used), len(certs), cneed, "ALL COVERED" if not bad else "NOT COVERED: %s" % bad[:3])); return not bad
if __name__ == "__main__":
    C = VC.read6(sys.argv[1]); good = set(int(l.split()[0]) for l in open(sys.argv[2]) if ' : VERIFIED' in l); t0 = time.time()
    print("# Curated by Paata Ivanisvili\n# certificates in the file: %d, verified: %d" % (len(C), len(good))); cover(C[0].n, [c for i, c in enumerate(C) if i in good]); print("# %.0f s" % (time.time()-t0))
