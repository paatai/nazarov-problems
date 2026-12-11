import sys
src, dst, variant = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding='utf-8').read()
R1_old = r"At a point of $A'$ that $\nu$ charges on one side only, Theorem~\ref{thm:noSC} gives no bound for the density, and we have no such reduction."
R1_new = r"At a point of $A'$ that $\nu$ charges on one side only, Corollary~\ref{cor:H1atoms} does not apply as stated."
O1_new = (r"\newinpaper\ The reduction also holds at a point $x\in A'$ that $\nu$ charges on one side only, provided $\nu((-\infty,x))>0$ and $\nu((x,\infty))>0$. "
          r"Indeed, Theorem~\ref{thm:densitywindow} needs mass of $\nu$ in $(a,a')$ and in $(b',b]$, not near $x$: for $y<x<z$ in $\supp\nu$, $a'\in(y,x)$, $b'\in(x,z)$ "
          r"and a good window $(a,b]$ with $a<y$ and $b>z$, it gives $\nu_{\rm na}\le C\,m_1$ on $(a',b')$, and the proof of Corollary~\ref{cor:H1atoms} applies. "
          r"Only the endpoints of the smallest closed interval that contains $\supp\nu$ are not covered.")
O2_old = r"; a point of $A'$ that $\nu$ charges on one side only is not covered by this reduction."
O2_new = (r"; by \newinpaper\ the remark after Corollary~\ref{cor:H1atoms}, the same holds at every point $x\in A'$ with $\nu((-\infty,x))>0$ and $\nu((x,\infty))>0$, "
          r"so only the endpoints of the smallest closed interval that contains $\supp\nu$ are not covered.")
O3_old = r"Corollary~\ref{cor:productnoSC}, the consequence in $\R^d$ by Theorem~\ref{thm:A}, and the corresponding sentences in the introduction were added in writing; neither check saw them."
O3_new = (r"Corollary~\ref{cor:productnoSC}, the consequence in $\R^d$ by Theorem~\ref{thm:A}, the corresponding sentences in the introduction, and the extension of the "
          r"reduction of (H1-loc) to points of $A'$ that $\nu$ charges on one side only (after Corollary~\ref{cor:H1atoms}) were added in writing; neither check saw them.")
O4_old = r"\cite[\S18.1]{Ho}. \emph{Let"
O4_new = r"\cite[\S18.1, Theorems~18.1.16 and~18.1.24]{Ho}. \emph{Let"
O5_old = r"\frac12\min\{n^{-2},w_1,\dots,w_n\}"
O5_new = r"\frac12\min\{n^{-2},m_\Omega,w_1,\dots,w_n\}"
O6_old = r"and $\nu|_{A'}$ carries the singular continuous part of $\nu$ and vanishes if $A'$ is countable"
O6_new = r"and $\nu|_{A'}$ carries the singular continuous part of $\nu$, which is zero by Theorem~\ref{thm:noSC}, and vanishes if $A'$ is countable"
O7_old = r"so the non-atomic mass of $\nu$ in an interval is at most a constant times its length."
O7_new = r"so, near every point that $\nu$ charges on both sides, the non-atomic mass of $\nu$ in an interval is at most a constant times its length."
if variant == 'required':
    reps = [(R1_old, R1_new)]
else:
    reps = [(R1_old, O1_new), (O2_old, O2_new), (O3_old, O3_new), (O4_old, O4_new), (O5_old, O5_new), (O6_old, O6_new), (O7_old, O7_new)]
for o, n in reps:
    c = s.count(o)
    assert c == 1, (o[:60], c)
    s = s.replace(o, n)
open(dst, 'w', encoding='utf-8').write(s)
print(variant, 'applied', len(reps))
