# Curated by Paata Ivanisvili
# Fixes of the paper audits on the two sheets of N055 (issue 6 of report 1; status of paper II). Issues 6 and 7 of report 2 were already made by the integrator.
import sys
p, kind = sys.argv[1], sys.argv[2]
t = open(p, encoding='utf-8').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:60]); t = t.replace(old, new)
rep(r"for $s<3$ this is the number in the table.)", r"for $s<3$, $s\ne2$, this is the number in the table.)")
assert t.count(r"the density can be estimated already at a larger scale; this is the worst case in step~6.") == 1
assert t.count(r"if it satisfies in addition a mild condition at small scales. Its proof") == 1
if kind == 'partial':
    rep(r"48~pp.; draft, paper audit pending)", r"48~pp.; paper final, passed two independent paper audits)")
    rep(r"One of the two independent audits of paper~II is finished (no mathematical error, small changes of wording), the other one is running.)", r"The two independent audits of paper~II are finished (no mathematical error, small changes of wording).)")
open(p, 'w', encoding='utf-8').write(t)
print('ok', p)
