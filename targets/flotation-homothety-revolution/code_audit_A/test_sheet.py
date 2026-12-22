# Curated by Paata Ivanisvili
"""Apply PART 1 and the OLD/NEW changes of PART 2 of n123_text.tex to a COPY of the sheet N123 in /tmp and compile it.  The sheet itself is only read.
Usage: python3 test_sheet.py [output folder in /tmp] [B]      B = variant of PART 3 (this item is (13), a dummy item stands for (12))"""
import glob, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, '../../..'))
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/n123-audit-A-sheet'; assert out.startswith('/tmp/'); os.makedirs(out, exist_ok=True)
sheet = open(glob.glob(root + '/problems/N123-*/problem.tex')[0]).read(); text = open(here + '/n123_text.tex').read()
item = text.split('%BEGIN ITEM\n')[1].split('%END ITEM')[0]
B = sys.argv[2:] == ['B']; part3 = text.split('PART 3: if the planar')[1]
def lines(block, tag): return '\n'.join(l[6:] for l in block.split('\n') if l.startswith('% ' + tag + '|'))
b1, b7 = part3.split('% [B1]')[1].split('% [B7]')
if B: assert item.count(lines(b1, 'OLD')) == 1; item = item.replace(lines(b1, 'OLD'), lines(b1, 'NEW')).replace('\\item[(12)]', '\\item[(12)] (Dummy: text for the plane.)\n\\item[(13)]')
part2 = text.split('PART 2: changes elsewhere')[1].split('PART 3: if the planar')[0]
old, new, ch, n = [], [], [], 0
for l in part2.split('\n') + ['']:
    if l.startswith('% OLD|'):
        if new: ch.append((old, new)); old, new = [], []
        old.append(l[6:])
    elif l.startswith('% NEW|'): new.append(l[6:])
if new: ch.append((old, new))
for o, w in ch:
    o, w = '\n'.join(o), '\n'.join(w)
    if B: w = lines(b7, 'NEW') if 'Still open' in o else w.replace('item (12)', 'item (13)').replace('(11), (12)', '(11), (12), (13)')
    assert sheet.count(o) == 1, ('OLD text not found exactly once', o[:80]); sheet = sheet.replace(o, w); n += 1
end = '\\end{itemize}\n\n\\emph{Proof in brief.}'; assert sheet.count(end) == 1; sheet = sheet.replace(end, item + end)
open(out + '/problem.tex', 'w').write(sheet)
for k in range(3): r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'problem.tex'], cwd=out, capture_output=True, text=True, errors='replace')
log = open(out + '/problem.log', errors='replace').read()
print('changes applied: %d; exit code %d; overfull: %d; undefined: %d; multiply defined: %d; %s' % (n, r.returncode, log.count('Overfull'), len(re.findall('undefined', log)), log.count('multiply'),
      re.findall('Output written.*', log)))
for m in re.findall(r'Overfull.*', log): print('  ', m)
