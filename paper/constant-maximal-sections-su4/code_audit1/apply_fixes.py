# Curated by Paata Ivanisvili
# Applies the corrections C1-C3 of n110_AUDIT_paper_su4_1.md to a copy. Usage: python3 apply_fixes.py main.tex check_identities.py outdir
import sys, os
tex=[(r"$25$ in (4) and $27$ for $Sp(4)$.", r"$25$ in (4), and $27$ for $SO(7)$ in (1) and for $Sp(4)$."),
     (r"$Sp(3)$ and $F_4$ in \texttt{constructor\_A9.md}, the other proof", r"$Sp(3)$ and $F_4$ in \texttt{constructor\_A9.md}, which uses the formulas of the folder \texttt{targets/maximal-sections-cartan}, the other proof")]
py=[("X, Y, Z, s, S, gam, p = sp.symbols('X Y Z s S gamma p')", "print('Curated by Paata Ivanisvili')\nX, Y, Z, s, S, gam, p = sp.symbols('X Y Z s S gamma p')")]
os.makedirs(sys.argv[3],exist_ok=True)
for f,L in ((sys.argv[1],tex),(sys.argv[2],py)):
    t=open(f).read()
    for a,b in L: assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
    open(os.path.join(sys.argv[3],os.path.basename(f)),'w').write(t)
print('ok:',len(tex)+len(py),'replacements, every old text occurs exactly once')
