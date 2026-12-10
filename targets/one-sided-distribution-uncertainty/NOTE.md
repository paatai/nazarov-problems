STATUS (2026-12-10): NOTE v1 (note-writer). Ledger §6 filled from constructor A pass 1. Nothing here has been audited or
blind-reconstructed. The doubly distributional problem (§2, (a)–(c)) remains open. Constructor A proves a sharp **mixed** theorem
(one side pointwise or L¹-tail decay, the other side in distribution), and identifies the missing step as a localization lemma
(§6).

# Target one-sided-distribution-uncertainty — one-sided uncertainty principle for decay in distribution (P004-Q6 / P005-Q6, N130)

Author: Curated by Paata Ivanisvili.

Literature status: STILL OPEN (`catalog/openness/E1_uncertainty.md`, block "P004-Q6 / P005-Q6", check of 2026-12-06).
Claim tags: [proved] (with a pointer to a written proof), [conditional on X], [numerical] (evidence only), [failed],
[to prove], [open].

## 1. Source (verbatim, exact locations)

Catalogue numbering: **P004** is the 1992 note and **P005** is the 1993 paper. (The launch message gives the title of P005 for
P004; the locations below follow the catalogue.)
- **P004.** F. L. Nazarov, *К теоремам Турана, Амрейна–Бертье и Зигмунда* (On the theorems of Turán, Amrein–Berthier and
  Zygmund), Zap. Nauchn. Sem. POMI 201 (1992), 117–123. English translation: J. Math. Sci. (N.Y.) 78 (1996), no. 2, 195–198,
  DOI 10.1007/BF02366034. It is an announcement without proofs. Text used: OCR `data/pdf/P004.txt` of the scan
  `data/pdf/P004.pdf`. Formulas are as reconstructed from the page images in `catalog/papers/P004.md` (P004-Q6).
- **P005.** F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty
  principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66. English translation: St. Petersburg Math. J. 5 (1994), no. 4, 663–717.
  Text used: the author's English AMS-TeX draft dated 28/DEC/1992, read in `/tmp/p005/paper.tex`. It is archived at
  web.archive.org (users.math.msu.edu/users/fedja/Published/paper.tex) and is not stored in the repository. The draft has no
  page numbers, so locations are draft line numbers.

**(Q1) P004, p. 121 (top)** — verbatim (Russian):
> Последний результат интересно сравнить с теоремой Моргана ([6], 1934 г.), утверждающей, что из условий
> $|f(x)|=O(e^{-B|x|^p})$, $|\hat f(x)|=O(e^{-B'|x|^{p'}})$ $(x\to\pm\infty)$ следует, что $f\equiv0$, если только
> $B^{1/p}B'^{1/p'}>a(p)=\frac{2\pi}{p^{1/p}p'^{1/p'}}\bigl|\cos\frac{\pi p'}{2}\bigr|^{1/p'}$ $(p\ge2,\ p'=\frac{p}{p-1})$, причем
> постоянная $a(p)$ неулучшаема. Заключение теоремы Моргана остается справедливым, если ограничиться быстрым убыванием $f$ и
> $\hat f$ лишь на левой полуоси $\mathbb R_-$ (константу $a(p)$ в этом случае надо заменить на
> $b(p)=\frac{2\pi}{p^{1/p}p'^{1/p'}}\sin\frac{\pi}{p'}$). Хорошего аналога для убывания по распределению здесь получить не
> удается. Я могу доказать лишь, что носители функций $f$ и $\hat f$ не могут одновременно пересекаться с $\mathbb R_-$ по
> множеству конечной меры. Верно также некоторое промежуточное утверждение: $\hat f$ не может убывать по распределению как
> $e^{-\varepsilon x^q}$ на левой полуоси, если $f\not\equiv0$ убывает по распределению как $e^{-\varepsilon x^p}$ на всей оси и
> $\frac1p+\frac1q<1$.

Translation: "It is interesting to compare the last result with Morgan's theorem ([6], 1934). That theorem asserts that the
conditions $|f(x)|=O(e^{-B|x|^p})$ and $|\hat f(x)|=O(e^{-B'|x|^{p'}})$ $(x\to\pm\infty)$ imply $f\equiv0$ provided
$B^{1/p}B'^{1/p'}>a(p)$, and that the constant $a(p)$ cannot be improved. The conclusion of Morgan's theorem remains valid if one
assumes fast decrease of $f$ and $\hat f$ only on the left half-line $\mathbb R_-$; in this case $a(p)$ must be replaced by
$b(p)$. **No good analogue for decrease in distribution can be obtained here.** I can only prove that the supports of $f$ and
$\hat f$ cannot both intersect $\mathbb R_-$ in a set of finite measure. A certain intermediate statement also holds: $\hat f$
cannot decrease in distribution like $e^{-\varepsilon x^q}$ on the left half-line if $f\not\equiv0$ decreases in distribution
like $e^{-\varepsilon x^p}$ on the whole line and $\frac1p+\frac1q<1$."

"The last result" is the uniqueness theorem for decreasing rearrangements on p. 120. Its definition (P004, pp. 120–121,
reconstructed from the scan) reads: "the not quite formal expression '$f$ decreases in distribution like $e^{-Bx^p}$' means here
that $\Phi(x)=O(e^{-Bx^p})$ as $x\to+\infty$ [$\Phi$ = decreasing rearrangement of $|f|$], or, in other words, that for some
constant $C>0$ we have $|f(x)|<Ce^{-Bt^p}$ for all $x\in\mathbb R$ except possibly on a set of measure $t$ ($t\ge t_0>0$)."

**(Q2) P005, end of §2.3** (draft lines 2339–2348 and 2374–2377):
> Comparing the statements of the Morgan theorem and Theorem 2.3, it is quite natural to ask the following question: What happens
> if the condition of fast distribution decrease is one-sided (i.e., it holds only on one of the semiaxis)? All I know about that
> is presented in \S4 and \S5. [...]
> If the condition of fast decrease is one-sided for both $f$ and $\hat f$, we know much less: in \S5 it will be shown only that
> the intersections of $\mathbb R_-$ with the supports of $f$ and $\hat f$ cannot have finite measure simultaneously.

The Chapter 2 introduction (lines 1689–1693) adds: "In Theorems 2.4 and 2.6 we try to treat the case where we have some
information about 'smallness' of $|f|$ and $|\hat f|$ not on the whole real line $\mathbb R$ but only on one of its half-lines,
say, $\mathbb R_-$ (though we do not succeed very much)."

**(D) Definition** (P005 §2.2, lines 2100–2111): "a decreasing function $\Phi:(0,+\infty)\to[0,+\infty]$ majorizes $|f|$ in
distribution if $\mu\{t\in\mathbb R:|f(t)|>y\}\le\mu\{t\in(0,+\infty):\Phi(t)>y\}$ for all $y>0$". The Fourier transform is
$\hat f(\lambda)=\int f(x)e^{-2\pi i\lambda x}dx$ (§2.1).

**(AB−) One-sided Amrein–Berthier** (P005 §2.5, lines 2672–2902): if $\mu(\operatorname{supp}f\cap\mathbb R_-)<\infty$ and
$\mu(\operatorname{spec}f\cap\mathbb R_-)<\infty$, then $f\equiv0$. The proof runs as follows.
- Dilate and modulate so that $\mu(\operatorname{supp}_-f)\le\frac12$, the part of $\operatorname{supp}_-f$ in $(-\infty,-1)$ is
  at most a small fraction $\delta/2$ of the part in $(-1,0)$, and $\mu(\operatorname{spec}_-f)\le\frac17$.
- Take a trigonometric polynomial $q(\xi)=\sum_{k\ge0}q_ke^{-2\pi ik\xi}$ with $q_0=1$, $|q|\le\rho^{-1/6}$, and $|q|\le\rho$ on
  the 1-periodization of $\operatorname{spec}_-f$. It is a Fejér mean of an outer function.
- Then $\Phi_\rho=(q\hat f\chi_{\mathbb R_+})^\vee\in H^2(\mathbb C_+)$ equals $f$ on $(-1,0)\setminus e$ up to $O(\rho)$, where
  $e=(-1,0)\cap\bigcup_{k\ge1}(\operatorname{supp}_-f+k)$, and $\|\Phi_\rho\|_{H^2}\lesssim\rho^{-1/6}$.
- Lemma 2.6 (two constants in a sawtooth Lipschitz domain $\Omega$) shows that $\Phi_{2^{-k}}$ converges in $H^2(\Omega)$ to a
  function equal to $f$ on $\partial\Omega\cap(-1,0)$. This function vanishes on a boundary set of positive measure but is not
  identically zero, a contradiction.
- The argument is purely qualitative: it uses exact vanishing and a limit.

## 2. Precise statements

**Notation.** $|\cdot|$ is Lebesgue measure and $\mathbb R_-=(-\infty,0)$. For $f\in L^2(\mathbb R)$ put
$$\alpha(a)=\alpha_f(a):=\inf_{E\subset\mathbb R_-,\ |E|\le a}\int_{\mathbb R_-\setminus E}|f|^2=\int_a^\infty\bigl((f\chi_{\mathbb R_-})^*\bigr)^2,\qquad
\beta(b)=\beta_f(b):=\inf_{\Sigma\subset\mathbb R_-,\ |\Sigma|\le b}\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2 .$$
Here $g^*$ is the decreasing rearrangement on $(0,\infty)$. A decreasing $\Phi$ **majorizes $|f|$ in distribution on
$\mathbb R_-$** if $|\{x<0:|f(x)|>y\}|\le|\{t>0:\Phi(t)>y\}|$ for all $y>0$; equivalently $(f\chi_{\mathbb R_-})^*\le\Phi$ a.e.
Then $\alpha(a)\le\int_a^\infty\Phi^2$, and $(f\chi_{\mathbb R_-})^*$ is itself a majorant. So the hypotheses below depend only
on $(\alpha,\beta)$. For power majorants: "$f$ decays in distribution on $\mathbb R_-$ like $e^{-Bt^p}$" means
$|\{x<0:|f(x)|>Ce^{-Bt^p}\}|\le t$ for all $t\ge t_0$. "Pointwise one-sided decay" means $|f(x)|\le Ce^{-B|x|^p}$ for a.e. $x<0$.
Pointwise decay implies distributional decay with the same $(B,p)$; the converse fails.

**The doubly distributional problem (open core).** $\Phi$ and $\Psi$ majorize $|f|$ and $|\hat f|$ in distribution on
$\mathbb R_-$ **only**.
- **(a)** Is there an absolute $C<\infty$ such that $\liminf_{a,b\to\infty}e^{Cab}(\alpha(a)+\beta(b))=0$ implies $f\equiv0$?
  The liminf is joint: $a_k,b_k\to\infty$.
- **(b)** (Morgan type.) Fix $p\in(1,\infty)$ and $p'=p/(p-1)$. Is there $K(p)<\infty$ such that $\Phi(t)\le Ce^{-Bt^p}$ and
  $\Psi(t)\le Ce^{-B't^{p'}}$ (for $t\ge t_0$) with $B^{1/p}B'^{1/p'}>K(p)$ force $f\equiv0$? What is the optimal $K(p)$?
- **(c)** (Order level.) Do $\Phi=O(e^{-\varepsilon t^p})$ and $\Psi=O(e^{-\varepsilon t^q})$ with $\frac1p+\frac1q<1$ force
  $f\equiv0$?
- (a) with constant $C$ implies (b) with $K(p)=C/2$ for every $p$ (take $b=(Ba^p/B')^{1/p'}$). (b) implies (c).
- The problem is invariant under $f\mapsto\overline{\hat f}$, which swaps $(\alpha,\Phi)\leftrightarrow(\beta,\Psi)$ and
  $p\leftrightarrow p'$. It is also invariant under dilations ($ab$ is preserved). Translation $f(\cdot-s)$ and modulation
  $e^{2\pi i\lambda x}f$ with $s,\lambda>0$ can only decrease $\alpha$, respectively $\beta$.

**Interpretation fixed: lower bounds on the constants.**
- Any admissible $C$ in (a) must exceed $2\pi$. For $f=e^{-\pi x^2}$ one has $(f\chi_{\mathbb R_-})^*(t)=e^{-\pi t^2}$, so
  $\alpha(a)=\beta(a)=\int_a^\infty e^{-2\pi t^2}$ and $e^{2\pi a^2}(\alpha+\beta)\to0$. This exceeds the threshold $\pi$ of the
  semi-one-sided problem N134, because one-sided rearrangement does not double the measure.
- $K(p)\ge b_2(p):=\frac{2\pi}{p^{1/p}p'^{1/p'}}\sin\frac\pi{p'}$, from Morgan's sharp pointwise examples. Note
  $b_2(p)=b_2(p')$ and $b_2(2)=\pi$.

**Trivial versions (not the open core)** [proved, constructor_A §1]:
- (T1) If $f=0$ a.e. on some left half-line $(-\infty,-R)$, then $e^{-2\pi iR\xi}\hat f\in H^2(\mathbb C_-)$. So
  $\int\log|\hat f|\,\frac{d\xi}{1+\xi^2}>-\infty$ unless $f=0$. One scale $b$ contributes at least
  $\approx\log(1/\beta(b))/(6b)$ to $\int\log^-|\hat f|\,d\xi/(1+\xi^2)$, which tends to $\infty$ along any sequence with
  $e^{Cab}\beta(b)\to0$, $a\to\infty$. Hence (a), (b), (c) hold trivially, for every $C>0$, when $f$ **or** $\hat f$ vanishes on
  a left half-line. In particular "$f$ supported in $\mathbb R_+$" makes $f$ trivially small on $\mathbb R_-$, but then
  $|\hat f|$ on $\mathbb R_-$ obeys the log-integral constraint: a distribution majorant $e^{-\psi(t)}$ with $\psi$ increasing
  is possible **iff** $\int^\infty\psi(t)\,dt/t^2<\infty$ (by rearrangement against $1/(1+\xi^2)$ and outer functions). So
  $e^{-Bt}$ is already impossible.
- (T2) No single-scale, $f$-independent inequality $\|f\|^2\le K(a,b)(\alpha(a)+\beta(b))$, nor even
  $\int_{\mathbb R_-}|f|^2\le K\cdot(\alpha+\beta)^\theta$, exists. Take $f\in H^2(\mathbb C_+)$ outer with $|f|=1$ on
  $(-\frac14,0)$ and $|f|=\eta$ on the rest of $\mathbb R_-$; then $\beta\equiv0$. No strong annihilation holds either: the
  angle between $L^2(\mathbb R_+)$ and $\{\hat f=0\text{ on }\mathbb R_-\}$ is $0$ (take $e^{2\pi iNx}g$, $g\in L^2(\mathbb R_+)$).
  Any theorem is therefore about one $f$ across scales.
- The open core is thus: **neither $f$ nor $\hat f$ vanishes on a left half-line, and the exceptional sets of both majorants
  spread to $-\infty$.**

**Localized variants (tractable).** The $f$-side exceptional sets are **$K$-localized** if
$\{x<0:|f(x)|>\Phi(t)\}\subset[-Kt,0]$ for all $t$. For $K=1$ this is pointwise decay $|f(x)|\le\Phi(|x|)$. Mixed problem
**(M)**: the $f$-side decay is pointwise or of $L^1$-tail type ($\int_{-\infty}^{-r}|f|\le C_\delta e^{-(B-\delta)r^p}$), and
the $\hat f$-side decay is only in distribution. The symmetric version has the roles swapped.

## 3. Known results (exact statements)

- **Two-sided, in distribution** (P005 Thm 2.2, Cor. 2.3; announced in P004 p. 120):
  - $\|f\|^2\le130e^{66|E||\Sigma|}(\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2)$.
  - Hence $\int_a^\infty\Phi^2+\int_b^\infty\Psi^2\ge\frac1{130}e^{-66ab}\|f\|^2$ for two-sided majorants, and two-sided
    majorants $e^{-Bx^p},e^{-B'x^{p'}}$ are impossible when $B^{1/p}B'^{1/p'}>33$.
  - The exponent constant for intervals is $\pi$ (project result, `paper/abn-constant`).
- **Semi-one-sided** (P005 Thm 2.4; project target `targets/semi-one-sided`, N134). For $\Phi$ on $\mathbb R$ and $\Psi$ on
  $\mathbb R_-$: $\liminf e^{97ab\log ab}(\int_a^\infty\Phi^2+\int_b^\infty\Psi^2)=0$ implies $f\equiv0$. This gives the
  "intermediate statement" of (Q1), i.e. (c) with two-sided $f$. Log-free in special geometries (project, unaudited).
- **Doubly one-sided, in distribution:** only (AB−), which is qualitative.
- **Pointwise one-sided** (Morgan, J. London Math. Soc. 9 (1934) 187–192; P005 §2.3, lines 2142–2167). For $p\in[2,\infty)$:
  - $f=O(e^{-B|x|^p})$ and $\hat f=O(e^{-B'|x|^{p'}})$ as $x\to-\infty$, with $B^{1/p}B'^{1/p'}>b_2(p)$, imply $f\equiv0$.
  - "Constants $b_1(p)$ and $b_2(p)$ are the best possible." By the symmetry $f\mapsto\bar{\hat f}$ and $b_2(p)=b_2(p')$, this
    holds for all $p\in(1,\infty)$.
  - The proof is Phragmén–Lindelöf in the sector of opening $\pi/p'$, followed by a log-integral over its boundary. P005
    line 2222 prints "$(\sin\frac\pi2)^q$" in the normalized form; the proof (lines 2244–2254) gives $(\sin\frac\pi q)^q$.
  - Demange, Mém. SMF 119 (2009), Thm 1.6.5: the same with $S'$-weighted conditions,
    $f e^{2\pi a^p|x_1|^p/p}\chi_+\in S'$, $\hat f e^{2\pi b^q|\xi_1|^q/q}\chi_+\in S'$, $ab>\sin\frac\pi p$, $1<p<2$.
    Critical case: "we do not know examples of solutions for $ab=\sin(\pi/p)$" (§1.6).
  - All of these are pointwise or weighted conditions; none is rearrangement-invariant.
- **Related one-sided results:** Malman, arXiv:2310.20188 ($\int_x^\infty|f|=O(e^{-c\sqrt x})$ implies spectral clumping);
  Havin–Jöricke, *The Uncertainty Principle in Harmonic Analysis* (1994), for log-integral / Beurling–Malliavin one-sided
  uniqueness. None concerns distribution majorants.

## 4. Case split

| Case | $f$ on $\mathbb R_-$ | $\hat f$ on $\mathbb R_-$ | Status |
|---|---|---|---|
| P | pointwise | pointwise | Morgan (B), sharp $b_2(p)$ |
| F | finite-measure support | finite-measure spectrum | (AB−), qualitative |
| T | vanishes on a left half-line | anything | trivial (T1), every $C$ |
| **M** | pointwise / $L^1$-tail / $K$-localized | distribution | **tractable**: Carleman–Jensen in the sector of opening $\pi/p'$ (constructor_A §2) |
| **D** | distribution, unlocalized | distribution, unlocalized | **open core** |

Sub-cases of D:
- (D1) Polynomially localized: exceptional sets in $[-Kt^\gamma,0]$, $\gamma>1$. Reduces to M at order level.
- (D2) Exceptional sets of both sides scattered to $-\infty$. No analytic continuation is available on either side.
- (D3) The hybrid "time support of finite measure, spectrum small in distribution". The single-scale part of (AB−) works, but
  the modulation $\lambda(b)$ that makes the periodized spectral set sparse grows with $b$ and enters as $e^{2\pi\lambda\,\mathrm{Im}z}$.

## 5. Forbidden / false routes

- **F1.** Phragmén–Lindelöf or analytic continuation on the distribution side: distributional smallness on a half-line gives no
  analyticity and no pointwise boundary bounds. It is usable only on a side with position-type decay (case M).
- **F2.** Morgan's convolution trick (P005 remark 3, $g=(f\bar{\tilde f})*(\bar f\tilde f)$) needs pointwise decay. Products and
  convolutions do not preserve distribution majorants: $\hat u$ for $u=f\overline{f(s-\cdot)}$ is concentrated on
  $\Sigma+\Sigma\cup\Sigma+\mathbb R_+$.
- **F3.** Single-scale $f$-independent inequalities are false (T2), so a proof must use one $f$ across scales or a fixed
  $f$-dependent quantity (a log-integral, or $\hat f_E(\lambda)$ as in Thm 2.4).
- **F4.** Two-sided $C(E,\Sigma)$ does not apply ($E\cup\mathbb R_+$ has infinite measure), and there is no strong annihilation
  (angle zero).
- **F5.** Random periodization of $f\chi_E$ with $E\subset\mathbb R_-$ loses everything. The negative Fourier coefficients become
  samples of $-\widehat{f\chi_{\mathbb R_+}}\in H^2(\mathbb C_-)$, which can be arbitrary.
- **F6.** Beurling–Malliavin multipliers $m$ with $\operatorname{spec}m\subset[0,\varepsilon]$ do preserve "$\hat f$ small on
  $\mathbb R_-$" in $L^2$. But they need regular weights, i.e. $f$-side exceptional sets thick at scale $1/\varepsilon$, and they
  fatten the spectral exceptional set by $\varepsilon$ per component. Both fail for scattered sets.
- **F7.** The constant: do not expect $C<2\pi$ in (a) or $K(p)<b_2(p)$ in (b) (§2).
- **F8.** Removing the modulation in the (AB−) construction with a multiplier $1+\sum_jc_je^{-2\pi is_j\xi}$ that has
  $L$-separated shifts $s_j\ge L$ and is small on $\Sigma$ itself is impossible when $\Sigma$ contains an interval $J$ with
  $L|J|>1$: Ingham's inequality bounds $\int_J|q|^2$ from below uniformly. Shorter gaps $g\lesssim1/b$ multiply the time-side bad
  set by $L/g$ (constructor_A Rem. 4.3).

## 6. Claims ledger (constructor A pass 1; pointers to `constructor_A.md`)

Tags: [proved] means self-checked by its author, **not** audited or blind-reconstructed.

| # | Claim | Tag | Pointer |
|---|---|---|---|
| 1 | Admissible $C$ in (a) must be $>2\pi$; $K(p)\ge b_2(p)$ in (b) | [proved] | §1 Prop. 1.1 |
| 2 | (T1): if $f$ or $\hat f$ vanishes a.e. on a left half-line, then (a) holds for every $C>0$ | [proved] | §1 Prop. 1.2 |
| 3 | A one-sided $H^2$ function has distribution majorant $e^{-\psi}$ on $\mathbb R_-$ iff $\int^\infty\psi/t^2<\infty$ (necessity proved; sufficiency for $\psi$ increasing) | [proved] | §1 Prop. 1.3 |
| 4 | (T2) no single-scale inequality; angle zero | [proved] | §1 Prop. 1.4 |
| 5 | **Theorem M** (sharp mixed one-sided Morgan): $f$ with $L^1$-tail/pointwise decay $e^{-B\lvert x\rvert^p}$ on $\mathbb R_-$, $\lvert\hat f\rvert$ with distribution majorant $e^{-B't^{p'}}$ on $\mathbb R_-$, $B^{1/p}B'^{1/p'}>b_2(p)$ $\Rightarrow f\equiv0$, all $p\in(1,\infty)$; sharp; the symmetric version too | [proved] | §2 Thm 2.1, Cor. 2.4 |
| 6 | Order level of M: $f$-side position order $p$, $\hat f$-side distribution order $q$, $\frac1p+\frac1q<1$ $\Rightarrow f\equiv0$ | [proved] | §2 Cor. 2.5 |
| 7 | Localized D: $f$-side exceptional sets $K$-localized $\Rightarrow$ (b) with $K(p)=K\,b_2(p)$; polynomial localization $[-Kt^\gamma,0]$ $\Rightarrow$ (c) when $\frac\gamma p+\frac1q<1$ | [proved] | §2 Cor. 2.6 |
| 8 | Half-disc kernel and Theorem M constants checked numerically | [numerical] | `code_A/` |
| 9 | Single-scale quantitative form of the (AB−) construction for distributional data (H² approximant with explicit errors) | [proved] | §3 Prop. 3.1 |
| 10 | Why the single-scale construction cannot close the argument without localization (unbounded modulation; no lower bound for the approximant) | [proved] (examples) | §3 |
| 11 | Smallest missing lemma: a **localization lemma** (LOC) — on at least one side, the exceptional sets $\{\lvert f\rvert>\Phi(t)\}\cap\mathbb R_-$ lie within $Kt$ of finitely many fixed centers — and its weaker decomposition form (LOC′) | [open] | §4 |
| 11a | (LOC) $\Rightarrow$ (b) with $K(p)=K\,b_2(p)$ (and (c)); (LOC′) $\Rightarrow$ (b) with $K^2b_2(p)$ | [proved] | §4 Props. 4.1, 4.2 |
| 11b | Modulation-free (AB−) via separated shifts (F8) | [failed] (obstruction proved) | §4 Rem. 4.3 |
| 11c | Gaussian-atom count: far atoms need $\sqrt{BB'}\le\pi/2$ ($p=2$); suggests (LOC) with $K=1$, i.e. sharp $K(2)=\pi$ | [heuristic] | §4 Rem. 4.4 |
| 12 | (a), (b), (c) in the doubly distributional, unlocalized case | **[open]** | — |

## Verification status (coordinator, after hostile audit A and blind reconstruction A; see `AUDIT.md`)

| Claim (constructor A) | Status | Novelty |
|---|---|---|
| Theorem M (Thm 2.1; one side pointwise or L¹-tail, the other in distribution; constant $b_2(p)$, sharp also at the threshold), roles exchanged (Cor. 2.4) | **VERIFIED** (hostile + blind) | NEW AFAWCT with the sharp constant; non-sharp form known in substance (Dzhrbashyan 1957 + Lemma R) |
| Cor. 2.5 (order level), Cor. 2.6 and Prop. 4.1 (localized / finitely many centres, constant $K b_2(p)$) | **VERIFIED** | NEW AFAWCT (elementary) |
| Prop. 1.1 (C > 2π; K(p) ≥ b₂(p); (a) ⟹ (b) ⟹ (c)), Props 1.2–1.4, Lemma R | **VERIFIED** | KNOWN / KNOWN IN SUBSTANCE |
| Prop. 4.2 ((LOC′) ⟹ (b) with $K^2b_2(p)$) | VERIFIED **only with** $f_1,f_2$ supported in $(-\infty,0]$ (fix F1) | NEW AFAWCT (elementary) |
| Rem. 4.3 (Ingham obstruction) | VERIFIED with the constant $(1/L)\cot(\pi/(2L|J|))$ | — |
| Prop. 3.1, Rem. 3.2, Ex. 3.3 (first part) | hostile VALID (blind not asked) | KNOWN IN SUBSTANCE / NEW (elementary) |
| Rem. 4.4, Ex. 3.3 closing paragraph | heuristic; specific claims FALSE as stated (fixes F4, F7) | — |
| (LOC), (a)–(c) doubly distributional | **open** | — |
