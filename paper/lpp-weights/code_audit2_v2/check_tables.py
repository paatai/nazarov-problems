"""Compare Tables 1, 3, 4 of main.tex with regenerated outputs (paper audit 2, version 2)."""
import re, sys
tex = open(sys.argv[1]).read()
outdir = sys.argv[2]

def table_rows(label):
    end = tex.index(r'\label{%s}' % label)
    start = tex.rindex(r'\begin{tabular}', 0, end)
    body = tex[start:end]
    body = body[body.index(r'\midrule'):body.index(r'\bottomrule')]
    rows = []
    for line in body.split(r'\\'):
        line = line.replace(r'\midrule', '').strip()
        if not line:
            continue
        cells = [c.strip() for c in line.split('&')]
        rows.append(cells)
    return rows

def num(c):
    c = c.strip().strip('$')
    return float(c)

bad = 0; checked = 0
# Table 4
out = {}
for line in open(outdir + '/lower_tail_output.txt'):
    m = re.match(r'(\S+)\s+n=\s*(\d+).*mean\(MT/n\)=([\d.]+)\s+q01\(MT/n\)=([\d.]+)\s+min\(MT/n\)=([\d.]+)\s+E\[log2 C\]/n=([\d.]+)\s+q01\(log2 C/n\)=([\d.]+)', line)
    if m:
        out[(m.group(1), int(m.group(2)))] = [float(m.group(k)) for k in range(3, 8)]
law = None; qi = 0
for cells in table_rows('tab:lower'):
    if cells[0]:
        law = cells[0].replace(r'\texttt{', '').replace('}', ''); qi = 0
    for j, n in enumerate([50, 100, 200, 400]):
        v = num(cells[2 + j]); w = out[(law, n)][qi]; checked += 1
        if abs(v - w) > 1e-9:
            bad += 1; print('T4 mismatch', law, n, qi, v, w)
    qi += 1
print('Table 4: checked', checked, 'mismatches', bad)

# Table 1
b1 = 0; c1 = 0; out1 = {}
for line in open(outdir + '/counts_output.txt'):
    m = re.match(r'(\S+)\s+n=\s*(\d+).*E\[log2 C\]/n=([\d.]+)\s+q01\(log2 C/n\)=([\d.]+)\s+P\(C=1\)=([\d.]+)\s+P\(log2 C<=0.02n\)=([\d.]+)', line)
    if m:
        out1[(m.group(1), int(m.group(2)))] = [float(m.group(3)), float(m.group(4)), float(m.group(6))]
law = None; qi = 0
for cells in table_rows('tab:counts'):
    if cells[0]:
        law = cells[0].replace(r'\texttt{', '').replace('}', ''); qi = 0
    for j, n in enumerate([50, 100, 200, 400]):
        v = num(cells[2 + j]); w = out1[(law, n)][qi]; c1 += 1
        if abs(v - w) > 1e-9:
            b1 += 1; print('T1 mismatch', law, n, qi, v, w)
    qi += 1
print('Table 1: checked', c1, 'mismatches', b1)

# Table 3
b3 = 0; c3 = 0; out3 = {}
for line in open(outdir + '/propB_output.txt'):
    m = re.match(r'\s*law=(\S+)\s+n=\s*(\d+).*-ln\(LB_n\)/n=([\d.]+)\s+median\(A_n\)/n=([\d.]+)', line)
    if m:
        out3[(m.group(1), int(m.group(2)))] = (float(m.group(3)), float(m.group(4)))
for cells in table_rows('tab:propB'):
    law = cells[0].replace(r'\texttt{', '').replace('}', '')
    for j, n in enumerate([50, 100, 200, 400, 800]):
        v = num(cells[1 + j]); w = round(out3[(law, n)][0], 3); c3 += 1
        if abs(v - w) > 1e-9:
            b3 += 1; print('T3 mismatch', law, n, v, w)
    v = num(cells[6]); w = round(out3[(law, 800)][1], 2); c3 += 1
    if abs(v - w) > 1e-9:
        b3 += 1; print('T3 median mismatch', law, v, w)
print('Table 3: checked', c3, 'mismatches', b3)
