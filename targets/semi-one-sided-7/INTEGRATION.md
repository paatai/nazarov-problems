Curated by Paata Ivanisvili

# INTEGRATION: target `semi-one-sided-7` (problem N134; 29 December 2026, PT)

Contents: (a) proposed fields for `problems.yaml`; (b) line for `catalog/openness/E1_uncertainty.md`; (c) files changed or created; (d) what was not done; (e) every change of the sheet N134 as LaTeX blocks; (f) notes for the sheets N130 and N133; (g) notes for the older papers.

**Base of the sheet:** `problems/N134-semi-one-sided-uniqueness-without-the-logarithmi/problem.tex` of commit 17c220ff8 (md5 230bc3f78d1e953af3748252743a1061), with the credits of the literature sweep of 29 December (Beauzamy, Enflo). They are kept.

## (a) Proposed fields for `problems.yaml`, entry N134

`progress: full`, `result: solved`, `target: semi-one-sided-7`; `literature_status` stays `STILL OPEN` (no published answer), `solution_citation` stays empty.

`our_status` (complete new field; the nine earlier passes are shortened, because the sheet keeps them in full):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction, 29 December 2026) — solved: yes, the logarithmic factor is superfluous. There is an absolute constant C such that f = 0 whenever f ∈ L²(ℝ), Φ majorizes the distribution of |f| on ℝ, Ψ majorizes the distribution of |f̂| on the negative half-line, and e^{Cab}(∫_a^∞Φ² + ∫_b^∞Ψ²) has the lower limit 0 as a, b → ∞. So Nazarov''s Theorem 2.4 holds with e^{Cab} in place of e^{97ab log(ab)}. The main tool is an inequality on the circle: if f ∈ L²(𝕋) has at most n negative frequencies, then |f̂(−k)| ≤ exp(C_A(n + ∫log⁺|f|)) for all k ≥ 0, where C_A is absolute and does not depend on the position of the frequencies. Consequences: a form of Turán''s lemma for H² without a logarithm (if h ∈ H² has norm at most 1 and at most n nonzero coefficients below the position N, and ∫_F|h|² ≤ ρ² ≤ 1 on a set F of measure at least 1 − β, then |ĥ(N)| ≤ e^{C_A(n+1)}ρ^{1−C_Aβ}); cost_μ(K) ≤ exp(C_A(|K| + μ(𝕋) + 1)) for the extremal problem on functions without zeros, for all measures μ and all finite sets K; and a uniqueness theorem: a function in L²(𝕋) that vanishes on a set of measure close to 1, and whose negative Fourier coefficients decrease faster than a fixed exponential in their number, is zero. The inequality has two independent complete proofs. Both are elementary; besides textbook facts they use only Nazarov''s form of Turán''s lemma for measurable sets. The constant is very large (about 10^25); every admissible constant is at least π² (paper distributional-uncertainty-tail). New as far as we can tell; the passage from the line to the circle is Nazarov''s, and for low coefficients in one block an inequality of this kind for H² is due to Beauzamy and Enflo (1985). Earlier partial results of this project (7 to 22 December 2026, verified, on the sheet as items (0)–(13)): special cases of the question with explicit constants, which are now contained in the theorem up to the constants; the lemma for special sets of measure at least 1/2 (arcs, combs) and for special positions of the low coefficients (arithmetic, lacunary, clusters), partly with bounds that do not depend on n; an exact formula for the largest cost, the sharp conjecture on it, its proof for point masses, and inequalities for Laguerre polynomials with gaps. Open, but not part of the question: the best constant; the lemma for all sets of measure at least 1/2; the sharp conjecture cost_μ(K) ≤ cost for a point mass and K = {1, …, n}; the case in which both conditions are on half-lines (N130)'
```

`short_title` (complete new field):

```yaml
  short_title: 'Semi-one-sided uniqueness: the logarithmic factor is superfluous; the coefficients of a function with n negative frequencies are at most exp(C(n + ∫log⁺|f|))'
```

`status_refs` (complete new field; the three present entries and two new ones):

```yaml
  status_refs:
  - label: B. Beauzamy, J. Reine Angew. Math. 433 (1992); generalized Jensen inequality for H² functions with concentration at low degrees (after B. Beauzamy and P. Enflo, 1985); it contains the inequality of item (4) for low coefficients in one block
    url: https://doi.org/10.1515/crll.1992.433.1
    locator: Lemma 3.2
  - label: B. Beauzamy, P. Enflo, J. Number Theory 21 (1985); concentration at low degrees, polynomials
    url: https://doi.org/10.1016/0022-314X(85)90062-9
  - label: G. Kozma, A. Olevskii, J. Anal. Math. 121 (2013); a related uniqueness question for spectra with a sparse negative part, "considered by F. Nazarov in the early 90s in an unpublished work"
    url: https://doi.org/10.1007/s11854-013-0036-8
    locator: end of § 4 (arXiv:1202.5538)
  - label: B. Jöricke, J. Soviet Math. 27 (1984); uniqueness on sets of positive measure for functions with negative frequencies −q_j, q_{j+1} a multiple of q_j (pseudocontinuation of lacunary series)
    url: https://doi.org/10.1007/BF01474144
    locator: Thm 1
  - label: R. G. Douglas, H. S. Shapiro, A. L. Shields, Ann. Inst. Fourier 20 (1970); lacunary series have no pseudocontinuation across the circle; the rotation argument
    url: https://doi.org/10.5802/aif.338
    locator: Thms 2.5.1, 2.5.5
```

`papers`: `semi-one-sided-sharp` (new, first), `semi-one-sided`, `semi-one-sided-extremal`. Possible new keywords: `logarithmic integral`, `stationary sequences`.

## (b) Line for the block P005-Q5 in `catalog/openness/E1_uncertainty.md`

- 2026-12-29 (17:51 PT): answered by this project: **yes** (sheet N134; `targets/semi-one-sided-7/AUDIT.md`; hostile audit and blind reconstruction VALID, two different proofs). Literature status unchanged (no published answer; searches of 29 December 2026). Theorem C: there is an absolute C such that liminf e^{Cab}(∫_a^∞Φ² + ∫_b^∞Ψ²) = 0 implies f ≡ 0. Theorem A: |f̂(−k)| ≤ exp(C_A(n + ∫log⁺|f|)), k ≥ 0, for f ∈ L²(𝕋) with at most n negative frequencies. The conditions that the earlier lines of this block call open (the lemma for |F| close to 1, the inequality for cost_μ(K)) are proved; open, and not needed, are the lemma for all |F| ≥ 1/2 and the sharp conjecture. Paper: `paper/semi-one-sided-sharp` (draft).

## (c) Files (all under `integration/n134/`, same relative paths as in the repository)

| File | State |
|---|---|
| `paper/semi-one-sided-sharp/main.tex`, `main.pdf`, `STATUS.md` | new |
| `targets/semi-one-sided-7/AUDIT.md`, `INTEGRATION.md` | new |
| `problems/N134-semi-one-sided-uniqueness-without-the-logarithmi/problem.tex`, `problem.pdf` | new version of the sheet, built from commit 17c220ff8 |

The files `constructor_A.md`, `audit_hostile_A.md`, `blind_statements_A.md`, `blind_reconstruction_A.md` of the target are in `targets/semi-one-sided-7/` of the shared folder and have to be copied as well.

## (d) Not done

- `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`, `catalog/openness/*` were not touched.
- The sheets N130 and N133 and the older papers were not edited; the proposed sentences are in (f) and (g).
- The paper audits are pending. The proof of Theorem A in the main text of the paper is that of the blind reconstruction; it was read by its author and by the integrator, but not by the hostile auditor, who checked the proof in the appendix. A paper auditor should begin with Section 4.
- The constant was not improved.

## (e) The sheet N134: every changed place

The complete new file is `problems/N134-semi-one-sided-uniqueness-without-the-logarithmi/problem.tex`. It differs from the version of commit 17c220ff8 exactly in the following places (and by a comment in the first line, as on the other sheets). Items (0)–(13) and their proofs are kept.

### 1. Header, line “Our progress”

Old: from `\textbf{Our progress:} verified (passed hostile audit and blind reconstruction); partial r` to `pen; paper final, version~4, items (0)--(8) --- see the section \emph{Our progress} below.`.

New:

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction, 29 December 2026) --- solved: \textbf{yes}, the logarithmic factor is superfluous. There is an absolute constant $C$ such that $\varliminf_{a,b\to+\infty}e^{Cab}\bigl(\int_a^{+\infty}\Phi^2+\int_b^{+\infty}\Psi^2\bigr)=0$ implies $f\equiv0$ for all $f$, $\Phi$ and $\Psi$ as in Theorem~2.4. This follows from an inequality on the circle: if $f\in L^2(\mathbb T)$ has at most $n$ negative frequencies, then $|\hat f(-k)|\le\exp\bigl(C_A(n+\int_{\mathbb T}\log^+|f|)\bigr)$ for all $k\ge0$, where $C_A$ is absolute and does not depend on the position of the frequencies. The constant in the proof is very large; every admissible $C$ is at least $\pi^2$. The earlier partial results of this project (7 to 22 December 2026) are kept below as items (0)--(13). Paper with two proofs: draft of 29 December 2026, paper audit pending --- see the section \emph{Our progress} below.
```

### 2. Section 2, item “What the logarithm costs”

Old:

```latex
An exponent $Cab$ would give, exactly as after Corollary~2.3, the Morgan-type statement for conjugate exponents $p,p'$ with $B^{1/p}B'^{1/p'}$ large.
```

New:

```latex
An exponent $Cab$ gives, exactly as after Corollary~2.3, the Morgan-type statement for conjugate exponents $p,p'$ with $B^{1/p}B'^{1/p'}$ large; see Section~\ref{sec:progress}.
```

### 3. Section 2, item “Origin of the logarithm”

Old:

```latex
a bound of the form in item (4) below, without a logarithm, is not excluded by this.
```

New:

```latex
a bound of the form in item (4) below, without a logarithm, is not excluded by this, and for sets of measure close to $1$ it is true (consequence (i) in Section~\ref{sec:progress}).
```

### 4. Section 2, last item

Old:

```latex
\item \textbf{Most recent confirmation of openness.} No paper states the problem and no citing work addressing Theorem~2.4 was found (openness check of 6 December 2026). Best known: $e^{(1+\varepsilon)ab\log ab}$ (as stated in \cite{N93}); two-sided analogue $e^{66ab}$.
```

New:

```latex
\item \textbf{Most recent confirmation of openness.} No paper states the problem and no citing work addressing Theorem~2.4 was found (openness check of 6 December 2026; further searches on 29 December 2026). Best known before the answer in Section~\ref{sec:progress}: $e^{(1+\varepsilon)ab\log ab}$ (as stated in \cite{N93}); two-sided analogue $e^{66ab}$.
```

### 5. Section 3, beginning (new text before the old items)

Old:

```latex
\section{Our progress}\label{sec:progress}
verified (passed hostile audit and blind reconstruction) --- partial result.

\begin{quote}
\textbf{Answer (partial).} Throughout, $\Phi$ majorizes
```

New:

```latex
\section{Our progress}\label{sec:progress}
verified (passed hostile audit and blind reconstruction, 29 December 2026) --- solved: yes.

\begin{quote}
\textbf{Answer: yes.} For $f\in L^2(\R)$ let $\alpha_f(a)=\inf_{|E|\le a}\int_{\R\setminus E}|f|^2$ and
$\beta_f(b)=\inf\{\int_{\R_-\setminus\Sigma}|\hat f|^2:\Sigma\subset\R_-,\ |\Sigma|\le b\}$. If $\Phi$ and $\Psi$ majorize the distributions of $|f|$ on
$\R$ and of $|\hat f|$ on $\R_-$, then $\alpha_f(a)\le\int_a^\infty\Phi^2$ and $\beta_f(b)\le\int_b^\infty\Psi^2$, with equality for the decreasing
rearrangements.

\smallskip
\textbf{Theorem C.} \emph{There is an absolute constant $C$ such that $f\equiv0$ for every $f\in L^2(\R)$ with
$\liminf_{a,b\to\infty}e^{Cab}(\alpha_f(a)+\beta_f(b))=0$. Consequently \cite[Theorem~2.4]{N93} holds with $e^{Cab}$ in place of $e^{97ab\log ab}$.}

\smallskip
So the logarithmic factor is superfluous. In particular, Theorem~2.4 holds with every positive constant in place of $97$, which contains the statement about
$1+\varepsilon$ in the source. The proof gives a constant of the size $10^{25}$; no attempt was made to make it small. Every admissible constant is at least $\pi^2$
(see the remark after item (13)). As after \cite[Corollary~2.3]{N93} one obtains a statement of Morgan type: if $\Phi(x)=O(e^{-Bx^p})$,
$\Psi(x)=O(e^{-B'x^{p'}})$, $\frac1p+\frac1{p'}=1$, and $B^{1/p}B'^{1/p'}$ is larger than an absolute constant, then $f\equiv0$.

The theorem follows from an inequality on the circle. Let $\mathbb T=\R/2\pi\Z$ with the normalized Lebesgue measure.

\smallskip
\textbf{Theorem A.} \emph{There is an absolute constant $C_A\ge1$ such that for every finite set $K$ of positive integers with $n$ elements and every
$f\in L^2(\mathbb T)$ with $\hat f(-k)=0$ for all integers $k\ge1$, $k\notin K$,}
\[
|\hat f(-k)|\le\exp\Bigl(C_A\Bigl(n+\int_{\mathbb T}\log^+|f|\Bigr)\Bigr)\qquad\text{for all integers }k\ge0 .
\]

\smallskip
\emph{Consequences.} (i) Let $h\in H^2(\mathbb D)$, $\|h\|_2\le1$, let at most $n$ of the coefficients $\hat h(k)$, $0\le k<N$, be different from $0$, and let
$\int_F|h|^2\le\rho^2$, $0<\rho\le1$, on a set $F\subset\mathbb T$ with $|F|\ge1-\beta$. Then $|\hat h(N)|\le e^{C_A(n+1)}\rho^{1-C_A\beta}$. This is the
inequality of the missing lemma in item (4) below for sets $F$ of measure close to $1$, and by (7)(c) this is what the question needs.

(ii) In the notation of item (9), $\mathrm{cost}_\mu(K)\le\exp(C_A(|K|+\mu(\mathbb T)+1))$ for all finite positive measures $\mu$ and all $K$. So the
hypothesis in (9)(a) holds for every $\beta<1/(C_A+1)$.

(iii) Let $f\in L^2(\mathbb T)$ vanish on a set of measure at least $1-\beta$, $C_A\beta<1$, let $\gamma=C_A/(1-C_A\beta)$, and let $q_1<q_2<\dots$ be
infinitely many positive integers that contain all integers $q\ge1$ with $\hat f(-q)\ne0$. If
$\liminf_{l\to\infty}e^{\gamma l}\bigl(\sum_{i>l}|\hat f(-q_i)|^2\bigr)^{1/2}=0$, then $f=0$. So the negative coefficients of a nonzero function that vanishes on
a large set cannot decrease faster than exponentially in the \emph{number} of the coefficient, wherever the negative frequencies lie.

\smallskip
\emph{Proof of Theorem A.} (The paper contains the details, and a second proof.) Let $c_k=\hat f(-k)$. The terms $c_kz^{-k}$ are subtracted from $f$, beginning
with the largest $k$, and one follows $V(t)=\int_{\mathbb T}(\log|f|-t)^+$ with a threshold $t$. If $m$ terms with $|c_k|\le e^t$ are subtracted, then $V(t)$
increases at most by $\log(m+1)$. If a coefficient is much larger than $e^t$, then the threshold must be raised, and this is paid by a decrease of $V$:

\emph{One step.} There is an absolute constant $c_2\in(0,1)$ such that for every $f\ne0$ as in the theorem with $K\ne\emptyset$ there are $N'\ge0$, $0<\rho\le1$ and $t\ge0$
with the following properties. Let $m$ be the number of the $k\in K$ with $k>N'$, let $F=f-\sum_{k\in K,\,k>N'}c_kz^{-k}$, and let $f_1(z)=F(\rho z)$ (Laurent series).
Then $m\ge1$, $|c_k|\le e^t$ for all $k\in K$ with $k>N'$, and
\[
\int_{\mathbb T}(\log|f_1|-t)^+\le\int_{\mathbb T}\log^+|f|-c_2t+2m. \tag{A.1}
\]
By induction on $n$ this gives $\log|c_k|\le\frac1{c_2}\bigl(\int_{\mathbb T}\log^+|f|+2n\bigr)$ for all $k\ge0$. For $n=0$ this is Jensen's inequality. For $n\ge1$ the function
$e^{-t}f_1$ has at most $n-m$ negative frequencies, and its coefficients at $-k$, $k\le N'$, are at least $e^{-t}|c_k|$ in absolute value. For $k>N'$ we have
$\log|c_k|\le t$, and $c_2t\le\int_{\mathbb T}\log^+|f|+2m$ by (A.1).

\emph{The choice in the step.} Let $q$ be a large absolute constant, $N_i=q^{-i}\max K$, let $\theta_i$ be the maximum of $0$ and of the numbers $\log|c_k|$ with $k\in K$, $k>N_i$, and
$d_i=\theta_{i+1}-\theta_i$. Choose $j$ such that $2^{-j}d_j$ is maximal, and let $N=N_j$, $N'=N_{j+3}$, $\theta=\theta_j$, $\theta'=\theta_{j+3}$, $D_0=d_j$ and
$D=\theta'-\theta$. Then $\theta\le D_0\le D\le\theta'\le8D_0$. Let $g$ be $f$ without the terms with $k>N$, let $F$ be as above, and let $v\ge v'$ be the harmonic
extensions of $(\log|f|-\theta)^+$ and $(\log|f|-\theta')^+$ to $\mathbb D$. Since $|g|\le|f|+me^\theta$ and $|F|\le|f|+me^{\theta'}$ on $\mathbb T$, Jensen's inequality
gives for $0<|z|<1$
\[
\log\frac{|g(z)|}{m+1}\le\theta+v(z)+N\log\frac1{|z|},\qquad\log\frac{|F(z)|}{m+1}\le\theta'+v'(z)+N'\log\frac1{|z|}. \tag{A.2}
\]

\emph{Main lemma.} There are absolute constants $c_1>0$ and $C'$ such that, if $D_0>C'm$, then $v\ge c_1D_0$ on more than three quarters of the circle $|z|=\rho=e^{-8qD/N}$.
Suppose that $v(\rho e^{ix_0/N})<c_1D_0$ for all $e^{ix_0/N}$ in a set $E\subset\mathbb T$ with $|E|\ge\frac14$. Write $z=e^{i\zeta/N}$, $\zeta=x+iy$. Then
$z^{-k}=e^{-i\kappa\zeta}$ with $\kappa=k/N$, and $|z|=\rho$ is the line $y=Y=8qD$. Let $y_0=\frac D{128}$. By Harnack's inequality $v\le\frac14D_0$ in the rectangle
$|x-x_0|\le\frac92Y$, $\frac12y_0\le y\le\frac32Y$. The product $\mathcal Q$ of the operators $i\frac d{d\zeta}-\frac kN$ over all $k\in K$ with $N'<k\le N$ annihilates $g-F$. So
$\Phi:=\mathcal Qg=\mathcal QF$. By Cauchy's estimates on discs of radius $\frac12y_0>m$ these operators cost at most a factor $2^m$. With $A_0=\theta+2m+\frac38D_0$ we
obtain from (A.2) that $|\Phi|\le e^{A_0}$ on the side $y=y_0$ of the rectangle $|x-x_0|\le4Y$, $y_0\le y\le Y$ (use $g$), and $|\Phi|\le e^{A_0+D}$ in the whole
rectangle (use $F$, for which $N\log\frac1{|z|}$ is replaced by $q^{-3}y$). By the two constants theorem $|\Phi(x_0+iy)|\le e^{A_0+y/(4q)}$ for $y_0\le y\le Y$. On this segment
the operators are $\frac d{dy}-\frac kN$. We solve the differential equations from $y=Y$ down to $y=y_0$, one for each $k$ with $\frac kN>\frac1{2q}$. Each of them costs a factor
$8q$, and the contribution of the values at $y=Y$, which are at most $e^{A_0+D}$, is multiplied by at most $e^{-D}$. So the terms of $g-F$ with $\frac kN>\frac1{2q}$, multiplied by the
constants that come from the operators with $\frac kN\le\frac1{2q}$, have at $x_0+iy_0$ a sum of modulus at most $3(8q)^me^{A_0+D_0/100}$. This holds for all
$e^{ix_0/N}\in E$. By Nazarov's form of Tur\'an's lemma for measurable sets \cite[Theorem~1.4]{N93} all coefficients of this trigonometric polynomial are at most $C^me^{A_0+D_0/100}$.
But there is $k_0\in K$ with $\frac1q<\frac{k_0}N\le1$ and $|c_{k_0}|=e^{\theta+D_0}$, and the constant that belongs to it is at least $(2q)^{-m}$. Hence $D_0\le C''m+\frac25D_0$, which is
false if $D_0>C'm$.

\emph{End of the proof.} If $D_0\le C'm$, or if $\int_{\mathbb T}(v-v')\ge\frac18c_1D_0$, we take $\rho=1$ and $t=\theta'\le8D_0$; then (A.1) follows from
$(\log|F|-\theta')^+\le\log(m+1)+v'$ on $\mathbb T$. Otherwise $v'\ge\frac12c_1D_0$ on more than half of the circle $|z|=\rho$, by the lemma and Chebyshev's inequality for $v-v'$. We
take this $\rho$ and $t=\theta'+\frac12c_1D_0\le9D_0$. As $N'\log\frac1\rho=8Dq^{-2}\le\frac18c_1D_0$, (A.2) gives
\[
\int_{\mathbb T}(\log|f_1|-t)^+\le m+\tfrac18c_1D_0+\int_{\mathbb T}\bigl(v'(\rho z)-\tfrac12c_1D_0\bigr)^+\le m+\tfrac18c_1D_0+\int_{\mathbb T}v'-\tfrac14c_1D_0 ,
\]
and this is (A.1) with $c_2=c_1/72$.

\smallskip
\emph{From the circle to the line.} Let $\|f\|_2=1$, $|E|\le a$, $\Sigma\subset\R_-$, $|\Sigma|\le b$ and
$\int_{\R\setminus E}|f|^2+\int_{\R_-\setminus\Sigma}|\hat f|^2\le\varepsilon^2\le1$, and let $P=2C_Aa$. For $0\le s<\frac1P$ the function
$\sum_{k\in\Z}f(x+kP)e^{-2\pi is(x+kP)}$ on $\R/P\Z$ has the Fourier coefficients $\frac1P\hat f(s+\frac jP)$, $j\in\Z$. (This periodization is used in the proof of the theorem of
Benedicks \cite{Ben}; Nazarov uses a random dilation.) We omit the coefficients with $j<0$ and $s+\frac jP\notin\Sigma$. By averaging over $s$ one sees that for at least a quarter of all
$s$ the remaining function $\psi_s$ has at most $4Pb$ negative frequencies, that $\|\psi_s\|_2^2\le\frac4P$, and that the norm of $\psi_s$ outside of the image of $E$ is at most
$\sigma=(8\varepsilon^2/P)^{1/2}$. This image has the normalized measure at most $\frac aP=\frac1{2C_A}$. So $\int\log^+(|\psi_s|/\sigma)\le1+\frac1{2C_A}\log\frac1\varepsilon$, and
Theorem~A for $\psi_s/\sigma$ and $k=0$ gives
\[
|\hat f(s)|\le4(C_Aa)^{1/2}e^{C_A}e^{8C_A^2ab}\varepsilon^{1/2}\qquad\text{for these }s .
\]
The same holds for the functions $e^{-2\pi i\xi_0x}f$, with $b+|\xi_0|$ in place of $b$. Under the hypothesis of Theorem~C with $C>32C_A^2$ this shows that $\hat f$ tends to $0$ on a part
of relative size at least $\frac14$ of the intervals $[\xi_0,\xi_0+\frac1P)$, where $P\to\infty$. So $\hat f=0$ at every Lebesgue point, and $f\equiv0$.

(i) follows from Theorem~A for $\rho^{-1}z^{-N}h$, because $\int\log^+(|h|/\rho)\le1+\beta\log\frac1\rho$. (ii) If $w$ is the component of $1$ that is orthogonal to the functions $C_k$, $k\in K$, in
the proof of (9)(e), then $\mathrm{cost}_\mu(K)=1/\|w\|_2$, and for bounded densities $\bar w=-\delta_\mu f$ with a function $f$ that has negative frequencies only in $-K$ and $\hat f(0)=-1$;
apply Theorem~A to $f/\|w\|_2$. (iii) Apply Theorem~A to $f$ without the terms with $i>l$, divided by the norm of the omitted part.

\emph{Second proof of Theorem A.} The first proof that was found is different; it is the one that the hostile audit has checked, and it is printed in the appendix of the paper. There the coefficients of the
highest block are bounded by a comparison of the growth of neighbouring blocks on lines inside the disc, at typical points of these lines; the influence of the lower blocks is controlled by a geometric
progression; and the losses in all steps are paid by a potential, which consists of the mean of the majorant of $\log|f|$ and of a weighted supremum of its typical values.

\emph{Novelty and credit.} Theorems~A and~C and the consequences (i)--(iii) are new as far as we can tell (searches up to 29 December 2026). The passage from the line to the circle, Tur\'an's lemma
for measurable sets and the idea to pay a constant factor for each low coefficient are due to Nazarov \cite{N93}. For low coefficients in one block next to $N$ see the item on Beauzamy and Enflo in
Section~\ref{sec:prev}. For (iii) compare the theorem of Volberg on functions whose negative coefficients decrease fast in terms of the frequency \cite{VJ}.

\noindent\emph{Still open} (not part of the question): the best constant $C$; it is at least $\pi^2$. The missing lemma (4) for all sets $F$ with $|F|\ge\frac12$ and arbitrary heads. The
sharp conjecture in (9)(b). The case in which both conditions are on half-lines (problem N130).
\end{quote}

\subsection*{Earlier partial results}
\noindent verified (passed hostile audit and blind reconstruction), 7 to 22 December 2026. These results were obtained before the question was answered, and they are kept because parts of them are
not contained in the theorems above. Items (1)--(3) and (6) are special cases of the question; apart from the values of the constants they are now contained in Theorem~C. Item (8)(b) is not contained in it, because the number and the total length of the short intervals in (8)(b) are not bounded. The items on
the lemma in (4) and on the extremal problem in (9) are independent of it. The question no longer depends on any of the conditions that are called open below.

\begin{quote}
\textbf{Notation.} Throughout, $\Phi$ majorizes
```

### 6. Item (2)

Old:

```latex
the logarithm is paid only for the part of
```

New:

```latex
in this argument the logarithm is paid only for the part of
```

### 7. Item (4)

Old:

```latex
contains a comb or an arc of length bounded below; for other sets $F$ see (7) and (8).
```

New:

```latex
contains a comb or an arc of length bounded below; for other sets $F$ see (7) and (8). (29 December 2026: by (i) above it holds for every head if $|F|\ge1-1/(2C_A)$, with $C=e^{2C_A}$ and $\vartheta=\frac12$.)
```

### 8. Item (8)(b)

Old:

```latex
(b) \emph{A new case of the problem.} Let $R=R(\theta)$
```

New:

```latex
(b) \emph{A special case of the problem.} Let $R=R(\theta)$
```

### 9. Item (9)(a)

Old:

```latex
answer, with every constant larger than $4\log(\sqrt2\,c_0e^B)/(\beta(1-\beta-A\beta))$.
```

New:

```latex
answer, with every constant larger than $4\log(\sqrt2\,c_0e^B)/(\beta(1-\beta-A\beta))$. (29 December 2026: by (ii) above the hypothesis is satisfied if $\beta$ is small.)
```

### 10. Item (9)(b)

Old:

```latex
This is open. It would give a positive answer to the problem with every constant larger than
```

New:

```latex
This is open. It would give Theorem~C with every constant larger than
```

### 11. Item (9), limits

Old:

```latex
\emph{Limits.} No new case of the problem follows from (9). The conjecture in (b) is open, and so is the weaker inequality in (a), for every $\beta$.
```

New:

```latex
\emph{Limits.} The conjecture in (b) is open. The weaker inequality in (a) is known for small $\beta$, by (ii) above.
```

### 12. Item (10), limits

Old:

```latex
with constants independent of $w$ is not excluded. So (10) does not reach spectral sets with intervals much longer than $1/a$
in each of many scales.
```

New:

```latex
with constants independent of $w$ is not excluded by this, and by (i) above such a bound is true for
sets $F$ of measure close to $1$.
```

### 13. Item (11)(b)

Old:

```latex
(b) So the problem has a positive answer if there are $C\ge1$ and $0<\varepsilon\le1$ such that $U_K(t)\le C\bigl(1+(|K|/t)^{1-\varepsilon}\bigr)$ for all $K$ and almost all
$t>0$. This is open.
```

New:

```latex
(b) So (9)(a) applies if there are $C\ge1$ and $0<\varepsilon\le1$ such that $U_K(t)\le C\bigl(1+(|K|/t)^{1-\varepsilon}\bigr)$ for all $K$ and almost all
$t>0$. This is open. By (a) and by (ii) above, the mean value of $U_K$ over $[0,M]$ is at most $C(1+|K|/M)$ with an absolute constant $C$.
```

### 14. Item (11), limits

Old:

```latex
\emph{Limits.} No new case of the problem follows from (11).
```

New:

```latex
\emph{Limits.} The conditions in (b) and in (d) are open, except in the cases that are named.
```

### 15. Item (12), limits

Old:

```latex
\emph{Limits.} No new case of the problem follows from (12): the measures in (9)(a) are absolutely continuous, and the proof does not extend
```

New:

```latex
\emph{Limits.} The measures in (9)(a) are absolutely continuous, and the proof of (12) does not extend
```

### 16. Item (13)(c)

Old:

```latex
for all $\varepsilon>0$. So the problem has a positive answer
```

New:

```latex
for all $\varepsilon>0$. So (9)(a) applies
```

### 17. Item (13), limits

Old:

```latex
\emph{Limits.} No new case of the problem follows from (13), and the problem itself stays open. The conditions in (c) and (d) are not known for any $\beta$; the one in (d), already for $t=0$, is a reformulation
of the inequality in (9)(a).
```

New:

```latex
\emph{Limits.} The condition in (c) is not known for any $\beta$. The condition in (d) is for $t=0$ a reformulation of the inequality in (9)(a), which is now known for small $\beta$; for $0<t<M$ it is open.
```

### 18. End of the credits

Old:

```latex
No published improvement of the logarithmic factor is known.
```

New:

```latex
No published improvement of the logarithmic factor was known before Theorem~C.
```

### 19. Paragraph “Still open” of the old text

Old: from `\noindent\emph{Still open:} the problem itself; the missing lemma (4) when $F$ contains ne` to `factor $\log\log ab$ in (3).`.

New:

```latex
\noindent\emph{Open points of these items} (the question does not depend on them): the missing lemma (4) for $|F|\ge\frac12$, when $|F|$ is not close to $1$, $F$ contains neither a comb nor an arc of length
bounded below, and the head is spread over many scales and is not of the kind in (7); the conjecture in (9)(b), already for sets $K$ with one element (for general measures); the conditions in (11)(b),
(11)(d), (13)(c) and (13)(d); lacunary heads with a small ratio, such as $k_j=\lfloor(3/2)^j\rfloor$, when $\frac12\le|F|\le\frac34$ (no weight continuous on the closed disc helps when the interior of
$\mathbb T\setminus F$ is dense, e.g.\ for nowhere dense $F$).
```

### 20. Audit records

Old:

```latex
Audit records: \texttt{targets/semi-one-sided/AUDIT.md} for (0)--(6),
```

New:

```latex
Audit records: \texttt{targets/semi-one-sided-7/AUDIT.md} for Theorems~A and~C and the consequences (i)--(iii), \texttt{targets/semi-one-sided/AUDIT.md} for (0)--(6),
```

### 21. Papers

Old:

```latex
Papers: Curated by Paata Ivanisvili, \emph{On the logarithmic factor
```

New:

```latex
Papers: Curated by Paata Ivanisvili, \emph{The logarithm in Nazarov's semi-one-sided uniqueness theorem is superfluous} (\texttt{paper/semi-one-sided-sharp/main.pdf}; draft, paper audit pending). It contains Theorems~A and~C and the consequences (i)--(iii), with two proofs of Theorem~A. Curated by Paata Ivanisvili, \emph{On the logarithmic factor
```

### 22. Bibliography, two new entries

Old:

```latex
\bibitem{Mor} G.~W.~Morgan,
```

New:

```latex
\bibitem{Ben} M.~Benedicks, \emph{On Fourier transforms of functions supported on sets of finite Lebesgue measure}, J.\ Math.\ Anal.\ Appl.\ \textbf{106} (1985), no.~1, 180--183, DOI 10.1016/0022-247X(85)90140-4.
\bibitem{VJ} A.~L.~Vol$'$berg, B.~J\"oricke, \emph{Summability of the logarithm of an almost analytic function and a generalization of the Levinson--Cartwright theorem}, Mat.\ Sb.\ (N.S.) \textbf{130(172)} (1986), no.~3, 335--348 (Russian); English transl.\ Math.\ USSR-Sb.\ \textbf{58} (1987), no.~2, 337--349, DOI 10.1070/SM1987v058n02ABEH003107.
\bibitem{Mor} G.~W.~Morgan,
```

## (f) Notes for the sheets N130 and N133

**N130** (`problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.tex`), Section 2, end of the item “Semi-one-sided case”; one new sentence:

```latex
\emph{Note of 29~December 2026:} by the answer to N134 the factor $e^{97ab\log ab}$ can be replaced by $e^{Cab}$ with an absolute constant $C$; so (a), and (b) if $B^{1/p}B'^{1/p'}$ is larger than an absolute constant, are true when $\Phi$ majorizes $|f|$ on all of $\R$, and only the case in which both conditions are on half-lines is open.
```

**N133** (`problems/N133-optimal-exponent-in-the-quantitative-zygmund-the/problem.tex`), end of Section 2; one new item (optional, since nothing changes for this problem):

```latex
\item \textbf{A related inequality} (29~December 2026). For functions with only $n$ negative frequencies and arbitrary nonnegative ones there is now an inequality of Tur\'an type that costs a constant factor for each negative frequency, wherever it lies (problem N134, Theorem~A); it gives no bound for $C(E,\Lambda)$, because the spectra considered here can be infinite in both directions.
```

## (g) Notes for the older papers

New reference for all of them:

```latex
\bibitem[SHARP]{SHARP}
Curated by Paata Ivanisvili, \emph{The logarithm in Nazarov's semi-one-sided uniqueness theorem is superfluous}, companion paper, 2026.
```

1. **`paper/semi-one-sided/main.tex`** (Section 1.2, after Problem Q; the same sentence can be repeated at the beginning of Section 13):

```latex
(Note added on 29 December 2026: Problem~Q has an affirmative answer \cite[Theorem~C]{SHARP}, and the inequality of Statement~(L$^*$) is proved there for all sets $F$ whose measure is close to $1$ \cite[Corollary~B]{SHARP}.)
```

2. **`paper/semi-one-sided-extremal/main.tex`** (Section 1.1, after “It is open; every such constant is at least $\pi^2$”):

```latex
(Note added on 29 December 2026: the answer is yes \cite[Theorem~C]{SHARP}, and \eqref{eq:main} holds for all measures $\mu$ with $A=B=C_A$ and $c_0=e^{C_A}$, where $C_A$ is absolute \cite[Corollary~D]{SHARP}; Conjecture~\ref{conj} remains open.)
```

3. **`paper/one-sided-morgan-distribution/main.tex`** (Section 1.3, paragraph “Semi-one-sided case”): replace the sentence “Whether the logarithm can be removed is problem N134 of this collection, on which the project's own paper \cite{SOS} gives a partial answer.” by

```latex
The logarithm can be removed \cite[Theorem~C]{SHARP} (problem N134 of this collection); for special cases with explicit constants see \cite{SOS}.
```

4. **`paper/distributional-uncertainty-tail/main.tex`** (after “Both questions are open, and we do not answer them.”):

```latex
(Note added on 29 December 2026: the second question has a positive answer \cite[Theorem~C]{SHARP}; the first one is open, and so is the critical constant in both cases.)
```


Written 29 December 2026, 17:51 PT.
