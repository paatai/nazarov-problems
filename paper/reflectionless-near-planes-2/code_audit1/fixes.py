# Curated by Paata Ivanisvili
# N045, paper audit 1 of "Reflectionless measures near planes II" (version 1.0).
# Applies the corrections of n045K2_AUDIT_paper_1.md to a COPY of main.tex.
# usage: python3 fixes.py <path to main.tex> <path of the corrected copy> [ids to leave out, e.g. O1]
import hashlib
import sys

MD5 = "61d810e54cd24e778b27b1b9a13aa77c"

F = []  # (issue, name, old text, new text)

F.append(("1", "1: Section 3.2, Theorem 1.3 for other k-planes",
r"""By rotation Theorem~\ref{thm:liouville} holds for every linear $k$-plane in place of $\R^k$. Suppose""",
r"""The orthogonal group is compact and maps $\cF_k$ onto itself. So, if we make $\omega_1$ smaller, Theorem~\ref{thm:liouville} holds for every linear $k$-plane in place of $\R^k$. Suppose"""))

F.append(("2", "2: Lemma 5.1, invariance under translations for all exponents",
r"""So $e\cdot\nabla U_*$ is a constant. If $\beta\ne1$, it is $0$, because $\nabla U_*$ is homogeneous of degree $\beta-1$. If $\beta=1$, it is $0$, because $\nabla V_*=0$ holds $\lambda_*$-almost everywhere in the weak sense. So $U_*$ and $\lambda_*$ are invariant under the translations in $L=\spn(\supp\lambda_*)$, and $\lambda_*$ lives on $L$.""",
r"""So $e\cdot\nabla U_*$ is a constant, and for every $t\in\R$ the function $U_*(\cdot+te)-U_*$ is a constant. By \eqref{eq:ext} $\lambda_*$ is invariant under the translation by $te$. So $\lambda_*$ is invariant under the translations in $L=\spn(\supp\lambda_*)$, and it lives on $L$."""))

F.append(("3", "3: Section 1.2, the constants near integers",
r"""They are not explicit, and they are not bounded as $s$ tends to an integer.""",
r"""They are not explicit, and the proofs give no bounds that are uniform as $s$ tends to an integer."""))

F.append(("4", "4a: Section 1.3, credit for integrals over the centres",
r"""New, as far as we can tell, are the average of the frequency over the centres, the estimate""",
r"""Integrals of the defect of homogeneity over the centre, with respect to a measure, were used by Naber and Valtorta \cite{NV17} and, for the equation in $\R^{k+1}$, by Focardi and Spadaro \cite{FS18} to estimate how far a measure is from a plane; there the normalized energy or the frequency is monotone for every single centre. New, as far as we can tell, are the monotonicity of the averaged frequency for measures that are only stationary, the estimate"""))
F.append(("4", "4b: new reference FS18",
r"""\bibitem{JN18} B.~Jaye""",
r"""\bibitem{FS18} M.~Focardi and E.~Spadaro, \emph{On the measure and the structure of the free boundary of the lower dimensional obstacle problem}, Arch. Ration. Mech. Anal. \textbf{230} (2018), no.~1, 125--184; arXiv:1703.00678.
\bibitem{JN18} B.~Jaye"""))
F.append(("4", "4c: new reference NV17",
r"""\bibitem{ROS14} X.~Ros-Oton""",
r"""\bibitem{NV17} A.~Naber and D.~Valtorta, \emph{Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps}, Ann. of Math. (2) \textbf{185} (2017), no.~1, 131--227; arXiv:1504.02043.
\bibitem{ROS14} X.~Ros-Oton"""))

F.append(("5", "5a: Section 1.2, for which pairs the random measures can exist",
r"""If the Wolff energy of finite measures cannot be bounded by their $s$-Riesz transform, then there is a random reflectionless measure""",
r"""If the Wolff energy of finite measures cannot be bounded by their $s$-Riesz transform (by \cite[Theorems~1.2 and~1.8(a)]{SQ} this is possible only if $d\ge59$ and $14<s<d-14$), then there is a random reflectionless measure"""))
F.append(("5", "5b: Section 1.3, when all points are exceptional",
r"""then all points are of this kind \cite[Corollary~1.3]{I}.""",
r"""then all points are of this kind \cite[Corollary~1.3]{I}; by \cite[Lemma~7.1]{JN18}, the $T(1)$ theorem and \cite[Theorems~1.2 and~1.8(a)]{SQ} this can happen only if $d\ge59$ and $14<s<d-14$."""))

F.append(("5", "5c: reference JN18, which numbers are quoted",
r"""no.~2, 599--638; arXiv:1409.8556.""",
r"""no.~2, 599--638; arXiv:1409.8556. (Numbers refer to the arXiv version.)"""))

F.append(("7", "7a: Corollary 1.5, order of the quantifiers",
r"""There is $w>0$, depending only on $s$ and $d$, such that almost surely $\nu$ is not $w$-close to an $m$-plane or to a $k$-plane at $(0,R)$ for all sufficiently large $R$.""",
r"""There is $w>0$, depending only on $s$ and $d$, with the following property: almost surely there is $R_0<\infty$ such that $\nu$ is not $w$-close to an $m$-plane or to a $k$-plane at $(0,R)$ for any $R\ge R_0$."""))
F.append(("7", "7b: proof of Corollary 1.5, tameness",
r"""Almost every $\nu$ is tame \cite[proof of Corollary~9.1]{I}.""",
r"""Almost every $\nu$ is tame; this part of the proof of \cite[Corollary~9.1]{I} does not use that the law is recurrent."""))

F.append(("8", "8: Lemma 4.1, the pairs near the diagonal",
r"""By Lemma~\ref{lem:states}(b) the left side converges. In $\nabla F_j$""",
r"""By Lemma~\ref{lem:states}(a) and (b) the left side converges; (a) is needed for the pairs near the diagonal, where $(x-x')\cdot(X(x)-X(x'))|x-x'|^{-2}$ is bounded, but not continuous. In $\nabla F_j$"""))

F.append(("9", "9: Section 1.4, where lambda is flat at all scales",
r"""There are disjoint balls $B(c_i,\rho_i)$, $\rho_i\le2$, outside of which $\lambda$ is flat at all scales. There $V$ has""",
r"""There are disjoint balls $B(c_i,\rho_i)$, $\rho_i\le2$, such that $\lambda$ is flat at all scales about every point outside of the balls $B(c_i,5\rho_i)$. At these points $V$ has"""))

F.append(("O1", "O1a: Theorem 1.4 with the weight (1+|x|)^{-3s-3}",
r"""then $\int f(x)^3(1+|x|)^{-3s-4}dx\le C$, where""",
r"""then $\int f(x)^3(1+|x|)^{-3s-3}dx\le C$, where"""))
F.append(("O1", "O1b: proof of Theorem 1.4 with this weight",
r"""$R=1$ and $\varphi(x)=(1+|x|)^{-3s-4}$. We have $m_r(x)\le C(1+r)^{s+1}(1+|x|)^{s+1}$ and $\lambda(B(0,t))\le(1+t)^{s+1}$. As $3s+4>3(s+1)$, the conditions \eqref{eq:weight} hold with a constant $A_0$ that depends on $s$, and""",
r"""$R=1$ and $\varphi(x)=(1+|x|)^{-3s-3}$. We have $m_r(x)\le(1+r)^{s+1}(1+|x|)^{s+1}$, so $\varphi\,\sq(\cdot,r)^2\le C_r(1+|x|)^{-s-1}$. Hence the conditions \eqref{eq:weight} hold with a constant $A_0$ that depends on $s$, and"""))

# sheet problems/N045-.../problem.tex (stage 4), not applied by this program
SHEET_OLD = r"""For the second statement in (a) one shows that a measure on $\R^k$ that looks like Lebesgue measure at all scales $\ge2$ about all points of its support is a multiple of Lebesgue measure."""
SHEET_NEW = r"""For the second statement in (a) one shows that a limit of such rescaled measures that lives on $\R^k$ and looks like Lebesgue measure at all scales $\ge2$ about all points of its support is a multiple of Lebesgue measure. (For arbitrary reflectionless measures on $\R^k$ this is false; an example is a family of parallel $m$-planes with equal small distances.)"""


def main():
    src, dst = sys.argv[1], sys.argv[2]
    skip = set(sys.argv[3:])
    raw = open(src, "rb").read()
    md5 = hashlib.md5(raw).hexdigest()
    assert md5 == MD5, "another version of main.tex: " + md5
    t = raw.decode("utf-8")
    for issue, name, old, new in F:
        if issue in skip:
            print("left out  ", name)
            continue
        n = t.count(old)
        assert n == 1, "%s: found %d times" % (name, n)
        t = t.replace(old, new)
        print("applied    ", name)
    open(dst, "w", encoding="utf-8").write(t)
    print("md5 of the corrected copy:", hashlib.md5(t.encode("utf-8")).hexdigest())


main()
