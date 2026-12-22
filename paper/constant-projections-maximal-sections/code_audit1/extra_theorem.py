"""Curated by Paata Ivanisvili

One more theorem (dimensions 14 and 26, no closeness to the ball). usage: python3 extra_theorem.py IN.tex OUT.tex d14|both
IN.tex is main.tex after fixes.diff. Every replacement must match exactly once.
d14:  the theorem for R^14, with its complete proof (section_R14.tex, in the folder of this program).
both: the theorem for R^14 and R^26, with both proofs (section_R14.tex, section_R26.tex); the program r26.py has to be put into code/.
"""
import os
import sys
V = sys.argv[3]; assert V in ("both", "d14")
s = open(sys.argv[1]).read()
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:90]); s = s.replace(o, n)
both = V == "both"
folder = os.path.dirname(os.path.abspath(__file__))
sec = open(os.path.join(folder, "section_R14.tex")).read()
# 1 abstract
rep("""Then $K$ is a ball if $d\\notin\\{5,8,14,26\\}$, and in these four dimensions $K$ is a ball if it is close to the unit ball in the Hausdorff metric. %R8
In dimension $8$ the condition of closeness is not needed. %R8
The four dimensions belong to the groups that act transitively on the level sets of Cartan's cubic.""",
"""Then $K$ is a ball if $d\\ne5$, and for $d=5$ it is a ball if it is close to the unit ball in the Hausdorff metric. The main step concerns the groups that act transitively on the level sets of Cartan's cubic, in the dimensions $5$, $8$, $14$ and $26$. The proof for $d=26$ uses exact computer algebra.""" if both else
"""Then $K$ is a ball if $d\\notin\\{5,26\\}$, and in these two dimensions it is a ball if it is close to the unit ball in the Hausdorff metric. The main step concerns the groups that act transitively on the level sets of Cartan's cubic, in the dimensions $5$, $8$, $14$ and $26$.""")
if both:
    rep("The second one says that there is no counterexample near the ball among the bodies with a large symmetry group.",
        "The second one says that there is no counterexample among the bodies with a large symmetry group, except possibly in dimension $5$ far from the ball.")
# 2 statement
rep("So in Theorem~\\ref{t:coh} the dimension $8$ can be removed from the list of the exceptional dimensions. Theorem~\\ref{t:eight} should be compared", "Theorem~\\ref{t:eight} should be compared")
rep("for $SU(3)$-invariant bodies this is impossible even for the directions near a single orbit.\n%R8 end\n",
"for $SU(3)$-invariant bodies this is impossible even for the directions near a single orbit.\n\n" + (
"""Closeness to the ball is not needed in the dimensions $14$ and $26$ either. The proof is longer, because there the relation between $P_K$ and $A_K$ contains derivatives of the orders $4$ and $8$ at the orbit $\\{\\det u=0\\}$.

\\begin{theorem}\\label{t:far}
Let $G=Sp(3)$ act on the space $\\R^{14}$ of traceless Hermitian $3\\times3$ matrices over the quaternions, or let $G=F_4$ act on the space $\\R^{26}$ of traceless Hermitian $3\\times3$ matrices over the octonions. Let $K$ be a $G$-invariant convex body in this space such that $P_K-M_K$ is constant in a neighbourhood of the orbit $\\{u:\\tr u^3=0\\}$ in the unit sphere. Then $K$ is a ball.
\\end{theorem}

So in Theorem~\\ref{t:coh} the dimensions $8$, $14$ and $26$ can be removed from the list of the exceptional dimensions: if $d\\ne5$, then no closeness to a ball is needed. For $d=26$ exact computer algebra is a part of the proof.
""" if both else
"""Closeness to the ball is not needed in dimension $14$ either. The proof is longer, because there the relation between $P_K$ and $A_K$ contains also fourth derivatives at the orbit $\\{\\det u=0\\}$.

\\begin{theorem}\\label{t:far}
Let $G=Sp(3)$ act on the space $\\R^{14}$ of traceless Hermitian $3\\times3$ matrices over the quaternions. Let $K\\subset\\R^{14}$ be a $G$-invariant convex body such that $P_K-M_K$ is constant in a neighbourhood of the orbit $\\{u\\in\\bS^{13}:\\tr u^3=0\\}$. Then $K$ is a ball.
\\end{theorem}

So in Theorem~\\ref{t:coh} the dimensions $8$ and $14$ can be removed from the list of the exceptional dimensions.
""") + "%R8 end\n")
rep("Our results say nothing about invariant bodies in $\\R^5$, $\\R^{14}$ and $\\R^{26}$ that are not close to a ball.",
    "Our results say nothing about $SO(3)$-invariant bodies in $\\R^5$ that are not close to a ball." if both else "Our results say nothing about invariant bodies in $\\R^5$ and $\\R^{26}$ that are not close to a ball.")
# 3 idea
rep("while the Cauchy--Schwarz inequality bounds the corresponding derivative of $M_K-A_K$ by $4$ times this value.\n%R8 end\n",
"while the Cauchy--Schwarz inequality bounds the corresponding derivative of $M_K-A_K$ by $4$ times this value.\n%R8 end\n\n" + (
"\\emph{Theorem~\\ref{t:far}.} The law of $\\ip u{g\\cdot x}$ for a random $g\\in G$ is computed from the compression of $u$ to the orthogonal complement of the eigenline that belongs to the middle eigenvalue of $g\\cdot x$. This gives an explicit formula for all sections of an invariant body. Near the orbit $\\{\\det u=0\\}$ it yields the Taylor polynomials of $P_K$, $A_K$ and $M_K$ " + ("up to the order $m=\\frac{d-2}3\\in\\{4,8\\}$" if both else "up to the order $4$") + " in terms of the boundary curve in the plane of diagonal matrices. In the linear relation the term with the highest power of the displacement of the section has a favourable sign, because " + ("$\\tau\\mapsto\\tau^m$" if both else "$\\tau\\mapsto\\tau^4$") + " is convex. The other terms are bounded, with the Cauchy--Schwarz inequality, by a multiple of $P_K-A_K$ with a factor less than $1$.\n"))
# 4 organization, 5 end of Section 8, 6 open questions
rep("is proved in Section~\\ref{s:cartan} and %R8\nTheorem~\\ref{t:eight} in Section~\\ref{s:eight}. These sections do not use",
    "is proved in Section~\\ref{s:cartan}, %R8\nTheorem~\\ref{t:eight} in Section~\\ref{s:eight}, and Theorem~\\ref{t:far} in Section~\\ref{s:far}" + (" (dimension $14$) and Section~\\ref{s:far26} (dimension $26$)" if both else "") + ". These sections do not use")
rep("For $m=4$ and $m=8$ it contains derivatives of higher order, and for $m=1$ it is not local.",
    "For $m=4$ and $m=8$ it contains derivatives up to the order $m$; " + ("these cases are treated in the next two sections" if both else "the case $m=4$ is treated in the next section") + ". For $m=1$ it is not local.")
if both:
    for o, n in (("\\section{Dimension 14: proof of Theorem \\ref{t:far}}", "\\section{Proof of Theorem \\ref{t:far} in dimension 14}"), ("\\begin{proof}[Proof of Theorem \\ref{t:far}]", "\\begin{proof}[Proof of Theorem \\ref{t:far} for $\\R^{14}$]")):
        assert sec.count(o) == 1; sec = sec.replace(o, n)
    sec += "\n" + open(os.path.join(folder, "section_R26.tex")).read()
rep("\\section{Open questions}\\label{s:open}", sec + "\n\\section{Open questions}\\label{s:open}")
rep("\\bibitem[Gar06]{Gar06}", "\\bibitem[FW08]{FW08}\nP.~J. Forrester and S.~O. Warnaar, \\emph{The importance of the Selberg integral}, Bull. Amer. Math. Soc. (N.S.) \\textbf{45} (2008), 489--534.\n\n\\bibitem[Gar06]{Gar06}")
rep("Theorem~\\ref{t:coh} does not cover the invariant bodies in $\\R^{5}$, $\\R^{14}$ and $\\R^{26}$ that are not close to a ball. For them we have",
    ("The $SO(3)$-invariant bodies in $\\R^5$ that are not close to a ball are not covered by our theorems." if both else "The invariant bodies in $\\R^5$ and $\\R^{26}$ that are not close to a ball are not covered by our theorems.") + " For them we have")
if both:
    rep("\\bibitem[Sch14]{Sch14}", "\\bibitem[Saw97]{Saw97}\nP. Sawyer, \\emph{Spherical functions on symmetric cones}, Trans. Amer. Math. Soc. \\textbf{349} (1997), 3569--3584.\n\n\\bibitem[Sch14]{Sch14}")
    rep("\n\\end{thebibliography}", "\n\\bibitem[Yok09]{Yok09}\nI. Yokota, \\emph{Exceptional Lie groups}, arXiv:0902.0431.\n\n\\end{thebibliography}")
open(sys.argv[2], "w").write(s)
