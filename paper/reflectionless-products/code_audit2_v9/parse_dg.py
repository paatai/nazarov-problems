import re, glob, os
os.chdir('/workspace/paper/reflectionless-products/code')
files = ['dg_test_run1.txt','dg_test2_heavy.txt','dg_test2_random.txt','dg_test2_cantor.txt','dg_refine_atom.txt','dg_refine_random.txt','dg_adv_b05_n8.txt','dg_adv_b09_n8.txt','dg_adv_b09_n14.txt','check_medium.txt','dgmin_test.txt','k9p_check.txt']
tot=0; allvals=[]
for f in files:
    L=[l for l in open(f) if not ('RuntimeWarning' in l or 'np.sign' in l)]
    vals=[]
    betas=set()
    for l in L:
        m=re.search(r'min gap/avgw=([0-9.]+)',l) or re.search(r'min ratio=([0-9.]+)',l)
        b=re.search(r'beta=([0-9.]+)',l)
        if b: betas.add(float(b.group(1)))
        if m and 'best' not in l: vals.append((float(m.group(1)),l.strip()[:150]))
    tot+=len(vals)
    if vals:
        mn=min(vals)
        print(f'{f}: {len(vals)} rows, betas={sorted(betas)}, min={mn[0]}  <- {mn[1]}')
    allvals+= [(v,f,l) for v,l in vals]
print('total rows', tot)
rest=[x for x in allvals if x[1] not in ('dg_refine_random.txt','check_medium.txt','dgmin_test.txt','k9p_check.txt')]
rest.sort()
print('smallest 5 among DG tests (excluding refine_random):'); [print(' ',x[0],x[1],x[2][:120]) for x in rest[:5]]
