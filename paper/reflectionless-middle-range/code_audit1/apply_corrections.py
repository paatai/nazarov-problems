# Curated by Paata Ivanisvili
# python3 apply_corrections.py main.tex main_corrected.tex : applies the Issues 1 to 3 of n047_AUDIT_paper_MR_1.md (exact replacements, each must occur once)
import sys
s=open(sys.argv[1],encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# Issue 1
r(r"Identities of Pohozaev type for the extension, which are used in Section~\ref{s:local}, are in the work of Ros-Oton and Serra \cite{ROS14}.",
  r"Identities of Pohozaev type for the extension, like the one in Section~\ref{ss:id}, are known, see for example \cite{BCPS13} and \cite[Lemma~3.1 of the arXiv version]{CC14}.")
r("\\bibitem{CS07}\n", r"""\bibitem{BCPS13}
C.~Br\"andle, E.~Colorado, A.~de~Pablo and U.~S\'anchez, \emph{A concave--convex elliptic problem involving the fractional Laplacian}, Proc. Roy. Soc. Edinburgh Sect. A \textbf{143} (2013), no.~1, 39--71; arXiv:1006.4510.

\bibitem{CC14}
X.~Cabr\'e and E.~Cinti, \emph{Sharp energy estimates for nonlinear fractional diffusion equations}, Calc. Var. Partial Differential Equations \textbf{49} (2014), no.~1--2, 233--269; arXiv:1207.6194.

\bibitem{CS07}
""")
r(r"""\bibitem{ROS14}
X.~Ros-Oton and J.~Serra, \emph{The Pohozaev identity for the fractional Laplacian}, Arch. Ration. Mech. Anal. \textbf{213} (2014), no.~2, 587--628; arXiv:1207.5986.

""", "")
# Issues 2 and 3
r(r"The matrix $\widehat M$ is multiplied by the positive factor $w^{s-\frac75}$.",
  r"The matrix $\widehat M$ is multiplied by a positive factor: $(w/z)^{s-\frac75}$ near $\bx$ and near $0$, and $w^{s-\frac75}$ elsewhere.")
r(r"With respect to $s$ this is Taylor's formula of order $2$, with respect to the coordinates it has the order $8$, and the remainder is in Lagrange's form: the Taylor coefficients of the next order are evaluated on the whole cell.",
  r"With respect to $s$ this is Taylor's formula of order $2$ about the centre $s_0$, where the coefficient of $(s-s_0)^2$ is enclosed for all $s$ in the interval. With respect to the coordinates this coefficient has the order $4$, and those of $1$ and $s-s_0$ have the order $8$. The remainders are in Lagrange's form: the Taylor coefficients of the next order are evaluated on the whole cell.")
open(sys.argv[2],'w',encoding='utf-8').write(s); print('all replacements applied')
