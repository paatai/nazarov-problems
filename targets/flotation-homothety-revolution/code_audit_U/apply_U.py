# Curated by Paata Ivanisvili
"""Apply the OLD/NEW changes of n123_text_U.tex to a COPY of the sheet N123 in /tmp and compile it.  The sheet itself is only read.
Usage: python3 apply_U.py [output folder in /tmp] [C] [O]      C = also the changes for the case that the planar theorem on buoyancy is on the sheet; O = also the optional change [O1]"""
import glob, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, '../../..'))
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/n123-audit-U-sheet'; assert out.startswith('/tmp/'); os.makedirs(out, exist_ok=True)
sheet = open(glob.glob(root + '/problems/N123-*/problem.tex')[0]).read(); text = open(here + '/n123_text_U.tex').read()
main, comb = text.split('% ================= [C1], [C2]'); comb, opt = comb.split('% ================= [O1]')
def changes(block):
    old, new, ch = [], [], []
    for l in block.split('\n'):
        if l.startswith('% OLD|'):
            if new: ch.append(('\n'.join(old), '\n'.join(new))); old, new = [], []
            old.append(l[6:])
        elif l.startswith('% NEW|'): new.append(l[6:])
    return ch + [('\n'.join(old), '\n'.join(new))]
n = 0
for o, w in changes(main) + (changes(comb) if 'C' in sys.argv[2:] else []) + (changes(opt) if 'O' in sys.argv[2:] else []):
    assert sheet.count(o) == 1, ('OLD text not found exactly once', sheet.count(o), o[:90]); sheet = sheet.replace(o, w); n += 1
open(out + '/problem.tex', 'w').write(sheet)
for k in range(3): r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'problem.tex'], cwd=out, capture_output=True, text=True, errors='replace')
log = open(out + '/problem.log', errors='replace').read()
print('changes applied: %d; exit code %d; overfull: %d; undefined: %d; multiply defined: %d; %s' % (n, r.returncode, log.count('Overfull'), len(re.findall('undefined', log)), log.count('multiply'), re.findall('Output written.*', log)))
for m in re.findall(r'Overfull.*', log): print('  ', m)
