import numpy as np, glob, re, ast
from collections import defaultdict
agg = defaultdict(float); Sd = defaultdict(int)
for f in sorted(glob.glob('exp10_seed20*.npy')):
    a, s = np.load(f, allow_pickle=True)
    for k, v in a.items(): agg[k] += v
    for k, v in s.items(): Sd[k] += v
print(dict(agg)); print('S distribution (complete zeros):', dict(sorted(Sd.items())))
print('mean S = %.4f (8/3=%.4f), mean N = %.4f' % (agg['S']/agg['zeros'], 8/3, agg['N']/agg['zeros']))
print('complete maxima: mean deg = %.4f, mean M = %.4f, P(M<deg) = %.4f, deficit/max = %.4f' % (
    agg['deg']/agg['maxima'], agg['M']/agg['maxima'], agg.get('M<deg',0)/agg['maxima'], (agg['deg']-agg['M'])/agg['maxima']))
print('intensities: saddles %.4f (0.4244), maxima %.4f (0.1061), skeleton loops %.5f per unit area = %.4f per maximum' % (
    agg['saddles_inner']/agg['area'], agg['max_inner_kac']/agg['area'], agg['skeleton_loops']/agg['area'],
    agg['skeleton_loops']/agg['area']/(1/(3*np.pi))))
# correspondence M<deg <-> skeleton loop maxima
sk, md = set(), []
for f in sorted(glob.glob('exp10_seed20*.log')):
    for line in open(f):
        m = re.match(r'seed (\d+) it (\d+): SKELETON LOOP saddle .* max \((.*?)\) zeros', line)
        if m:
            sk.add((m.group(1), m.group(2), re.sub(r'np\.float64\(([-\d.e]+)\)', r'\1', m.group(3))))
        m = re.match(r'seed (\d+) it (\d+): M<deg at max \((.*?)\): deg (\d+), M (\d+)', line)
        if m:
            md.append((m.group(1), m.group(2), re.sub(r'np\.float64\(([-\d.e]+)\)', r'\1', m.group(3)), int(m.group(4)), int(m.group(5))))
print('M<deg events:', len(md), ' of which at a skeleton-loop maximum:', sum((a, b, c) in sk for a, b, c, _, _ in md))
print('deg at M<deg maxima:', sorted(d for *_, d, _ in md), ' deficits:', sorted(d - M for *_, d, M in md))
