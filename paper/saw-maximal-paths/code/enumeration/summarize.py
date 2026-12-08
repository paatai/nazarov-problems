#!/usr/bin/env python3
"""Summarise /tmp/nh/*.txt produced by run_all.sh (one line per pattern: holes Lmax N0 N1 N2 maskhex,
N0 = #open SAWs of Lmax steps from the source, N1, N2 for Lmax-1, Lmax-2)."""
import glob, math, os, re, sys

def comp_size(mask, mx, my, src):
    seen, stack = {src}, [src]
    while stack:
        x, y = stack.pop()
        for u, v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= u < mx and 0 <= v < my and (mask >> (mx * v + u)) & 1 and (u, v) not in seen:
                seen.add((u, v)); stack.append((u, v))
    return len(seen)

def grid(mask, mx, my, src):
    rows = []
    for y in range(my - 1, -1, -1):
        rows.append(''.join('S' if (x, y) == src else ('.' if (mask >> (mx * y + x)) & 1 else '#') for x in range(mx)))
    return ' / '.join(rows)

def q(v, t):
    v = sorted(v)
    return v[min(len(v) - 1, int(t * len(v)))]

def params(tag):
    m = re.match(r'e[123]_(\d+)(?:x(\d+))?([cm]?)', tag)
    if tag.startswith('e3_'):
        mx, my = int(m.group(1)), int(m.group(2)); return mx, my, (0, 0)
    mx = my = int(m.group(1))
    src = (0, 0) if m.group(3) == 'c' else ((mx - 1) // 2, (mx - 1) // 2)
    return mx, my, src

files = sorted(glob.glob('/tmp/nh/*.txt'))
print('r_j := log2 N[Lmax-j] / (Lmax-j); ham% := share of patterns with Lmax = |C(0)| - 1; patterns with Lmax < 8 skipped')
print('%-16s %5s %4s %6s %6s | %-20s | %-20s | %-20s | worst pattern (rows top to bottom; S source, # hole)' %
      ('run', 'pats', 'skip', 'ham%', 'Lmed', 'r0 min/q10/med', 'r1 min/q10/med', 'r2 min/q10/med'))
for f in files:
    tag = os.path.basename(f)[:-4]
    mx, my, src = params(tag)
    R0, R1, R2, L, ham, worst, skip = [], [], [], [], 0, None, 0
    for line in open(f):
        h, lm, n0, n1, n2, mk = line.split()
        lm, n0, n1, n2, mk = int(lm), int(n0), int(n1), int(n2), int(mk, 16)
        if lm < 8:
            skip += 1
            continue
        r0 = math.log2(n0) / lm; R0.append(r0)
        R1.append(math.log2(n1) / (lm - 1) if n1 else 0.0)
        R2.append(math.log2(n2) / (lm - 2) if n2 else 0.0)
        L.append(lm)
        if lm == comp_size(mk, mx, my, src) - 1:
            ham += 1
        if worst is None or r0 < worst[0]:
            worst = (r0, lm, n0, mk)
    if not R0:
        continue
    fmt = lambda v: '%.3f/%.3f/%.3f' % (min(v), q(v, 0.1), q(v, 0.5))
    print('%-16s %5d %4d %5.0f%% %6d | %-20s | %-20s | %-20s | Lmax=%d N=%d  %s' %
          (tag, len(R0), skip, 100.0 * ham / len(R0), q(L, 0.5), fmt(R0), fmt(R1), fmt(R2), worst[1], worst[2],
           grid(worst[3], mx, my, src) if mx * my <= 49 else ''))
