# Builds the corrected main.tex from the audited one. usage: python3 apply_fixes.py main.tex out.tex
# Every old text must occur exactly once in the audited file.
import sys

F = []


def fix(tag, old, new, count=1):
    F.append((tag, old, new, count))


# M1: credit for the low-degree mechanism
fix("M1", r"is the mechanism of \cite{GW11,DL22,Anc24}.",
    r"is the mechanism of \cite{DL22,Anc24}; the first rarefaction result, for curves, is in \cite{GW11}, by a different method.")

# M2: Proposition 1.5 at every level (Theorem 1.1, the sentence on optimality and Section 9(2) concern every level)
fix("M2a", r"Let $m\ge2$ and $\Lambda<\infty$. There are $C<\infty$ and $n_0$ with $\Prob\{N(f_n)\ge\Lambda n^{m/2}\}\ge e^{-Cn^{m/2}}$ for all $n\ge n_0$.",
    r"Let $m\ge2$, $\ell\in\R$ and $\Lambda<\infty$. There are $C<\infty$ and $n_0$ with $\Prob\{N(f_n-\ell)\ge\Lambda n^{m/2}\}\ge e^{-Cn^{m/2}}$ for all $n\ge n_0$.")
fix("M2b", r"is optimal for Kostlan's ensemble, for every $\eps>0$.",
    r"is optimal for Kostlan's ensemble, for every $\ell$ and every $\eps>0$.")
fix("M2c", r"By (P2) there is an absolute $a_0$ such that $\Prob\{\sup_{\bar B(0,1)}|f\circ\chi_c|>a_0/8\}\le\frac18$ for every $c$. So with probability at least $\frac34$ we have $|f\circ\chi_{c_i}|\le a_0/8$ on $\bar B(0,1)$ for at least half of the $i\in I$. For such $i$, $a_0^{-1}(f+h)\circ\chi_{c_i}$ differs from $\lambda P$ by at most $\frac14$ on $\bar B(0,1)$. Since $\lambda\ge e^{-1/2}>0.6$ there, $f+h$ is positive on the boundary of each of the $b^m$ boxes and negative at an interior point, so each open box contains a component of $Z(f+h)$.",
    r"By (P2) there is an absolute $a_0\ge1$ such that $\Prob\{\sup_{\bar B(0,1)}|f\circ\chi_c-\ell|>a_0/8\}\le\frac18$ for every $c$. So with probability at least $\frac34$ we have $|f\circ\chi_{c_i}-\ell|\le a_0/8$ on $\bar B(0,1)$ for at least half of the $i\in I$. For such $i$, $a_0^{-1}(f+h-\ell)\circ\chi_{c_i}$ differs from $\lambda P$ by at most $\frac14$ on $\bar B(0,1)$. Since $\lambda\ge e^{-1/2}>0.6$ there, $f+h-\ell$ is positive on the boundary of each of the $b^m$ boxes and negative at an interior point, so each open box contains a component of $Z(f+h-\ell)$.")
fix("M2d", r"N(f+h)\ge\tfrac12|I|b^m\ge", r"N(f+h-\ell)\ge\tfrac12|I|b^m\ge")
fix("M2e", r"\Prob\{N(f)\ge\Lambda n^{m/2}\}&=\E\bigl[\mathbf 1\{N(f+h)\ge\Lambda n^{m/2}\}",
    r"\Prob\{N(f-\ell)\ge\Lambda n^{m/2}\}&=\E\bigl[\mathbf 1\{N(f+h-\ell)\ge\Lambda n^{m/2}\}")

# M3: bounded L, also for the components in the last sentence of Theorem 1.4
fix("M3", r"and Theorem~\ref{thm:joint} is trivial because the number of nodal domains is then bounded by a constant (property (P4) below).",
    r"and Theorem~\ref{thm:joint} is trivial: $f-\ell$ is then an algebraic or trigonometric polynomial of bounded degree, so the numbers of its nodal domains and of the components of its zero set are bounded by a constant.")

# M4: the condition on the support of sigma_k is used for all T in (P4)
fix("M4", r"The inequalities need to hold only for large $T$, since bounded $T$ play no role;",
    r"The bounds for $\sigma_k^2$ and $\sigma_j^2$ need to hold only for large $T$, since bounded $T$ play no role;")

# M5: exact scope of three cited results
fix("M5a", r"and the planar monochromatic wave and its analogues on growing balls (Lakshmi Priya \cite[Theorems~1.6 and~1.9]{LP26}).",
    r"planar monochromatic waves, and spherical harmonics on growing geodesic balls (Lakshmi Priya \cite[Theorems~1.6 and~1.9]{LP26}).")
fix("M5b", r"Rivera and Vanneuville \cite[Theorem~1.4]{RV19} and of Beliaev,", r"Rivera and Vanneuville \cite[Theorem~1.4]{RV19} (for $m=2$) and of Beliaev,")
fix("M5c", r"by McAuley \cite[Corollary~2.5]{McA26}.",
    r"by McAuley \cite[Corollary~2.5]{McA26} (for $m\ge3$ under an additional hypothesis on the decay of connection probabilities).")

# M6: relation to the companion paper, and earlier use of a window times a product of linear factors
fix("M6a", r"at a relative distance bounded below by a constant (Lemma~\ref{lem:many}).",
    r"at a relative distance bounded below by a constant (Lemma~\ref{lem:many}). The averaging argument, and density bounds for stationary fields, are also in the companion paper \cite{Plane}. For $m=1$ and values only, a window times $\prod_i(x-x_i)$ is used as a test function, as in Lemma~\ref{lem:one}, in \cite[Theorem~4.1]{KS26}.")
fix("M6b", "\\bibitem[LP26]{LP26}\n",
    "\\bibitem[KS26]{KS26}\nT.~Karvonen and Y.~Suzuki, \\emph{Approximation in Hilbert spaces of the Gaussian and related analytic kernels}, IMA J. Numer. Anal. \\textbf{46} (2026), no.~4, 2344--2376; arXiv:2209.12473.\n\n\\bibitem[LP26]{LP26}\n")

# M7: two meanings of c in one sentence
fix("M7", r"has determinant at least $c$, and by (P2)(a),(c) and Cauchy's estimates its trace is at most $C$. So its eigenvalues are at least $c$.",
    r"has determinant at least $1/C$, and by (P2)(a),(c) and Cauchy's estimates its trace is at most $C$. So its eigenvalues are at least $1/C$.")

# M8: K_i and the number of peaks \cK_i in the same proof
fix("M8a", r"and $K_i=2e^A\sm_{*,i}$, so that $\|D^2u_i\|\le K_i$ on", r"and $M_i=2e^A\sm_{*,i}$, so that $\|D^2u_i\|\le M_i$ on")
fix("M8b", r"|\nabla u_i(x_{i,b})|\le K_i\eps,", r"|\nabla u_i(x_{i,b})|\le M_i\eps,")
fix("M8c", r"(\omega_mK_i^m\eps^m)^{k_i}", r"(\omega_mM_i^m\eps^m)^{k_i}")

# M9: an embedding is neither needed nor proved
fix("M9", r"and $\mathcal G$ embeds in $X$ such that the composition $\mathcal G\to X\to\mathcal G$ is homotopic to the identity.",
    r"and arcs that cross one component of $\{h=\ell\}$ each define a map $\mathcal G\to X$ such that the composition $\mathcal G\to X\to\mathcal G$ is homotopic to the identity.")

# M10: epsilon must be monotone, since s_L varies in [s,2s]
fix("M10", r"where $\epsilon(t)\to0$ as $t\to\infty$, uniformly for $\mathsf A$ in compact sets of invertible matrices.",
    r"where $\epsilon$ is non-increasing and $\epsilon(t)\to0$ as $t\to\infty$, uniformly for $\mathsf A$ in compact sets of invertible matrices.")

# M11: symbols that are not defined where they are used (abstract, Section 1.5)
fix("M11a", r"The numbers of components in small discs have joint tails $C^k\exp(-c(\kappa_1+\dots+\kappa_k)^{2/m})$.",
    r"The probability that $k$ given disjoint small balls contain at least $\kappa_1,\dots,\kappa_k\ge1$ components is at most $C^k\exp(-c(\kappa_1+\dots+\kappa_k)^{2/m})$.")
fix("M11b", r"In complex directions $f$ grows like $e^{A|\Im s|^q}$, so on a ball",
    r"In complex directions $f$ grows like $e^{A|\Im s|^q}$, where $s$ is a local coordinate in these units, so on a ball")

if __name__ == "__main__":
    t = open(sys.argv[1], encoding="utf8").read()
    for tag, old, new, count in F:
        k = t.count(old)
        if k != count:
            print("FIX", tag, "occurs", k, "times")
            sys.exit(1)
        t = t.replace(old, new)
    open(sys.argv[2], "w", encoding="utf8").write(t)
    print(len(F), "replacements applied")
