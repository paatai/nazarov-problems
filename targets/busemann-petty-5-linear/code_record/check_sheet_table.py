# Curated by Paata Ivanisvili
# Compares the table in the outline of the proof on the sheet N112 with the outputs of the programs and with the certificate files.
#   usage: python3 check_sheet_table.py > check_sheet_table.txt
import re, glob, os, json, math
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = open(glob.glob(os.path.join(T, '../../problems/N112-*/problem.tex'))[0]).read()
part = {5: 'A3', 6: 'A2', 7: 'A3', 8: 'A3', 9: 'A4', 10: 'A4', 11: 'A4', 12: 'A5', 13: 'A6'}
rows = re.findall(r'^\$(\d+)\$&\$([^$]*)\$&\$(\d+)\$&\$([\d\\,]+)\$&\$([\d\\,]+)\$&\$([\d.]+)\$&\$(\d+)\$', S, re.M); num = lambda s: int(s.replace('\\,', '')); ok = True
print('# Curated by Paata Ivanisvili')
m = re.search(r'newcommand\{\\settled\}\{(\d+)\\le n\\le(\d+)\}', S); dims = list(range(int(m[1]), int(m[2])+1)); print('dimensions in the preamble:', dims, '; rows of the table:', [int(r[0]) for r in rows]); ok &= dims == [int(r[0]) for r in rows]
D = lambda n: {5: f'{T}/code_blind_A3/n5', 13: f'{T}/code_blind_A6/n13'}.get(n, f'{T}/code_blind_A4/n{n}')      # certificates of the second proof
second = lambda n: (sum(1 for _ in open(f'{T}/code_blind_A2/certs_n6.json'))+sum(1 for _ in open(f'{T}/code_blind_A2/strips_n6.json'))+1 if n == 6 else
    sum(1 for f in glob.glob(f'{T}/code_blind_A3/certs_n{n}.txt')+glob.glob(f'{T}/code_blind_A3/strips_n{n}.txt') for _ in open(f))+1 if n in (7, 8) else
    sum(1 for f in glob.glob(D(n)+'/*.txt') for l in open(f) if l.strip())+len(glob.glob(D(n)+'/corner*.json')))
for n, ex, ce, bo, cl, ra, se in rows:
    n = int(n); d = f'{T}/code_{part[n]}'; V = [l for l in open(f'{d}/verify_n{n}.txt') if ' : VERIFIED' in l]; bad = [l for l in open(f'{d}/verify_n{n}.txt') if 'NOT_VERIFIED' in l]; c = open(f'{d}/cover_n{n}.txt').read()
    boxes = sum(int(re.search(r'(?:cells|boxes)=(\d+)', l)[1]) for l in V); cells = int(re.search(r'(\d+) parameter cells', c)[1]); R = float(re.search(r'R/r <= ([\d.]+)', c)[1])
    tok = [l for l in open(f'{d}/certs_n{n}.txt') if not l.startswith('#')]; e = tok[2].split()
    t = [e == ex.replace('\\,', ' ').replace(',', ' ').split(), len(V) == int(ce) and not bad, boxes == num(bo), cells == num(cl) and 'ALL COVERED' in c, 0 <= float(ra)-R < .00101, second(n) == int(se)]
    print('n=%d: exponents %s, certificates %d, boxes %d, cells %d, R/r %.6f, second proof %d : %s' % (n, e, len(V), boxes, cells, R, second(n), 'agrees' if all(t) else 'DIFFERENT %s' % t)); ok &= all(t)
print('RESULT:', 'the table agrees with the files' if ok else 'ERROR')
