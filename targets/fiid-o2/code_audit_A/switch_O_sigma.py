"""Which cases of switch_O.py the negative control 'break2' actually perturbs (auditor's code).

'break2' replaces the hop a^{3 sigma} (sigma = +1 at a lower rung end of P_0, -1 at an upper rung end) by a^{+3}.
It changes the gadgets only if sigma = -1 occurs at some hop point of the forward or the reverse template; in the
other cases 'break2' coincides with the normal mode and cannot fail.  Likewise 'break1' (reverse gadget started at
height q instead of 3q) changes the displacement of the b-steps only if t^{2q} is not central, i.e. 3 does not divide q.

Usage: python3 switch_O_sigma.py      (no argument: the templates are built in the normal mode)
"""

import sys

sys.argv = sys.argv[:1]

from switch_O import G, SystemO  # noqa: E402

CASES = [
    (1, (1, 0), 1), (5, (1, 0), 1), (5, (1, 1), 1), (7, (1, 0), 1), (5, (2, -1), 2), (7, (0, 1), 1),
    (3, (1, 0), 1, ((1, 0, 1),)), (9, (1, -1), 1, ((0, 1, 2),)), (11, (1, 0), 1),
    (15, (1, 2), 1, ((1, 0, 2),)), (5, (1, 0), 5, ((0, 1, 6),)),
]


def sigmas(sysO, tmpl):
    """sigma at each hop, recovered from consecutive template points (hop = a^{3 sigma})."""
    out = []
    for i in range(1, len(tmpl) - 1, 2):
        g, g2 = tmpl[i], tmpl[i + 1]
        d = G.mul(G.inv(g), g2)
        if d == G.pow(sysO.a, 3):
            out.append(1)
        elif d == G.pow(sysO.a, -3):
            out.append(-1)
        else:
            raise AssertionError('not a hop')
        assert out[-1] == (1 if sysO.lower(0, g) else -1)
    return out


def main():
    for c in CASES:
        q, w, k = c[:3]
        extra = c[3] if len(c) > 3 else ()
        s = SystemO(q, w, k, extra)
        sf, sr = sigmas(s, s.fwd), sigmas(s, s.rev)
        hops = len(sf) + len(sr)
        down = sf.count(-1) + sr.count(-1)
        print('q=%d w=%s k=%d L=%d: hops=%d, hops with sigma=-1: %d -> break2 %s; 3|q: %s -> break1 %s'
              % (q, w, k, s.L, hops, down, 'perturbs' if down else 'vacuous',
                 q % 3 == 0, 'vacuous' if q % 3 == 0 else 'perturbs'))


if __name__ == '__main__':
    main()
