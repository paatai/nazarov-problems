"""Hostile audit A.  Applies the sheet corrections S1-S8 of audit_hostile_A.md to a COPY of the N095 sheet.

Input : problems/N095-.../problem.tex, md5 64b907cdb3c24497d3d75b40a71531dd (996 lines); never modified here.
Output: <outdir>/problem.tex (corrected copy) and sheet_item24.diff next to this script.
Every anchor is checked to occur exactly once, so the script fails loudly if the sheet has changed.

Run: python3 -B make_sheet_patch.py /tmp/sheet24
"""
import difflib
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SHEET = HERE.parents[2] / "problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex"
MD5 = "64b907cdb3c24497d3d75b40a71531dd"

ITEM = r"""\item[(24)] \emph{Part (b): the upper tail for band-limited ensembles on the round spheres and on $\R^m/2\pi\Z^m$.} Let $m\ge2$, let
$(M,g)$ be the unit sphere $\mathbb S^m$ with its round metric or the flat torus $\mathbb T^m=\R^m/2\pi\Z^m$, let $V=0$, and let $f_T$ and
$\nu_\alpha$ be as in (19), with $0\le\alpha<1$ on $\mathbb S^m$ and $0<\alpha<1$ on $\mathbb T^m$ (for $\alpha=0$ the torus ensemble is
the ball ensemble of (13) and (14)). Let $N^{\ge\delta}(f_T)$ be the number of components of $Z(f_T)$ of geodesic diameter at least
$\delta/T$. For every $\varepsilon>0$ and $\delta\in(0,1]$ there are $c,C>0$ such that for all $T\ge1$ for which the band is non-empty
\[
\begin{aligned}
\P\{N(f_T)>(\nu_\alpha\operatorname{vol}_g(M)+\varepsilon)T^m\}&\le Ce^{-cT},\\
\P\{N^{\ge\delta}(f_T)>(\nu_\alpha\operatorname{vol}_g(M)+\varepsilon)T^m\}&\le Ce^{-cT^{s_m}},
\end{aligned}
\]
with $s_2=2$ (the natural speed $T^m$ when $m=2$) and $s_m=m/(m-1)$ for $m\ge3$. With (19),
$\P\{|N(f_T)-\nu_\alpha\operatorname{vol}_g(M)T^m|>\varepsilon T^m\}\le Ce^{-cT}$ for the same $T$: the count concentrates at speed $T$
in both directions. The same holds for the number of nodal domains, which almost surely equals $N(f_T)+1$ on $\mathbb S^m$ and lies between
$N(f_T)+1-m$ and $N(f_T)+1$ on $\mathbb T^m$.
"""

PROOF = r"""(24): on $\mathbb T^m$ the proof of (14) runs with the annulus $\{\alpha\le|\xi|\le1\}$ in place of the ball. The smooth spectral split
uses a radial multiplier that is supported in the annulus and equals $1$ on $\{\alpha+2\omega\le|\xi|\le1-2\omega\}$, so the variance of
the shell is at most $4m\omega/(1-\alpha^m)+o(1)$ times that of $f_T$ as $T\to\infty$; the tube integral is diagonal in the Fourier
coefficients for every set of frequencies; the hypotheses of \cite[Theorem~3]{NS16} hold for the annulus; and the joint densities on faces
are those of sub-vectors of $(f_T,\nabla f_T)$, so the spectra of the restrictions of $f_T$ to coordinate subtori do not enter. On
$\mathbb S^m$ the proof of (10) is run with three inputs, modelled on those of (14), in place of the Gaussian decay of Kostlan's kernel.
(i) A smooth spectral split: for $T\ge1/\omega$, in law $f_T=\varphi(\sqrt{1-\Delta}/T)W+S$, where $W$ is white noise on $\mathbb S^m$,
$\varphi$ is even and smooth, $0\le\varphi\le1$, supported in $\{\alpha+\omega\le|t|\le1-\omega\}$ and equal to $1$ on
$\{\alpha+2\omega\le|t|\le1-2\omega\}$, and $S$ is an independent field (the shell), whose variance is again at most
$4m\omega/(1-\alpha^m)+o(1)$ times that of $f_T$. In normal coordinates the
kernel $q_T$ of $\varphi(\sqrt{1-\Delta}/T)$ satisfies $|\partial^a_x\partial^b_yq_T(x,y)|\le C_NT^{m+|a|+|b|}(1+Td(x,y))^{-N}$, uniformly
up to the antipode (proof of item (7) of problem N094; without derivatives, and with $\frac{(m-1)^2}4-\Delta$ in place of $1-\Delta$, this is
\cite[Theorem~3.5]{NPW06}): finite propagation speed \cite{CGT82} is used only up to time $d(x,y)/2\le\pi/2$, so the refocusing of the wave
group at time $\pi$ never enters. The bulk is then cut to finite range.
(ii) On the complexified sphere $\{z\in\mathbb C^{m+1}:z\cdot z=1\}$, written as $z=(1+|b|^2)^{1/2}x+ib$ with $x\in\mathbb S^m$ and $b\perp x$
and given the measure $d\operatorname{vol}(x)\,db$, the integral of $|f|^2$ over the tube $\{|\operatorname{Im}z|\le\beta/T\}$ is diagonal
in the coefficients of $f$: it is $O(m+1)$-invariant, distinct degrees are orthogonal (Casimir operator), and within a degree it is a
multiple of the $L^2(\mathbb S^m)$ form by Schur's lemma, because the complexified spaces of spherical harmonics are irreducible for
$m\ge2$. For degrees $\ell\le T$ the multiple is at most $e^{2\beta}\omega_m\beta^mT^{-m}$, $\omega_m$ the volume of the unit ball of $\R^m$, by
the addition theorem \cite[Ch.~IV, \S2]{SW71} and the inequality
$C^{(\lambda)}_\ell(\cosh\sigma)\le\cosh(\ell\sigma)\,C^{(\lambda)}_\ell(1)$, $\lambda=\frac{m-1}2$, which follows from
\cite[(18.5.11)]{DLMF}. With the sub-mean-value inequality in holomorphic gnomonic charts this gives Chernoff bounds for complex suprema of the
field and of the shell; for the field they replace the Borell--TIS bounds of (10), which need summable correlations.
(iii) Joint densities at points at mutual distance at least $D/T$ are bounded through the bulk of a fixed auxiliary split. The cells are the
radial projections of a subdivided cube, with all $2(m+1)$ faces (there is no antipodal symmetry). The upper bound for the means comes from
the global mean of (19) by superadditivity. For $m\ge3$ the recursion over faces of (10) runs on great subspheres. The measurability of
$N^{\ge\delta}(f_T)$ is as in (14), and nodal domains are compared with components as in (19), with $b_1(\mathbb S^m;\mathbb F_2)=0$ and
$b_1(\mathbb T^m;\mathbb F_2)=m$.
"""

CREDIT = r"""(24) is new as far as we can tell. \cite[\S1.6.3]{NS16} and \cite[Question~7]{Sod16} record exponential concentration for random functions
that are not Laplace eigenfunctions as open; the exponential bounds of \cite{NS09,Roz,Pri26} are for eigenfunctions;
\cite[Theorems~1.4 and~1.5]{MW26} concern the area of the giant excursion component of these ensembles on $\mathbb S^2$ at non-zero levels;
and \cite[Corollary~2.5]{McA26} gives super-polynomial concentration for stationary fields on $\R^m$ whose covariance decays faster than every
power, which fails for the limit field here (its covariance decays only like $|x|^{-(m+1)/2}$). On the torus, (24) is the proof of (14) with the
annulus in place of the ball, a remark-level extension. On the sphere no new probabilistic method is claimed: the proof is that of (10), with
the smooth spectral split and the tube integral of (14) carried over to $\mathbb S^m$. The bounds for the kernels of smooth spectral
multipliers, uniform up to the antipode, are known \cite[Theorem~3.5]{NPW06} (see \cite{CGT82} for the method), and the orthogonality behind the
tube integral is standard representation theory (compare the Segal--Bargmann transform on spheres \cite{HM02}). New, as far as we
can tell, is their use for nodal counts: the Chernoff bound for complex suprema of a spherical ensemble whose correlations decay only
polynomially, and the treatment of the sharp spectral edges as an independent field of small variance. The moving-average representation of
\cite[\S3.3]{MW26} uses the kernel of the sharp band, whose truncation error is only polynomial in the truncation radius.
"""

OLD_OPEN = r"""for the band-limited ensembles of (19): the upper tail, the optimality of the speed $D_T$ for $0<\alpha<1$ and for
windows (every function in these ensembles changes sign, so the shift along the ground state is not available), windows
"""

NEW_OPEN = r"""for the band-limited ensembles of (19): the upper tail on other manifolds, for $V\ne0$ and for windows ((24) proves it at speed $T$ for $V=0$
on the unit spheres and on $\R^m/2\pi\Z^m$), the optimal speed of the upper tail in (24), in particular whether $N$ has the natural speed $T^m$
(proved in (24) for $N^{\ge\delta}$ when $m=2$; for $m\ge3$ it would follow for $N^{\ge\delta}$ from exponential joint tails for the component
counts of the restrictions of $f_T$ to great $k$-spheres, resp.\ coordinate $k$-subtori, in separated boxes of size $O(1/T)$, $2\le k\le m-1$,
an analogue of Lemma~U), the optimality of the speed $D_T$ in (19) for $0<\alpha<1$ and for
windows (every function in these ensembles changes sign, so the shift along the ground state is not available), windows
"""

BIB = r"""\bibitem{Sod16} M.~Sodin, \emph{Lectures on random nodal portraits}, in: Probability and Statistical Physics in St.~Petersburg
(V.~Sidoravicius, S.~Smirnov, eds.), Proc.\ Sympos.\ Pure Math.\ \textbf{91}, Amer.\ Math.\ Soc., Providence, RI, 2016, 395--422.
\bibitem{CGT82} J.~Cheeger, M.~Gromov, M.~Taylor, \emph{Finite propagation speed, kernel estimates for functions of the Laplace
operator, and the geometry of complete Riemannian manifolds}, J.\ Differential Geom.\ \textbf{17} (1982), no.~1, 15--53,
DOI 10.4310/jdg/1214436699.
\bibitem{NPW06} F.~J.~Narcowich, P.~Petrushev, J.~D.~Ward, \emph{Localized tight frames on spheres}, SIAM J.\ Math.\ Anal.\ \textbf{38}
(2006), no.~2, 574--594, DOI 10.1137/040614359.
\bibitem{HM02} B.~C.~Hall, J.~J.~Mitchell, \emph{Coherent states on spheres}, J.\ Math.\ Phys.\ \textbf{43} (2002), no.~3, 1211--1236,
DOI 10.1063/1.1446664; arXiv:quant-ph/0109086.
\bibitem{SW71} E.~M.~Stein, G.~Weiss, \emph{Introduction to Fourier Analysis on Euclidean Spaces}, Princeton Mathematical Series
\textbf{32}, Princeton University Press, Princeton, NJ, 1971, DOI 10.1515/9781400883899.
\bibitem{DLMF} \emph{NIST Digital Library of Mathematical Functions}, F.~W.~J.~Olver et al., eds., \url{https://dlmf.nist.gov/},
Version~1.2.9, release date 2026-12-15.
"""

OLD_HEAD = r"natural speed $L^m$ remains open; paper final for items (1)--(4) --- see the section \emph{Our progress} below."
NEW_HEAD = r"""natural speed $L^m$ remains open; for the band-limited ensembles of $-\Delta_g+V$ (frequencies between $\alpha T$ and $T$, $0\le\alpha<1$) the
lower tail holds at speed $T^m$ on every closed Riemannian manifold of dimension $m\ge2$, and for $V=0$ on the unit spheres $\mathbb S^m$ and
on the tori $\R^m/2\pi\Z^m$ the upper tail holds at speed $T$, with components of diameter at least $\delta/T$ at speed $T^2$ for $m=2$ and
$T^{m/(m-1)}$ for $m\ge3$, so that the count concentrates at speed $T$ in both directions there (new as far as we can tell), while the upper
tail at the natural speed $T^m$ remains open; paper final for items (1)--(4) --- see the section \emph{Our progress} below."""

OLD_BOX = r"for every smooth real $V$ (speed $n$).} Let $W$ be white"
NEW_BOX = r"""for every smooth real $V$ (speed $n$). On the
unit spheres $\mathbb S^m$ and on the tori $\R^m/2\pi\Z^m$, with $V=0$, the band-limited ensembles with cutoff frequency $T$ also satisfy the
upper tail at speed $T$, so their counts concentrate at speed $T$ in both directions.} Let $W$ be white"""

OLD_AUDIT = r"item (23): \texttt{targets/spike-lower-tail/AUDIT.md}.\\"
NEW_AUDIT = r"item (23): \texttt{targets/spike-lower-tail/AUDIT.md}; item (24): \texttt{targets/bandlimited-upper-tail/AUDIT.md}.\\"

A_ITEM = "$\\kappa>0$ forces $\\rho=p\\,d\\lambda$ with $p\\in L^\\infty_{\\rm loc}$ and $p(\\lambda)\\le C\\log(2+|\\lambda|)$.\n"
A_PROOF = "$\\frac18$), and for the deterministic step it projects a compact component onto $u^\\perp$, where its image would be open and compact.\n"
A_CREDIT = "$\\pm(1,0),\\pm(0,1),\\pm(1,1)/\\sqrt2$, the count does not concentrate at all \\cite[\\S7]{KW18}.\n"
A_BIB = "arXiv version).\n\\end{thebibliography}\n"


def once(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:80])
    return s.replace(old, new)


def main(outdir):
    raw = SHEET.read_bytes()
    assert hashlib.md5(raw).hexdigest() == MD5, "the sheet has changed; re-check the anchors"
    old = raw.decode()
    s = old
    s = once(s, OLD_HEAD, NEW_HEAD)
    s = once(s, OLD_BOX, NEW_BOX)
    s = once(s, A_ITEM, A_ITEM + ITEM)
    s = once(s, A_PROOF, A_PROOF + PROOF)
    s = once(s, A_CREDIT, A_CREDIT + CREDIT)
    s = once(s, OLD_OPEN, NEW_OPEN)
    s = once(s, OLD_AUDIT, NEW_AUDIT)
    s = once(s, A_BIB, "arXiv version).\n" + BIB + "\\end{thebibliography}\n")
    out = pathlib.Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "problem.tex").write_text(s)
    name = "problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex"
    diff = difflib.unified_diff(old.splitlines(True), s.splitlines(True), "a/" + name, "b/" + name)
    (HERE / "sheet_item24.diff").write_text("".join(diff))
    lines = old.split("\n")
    for tag, anchor in (("S5 header", OLD_HEAD), ("S6 box", OLD_BOX), ("S1 item after", A_ITEM.strip()),
                        ("S2 proof after", A_PROOF.strip()), ("S3 credit after", A_CREDIT.strip()),
                        ("S4 open from", OLD_OPEN.split("\n")[0]), ("S7 audit", OLD_AUDIT), ("S8 bib after", "arXiv version).")):
        print(tag, [i + 1 for i, x in enumerate(lines) if anchor in x])


if __name__ == "__main__":
    main(sys.argv[1])
