# Curated by Paata Ivanisvili
# N121, paper centres-planar-table: all replacements of the merge of the two paper audits (A1, A2 = number of the issue in AUDIT_paper_1/2.md).
# Usage: python3 merge_fixes.py old_main.tex new_main.tex   (old_main.tex = audited draft 0.1). Every old text must occur exactly once.
import hashlib, sys
F = [
("A1.5, A2.5", r"\date{Draft, version 0.1, \today}", r"\date{Version 1.0, 30 December 2026}"),
("A1.2", r"Its boundary consists of segments, arcs of the circumscribed circle and arcs of catenaries (for $b$ and $o$), of curves parallel to catenaries (for $s$ and $b$) or of elastic curves (for $g$ and $o$).",
 r"Its boundary consists of a segment, an arc of the circumscribed circle and two arcs of catenaries (for $b$ and $o$), of a segment and an arc of a curve parallel to a catenary (for $s$ and $b$), or of three segments, an arc of the circumscribed circle and two arcs of elastic curves (for $g$ and $o$)."),
("A1.1, A2.2", r"for the width in a given direction and for the diameter; for all dimensions see \cite{MRTY}.",
 r"for the width in a given direction, the diameter and the perimeter; for the width and the diameter in all dimensions see \cite{MRTY}."),
("A1.1, A2.2", r"Yaskin \cite{NRY}; the entries for $\wb(K)$ and $R$ follow from the one for $\diam K$.",
 r"Yaskin \cite{NRY}: the entry for $\wb(K)$ is their bound $|g-b|\le\frac1{12}L(K)$, and the entry for $R$ follows from the one for $\diam K$, because $\diam K\le2R$ and thin isosceles triangles are optimal."),
("A2.4", r"the constant for the diameter was found by Eggleston \cite{Egg}, the one for $R$",
 r"the constant for the diameter was found by Eggleston \cite{Egg} (he prints $0.2140\ldots$; his equation gives $0.21393\ldots$), the one for $R$"),
("A2.1", "with half-widths $10^{-12}$ and a centre near\n\\[\n(0.42665687144,\\ 0.12385920270,\\ -0.04999619110)\n\\]",
 "with half-widths $10^{-15}$ and a centre near\n\\[\n(0.42665687144034,\\ 0.12385920269795,\\ -0.04999619110195)\n\\]"),
("A2.1", r"satisfies $|\pi m-0.26349020013|\le7\cdot10^{-12}$.", r"satisfies $|\pi m-0.26349020013107|\le9\cdot10^{-15}$."),
("A1.3", r"(P3) needs $983$ intervals and (P4) $29$ intervals.", r"The program treats $983$ intervals for (P3) and $29$ for (P4), including those that were divided further."),
("A1.3", r"($2097$ boxes);", r"($2097$ boxes, including those that were divided further);"),
("A2.3", r"in one of the two excluded sets or outside of $4m\le G\le G_0$.",
 r"in one of the two excluded sets or outside of $4m\le G\le G_0$. (In the direction of $S$ such a box may reach over the end $0.05$ or $0.3$ by less than $10^{-14}$; these points belong also to the next strip of boxes, which begins at this end.)"),
("A1.3", r"The result is a cover with $19386$ boxes.", r"The program treats $19386$ boxes; $10388$ of them form the cover, the others were divided further."),
("A1.4", r"computed as a polygon with $4001$ vertices from the definitions of $s$, $b$ and the diameter, $|s-b|/\diam K=0.0405778783$.",
 r"computed as a polygon with $8000$ vertices from the definitions of $s$, $b$ and the diameter (\prog{test\_bodies.py}), $|s-b|/\diam K=0.040577880$."),
]
if __name__ == "__main__":
    b = open(sys.argv[1], "rb").read()
    if hashlib.md5(b).hexdigest() != "7abeeb824f7698493f627af46b1044e7": sys.exit("not the audited draft")
    t = b.decode()
    for name, old, new in F:
        if t.count(old) != 1: sys.exit("%s: old text occurs %d times" % (name, t.count(old)))
        t = t.replace(old, new)
    open(sys.argv[2], "w").write(t); print(len(F), "replacements, md5", hashlib.md5(t.encode()).hexdigest())
