# Curated by Paata Ivanisvili
# The corrections F1-F3 of the hostile audit of the fourth text as old/new pairs.  Usage: python3 apply_fixes_4.py <folder with constructor_4.md> <output folder>
# The audited text stays unchanged; the corrected one is written as constructor_4_v2.md.  Every old text must occur exactly once.
import sys,hashlib,os
S,O=sys.argv[1:3]; md=lambda b:hashlib.md5(b).hexdigest()
A=[
('F3a',"**Status: Theorem N and Corollary O PROVED from Theorem J (`constructor_3.md`, frozen, not yet audited) and Section 6 of [3A]; not audited.**","**Status: Theorem N and Corollary O PROVED from Theorem J (`constructor_3.md`, both checks passed) and Section 6 of [3A]. State of the checks: `AUDIT.md`.**"),
('F1a',"|E'| <= a, |Sigma'| <= b, Y >= 10^9 a log m,","|E'| <= a, |Sigma'| <= b, Y >= 10^9 max(a,b) log m,"),
('F2',"The conditions (1.2) of [3A] are the two conditions above, if c_2 is small enough.","The conditions (1.2) of [3A] are the two conditions above, if c_2 is small enough. The number N_0 in Lemma 2 of [3A] need not be ceil(8m). For a function of the level m' the proof there uses only 8m' <= N_0 <= 9m' (N_0 <= 9m' for R_X <= S_X/24, and N_0 >= 8m' for the part |s| > R_X in Proposition 5 and for the terms e^{-N_0} in Proposition 8); kappa = 1+log N_0. We take N_0 = ceil(8m) for the level m in (i) and for the level m' = 0.94m in (iii); this is allowed, because 8m' <= ceil(8m) <= 8.52m'+1 <= 9m' for large m. So the function beta is the same in both variables."),
('F1b',"(iii) Apply (i) to the function G^# = conj(G^), for which E' and Sigma' change their roles, with 0.94m in place of m (c_2 is chosen a little smaller):","(iii) Apply (i) to the function G^# = conj(G^), for which E' and Sigma' change their roles, with 0.94m in place of m (c_2 is chosen a little smaller; here the first column needs Y >= 2.4*10^7 kappa b, which holds):"),
('F1c',"Its conditions: Y >= M^3 >= 10^9 a log M;","Its conditions: Y >= M^3 >= 10^9 max(a,b) log M, since a, b <= ab <= M;"),
('F3b',"So P gamma_s(D)gamma_s g = P g + O(e^{-m}).","So P gamma_s(D)gamma_s g = P g + O(e^{-m}) for every g with ||g|| <= 1."),
('F3c',"such that all critical scales are contained in a union of N non-empty disjoint intervals of integers with J elements altogether (J := 1 if N = 0), and","such that all critical scales are contained in a union of N non-empty disjoint intervals of integers with J elements altogether (J := 1 if N = 0; the intervals may contain scales that are not critical), and"),
]
src='constructor_4.md'; b=open(os.path.join(S,src),'rb').read(); m=md(b); t=b.decode('utf-8')
for i,o,n in A:
    c=t.count(o); assert c==1,(i,c,o[:90]); t=t.replace(o,n)
head='Curated by Paata Ivanisvili\n'; assert t.startswith(head)
t=head+'\n*(Version 2, 30 December 2026: `'+src+'`, md5 '+m+', with the corrections F1-F3 of the hostile audit (`audit_hostile_4.md`). The audited version is kept unchanged.)*\n'+t[len(head):]
open(os.path.join(O,'constructor_4_v2.md'),'w',encoding='utf-8').write(t); print(m,len(A),'replacements, md5',md(t.encode('utf-8')))
