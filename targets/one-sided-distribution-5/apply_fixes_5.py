# Curated by Paata Ivanisvili
# The corrections S1, S2 of the hostile audit of the fifth text as old/new pairs.  Usage: python3 apply_fixes_5.py <folder with constructor_5.md> <output folder>
# The audited text stays unchanged; the corrected one is written as constructor_5_v2.md.  Every old text must occur exactly once.
import sys,hashlib,os
S,O=sys.argv[1:3]; md=lambda b:hashlib.md5(b).hexdigest()
A=[
('head',"**Status: Theorems P, Q and Corollary R PROVED (Sections 2-8); not audited.**","**Status: Theorems P, Q and Corollary R PROVED (Sections 2-8). State of the checks: `AUDIT.md`.**"),
('S1',"The rest is as in `constructor_4.md`, Step T, (ii), (iii):","The rest is as in `constructor_4_v2.md`, Step T, (ii), (iii). In both applications of the claim we take the cut-off $\\theta$ of [3A], Lemma 2, with $N_0=\\lceil8m\\rceil$ and $\\kappa_m=1+\\log N_0$; so $\\beta$ is the same function in $x$ and in $\\xi$. For the second application the level is $m'=m-\\frac{C_3L}3-\\log2$; the proof in [3A] needs only $8m'\\le N_0\\le9m'$, and this holds if $C_3c_3\\le\\frac14$ and $m$ is large. The claim is used there with $b$ in place of $a$, with the same $J'$, and with $L$ computed with $m$; its hypothesis $L\\le c_3m'$ holds after replacing $c_3$ by $\\frac{c_3}2$, and $Y\\ge m^3\\ge m'^2\\max(a,b)$. So:"),
('S2',"$C,c>0$ are absolute constants that do **not** depend on $A$; $C_A$ may depend on $A$.","$C,c>0$ are absolute constants that do **not** depend on $A$; $C_A$ may depend on $A$. (Letters with two meanings: $\\omega$ is the parameter of Theorem P and, in the proof at the end of Section 7, a cut-off; $\\omega'$ is an integration variable; $H$ is a function in Sections 4-6, an integer in Section 8 and a height in [3A].)"),
]
src='constructor_5.md'; b=open(os.path.join(S,src),'rb').read(); m=md(b); t=b.decode('utf-8')
for i,o,n in A:
    c=t.count(o); assert c==1,(i,c,o[:90]); t=t.replace(o,n)
head='Curated by Paata Ivanisvili\n'; assert t.startswith(head)
t=head+'\n*(Version 2, 30 December 2026: `'+src+'`, md5 '+m+', with the corrections S1, S2 of the hostile audit (`audit_hostile_5.md`). The audited version is kept unchanged. The conditions on X in Theorems P, Q and Corollary R are superfluous: Section 4, D1, of that audit.)*\n'+t[len(head):]
open(os.path.join(O,'constructor_5_v2.md'),'w',encoding='utf-8').write(t); print(m,len(A),'replacements, md5',md(t.encode('utf-8')))
