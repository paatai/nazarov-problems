# Curated by Paata Ivanisvili
"""
Independent check of a complete certificate file for one dimension n (covariance position alone, all c>=1).
usage:  python3 check_cover.py n [first last]           one dimension (optional range of lines to verify; cover test always)
        python3 check_cover.py all n0 n1 [log.txt]       the dimensions n0..n1 one after the other; the result lines are appended to log.txt
Data (directory ../data relative to this file, or the environment variable BP5_DATA): n<n>_certs.jsonl (leaves), n<n>_state.json (only the entry "root" = root rectangle is used),
n<n>_pre.jsonl (V-mode certificates, if there are any); each file may be plain or xz-compressed (.xz appended).   Needs python-flint and numpy.   Exit code 0 only if everything is proved.

What is proved for dimension n when the output is  "THEOREM n=..: OK" :
  every K=-K in R^n with h*Funk(rho^m)=1 and C_K=s^2 Id is a ball.
Argument: put C=|B|/|K|=1/<rho^n>.  The pair (C,s) lies in the root rectangle [Clo,Chi]x[slo,shi] unless K is a ball:
  * C<Clo : H0(C)<=H0(Clo)<=1, so max rho<=s, while <rho^2> under rho^n d sigma/A is s^2 : rho constant.
  * s>shi (C>=Clo): min rho>=s L0(C)>=shi L0(Clo)>=1>=iota^(1/m): rho constant (min rho^m<=<rho^m>=iota).
  * s<slo : C s>=1/iota and iota<=C^(-m/n) give s>=C^(-1/n)>=Chi^(-1/n)>=slo for C<=Chi (for C<1 one even gets s>=1).
  * C>Chi, n>=25 : Chi>=CMAX(n)=1.40 (n<=26), 1.39 (n<=40), 1.35 (n<=89) is excluded by the gradient bound l.2203-2252 (coordinator's program part3_largeC_27_89.py).
  * C>Chi otherwise: s>=C^(-1/n) and L0(C)>=L0(Chi)>=1 give min rho^m>=C^(-m/n)>=iota : rho constant.
  (L0, H0 are nondecreasing in C: l.406 of main.tex; iota=<rho^m>, 1/(C s)<=iota<=min(1,C^(-m/n),C^(1/n)).)
  The leaf boxes cover the root rectangle; each leaf is 'empty' (no nonball), 'sdp' (a>0: contradiction) or
  'ball' (V<=-a/q, then the local criterion gives a ball).
"""
import sys, os, json, time, lzma
from flint import fmpq, arb
import rig, verify_cov as V, local as LC
from rig import Q, rup
if not __debug__: sys.exit('do not use python -O: the checker uses assert')
DATA = os.environ.get('BP5_DATA') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
LOG = []


def have(p): return os.path.exists(p) or os.path.exists(p + '.xz')


def opn(p):
    """plain file if it exists, otherwise the xz-compressed one"""
    return open(p) if os.path.exists(p) else lzma.open(p + '.xz', 'rt')


def say(*z):
    LOG.append(' '.join(str(t) for t in z)); print(*z, flush=True)


def covered(boxes, root):
    """exact test: the closed boxes [L,H]x[u,v]x[i1,i2] cover root rectangle x [0,2] (iota<=1; boxes without iota-interval have [0,2]).  Boxes with a slab in mubar have a 7th entry s0 (the reference value
    in the definition of mubar) and [i1,i2] is the mubar-interval: over every (C,s)-cell either the iota-intervals cover [0,2] or, for ONE value s0, the mubar-intervals cover [0,9] (9 = no upper bound)"""
    Clo, Chi, slo, shi = root
    cuts = sorted(set([Clo, Chi] + [z for b in boxes for z in b[:2] if Clo < z < Chi]))
    boxes = sorted(boxes, key=lambda b: b[0]); act = []; k = 0
    for a, b in zip(cuts, cuts[1:]):
        while k < len(boxes) and boxes[k][0] <= a: act.append(boxes[k]); k += 1
        act = [z for z in act if z[1] >= b]
        sc = sorted(set([slo, shi] + [z for t in act for z in t[2:4] if slo < z < shi]))
        for c, d in zip(sc, sc[1:]):
            here = [z for z in act if z[2] <= c and z[3] >= d]; good = False
            for key in set(z[6] if len(z) > 6 else None for z in here):
                pos = fmpq(0)
                for i1, i2 in sorted((z[4], z[5]) for z in here if (z[6] if len(z) > 6 else None) == key):
                    if i1 > pos: break
                    if i2 > pos: pos = i2
                if pos >= (2 if key is None else 9): good = True; break
            if not good: return False, (a, b, c, d)
    return True, len(cuts)


def main(n, first=0, last=None):
    t0 = time.process_time(); m = n - 1
    assert rig.lines_proved()
    lines = [json.loads(z) for z in opn(os.path.join(DATA, 'n%d_certs.jsonl' % n))]
    S = json.load(opn(os.path.join(DATA, 'n%d_state.json' % n)))
    root = [Q(z) for z in S['root']]; Clo, Chi, slo, shi = root
    CM = rig.CMAX(n)                                               # C >= CM is excluded a priori (n>=27)
    ok_root = rig.H0_up(n, Clo) <= 1 and (rig.L0_low(n, Chi) >= 1 or (CM is not None and Chi >= CM)) and shi * rig.L0_low(n, Clo) >= 1 and arb(Chi) ** fmpq(-1, n) >= arb(slo) and Clo < 1 < Chi
    boxes = [[Q(z) for z in c['box'] + (c['mu'] if 'mu' in c else c.get('iota', ['0', '2']))] for c in lines]
    assert not any('mu' in c and 'iota' in c and [Q(z) for z in c['iota']] != [0, 2] for c in lines)
    cov, info = covered(boxes, root)
    say('n', n, 'leaves', len(lines), 'root ok', bool(ok_root), 'cover', cov, info)
    pf = os.path.join(DATA, 'n%d_pre.jsonl' % n); pre = {}; memo = {}
    if have(pf):
        for z in opn(pf): z = json.loads(z); pre[z['id']] = z
    assert not any(k in y for z in lines + list(pre.values()) for y in [z] + (z.get('passes') or []) for k in ('mu', 'mm')), 'fields mu, mm (slab in mubar): not described in the proof text, not used by any certificate'

    def bound(c):
        """proved bound V1 of <(y-iota)^2> on the box of c, from the certificates listed in c['pre'] (their boxes contain the box of c)"""
        best = None
        for i_ in c.get('pre', []):
            p_ = pre[i_]; assert p_['n'] == c['n'] and p_.get('vm') and 'rR' not in p_; B_ = [Q(z) for z in p_['box']]; b_ = [Q(z) for z in c['box']]
            B_ += [Q(z) for z in p_.get('iota', ['0', '2'])]; b_ += [Q(z) for z in c.get('iota', ['0', '2'])]
            if 'mu' in p_:                                               # bound proved on a mubar-slab: the slab of c must lie in it (same s0)
                m1, m2 = [Q(z) for z in p_['mu']], [Q(z) for z in c.get('mu', ['0', '9', '0'])]
                if not (m1[2] == m2[2] and m1[0] <= m2[0] and m2[1] <= m1[1]): raise V.Fail('pre slab does not contain the slab')
            if not all(B_[k] <= b_[k] and b_[k + 1] <= B_[k + 1] for k in (0, 2, 4)): raise V.Fail('pre box does not contain the box')
            if i_ not in memo:
                r_ = V.verify(p_, fmpq(1), stats=st, V1=bound(p_)); assert r_[0] == 'ok' and r_[2] > 0; memo[i_] = max(fmpq(0), -r_[1] / r_[2])
            best = memo[i_] if best is None or memo[i_] < best else best
        return best
    st = {}; cnt = dict(empty=0, sdp=0, ball=0); bad = 0; amin = None; Vmax = None; worst = 0
    for i, c in enumerate(lines[first:last]):
        assert c['n'] == n
        L, H, u, v = [Q(z) for z in c['box']]
        try:
            if c['type'] == 'empty':
                g0 = V.box_constants(n, L, H, u, v, fmpq(1)); good = g0[0] == 'empty' or ('iota' in c and max(g0[1]['il'], Q(c['iota'][0])) > min(g0[1]['ih'], Q(c['iota'][1])))
            elif c['type'] == 'sdp':
                assert 'rR' not in c
                res = V.verify(c, fmpq(1), stats=st, V1=bound(c))
                good = res[0] == 'empty' or (res[0] == 'ok' and res[1] > 0 and res[2] >= 0)
                if res[0] == 'ok': amin = res[1] if amin is None or res[1] < amin else amin
            else:
                il = 1 / (H * v); V0 = None; rb, Rb = None, None; good = True; cmax = rup(arb(1 / il) ** fmpq(n, m)); inf = {}
                pss = c.get('passes') or [c]; assert all(bool(z.get('gm')) == bool(pss[0].get('gm')) and not z.get('vm') and 'iota' not in z for z in pss)   # all passes bound the same functional, on the whole box
                if c.get('triv'):                                        # entropy bound without a certificate: <f_o log f_o> <= m log <rho_o^n> <= m log(il^(-n/m)/L)  (Jensen for f_o dsigma; rho_o=iota^(-1/m) rho, <rho_o^n>=iota^(-n/m)/C)
                    assert all(z.get('gm') for z in pss); V0 = rup((arb(il) ** fmpq(-n, m) / arb(L)).log() * m, 10 ** 9)
                for ps in pss:
                    assert ps['n'] == n and ps['box'] == c['box']; gm = bool(ps.get('gm'))
                    if 'rR' in ps:                                       # radii improved by the bound V0 (variance, or entropy in G-mode) of the previous pass
                        r_, R_ = Q(ps['rR'][0]), Q(ps['rR'][1])
                        if gm:
                            B, Lr, kB, kL = ps['ax']; B = Q(B); good &= V0 is not None and LC.axes_entropy(n, V0, B, Q(Lr) if Lr is not None else fmpq(1, 100), kB, kL or kB)
                        else:
                            k, B, Lr = ps['ax']; B = Q(B); good &= V0 is not None and LC.axes(n, V0, k, B, Q(Lr) if Lr is not None else fmpq(1, 100))
                        # c/R>B, r/c>Lr in the normalisation <rho^m>=1  ->  R<1/(iota B), r>Lr/iota here (iota<=1)
                        Rb = min(1 / (il * B), Rb) if Rb is not None else 1 / (il * B)
                        rn = Q(Lr) if Lr is not None else fmpq(0); rb = max(rb, rn) if rb is not None else rn
                        K0 = V.box_constants(n, L, H, u, v, fmpq(1))[1]
                        good &= r_ <= max(rb, K0['r']) and R_ >= min(Rb, K0['R'])
                    res = V.verify(ps, fmpq(1), stats=st); good &= res[0] == 'ok' and res[2] > 0
                    V0 = -res[1] / res[2] / (il if gm else il * il)      # variance resp. entropy bound in the normalisation <rho^m>=1
                if gm:
                    B, Lr, kB, kL = ps['lx']; good &= LC.local_ok_entropy(n, V0, cmax, Q(B), Q(Lr), kB, kL, inf)
                else: good &= LC.local_ok(n, V0, cmax, inf)
                Vmax = V0 if Vmax is None or V0 > Vmax else Vmax; worst = max(worst, inf.get('ratio', 9))
        except V.Fail as e:
            good = False; say('  line', first + i, 'FAIL', e, c['box'])
        cnt[c['type']] += 1
        if not good: bad += 1; say('  line', first + i, 'NOT VERIFIED', c['type'], c['box'])
    whole = first == 0 and last is None
    say('n', n, cnt, 'not verified', bad, 'radial pieces', st.get('pieces'), 'max bisection depth', st.get('depth'), 'min a %.3g' % (float(arb(amin)) if amin is not None else 0),
          'ball boxes: V0<=%.3g, local ratio %.3f' % (float(arb(Vmax)) if Vmax is not None else 0, worst), 'cpu %.0f s' % (time.process_time() - t0))
    if whole: say('THEOREM n=%d: %s' % (n, 'OK' if ok_root and cov and bad == 0 else 'NOT PROVED'))
    return bool(ok_root and cov and bad == 0)


if __name__ == '__main__':
    if sys.argv[1] == 'all':
        allok = True
        for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            del LOG[:]
            try: good = main(n) if have(os.path.join(DATA, 'n%d_certs.jsonl' % n)) else say('THEOREM n=%d: NO DATA' % n)
            except Exception as e: good = False; say('THEOREM n=%d: ERROR %s: %s' % (n, type(e).__name__, e))
            allok = allok and bool(good)
            if len(sys.argv) > 4: open(sys.argv[4], 'a').write(time.strftime('%Y-%m-%d %H:%M:%S ') + '\n' + '\n'.join(LOG) + '\n')
        sys.exit(0 if allok else 1)
    a = [int(z) for z in sys.argv[1:]]
    sys.exit(0 if main(a[0], *(a[1:] if len(a) > 1 else ())) else 1)
