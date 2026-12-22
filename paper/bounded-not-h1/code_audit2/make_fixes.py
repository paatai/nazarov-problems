"""Audit 2: exact replacements for main.tex (md5 f548eafaf37e4c92fe45e9a8d1295595).

Every old text must occur exactly once.  Usage:
  python3 make_fixes.py SRC DST        apply all fixes to SRC and write DST
"""
import sys

FIX = []
def fix(tag, old, new): FIX.append((tag, old, new))

# ---- M1: linear equations = abstract kinetic equations (missing literature) ----------------------------------
fix("M1a",
r"\emph{Linear equation.} For $\cG=0$ the bounded solutions",
r"\emph{Linear equations.} For $\cG=0$ the bounded solutions")
fix("M1b",
r"and the point of Theorem~\ref{thm:exist} is that it holds for every $\cG$. The boundedness of",
r"and the point of Theorem~\ref{thm:exist} is that it holds for every $\cG$. If $\cG(x)=Lx$ is linear, then \eqref{eq:main} is an abstract kinetic equation $(Ax)'=-(1-L)x$, and a solution with prescribed $x_+(0)$ is a solution of a half-space problem with partial-range data. The theory of these problems includes operators $A$ whose spectrum accumulates at $0$ from both sides; see Beals \cite{Be} and the monograph of Greenberg, van der Mee and Protopopescu \cite{GMP}. Usually one works in the completion of $\HH$ in the norm $||A|^{1/2}\,\cdot\,|$, as in Lemma~\ref{lem:L2} below, or one assumes that $L$ is compact and satisfies a regularity condition with respect to $A$; compare Remark~\ref{rem:example}(c). The boundedness of")
fix("M1c",
r"For linear equations such data are used in \cite[Proposition~3.10]{NZ}.",
r"For linear equations such data are used in \cite{Be} and in \cite[Proposition~3.10]{NZ}.")

# ---- M2: Liu-Yu -----------------------------------------------------------------------------------------------
fix("M2",
r"Liu and Yu \cite{LY} study invariant manifolds for hard spheres in a weighted supremum norm in position and velocity; compare the remarks in \cite[Section 1.4.1]{PZ1} and \cite[Section 4]{PZ3}.",
r"Liu and Yu \cite{LY} study invariant manifolds for hard spheres in a weighted supremum norm in position and velocity. Zumbrun \cite{Zu} disputes a resolvent estimate that is used there; see also the reply \cite{LY2} of Liu and Yu, and \cite[Section~4]{PZ3}.")

# ---- M3: same-order nonlinearities in ill-posed equations: Mielke, Pogan-Zumbrun 2018 --------------------------
fix("M3",
r"In $x'=-A^{-1}x+A^{-1}\cG(x)$ both parts have the same order. An unrefereed preprint",
r"In $x'=-A^{-1}x+A^{-1}\cG(x)$ both parts have the same order. On the whole line such problems have been treated with maximal regularity: Mielke \cite{Mi2} constructs center manifolds for quasilinear elliptic equations in cylindrical domains, Arendt and Duelli \cite{AD} solve quasilinear parabolic and elliptic equations on the line, and Pogan and Zumbrun \cite{PZ2} construct center manifolds for \eqref{eq:Q} in weighted $H^1$ spaces. An unrefereed preprint")

# ---- M4: the parameter kappa(x) and the necessary condition are in [PZ1] ----------------------------------------
fix("M4",
r"Our starting point is that the argument also works for $\frac12<s<1$, and that",
r"The parameter $\kappa(x)$ is taken from \cite{PZ1} as well: it is used there instead of $x_+(0)$, because $\kappa(x)\in\Ran(A_+^{1/2})$ is necessary for $x\in H^1(0,\infty)$ \cite[Section~1.4]{PZ1}. Our starting point is that the argument also works for $\frac12<s<1$, and that")

# ---- M5: trace spaces and critical spaces ----------------------------------------------------------------------
fix("M5a",
r"For $A\ge0$, fractional Sobolev regularity in time for data in interpolation spaces such as $\cK_s$ is classical; see Di Blasio \cite{DB}.",
r"For injective $A\ge0$ and $\frac12<s<1$ it is classical that the solution of $(Ax)'=-x+f$ with $f\in H^s(0,T;\HH)$ belongs to $H^s(0,T;\HH)$ if $x(0)-f(0)\in\cK_s$; see Di Blasio \cite[Theorem~30]{DB}. So the spaces $\cK_s$ are the usual trace spaces, and Lemma~\ref{lem:equiv} is a version of this fact for indefinite $A$.")
fix("M5b",
r"see Da Prato and Lunardi \cite{DPL} and Lunardi \cite[Section~9.1]{Lu}. The same reduction applies",
r"see Da Prato and Lunardi \cite{DPL} and Lunardi \cite[Section~9.1.1]{Lu}. For $\cG(x)=B(x,x)$ this is a limiting case in the theory of critical spaces of Pr\"uss, Simonett and Wilke \cite{PSW}, who consider $u'+Su=F(u,u)$ with a bounded bilinear map $F$ from the domain of $S^\beta$ to the ground space and $\beta<1$. Here $S=A^{-1}$, the ground space has the norm $|A\,\cdot\,|$, and $\beta=1$. As $\beta\to1$ the critical space of initial data becomes $\HH$; the spaces $\cK_s$ with $s>\frac12$ are subcritical. The same reduction applies")
fix("M5c",
r"it is a statement on the stable manifold of a saddle point. See also",
r"it is a statement on the stable manifold of a saddle point, see \cite[Section~9.1.2]{Lu}. See also")

# ---- M6: linear obstruction (addition to Remark 8.3) --------------------------------------------------------------
fix("M6",
r"The proof uses the well-known fact that this triangular truncation of a bounded matrix is not bounded on $\ell^2$." + "\n",
r"The proof uses the well-known fact that this triangular truncation of a bounded matrix is not bounded on $\ell^2$." + "\n\n" +
r"(c) The obstruction is present already for linear equations. Let $\eps\ne0$ and $\cG(x)=Lx$ with $Lx=\eps\sum_{n\ge1}\sum_{k\ge1,\,k\ne n}\frac{\ip x{e_k}}{n-k}\,f_n$, so that $\|L\|\le\pi|\eps|$. The same proof, with $E_0$ replaced by $1$ and $\delta^2$ by $\eps\delta$, shows that for $\delta\ne0$ the vector $\delta\sum_{k\ge1}\eta_ke_k$ is not the trace of a bounded solution on any interval $(0,T)$. So, if the spectrum of $A$ accumulates at $0$ from both sides, the half-space problem for $(Ax)'=-(1-L)x$ is in general not solvable in $\HH$ for all data in $\HH_+$, no matter how small $\|L\|$ is." + "\n")

# ---- M7: reason for a claim on the manifold of [PZ3] ------------------------------------------------------------
fix("M7",
r"On this manifold $\kappa(x)$ takes all values in a neighbourhood of $0$ in $\HH_+$. So the manifold",
r"On this manifold $\kappa(x)$ is a $C^1$ function of $h=x_+(0)$ whose derivative at $h=0$ is the identity, so it takes all values in a neighbourhood of $0$ in $\HH_+$; and $\kappa(x)\in\Ran(A_+^{1/2})$ if $x\in H^1(0,\infty)$. So the manifold")

# ---- M8: H^s, s<1, for the stationary linearized Boltzmann equation -----------------------------------------------
fix("M8",
r"For the stationary equation in bounded convex domains, $f$ has $s$ derivatives in $L^2$ with respect to the space variable for all $s<1$, also in the weakly nonlinear case and for sufficiently regular boundary data, by an unrefereed preprint of Kawagoe \cite{Ka}; for the linearized equation $H^1$ regularity can fail",
r"For the stationary linearized equation in a bounded convex domain whose boundary has positive Gaussian curvature, and for sufficiently regular boundary data, $f$ has $s$ derivatives in $L^2$ with respect to the space variable for all $s<1$, by I-K.~Chen, Chuang, Hsia and Su \cite{CCHS}. An unrefereed preprint of Kawagoe \cite{Ka} removes the curvature condition and includes the weakly nonlinear equation. For the linearized equation $H^1$ regularity can fail")

# ---- M9: the Boltzmann equation is reduced to (1.1) only near an equilibrium -------------------------------------
fix("M9a",
r"The steady Boltzmann equation has this form with $\cG(x)=B(x,x)$, where $B$ is bounded and bilinear.",
r"The steady Boltzmann equation with hard spheres can be reduced to this form near an equilibrium, with $\cG(x)=B(x,x)$ and a bounded bilinear map $B$.")
fix("M9b",
r"The steady Boltzmann equation with hard spheres can be written in this form \cite{MZ,PZ1}.",
r"The steady Boltzmann equation with hard spheres can be reduced to this form near an equilibrium \cite{MZ,PZ1}; see Sections~\ref{ss:boltz} and~\ref{s:boltz}.")

# ---- M10: small points -----------------------------------------------------------------------------------------
fix("M10a",
r"for the smallest number $b$ such that $|B(u,v)|\le b|u||v|$ for all $u,v$.",
r"for the smallest number $b$ such that $|B(u,v)|\le b|u||v|$ for all $u,v$; if $B=0$, then $1/(2\|B\|)$ means $\infty$.")
fix("M10b",
r"let $\cK_s=\Ran(A_+^{s-1/2})\subset\HH_+$, with the graph norm. These are Hilbert spaces",
r"let $\cK_s=\Ran(A_+^{s-1/2})\subset\HH_+$, with the graph norm of the inverse operator $A_+^{1/2-s}$. These are Hilbert spaces")
fix("M10c",
r"and its value at $0$ is $f(0)(\omega)$. So we can argue",
r"and its value at $0$ is $f(0)(\omega)$, because both numbers are limits of the averages $\ell^{-1}\int_0^\ell f(t,\omega)\,dt$ along a sequence $\ell\to0$. So we can argue")

fix("M10d",
r"For the steady Boltzmann equation $\sigma(A)=[-1,1]$. So by Theorem~\ref{thm:data}(b) the boundedness of the collision operator alone does not give a full stable manifold for this equation.",
r"For the steady Boltzmann equation $\sigma(A)=[-1,1]$, and by Lemma~\ref{lem:cong}, applied to $A$ and to $-A$, the spectrum of the operator in the reduced equation of Section~\ref{s:boltz} accumulates at $0$ from both sides as well. So by Theorem~\ref{thm:data}(b) the boundedness of the bilinear map in the reduced equation alone does not give a full stable manifold.")

# ---- bibliography -----------------------------------------------------------------------------------------------
fix("bib Be",
r"\bibitem{BG}" + "\n",
r"""\bibitem{Be}
R.~Beals, \emph{An abstract treatment of some forward-backward problems of transport and scattering}, J. Funct. Anal. \textbf{34} (1979), no.~1, 1--20.

\bibitem{BG}
""")
fix("bib CCHS",
r"\bibitem{CHKS}" + "\n",
r"""\bibitem{CCHS}
I-K.~Chen, P.-H.~Chuang, C.-H.~Hsia and J.-K.~Su, \emph{A revisit of the velocity averaging lemma: on the regularity of stationary Boltzmann equation in a bounded convex domain}, J. Stat. Phys. \textbf{189} (2022), no.~2, Paper No.~17; arXiv:2011.00180.

\bibitem{CHKS}
""")
fix("bib GMP",
r"\bibitem{Iv}" + "\n",
r"""\bibitem{GMP}
W.~Greenberg, C.~van~der~Mee and V.~Protopopescu, \emph{Boundary Value Problems in Abstract Kinetic Theory}, Operator Theory: Advances and Applications \textbf{23}, Birkh\"auser, Basel, 1987.

\bibitem{Iv}
""")
fix("bib LY2",
r"\bibitem{Lu}" + "\n",
r"""\bibitem{LY2}
T.-P.~Liu and S.-H.~Yu, \emph{Letter to the editors in chief}, Kinet. Relat. Models \textbf{11} (2018), no.~1, 215--217.

\bibitem{Lu}
""")
fix("bib Mi2",
r"\bibitem{NZ}" + "\n",
r"""\bibitem{Mi2}
A.~Mielke, \emph{Reduction of quasilinear elliptic equations in cylindrical domains with applications}, Math. Methods Appl. Sci. \textbf{10} (1988), no.~1, 51--66.

\bibitem{NZ}
""")
fix("bib PZ2",
r"\bibitem{PZ3}" + "\n",
r"""\bibitem{PZ2}
A.~Pogan and K.~Zumbrun, \emph{Center manifolds for a class of degenerate evolution equations and existence of small-amplitude kinetic shocks}, J. Differential Equations \textbf{264} (2018), no.~11, 6752--6808; arXiv:1612.05676.

\bibitem{PZ3}
""")
fix("bib PSW",
r"\bibitem{SZ}" + "\n",
r"""\bibitem{PSW}
J.~Pr\"uss, G.~Simonett and M.~Wilke, \emph{Critical spaces for quasilinear parabolic evolution equations and applications}, J. Differential Equations \textbf{264} (2018), no.~3, 2028--2074; arXiv:1708.08550.

\bibitem{SZ}
""")
fix("bib Zu",
r"no.~3, 373--393." + "\n\n" + r"\end{thebibliography}",
r"""no.~3, 373--393.

\bibitem{Zu}
K.~Zumbrun, \emph{$L^\infty$ resolvent bounds for steady Boltzmann's equation}, Kinet. Relat. Models \textbf{10} (2017), no.~4, 1255--1257; arXiv:1612.06916.

\end{thebibliography}""")

def apply(text):
    for tag, old, new in FIX:
        n = text.count(old)
        if n != 1: raise SystemExit("%s: old text occurs %d times" % (tag, n))
        text = text.replace(old, new)
    return text

if __name__ == "__main__":
    s = open(sys.argv[1], encoding="utf-8").read()
    # uniqueness in the ORIGINAL file, independently of the order of application
    for tag, old, new in FIX: assert s.count(old) == 1, (tag, s.count(old))
    open(sys.argv[2], "w", encoding="utf-8").write(apply(s))
    print("%d replacements applied" % len(FIX))
