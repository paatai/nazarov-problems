Curated by Paata Ivanisvili

# Paper audit 1 of `paper/bounded-not-h1` (problem N180)

Paper: "Bounded solutions of a degenerate evolution equation outside the $H^1$ stable manifold", 15 pages, 22 references.
Audited: `main.tex`, md5 f548eafaf37e4c92fe45e9a8d1295595 at the start (22:26 PT, 21 December 2026) and at the end (23:08 PT on 21 December 2026). The folder of the other paper auditor was not opened.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 13. **Every theorem, proposition, corollary, lemma and remark is correct as printed, and every proof is complete.** I re-derived all of them line by line; no gap was found in the main theorems or in the parts that had been checked only once.

The minor points are credit (the operator $\mathcal S$, the parameter $\kappa(x)$ and a remark in [PZ3]), one general sentence about the literature that is false as printed (m9), missing hypotheses in sentences about other papers, and wording. Points m1-m12 are repaired by `code_audit1/fixes.diff`.

Point m13 is different in kind: the last question that the paper calls open has a **negative answer**. Section 6 contains a complete proof, ready as Proposition 6.1 of the paper in `code_audit1/optional_kappa.diff`. It is a new statement with one check only (mine). It needs a second check before it goes into the paper, and the acceptance does not depend on it.

## 2. Parts that had been checked only once, or are new in the paper

| Part | Result | How it was checked |
|---|---|---|
| Section 8.3, second case (new proof of Theorem 4(a)) | **correct** | $x_n\to x$ in $L^2$: all three terms; $x_n\in L^\infty$ before $N$ is used; Lemma 4.1(ii) with $\gamma\le\frac16$ gives $0.49\le1$; the four terms have the norms $\lvert h\rvert$, $\frac{\log2}e\gamma N$, $\frac2e\gamma N$, $\gamma N$, and $\log2+2=2.693<e$; parts on $\{a_n=0\}$ and $\{a_n<0\}$; $N\le\lvert h\rvert+(3+\alpha/\varepsilon)\gamma N$; the trace is $h$ because $A_+^{1/2}$ is injective. Degenerate cases $A_n=0$, $A\ge0$, $B=0$ are fine. Numerics: up to 18 modes, no growth |
| Section 8.4 (accumulation from both sides) | **correct** | $h_1\in\mathbb H_+$; the variation of constants on $(t,T_1)$ and the size of $r_n$; exponents of 16 in both cases of (8.7): $a_k\ge16^{2(n-k)+1}\lvert b_n\rvert$ and $a_k\le16^{-(2(k-n)-1)}\lvert b_n\rvert$; $c_n\ge\eta_n(\frac12\log n-\log2)$; Fatou and Bessel. It works for every $\delta\ne0$ and every $T$. Numerics: 3000 random spectral measures, no violation |
| Remark 8.3 | correct (wording: m12) | (a) $q_{nk}=2^n/(2^n+2^k+1)$ satisfies (8.7); (b) the difference is bounded by Schur's test |
| Section 7.2, Proposition 1.2 | **correct** | equation, $\varepsilon_n\le C\delta2^{-3n/2}$, both ranges of $t$, $\lVert B\rVert\le\frac12+\lvert\varepsilon\rvert$, lower bound near $t=0$. Numerics: $\int_0^1\lvert x_n'\rvert^2\to\delta^2(R-1)/2$; $2\lVert B\rVert\sup\lvert x\rvert\le1.058$ for $R=1.02$, $\delta=0.02$ |
| Lemma 2.1 | **correct** | dilation, Minkowski, $1-\theta^p\ge p(1-\theta)$; before the last step it gives the constant of [FS, Theorem 1.1] for $N=1$, $p=2$. Numerics: closed forms on 6000 exponential sums |
| Lemma 3.2; $s_0=\frac12$ for $A\ge0$ | **correct** | $(\mathcal Sf)^\circ=k_a*f^\circ$ for $a>0$. For $a<0$ the ratio $\lvert\mathcal Sf\rvert_s/\lvert f\rvert_s$ does exceed 1 (1.80 in the tests), so the factor $c_s$ is needed and the case $A\ge0$ is really different |
| Uniqueness by the trace (Section 8.2) | **correct** | Lemma 8.1; $A_+^{1/2}(x_+(t)-h)\to0$ is the product of a norm limit and a bounded function |
| (6.2) | **correct** | both directions use $\lVert(\mathcal Sf)'\rVert\le\lVert f'\rVert$; $\kappa$ need not be small in $\mathcal K_1$. Test case $D\mathcal G(0)=\theta$: ratio $(1-\theta)^{-1/2}$, inside the interval |
| Remark 8.2 | **correct** | [NZ, Remark 1.5] gives $\lvert x'(t)\rvert\le Ct^{-3/2}$, hence $x\in H^1(t_0,\infty)$ |
| Rate $c$ in Theorem 1 | **correct** | Lemma 4.1(iii) has the rate $(1-\gamma)/\alpha$ for every $\gamma>\lVert D\mathcal G(0)\rVert$; the constant $C$ does not depend on the solution, and $c$ is fixed before $\delta$ |

## 3. Main theorems, line by line

- **Theorem 1** (6.4): correct. $s_1>\max(s,s_0)$, $\kappa_0\in\mathcal K_{s_1}\setminus\mathcal K_1$ from Lemma 3.1(iv), $x_\beta\notin H^1$ by Theorem 3(b), smallness and decay by (2.3) and Lemma 4.1.
- **Theorem 2** (Lemma 4.1(i), (iv)): correct; both constants are attained by $A=1$, $\mathcal G=0$. No smallness is used, only the Lipschitz constant on the range of $x$ and $0$. Corollary 1.1 follows.
- **Theorem 3**: 6.1 (order of the choices $\ell$, then $\mu$), 6.2 (a), (b), (c), and 6.3 (minimal extension commutes with $L$ because $L$ and $L^*$ preserve $\mathcal Z$) are correct. $s_0$ depends only on $\lVert D\mathcal G(0)\rVert$. Lemma 5.1 uses only $\mathcal G\in C^2$ near $0$.
- **Theorem 4**: Section 2 above; first case of (a): $D\mathcal G(0)=0$ allows $s=\frac34$, and $\mathcal K_s=\mathbb H_+$.
- **Corollary 1.3, Lemma 9.1**: correct. The reduction was compared with [PZ1, (4.2)-(4.5)]. Used are (H1), (H3) without the operator $K$, and (H5).
- Special cases $A=0$, $A\le0$, $\mathbb H_+=\{0\}$, $\ker A\ne0$, $B$ not symmetric: consistent.
- The paper claims no more than the sheet except where `STATUS.md` says so; each such statement has a complete proof in the paper.

## 4. Sources

Opened and read at the cited places: [NZ], [PZ1] version 2, [PZ3], [FS], [MZ] (arXiv:0907.1525) (arXiv sources, compiled to compare the numbers); [BG], [Ch], [CHKS], [Ka] version 3, [SZ] (arXiv sources); Golse 2008 (HAL).

- **Match with the source.** (1.1), (1.2), the notion of weak solution, Theorem 1.3, Remarks 1.1 and 1.5, Lemma 2.3, Proposition 3.10 and the passage in Section 5 of [NZ] are quoted correctly. The three quotations ([NZ, Section 5], [PZ1, Section 1.4.2], [PZ3, Section 1]) are verbatim. Example 4.7, Sections 1.1, 1.3, 1.4.1, 1.4.2 of [PZ1] and Theorem 1.5, Sections 3.2 and 4 of [PZ3] say what the paper says.
- **Boltzmann.** (H1)-(H5) are reproduced correctly. [PZ1, Section 1.3] asserts them for hard spheres, and [PZ1, Section 1.1] restricts to nonzero characteristics; (H5) is this condition, since $\langle A\psi_i,\psi_j\rangle$ is the flux matrix of the Euler equations. The linearized operator is self-adjoint only in the space with the weight $M^{-1}$ of the *same* Maxwellian [MZ, Sections 3, 4]. So the solutions that are meant are close to $M$ in $L^2(\langle\xi\rangle M^{-1}d\xi)$, uniformly in $z$; the paper should name the space (m6).
- **Known only from abstracts.** For Mielke, Da Prato-Lunardi, Lunardi, Petzeltová-Staffans and Liu-Yu I compared the text with the abstract or review, with the table of contents of Lunardi's book (9.1.1 stability by linearization, 9.1.2 saddle point property), and with later papers that quote the theorems of Da Prato and Lunardi. Nothing is attributed to these works beyond that.
- **Bibliography.** 18 entries were compared with Crossref (the last page of [NZ] with the page of the journal), [Ka] and [SZ] with arXiv, Golse with HAL: no error.
- **Earlier work.** Searches (arXiv, web, 21 December 2026) found no later paper on the question and no earlier version of Theorems 1-4 for two-sided accumulation. Missing: Mielke's centre manifold theorem of 1988 and [PZ2], see m9.

## 5. Issues (all MINOR) and exact replacements

All replacements together: `fixes.diff` (usable with `patch -p1` in the paper folder). Tested on a copy: applies, three runs of pdflatex without warnings, no overfull or underfull boxes, 16 pages (two lines on the last one).

**m1. The Boltzmann equation is of the form (1.1) only after a reduction** near an equilibrium, and only for nonzero characteristic speeds. Abstract and Section 1.1.

```latex
OLD (m1a): The steady Boltzmann equation has this form with $\cG(x)=B(x,x)$, where $B$ is bounded and bilinear.
NEW (m1a): The steady Boltzmann equation near an equilibrium can be reduced to this form with $\cG(x)=B(x,x)$, where $B$ is bounded and bilinear.
```

```latex
OLD (m1b): The steady Boltzmann equation with hard spheres can be written in this form \cite{MZ,PZ1}.
NEW (m1b): The steady Boltzmann equation with hard spheres can be reduced to this form near an equilibrium with nonzero characteristic speeds \cite{MZ,PZ1}; see Section~\ref{s:boltz}.
```

**m2. [PZ1] assumes that $A$ is injective** ((H4), Hypothesis (S)); the paper does not.

```latex
OLD (m2a): For the model \eqref{eq:bil} Pogan and Zumbrun \cite{PZ1} had constructed a stable manifold
NEW (m2a): For the model \eqref{eq:bil} with injective $A$ Pogan and Zumbrun \cite{PZ1} had constructed a stable manifold
```

```latex
OLD (m2b): For $s=1$ and \eqref{eq:bil} the manifold is that of \cite{PZ1}; there the parameter
NEW (m2b): For $s=1$ and \eqref{eq:bil} the manifold is that of \cite{PZ1} (for injective $A$; see \cite[Remark~3.12]{NZ} for general $A$); there the parameter
```

**m3. Origin of the question on the full manifold.** [PZ3] writes that it "was cited as an interesting open problem in" [PZ1].

```latex
OLD (m3): This is the question of \cite{PZ3} ``whether there exists
NEW (m3): This is the question, attributed in \cite{PZ3} to \cite{PZ1}, ``whether there exists
```

**m4. The example in Section 1.4 does not point to its proof** (Remark 8.3(a) is nowhere referred to).

```latex
OLD (m4): These limits are not square summable.
NEW (m4): These limits are not square summable; see Section~\ref{ss:pb} and Remark~\ref{rem:example}(a).
```

**m5. Theorem 4(b) is a statement on (1.1), not on (1.4).** One needs the spectrum of the reduced operator.

```latex
OLD (m5): For the steady Boltzmann equation $\sigma(A)=[-1,1]$. So by Theorem~\ref{thm:data}(b)
NEW (m5): For the steady Boltzmann equation $\sigma(A)=[-1,1]$. By Lemma~\ref{lem:cong}, applied to $\pm A$, the spectrum of the operator $A_{\mathrm r}$ in the reduced equation of Section~\ref{s:boltz} accumulates at $0$ from both sides, too. So by Theorem~\ref{thm:data}(b)
```

**m6. The Hilbert space of Corollary 1.3 for the Boltzmann equation is not named**, although the norm in the statement depends on it.

```latex
OLD (m6): Here $t=z$, $A$ is the multiplication by $\xi_1/\langle\xi\rangle$, so that $\sigma(A)=[-1,1]$, and $u_*$ is an equilibrium with nonzero characteristic speeds; the last condition is (H5).
NEW (m6): Here $t=z$, $\HH=L^2(\R^3;M^{-1}d\xi)$, where $M$ is the Maxwellian that corresponds to $u_*$ \cite[Sections~3 and~4]{MZ}, $A$ is the multiplication by $\xi_1/\langle\xi\rangle$, so that $\sigma(A)=[-1,1]$, and $u_*$ is an equilibrium with nonzero characteristic speeds; the last condition is (H5).
```

**m7. Credit.** $\mathcal S$ is the operator $\mathcal K^{\mathrm{mod}}$ of [PZ1, Section 4], and the identity $(\mathcal Sf)'=k_a*(1_{(0,\infty)}f')$ is [PZ1, Lemma 4.8]. The parameter $\kappa(x)$ is $v_0$ there, and the necessity of $\kappa(x)\in\operatorname{Ran}(A_+^{1/2})$ is noted in [PZ1, Section 1.4]. The paper credits only "the argument" in general. The linear criterion is in [PZ3, Section 1].

```latex
OLD (m7a): and $x\in H^1(0,\infty)$ if and only if $\kappa\in\Ran(A_+^{1/2})$. So the question is trivial for $\cG=0$
NEW (m7a): and $x\in H^1(0,\infty)$ if and only if $\kappa\in\Ran(A_+^{1/2})$ \cite[Section~1]{PZ3}. So the question is trivial for $\cG=0$
```

```latex
OLD (m7b): and that the resulting larger manifold is not contained in $H^1(0,\infty)$ if $\Ran A_+$ is not closed.
NEW (m7b): and that the resulting larger manifold is not contained in $H^1(0,\infty)$ if $\Ran A_+$ is not closed. The operator $\cS$ of Section~\ref{ss:S} and the parameter $\kappa(x)$ are those of \cite[Lemma~4.8 and Section~5]{PZ1}, where $s=1$; that $\kappa(x)\in\Ran(A_+^{1/2})$ if $x\in H^1(0,\infty)$ is noted in \cite[Section~1.4]{PZ1}.
```

**m8. [PZ3] is closer to solutions outside $H^1$ than the text says.** Its Section 4 states that the condition for $H^1$ "is not needed" and that this "extends the results" of [PZ1].

```latex
OLD (m8): is not closed; this is not stated in \cite{PZ3}. They also show
NEW (m8): is not closed. This is not stated explicitly in \cite{PZ3}, but it is said there that the condition $\kappa(x)\in\Ran(A_+^{1/2})$ of \cite{PZ1} is not needed \cite[Section~4]{PZ3}. They also show
```

**m9. False as printed:** "The stable manifold theorems for ill-posed equations that we know ... assume that the nonlinearity is of lower order". [PZ1] and [PZ3] are such theorems with a nonlinearity of the same order. The centre manifold theorems with this property should be mentioned.

```latex
OLD (m9a): The stable manifold theorems for ill-posed equations that we know, for instance
NEW (m9a): Apart from \cite{PZ1,PZ3}, the stable manifold theorems for ill-posed equations that we know, for instance
```

```latex
OLD (m9b): admits nonlinearities of the same order, but takes data in the domain of a power of the generator.
NEW (m9b): admits nonlinearities of the same order, but takes data in the domain of a power of the generator. For centre manifolds such nonlinearities are admitted by Mielke \cite{Mi2} (quasilinear elliptic equations in cylinders) and in \cite{PZ2} (equation \eqref{eq:Q}).
```

```latex
OLD (m9c): \bibitem{NZ}
NEW (m9c): \bibitem{Mi2}
A.~Mielke, \emph{Reduction of quasilinear elliptic equations in cylindrical domains with applications}, Math. Methods Appl. Sci. \textbf{10} (1988), no.~1, 51--66.

\bibitem{NZ}
```

```latex
OLD (m9d): \bibitem{PZ3}
NEW (m9d): \bibitem{PZ2}
A.~Pogan and K.~Zumbrun, \emph{Center manifolds for a class of degenerate evolution equations and existence of small-amplitude kinetic shocks}, J. Differential Equations \textbf{264} (2018), no.~11, 6752--6808; arXiv:1612.05676.

\bibitem{PZ3}
```

**m10. "Incoming data that are small"**: only the deviation from the equilibrium is small. The same for Kawagoe's theorem.

```latex
OLD (m10a): For hard spheres, solutions of the half-space problem for incoming data that are small in a weighted supremum norm in the velocity and satisfy finitely many solvability conditions were constructed by Ukai, Yang and Yu \cite{UYY}, Golse \cite{Go}, and Bernhoff and Golse \cite{BG}. They are bounded and decay exponentially.
NEW (m10a): For hard spheres, solutions of the half-space problem were constructed by Ukai, Yang and Yu \cite{UYY}, Golse \cite{Go}, and Bernhoff and Golse \cite{BG}, for incoming data that are close to the equilibrium in a weighted supremum norm in the velocity and satisfy finitely many solvability conditions. They are bounded and converge exponentially.
```

```latex
OLD (m10b): for all $s<1$, also in the weakly nonlinear case and for sufficiently regular boundary data, by an unrefereed preprint of Kawagoe \cite{Ka};
NEW (m10b): for all $s<1$ if the boundary data are sufficiently regular and close to a Maxwellian, by an unrefereed preprint of Kawagoe \cite{Ka};
```

**m11. Lemma 4.1, "for almost all $t$, $t'$".** The proof uses the pairs $(t+\tau,t)$ for fixed $\tau$, a null set in the plane.

```latex
OLD (m11): and $|g(t)-g(t')|\le\gamma|x(t)-x(t')|$ for almost all $t$, $t'$.
NEW (m11): and $|g(t)-g(t')|\le\gamma|x(t)-x(t')|$ for all $t$, $t'$ outside a null set.
```

**m12. Remark 8.3(b).** Step 4 does not use the fact on triangular truncation, it proves an instance of it.

```latex
OLD (m12): The proof uses the well-known fact that this triangular truncation of a bounded matrix is not bounded on $\ell^2$.
NEW (m12): So Step~4 is an instance of the well-known fact that the triangular truncation of a bounded matrix need not be bounded on $\ell^2$.
```

**m13. Section 10, last paragraph:** "We do not know whether Theorem 3(a) holds for all $s\in(\frac12,1)$ in this case." It does not; see Section 6. If the coordinator does not want to add the proposition now, the sentence can stay until the second check.

## 6. Optional addition: the last open question has a negative answer

**Proposition.** *For every $m\in(0,1)$ there are bounded self-adjoint operators $A$ (injective) and $L$ with $\lVert L\rVert=m$, a number $s\in(\frac12,1)$ and a solution $x\ne0$ in $H^s(0,\infty)$ of $(Ax)'=-x+Lx$ with $\kappa(x)=(x(0)-Lx(0))_+=0$. Moreover $x\notin H^1(0,\infty)$.*

So for $\mathcal G(x)=Lx$ and this $s$ the map $\kappa$ is not injective on $\mathcal M_{s,\eta}$, and the criterion (b) fails, for every $\eta>0$. The restriction $s>s_0$ in Theorem 3 is not an artefact of the proof: $s_0=\frac12$ is impossible for every value of $\lVert D\mathcal G(0)\rVert\in(0,1)$. This also answers item (3) of "What remains open" on the sheet. Theorems 1, 2, 4 and the first part of Theorem 3 are not affected. It is the mechanism of Theorem 4(b) (triangular truncation) once more.

*Idea.* On $\ell^2(\mathbb N_0;\mathbb R^2)$ let $L$ have the blocks $L_{nj}=\frac{2m}{\pi(j-n)}J$ for odd $j-n$ and $0$ otherwise, $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Then $L=L^*$, $\lVert L\rVert=m$ (the supremum of the symbol $im\operatorname{sgn}(\vartheta)J$), and $1-L=\sqrt{1-m^2}\,WW^{\mathsf T}$ with the upper triangular operator $W=\Phi(R)$, $\Phi(z)=\exp\bigl(-\frac c\pi\log\frac{1+z}{1-z}J\bigr)$, $c=\operatorname{artanh}m$, $R$ the backward shift; $W^{\pm1}$ is bounded. For $A=W\Sigma DW^{\mathsf T}$, $D=\operatorname{diag}(q^{-n})$, $\Sigma=\operatorname{diag}(1,-1)$, all stable solutions are explicit, and $\kappa$ becomes, up to an error $O(q^{-1/4})$ in the norm of $\mathcal K_s$, the operator $u(R)$ with $u(z)=\cos\bigl(\frac c\pi\log\frac{1+z}{1-z}\bigr)$. This function has the zeros $\pm z_0=\pm\tanh\frac{\pi^2}{4c}$ in the unit disc, so on the weighted space $\mathcal K_s$ the kernel of $u(R)$ contains $(z_0^n)$ and $((-z_0)^n)$ as soon as $q^{-(s-1/2)}>z_0$. For $q^{-(s-1/2)}$ slightly larger than $z_0$ the operator $u(R)$ is also surjective, so the kernel survives small perturbations.

*Complete proof:* five steps, one page, in `optional_kappa.diff` (to be applied after `fixes.diff`; it adds Section 6.5 with Proposition 6.1, one sentence after Theorem 3, the entry in "What is new", and a new last paragraph of Section 10). Tested: compiles without warnings, 17 pages. I checked each step twice. The points that a second reader should look at: the symbol of $WW^{\mathsf T}$; $\lvert Dx\rvert\le2K^2\lvert Ax\rvert$ and the use of the Löwner-Heinz inequality; the resolvent identity for $\operatorname{sgn}A-\operatorname{sgn}\Sigma D$; the right inverse of $u(R)$, which does not depend on $q$ for fixed $r=q^{-(s-1/2)}$.

*Numerics* (`check_kappa.py`, $m=0.99$, $q=100$, 45 to 92 digits): $\lVert L\rVert=0.990$, $\lVert P-P_0\rVert=0.033$. For $s-\frac12=0.01,\ 0.03,\ 0.05$ exactly two singular values of $\kappa$ decay, by the factors $0.776,\ 0.850,\ 0.921$ per mode (predicted $z_0/r=0.766,\ 0.840,\ 0.921$); for $s-\frac12\ge0.1$ they stay bounded below (predicted threshold $0.068$). A second experiment with a diagonal $A$ and the same $L$ (`check_kappa_diagonal.py`) shows the same behaviour.

## 7. Numerical checks (`code_audit1/`, one process)

- `check_linear.py`: (2.1)-(2.3), Lemma 2.1, Lemma 3.2 on 6000 random exponential sums with closed forms; no violation.
- `check_nonlinear.py`: (6.2) for systems with up to 29 components and spectrum on both sides; Section 8.3, second case, up to 22 components: $\sup\lvert x\rvert/\lvert h\rvert=1.0000$ (bound 2).
- `check_examples.py`: Section 7.2 for $R=1.02,\dots,4$ and $n\le22$; (8.7) for 3000 random spectral measures; $c_n\sqrt n\ge1.258$ for $16\le n\le4000$; $\sum_{n\le N}c_n^2$ grows like $\log N$.
- `check_kappa.py`, `check_kappa_diagonal.py`: Section 6.

The outputs are in the `.txt` files. The proofs do not depend on them.

## 8. Writing and form

Clear and self-contained. Author line, `pdfauthor`, and the acknowledgment sentence are as prescribed; there is no other mention of tools or companies and no e-mail address. All 22 references are cited, there are no duplicate or undefined labels, and the original compiles without warnings. Title and abstract are accurate (with m1).
