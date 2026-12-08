STATUS (2026-12-08 05:15 UTC): NOTE v1 written (note-writer). Constructor A running. Ledger §6 to be updated at the end of the pass.

# Target semi-one-sided — semi-one-sided uniqueness without the logarithmic factor (P005-Q5, problem N134)

Author: Curated by Paata Ivanisvili.

Status (literature): STILL OPEN (`catalog/openness/E1_uncertainty.md`, block P005-Q5, check of 2026-12-06). Claim tags:
[proved] (with pointer to a written proof), [conditional on X], [numerical] (evidence only), [failed], [to prove], [open].

## 1. Source (verbatim, exact locations)

F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle
type*, Algebra i Analiz 5 (1993), no. 4, 3–66 (Russian); English transl. St. Petersburg Math. J. 5 (1994), no. 4, 663–717.
Text used: the author's English AMS-TeX draft `paper.tex` dated 28/DEC/1992 (5506 lines), archived at
https://web.archive.org/web/2022/https://users.math.msu.edu/users/fedja/Published/paper.tex , read in `/tmp/p005/paper.tex`
(not stored in the repository; `data/src/P005/` does not exist). The draft has no page numbers; locations are section/theorem and
draft line numbers. Catalogue: `catalog/papers/P005.md` (P005-Q5); problem sheet
`problems/N134-semi-one-sided-uniqueness-without-the-logarithmi/problem.tex`.

**(Q) The question and Theorem 2.4** (end of §2.3 "The Morgan theorem", lines 2339–2372):

> Comparing the statements of the Morgan theorem and Theorem 2.3, it is quite natural to ask the following question: What happens
> if the condition of fast distribution decrease is one-sided (i.e., it holds only on one of the semiaxis)? All I know about that
> is presented in \S4 and \S5. \S4 is devoted to the case where $f$ rapidly decreases on the whole real line $\BR$, while $\hf$
> only on $\BR_-$. In this case the following uniqueness theorem, rather close to Theorem 2.3, can be proved.
>
> **Theorem 2.4** Let $f\in L^2(\BR)$. If $\Phi$ majorizes the distribution of $|f|$ on the whole real line $\BR$ and $\Psi$
> majorizes the distribution of $|\hf|$ on the left semiaxis $\BR_-$, then the condition
> $\varliminf_{a,b\to+\infty}e^{97ab\log ab}\bigl(\int_a^{+\infty}\Phi^2+\int_b^{+\infty}\Psi^2\bigr)=0$ implies $f\equiv0$.
>
> The constant 97 in the exponent can be replaced by $1+\ep$, but this is of no value because even the logarithmic factor might
> have been superfluous.
>
> Nevertheless, Theorem 2.4 allows us to catch the best possible rate of decrease for majorants but on a rougher level (with order
> in place of type): this theorem implies that the estimates $\Phi(x)=O(e^{-\dl x^p})$, $\Psi(x)=O(e^{-\dl x^q})$ ($\dl>0$,
> $\frac1p+\frac1q<1$) are incompatible unless $f\equiv0$.

("\S4" and "\S5" in the draft are §2.4 and §2.5 of Chapter 2. "Theorem 2.3" is printed as Corollary 2.3.)
Followed by (lines 2374–2377, the doubly one-sided case = P005-Q6, not this target): "If the condition of fast decrease is
one-sided for both $f$ and $\hf$, we know much less: in \S5 it will be shown only that the intersections of $\BR_-$ with the
supports of $f$ and $\hf$ cannot have finite measure simultaneously."
Chapter 2 introduction (lines 1689–1693): "In Theorems 2.4 and 2.6 we try to treat the case where we have some information about
``smallness'' of $|f|$ and $|\hf|$ not on the whole real line $\BR$ but only on one of its half-lines, say, $\BR_-$ (though we do
not succeed very much)."

**(D) Definition** (§2.2, lines 2100–2111): "We say that a decreasing function $\Phi\:(0,+\infty)\to[0,+\infty]$ majorizes $|f|$
in distribution if $\mu\{t\in\BR:|f(t)|>y\}\le\mu\{t\in(0,+\infty):\Phi(t)>y\}$ for all $y>0$. This condition is equivalent to the
inequality $\mu\{t\in\BR:|f(t)|>\Phi(y)\}\le y$ for all $y>0$." (Fourier transform: $\hf(\lambda)=\int f(x)e^{-2\pi i\lambda x}dx$,
§2.1.)

**(T) Two-sided analogue** (Corollary 2.3, lines 2116–2132): "For every $a,b>0$, $\int_a^{+\infty}\Phi^2+\int_b^{+\infty}\Psi^2\ge
\frac1{130}e^{-66ab}\|f\|_{L^2(\BR)}^2$. In particular, $\varliminf_{a,b\to+\infty}e^{66ab}(\dots)=0$ implies $f\equiv0$." (Here
$\Phi,\Psi$ majorize $|f|,|\hf|$ on all of $\BR$.) "It follows that the majorants $\Phi$ and $\Psi$ cannot decrease as $e^{-Bx^p}$
and $e^{-B'x^{p'}}$, respectively, $1/p+1/p'=1$ and $B^{1/p}{B'}^{1/p'}>33$."

**(L) Where the logarithm comes from** (§2.4, Lemma 2.5, lines 2388–2396): "Let
$f(z)=c_0z^{m_0}+c_1z^{m_1}+\dots+c_nz^{m_n}+\dots\in H^2(\BD)$ ($0\le m_0<m_1<\dots$), $\|f\|_{H^2(\BD)}\le1$. Let
$G(f)\defeq\exp\int_{\BT}\log|f|\,d\mu$ be the geometric mean of $|f|$ over the unit circumference $\BT$. If $G(f)\le G\le1$, then
$|c_n|\le e^n(1+\log\frac1G)^nG$." Corollary (lines 2515–2520): $|c_n|\le(4en)^n\sqrt G$. Final remark (lines 2528–2545): if
$\|f\|_{H^2}\le1$, $\int_F|f|^2\le\rho^2<1$, $\mu(F)\ge\frac12$, then $G(f)\le e\rho^{1/2}$ and $|c_n|\le(4en)^ne\rho^{1/4}$.
Proof of Theorem 2.4 (lines 2550–2669): random periodization of $f_E=f\chi_E$ with $\ep=1/(4a)$; the trigonometric polynomial $p$
has at most $12ab$ "large" negative coefficients (lattice points $m\ep v\in\Si$), and the final remark gives
$|\hf_E(0)|\le20\sqrt a(144ab)^{12ab}(\Phi_a^2+\Psi_b^2)^{1/8}$; the factor $(144ab)^{12ab}=e^{12ab\log(144ab)}$ is the logarithm.

## 2. Precise statement(s)

Notation. $|\cdot|$ = Lebesgue measure; $\mathbb R_-=(-\infty,0)$; $\hat f(\lambda)=\int f(x)e^{-2\pi i\lambda x}dx$; for a
decreasing $\Phi$, $\Phi_a^2:=\int_a^\infty\Phi^2$. "Majorizes on $S$" means (D) with $\{t\in S:\dots\}$ on the left.
For $f\in L^2(\mathbb R)$ put
$$\alpha_f(a):=\min_{E\subset\mathbb R,\ |E|\le a}\int_{\mathbb R\setminus E}|f|^2=\int_a^\infty (f^*)^2,\qquad
\beta_f(b):=\min_{\Sigma\subset\mathbb R_-,\ |\Sigma|\le b}\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2 ,$$
($f^*$ = decreasing rearrangement of $|f|$). If $\Phi$ majorizes $|f|$ in distribution on $\mathbb R$ then $f^*\le\Phi$ on
$(0,\infty)$, hence $\alpha_f(a)\le\Phi_a^2$; likewise $\beta_f(b)\le\Psi_b^2$. Conversely $f^*$ and $(\hat f\chi_{\mathbb R_-})^*$
are majorants. So the hypotheses of Theorem 2.4 depend only on $(\alpha_f,\beta_f)$, and WLOG $\Phi,\Psi$ are the rearrangements.

**Problem Q5 (locked).** Is there an absolute constant $C<\infty$ such that for every $f\in L^2(\mathbb R)$:
$$\liminf_{a,b\to+\infty}e^{Cab}\bigl(\alpha_f(a)+\beta_f(b)\bigr)=0\ \Longrightarrow\ f\equiv0 ?$$
(liminf over $a,b\to\infty$ jointly: there are $a_k,b_k\to\infty$ with $e^{Ca_kb_k}(\alpha_f(a_k)+\beta_f(b_k))\to0$.)
Equivalently: for each $f\ne0$ there are $c_f,R_f>0$ with $\alpha_f(a)+\beta_f(b)\ge c_fe^{-Cab}$ for all $a,b\ge R_f$.
**Q5′(ω) (weaker).** The same with $e^{Cab}$ replaced by $e^{\omega(a,b)}$, $\omega=o(ab\log ab)$ (problem sheet, "more modestly").
**Gaussian test class Q5_G.** Is there $\kappa_0<\infty$ such that $\alpha_f(a)\le Ce^{-2Aa^2}$, $\beta_f(b)\le Ce^{-2Bb^2}$ (all
$a,b$) with $AB>\kappa_0$ force $f\equiv0$? Q5 ⇒ Q5_G with $\kappa_0=C^2/4$; Theorem 2.4 gives nothing here (see §4).

**Remarks fixing the interpretation.**
(i) No $f$-independent inequality $\|f\|^2\le K(a,b)(\alpha_f(a)+\beta_f(b))$ exists, for any $a,b$: if $\hat f$ vanishes on
$\mathbb R_-$ ($f\in H^2(\mathbb C_+)$), then $\beta_f\equiv0$, and $\alpha_f(a)/\|f\|^2$ can be made arbitrarily small for fixed
$a$ (outer functions with modulus $1$ on $[-a/2,a/2]$ and $\eta/(1+x^2)$ elsewhere, $\eta\to0$). Hence Q5 is a statement about a
single $f$ across scales; the proofs give pointwise Hölder-type bounds on $\hat f_E$ (form QF below).
(ii) Quantitative form **QF(C,θ)**: there are $A,\theta>0$ such that for $\|f\|_2=1$, $|E|\le a$, $\Sigma\subset\mathbb R_-$,
$|\Sigma|\le b$, $\delta:=\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2$, and all $\lambda\in\mathbb R$:
$|\hat f_E(\lambda)|\le A\sqrt a\,e^{Ca(b+\lambda^+)}\delta^\theta$ ($f_E=f\chi_E$). QF(C,θ) ⇒ Q5 with every constant $>C/\theta$
(Nazarov's last paragraph, lines 2662–2669). Nazarov proves QF with $e^{12a(b+\lambda^+)\log(144a(b+\lambda^+))}$, $\theta=1/8$.
(iii) Discrete core. After random periodization (§2.1 of the source) everything reduces to the following "H² Turán lemma with a
sparse head"; its log-free form would remove the logarithm (constructor_A §6):
**(L\*)** There are absolute $C,\theta>0$ such that: if $h\in H^2(\mathbb D)$, $\|h\|_2\le1$,
$h=\sum_{j=1}^na_jz^{k_j}+z^NH(z)$ with $0\le k_1<\dots<k_n<N$, $H\in H^2$, and $\int_F|h|^2\le\rho^2$ for some $F\subset\mathbb T$,
$|F|\ge\frac12$, then $|H(0)|\le C^n\rho^\theta$. (Lemma 2.5 + final remark give $(4en)^ne\rho^{1/4}$.)
G-form **(L\*_G)**: if $\|h\|_2\le1$ and $G(h)\le G\le1$ then $|H(0)|\le C^nG^\theta$.

## 3. Known results (exact statements)

- **Hardy (1933)** (normalization above): $|f(x)|\le Ce^{-\pi Ax^2}$, $|\hat f(\xi)|\le Ce^{-\pi B\xi^2}$, $AB>1$ ⇒ $f=0$
  ($AB=1$: $f=ce^{-\pi Ax^2}$).
- **Morgan (1934)** (source lines 2142–2155, $f\in S$, $p\in[2,\infty)$, $p'=p/(p-1)$): (A) $f=O(e^{-B|x|^p})$,
  $\hat f=O(e^{-B'|x|^{p'}})$ as $x\to\pm\infty$ and $B^{1/p}B'^{1/p'}>b_1(p)=\frac{2\pi}{p^{1/p}p'^{1/p'}}|\cos\frac{\pi p'}2|^{1/p'}$
  ⇒ $f\equiv0$; (B) the same as $x\to-\infty$ only, with $b_2(p)=\frac{2\pi}{p^{1/p}p'^{1/p'}}\sin\frac\pi{p'}$. Both constants are
  best possible; "the conclusion of (A) remains valid if $f$ rapidly decreases only on the left semiaxis" (source, lines
  2159–2161; $\hat f$ still on both). For $p=p'=2$: $b_1=b_2=\pi$.
  Pointwise one-sided theory is by analytic continuation (Phragmén–Lindelöf); it does not apply to distribution majorants.
- **Beurling** (Hörmander 1991): $\iint|f(x)||\hat f(y)|e^{2\pi|xy|}dxdy<\infty$ ⇒ $f=0$. Hedenmalm, J. Anal. Math. 118 (2012)
  691–702, arXiv:1203.5222: Theorem 1.1 assumes only that $F(\lambda)=\int\bar f(x)f(\lambda x)dx$ extends holomorphically to a
  neighbourhood of $\bar{\mathbb D}\setminus\{\pm i\}$ with $\int_{\mathbb D}|F|^2|\lambda^2+1|dA<\infty$; then
  $F=c_0(1+\lambda^2)^{-1/2}$, and $c_0=0$ ⇒ $f=0$. Bonami–Demange–Jaming (Rev. Mat. Iberoam. 19 (2003)): Beurling–Hörmander with
  polynomial weights, Hermite functions as the only solutions, all dimensions. Demange, Mém. SMF 119 (2009), §1.6: Morgan/Hardy
  one-sided versions for tempered distributions ("Nazarov gave in [23] an interesting analogue ... which can be called a one-sided
  uncertainty principle. It only asks for Morgan's conditions on one half line"). All pointwise or weighted-integral, none in
  distribution.
- **Nazarov 1993 (source).** Theorem 2.2: $\|f\|^2\le130e^{66\mu(E)\mu(\Sigma)}(\int_{\mathbb R\setminus E}|f|^2+
  \int_{\mathbb R\setminus\Sigma}|\hat f|^2)$ for $E,\Sigma$ of finite measure. Corollary 2.3 (two-sided, $e^{-66ab}$). Theorem 2.4
  ($e^{97ab\log ab}$; "97 can be replaced by $1+\varepsilon$", not proved in the paper). Lemma 2.5 (above). §2.5 (one-sided
  Amrein–Berthier): $\mu(\operatorname{supp}f\cap\mathbb R_-)<\infty$ and $\mu(\operatorname{spec}f\cap\mathbb R_-)<\infty$ ⇒
  $f\equiv0$ (qualitative).
- **Later one-sided work** (not addressing Theorem 2.4): Malman, arXiv:2310.20188 (2023): if $f\in L^2$ and
  $\int_x^\infty|f|=O(e^{-c\sqrt x})$ then $\sigma(f)=\{|\hat f|>0\}$ is a.e. an open set on which $\log|\hat f|$ is locally
  integrable (spectral clumping), nearly sharp. Fernández-Bertolin–Malinnikova (survey, dynamical Hardy). No paper states or
  improves the logarithm in Theorem 2.4 (openness check 2026-12-06; quick re-check 2026-12-08: Hedenmalm 2012, Malman 2023,
  A. Limani, lecture notes arXiv:2604.24900 (2026), §5.4 "On measures exhibiting one-sided rapid Fourier decay" — nothing on
  distribution majorants).
- **Project results** (Turán lemmas for exponential sums, not for $H^2$ tails): `paper/turan-constant/` (sharp-constant
  questions in Turán's lemma), `paper/turan-small-sets/` (Turán with small exceptional sets), `paper/zygmund-union/` (Zygmund
  theorem for unions of spectra). None handles an $H^2$ tail; they are not used below except for orientation.
- **Best known now:** Q5′ with $\omega=(1+\varepsilon)ab\log ab$ (claimed in the source), $97ab\log ab$ (proved there).
  Lower bound for admissible $C$ in Q5: see ledger (Gaussian, $C>\pi$ necessary).

## 4. Case split (where the logarithm enters)

Periodize $f_E$ with $\varepsilon=1/(4a)$, $v\in(1,2)$ uniform: $g$ vanishes on $F\subset\mathbb T$, $|F|\ge1/2$; the coefficients
$\hat g_m=\sqrt{\varepsilon v}\hat f_E(m\varepsilon v)$ with $m<0$ are small in $\ell^2$ except at the lattice points
$M_1=\{m<0:\ m\varepsilon v\in\Sigma\}$ ($\mathbb E\#M_1\le4ab$). With $D=\max|M_1|$, $h=z^Dp$ is an $H^2$ function whose head
(positions $<D$) is the set $\{D+m: m\in M_1\}$ and whose target coefficient (position $D$) is $\hat g_0$. The loss depends only on
the **geometry of $M_1$ relative to the target $0$**:
- **C1 (near).** $\Sigma\subset[-\Lambda,0)$: the head is a dense block of length $\approx4a\Lambda$ just below the target; Cauchy
  estimates give $2^{4a\Lambda}$; log-free if $\Lambda=O(b)$ (e.g. pointwise monotone Fourier majorant on $\mathbb R_-$).
- **C2 (one far scale).** $\Sigma\cap(-\infty,-\Lambda)\subset[-T,-\eta T]$: head positions all $\le(1-\eta)N$; an Euler-operator
  polynomial $\prod(\theta-k_j)$ ($\theta=z\frac d{dz}$) kills the whole head at once; loss $(C(L/d+1)/\eta)^d$, log-free.
- **C3 (many scales).** Lattice points spread over many $\eta$-adic distance scales (worst: one point per scale, e.g.
  $M_1=\{-2^j\}$): every known mechanism loses one factor $\log(1/\rho)$ per scale ⇒ $n\log n$. Conjecturally the loss is governed by
  the scale entropy $H=\sum w_i\log(1/w_i)$ of the mass of $\Sigma$ among scales ($H\le\log n$).
- **C4 (decay classes).** Super-Gaussian/sub-Gaussian pairs with $1/p+1/q<1$: already settled by Theorem 2.4 (order). Conjugate
  pair $1/p+1/q=1$ (e.g. Gaussian majorants): exactly the logarithm question; Theorem 2.4 gives nothing since
  $Aa^2+Bb^2\ge2\sqrt{AB}\,ab\ll ab\log ab$.
- **C5 (structure of E).** $E$ arbitrary measurable ⇒ $F$ arbitrary; if $E$ is an interval, $F$ is an arc. The mechanisms in C1–C2
  do not need any structure of $F$ (only $|F|\ge1/2$).

## 5. Forbidden / false routes

- **F1.** Uniform inequalities in $(a,b)$ independent of $f$ — false (Remark (i)).
- **F2.** Pointwise one-sided theory (Morgan B, Phragmén–Lindelöf, Bargmann transform): distribution majorants give no analytic
  continuation (large values may sit anywhere); not applicable.
- **F3.** Improving Lemma 2.5 in its stated G-form at fixed $n$: the factor $(1+\log\frac1G)$ is sharp for $n=1$ up to an absolute
  constant (constructor_A, Prop. 2.3); any gain must come from the $n$-dependence (the conjectured $1/n!$) or from smallness on a set
  of measure $\ge1/2$ with a smaller exponent $\theta$.
- **F4.** "Turán for sparse polynomials" ($C^n$, Nazarov Thm 1.4) does not apply: the $H^2$ tail has infinitely many terms.
- **F5.** One Euler-operator polynomial $\prod_j(\theta-k_j)$ with one dilation for the whole head fails when head positions
  accumulate at the target in many scales ($N-k_j=2^j$): the multiplier $\prod_j(N-k_j)$ is $2^{-n^2/2}N^n$ (constructor_A §5).
- **F6.** Subtracting the head coefficients one by one (Jensen + subtraction) halves the Hölder exponent at each step
  ($\rho\to\rho^{2^{-n}}$) — useless.
- **F7.** Do not claim "Lemma 2.5 is sharp" in $n$: unproved (the single-scale extremal family gives $G(4L/\pi)^n/n!$,
  $n!$ below the lemma).

## 6. Claim ledger (constructor A, first pass; pointers to `constructor_A.md`)

(to be filled at the end of the pass)
