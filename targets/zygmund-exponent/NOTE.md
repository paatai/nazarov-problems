STATUS (2026-12-08 03:26 UTC, note-writer): NOTE v2. Sections 1–5 complete; §4 and the §6 ledger are updated with the results
of constructor_A.md (first pass, not yet audited). Next: killer / literature / audit of A2, A3–A3d, A4.

# Target zygmund-exponent — optimal exponent $\beta^*$ in Nazarov's quantitative Zygmund theorem (N133, catalogue P005-Q4)

Curated by Paata Ivanisvili

Claim tags: **[proved]** (with pointer to a written proof), **[conditional on X]**, **[numerical]** (evidence only),
**[failed]**, **[heuristic]** (guidance, not a claim), **[open]**. "Source" = quoted from the cited text, not re-proved here.

## 1. Source

F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty
principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66; English transl. St. Petersburg Math. J. 5 (1994), no. 4, 663–717
(no arXiv). Text used: the author's archived English AMS-TeX draft `paper.tex` (dated 28/DEC/1992, 5506 lines; local copy
`data/pdf/arch_paper.tex`, git-ignored). The draft has no page numbers; "l." = line of that file. Below "N93".
Catalogue: `catalog/papers/P005.md` (P005-Q4); openness: `catalog/openness/E1_uncertainty.md` (blocks P004-Q4, P005-Q4);
problem sheet `problems/N133-optimal-exponent-in-the-quantitative-zygmund-the/problem.tex`. No `data/src/P005/` exists.
Second source: Nazarov's unpublished 1995 preprint *Summability of large powers of logarithm of classic lacunary series and
its simplest consequences* (archived `logp.tex`, 387 lines; copy in `/tmp/zu_audit/logp.tex`, not in the repository), below
"N95".

**Definitions (N93 §3.4, l. 3699–3717, verbatim).**
> Let a set $\La=\{m_k\}_{k=-\infty}^\infty\subset\BZ$ satisfy the condition
> $$\sup_{r\ne0}\card\bigl\{\,(k',k''):m_{k'}-m_{k''}=r\,\bigr\} \defeq R(\La)<+\infty. \tag 3.1$$
> If $f\in L^2(\BT)$ and $\spec f\subset\La$, then $$\|f\|_{L^2(\BT)}^2\le C(E,\La)\int_E|f|^2\,d\mu, \tag 3.2$$
> where $E\subset\BT$ is an arbitrary set of positive measure and the constant $C(E,\La)$ depends on $E$ and $\La$ but not on $f$.

**Theorem 3.6 and Corollary 3.7 (l. 3754–3776, verbatim).**
> **Theorem 3.6** (the Zygmund theorem). If a spectrum $\La$ satisfies (3.1), then, for an arbitrarily small $\ep>0$, in
> inequality (3.2) we can take $$C(E,\La)=\exp\biggl\{\frac{B(\ep,R(\La))}{\mu(E)^{2+\ep}}\biggr\},$$ where $B(\ep,R(\La))$ is a
> constant depending only on $\ep$ and $R(\La)$.
>
> **Corollary 3.7** (the "logarithm summability" theorem). Under the same assumptions on $\La$, if $f\in L^2(\BT)$ and
> $\spec f\subset\La$, then for each $\ep>0$ $$\int_{\BT}\log^{\frac12-\ep}\biggl(1+\frac1{|f|}\biggr)\,d\mu<+\infty$$ unless $f\equiv0$.

**The sharpness remark (l. 3785–3793, verbatim).**
> As to the sharpness of Theorem 3.6, it is not so bad as one could think: from a result due to Mandelbrojt it follows that for
> each $\ep>0$ there exists a spectrum $\La$ satisfying (3.1) for which the constant $C(E,\La)$ cannot be taken less than
> $\exp\bigl\{\frac B{\mu(E)^{1-\ep}}\bigr\}$ even if we restrict ourselves to arcs $E\subset\BT$.

**§4.3 "The Mandelbrojt theorem" (l. 5320–5362, verbatim).**
> **Theorem.** Let $0<\si<1$, $\La\subset\BZ$. The following statements are equivalent: (a) Among every $N$ successive integers
> there is at most $\const N^\si$ elements of $\La$; (b) For every function $f\in L^2(\BT)$ with spectrum contained in $\La$ and
> every $\gL\subset\BT$ $\int_{\gL}|f|^2\,d\mu\le \const|\gL|^{1-\si}\|f\|_{L^2(\BT)}^2$; (c) For every function $f\in L^2(\BT)$
> with spectrum contained in $\La$ and every $\gL\subset\BT$ $\|f\|_{L^2(\BT)}^2\le\exp\bigl\{\const|\gL|^{-\frac{\si}{1-\si}}\bigr\}
> \int_{\gL}|f|^2\,d\mu.$
>
> Clearly, this theorem implies that to prove the sharpness of Theorem 3.6 […] it suffices to construct a set $\La\subset\BZ$
> satisfying the Zygmund condition and such that card ${\La\cap[0,N]}\ge cN^{\frac 12-\ep}$ for each $N=1,2,\dots$. Simple
> computations show that as $\La$ we can take the random set $\{\,n\in\BN : \xi_n=1\,\}$, where $\xi_n$ are independent random
> variables defined by $P(\xi_n=1)=n^{-\frac 12-\ep}$, $P(\xi_n=0)=1-n^{-\frac 12-\ep}$.

(Here $\gL$ is an arc — the remark of l. 3785–3793 says "even if we restrict ourselves to arcs"; the source does not track the
constants "const" of the equivalence.)

**The author's own diagnosis of the bottleneck (N93 l. 4080–4095, verbatim)** — essential for this target:
> The efficiency of this estimate crucially depends on the number $\nu\defeq\mu(\tE\sm e^{2\pi in\tau}\tE)$ which, on one hand,
> stands (in the power $4n$) in the denominator of the factor $W$ and, on the other hand, serves as an estimate from below for the
> measure $\mu(E_1\sm E)$, so the greater $\nu$ is, the better estimate we have (and on the wider set). Unfortunately, the above
> restriction $\mu(E_t)\ge\frac12\mu(E)$ for every $t\in(0,\tau)$ hinders us in making $\nu$ large: to ensure this condition we
> must demand $\mu(\tE\sm e^{2\pi is}\tE)\le\frac{\mu(E)}{2n}$ for every $s\in(0,n\tau)$ (at least I cannot devise anything
> better), and this does not allow us to take $\nu>\frac{\mu(E)}{2n}$.

## 2. Precise statement

Notation. $\mathbb T=\mathbb R/\mathbb Z$ (N93 writes $z=e^{2\pi ix}$), $\mu$ = normalized Lebesgue measure, $e_r(x)=e^{2\pi irx}$,
$\hat\chi_E(r)=\int_Ee_{-r}\,d\mu$. For $\Lambda\subset\mathbb Z$: $L^2_\Lambda=\{f\in L^2(\mathbb T):\operatorname{spec}f\subset\Lambda\}$,
$T_E=P_\Lambda\chi_E|_{L^2_\Lambda}$ (matrix $(\hat\chi_E(\lambda-\lambda'))_{\lambda,\lambda'\in\Lambda}$),
$C(E,\Lambda)=\sup\{\|f\|_2^2/\int_E|f|^2: 0\ne f\in L^2_\Lambda\}=1/\min\sigma(T_E)\in[1,\infty]$ (best constant in (3.2)).
$N_\Lambda(r)=\#\{(\lambda,\lambda')\in\Lambda^2:\lambda-\lambda'=r\}$, $R(\Lambda)=\sup_{r\ne0}N_\Lambda(r)$ (ordered pairs; $R=1$ for
Sidon sets with $\ge2$ elements). $\mathcal Z_R=\{\Lambda\subset\mathbb Z: R(\Lambda)\le R\}$.

Optimal constant: $D_R(m)=\sup\{C(E,\Lambda):\Lambda\in\mathcal Z_R,\ E\subset\mathbb T\text{ measurable},\ \mu(E)\ge m\}$, $0<m\le1$
(nonincreasing in $m$; finite by Theorem 3.6).

**Definition.** $\beta^*=\inf\{\beta>0:\ \forall R\ \exists B=B(R,\beta):\ C(E,\Lambda)\le\exp(B\mu(E)^{-\beta})\ \forall\Lambda\in\mathcal Z_R,
\ \forall E,\ \mu(E)>0\}$. Equivalently $\beta^*=\sup_R\beta^*_R$ with
$\beta^*_R=\limsup_{m\to0}\frac{\log\log D_R(m)}{\log(1/m)}$ (well defined since $D_R(m)\to\infty$, §3.3).
Variant exponents: $\beta^*_{\rm arc}$ (only arcs $E$), $\beta^*(\mathcal E)$ for a class $\mathcal E$ of sets, and $\beta^*$ for a
subclass of spectra.

**Problem (P005-Q4 / N133).** Known: $1\le\beta^*\le2$. Determine $\beta^*$; anything $<2$ is new; is $\beta^*=1$?
Consequence for log-summability (N93 Cor. 3.7 mechanism): a bound $\exp(B\mu^{-\beta})$ gives
$\int\log^s(1+1/|f|)<\infty$ for every $s<1/\beta$ (apply (3.2) to $E=\{|f|<\delta\}$: $\mu\{|f|<\delta\|f\|\}\lesssim\log^{-1/\beta}(1/\delta)$).
$\beta^*=1$ would give $s<1$; Havin's question (N128/P004-Q4: $\log|f|\in L^1$) needs more (e.g. $\beta<1$, impossible in
general, or a direct argument).

## 3. Known results (exact statements)

### 3.1 Upper bound $\beta^*\le2$ (N93 Theorem 3.6) and its proof structure (l. 3907–4262; re-read line by line)
1. Zygmund's identity (l. 3911–3925): $\int_E|f|^2=\mu(E)\|f\|^2+\langle Q_Ef,f\rangle$, $Q_E$ = off-diagonal part of $T_E$ with
   entries $\hat\chi_E(m_{k''}-m_{k'})$, and (l. 3936–3946) $\|Q_E\|_{HS}^2=\sum_{r\ne0}N_\Lambda(r)|\hat\chi_E(r)|^2\le R\mu(E)(1-\mu(E))$.
2. Bad subspace (l. 3985–4011): $|\sigma_{n+1}(Q_E)|\le\mu(E)^2/4$ for $n=n(E)=[4R(1-\mu(E))/\mu(E)]$; hence
   $\|f\|^2\le\frac2{\mu(E)}\int_E|f|^2$ for $f\perp V_E$, $\dim V_E\le n(E)$; $V_E=0$ if $\mu(E)\ge\frac{4R}{4R+1}$.
3. Shifts (l. 4024–4073): $n=[8R/\mu(E)]$; if $\mu(E_t)\ge\mu(E)/2$ for all $t\in(0,\tau)$, where
   $E_t=\bigcap_{k=0}^ne^{-2\pi ikt}E$ (condition $(C_\tau)$), then $f\in EP^n_{\rm loc}(\tau,\kappa)$ with
   $\kappa^2=\frac{4(n+1)}{\mu(E)}\int_E|f|^2$. Here (l. 2916–2926) $f\in EP^n_{\rm loc}(\tau,\kappa)$ iff for every $t\in(0,\tau)$ some
   unit vector $(a_k(t))_{k=0}^n$ has $\|\sum_ka_k(t)f(\cdot+kt)\|_2\le\kappa$.
4. Local Turán expansion, Corollary 3.5′ (l. 3889–3900; periodic version l. 3848–3876): if
   $\mu(\tilde E\setminus e^{2\pi in\tau}\tilde E)=\nu$, $f\in EP^n_{\rm loc}(\tau,\kappa)$, $\int_{\mathbb T\setminus\tilde E}|f|^2\le\tilde\kappa^2$,
   then some $\tilde E'\subset\tilde E$, $\mu(\tilde E')\ge\nu/2$, has
   $\int_{(\mathbb T\setminus\tilde E)\cup\tilde E'}|f|^2\le(A'''n^3\mu(\tilde E)^2/\nu^2)^{2n}(\tilde\kappa^2+\kappa^2)$; applied with
   $\tilde E=\mathbb T\setminus E$. Ingredients: Lemma 3.1/§3.1 (essential spectrum $\lambda_1,\dots,\lambda_n$), Lemma 3.2/§3.2 (on every
   interval of length $\le M\tau$, $|f-p^{(J)}|\le M^n\Phi$ with $\|\Phi\|\le\{200(n+1)\}^{2n}\kappa$), Lemma 3.3 ($L^2$ Turán:
   $\|p\|_{L^2(I)}\le\{A\mu(I)/\mu(e)\}^{n-\frac12}\|p\|_{L^2(e)}$), white/black intervals of length $M\tau$, $M=8n\mu(\tilde E)/\nu$,
   $\gamma=\nu/(8\mu(\tilde E))$, Lemma 3.4 ($\mu(\tilde E_w)\ge\nu/2$). If $M\tau>1$ the whole period is white and $\tilde E'=\tilde E$
   (l. 3854–3876).
5. Choice of $\tau$ (l. 4096–4130): union bound $\mu(E\setminus E_t)\le\sum_{k=1}^n\mu(\tilde E\setminus e^{2\pi ikt}\tilde E)$, so
   $\nu=\mu(E)/(2n)$ ($\tau=\sigma/n$, $\sigma$ the first $s$ with $\psi(s)=\mu(E)/(2n)$; exists since $\int_0^1\psi=\mu(E)\mu(\tilde E)$).
6. One step (l. 4132–4160): $\mu(E_1\setminus E)\ge\mu(E)/(4n)\ge\mu(E)^2/(32R)$ and
   $\int_{E_1}|f|^2\le(BR/\mu(E))^{120R/\mu(E)}\int_E|f|^2$. I.e. (l. 4180–4184): I) $C(\mu)\le2/\mu$ for $\mu\ge\frac{4R}{4R+1}$;
   II) $C(\mu)\le(BR/\mu)^{120R/\mu}C(\mu+\frac{\mu^2}{32R})$.
7. Difference-inequality lemma (l. 4190–4211) and conclusion (l. 4239–4262): $\psi=\log C$ satisfies
   $\frac{\psi(\mu)-\psi(\mu+d)}{d}\le 32R\cdot120\frac R{\mu^3}\log\frac{BR}\mu$, $d=\frac{\mu^2}{32R}$; integrating, the proof actually gives
   **$C(E,\Lambda)\le\exp\{B'R^2\mu(E)^{-2}\log(BR/\mu(E))\}$** (our reading; Nazarov writes $\mu^{-2-\varepsilon}$).

**Budget [proved bookkeeping, constructor_A §1]:** $2=\underbrace{1}_{n\asymp R/\mu\text{ in the Turán exponent }2n}
+\underbrace{1}_{\text{gain }\mu/(4n)\text{ per step}\Rightarrow\asymp n\text{ steps per doubling}}$, plus one $\log(1/\mu)$ (from
$(n^5/\mu^2)^{2n}$). The number of doublings ($\log\frac1\mu$) does not enter (geometric sum).

### 3.2 Upper bounds for subclasses
- **N95, Theorem 2 (l. 62–83):** if $R(\Lambda)<\infty$ and $D\Lambda=\{m_{k'}-m_{k''}:k'\ne k''\}$ is a $\Lambda(p)$-system, $p>2$, then
  $\|f\|^2\le\exp\{B/\mu(E)^{4/p+\varepsilon}\}\int_E|f|^2$, $B=B(\varepsilon,\Lambda)$. Mechanism (l. 126–151): in the Main lemma
  (l. 94–117: if $\frac4{\mu(E')^2}\sum_{i\ne j}|\hat\chi_{E'}(m_i-m_j)|^2\le n+1$ for all $E'\subset E$, $\mu(E')\ge\mu(E)/2$, then some
  $E_1\supset E$ has $\mu(E_1\setminus E)\ge\mu(E)/(4n)$ and $\int_{E_1}|f|^2\le\{An^5/\mu(E)^2\}^{3n}\int_E|f|^2$), the HS sum is
  $\le R(\Lambda)C^2\mu(E')^{2-2/p}$, so $n\asymp\mu^{-2/p}$. Hadamard gaps: $\exp\{B\log^{10}(2/\mu(E))\}$ (l. 186–193): "The power 10
  isn't, of course, the best possible one, but it cannot be replaced by any number less than 2 even for arcs $E$."
  Lower-bound remark (l. 210–214): "the power $-\frac4p-\varepsilon$ in the conclusion of the theorem 2 cannot be replaced by
  $-\frac1{2p-1}+\varepsilon$ even for arcs $E$ (at least for $p=4,6,\cdots$)".
- **Sartori**, Comm. Math. Phys. 402 (2023) 1513–1549, arXiv:2101.06985, Theorem 4.3 ("(Nazarov)", proof in Appendix A, Spreading
  Lemma A.1 = N95 Main lemma): for integer $p>2$, $R(V)<\infty$, $D(V)$ a $\Lambda(p)$-system: $\|g\|^2\le\exp(C/\rho(U)^{4/p+\varepsilon})\int_U|g|^2$.
- **Arcs.** Mandelbrojt's theorem (§1) with $\sigma=\frac12$: every $\Lambda\in\mathcal Z_R$ has
  $\#(\Lambda\cap[a,a+N])\le1+\sqrt{2RN}$ (the $k(k-1)$ ordered differences lie in $[-N,N]\setminus0$, each at most $R$ times), so (c)
  gives $C(\text{arc},\Lambda)\le\exp\{\mathrm{const}/|\text{arc}|\}$, i.e. **$\beta^*_{\rm arc}\le1$** (constant dependence on $R$ not
  tracked in the source). A self-contained proof with a log loss via N93's machinery: constructor_A §3.

### 3.3 Lower bound $\beta^*\ge1$
N93 §4.3 (random $\Lambda$, density $n^{-1/2-\varepsilon}$, Mandelbrojt (c)⇒(a)): $\beta^*\ge1-O(\varepsilon)$ for each $\varepsilon$, so
$\beta^*\ge1$; on arcs. A deterministic, self-contained version with $R(\Lambda)=1$ (Sidon) and exponent exactly 1 on arcs:
constructor_A §2 (Erdős–Turán blocks + high-order vanishing).

### 3.4 Related project results
- N080 (`targets/rademacher-exponent`, `paper/rademacher-exponent/main.tex`): $\kappa^*\le4$ for Rademacher Fourier series via a
  dimension lemma (bad subspace $O(\log\frac2\mu)$ instead of $O(\log^2)$; budget $6=2+2+1+1$). Its missing lemma DL (doubling with
  cost $e^{O(\log^2)}$) is the exact analogue of our missing lemma (constructor_A §6).
- N132 (`targets/zygmund-union`, verified): N93 proof structure, Proposition A2 (expansion scheme with an abstract bad-subspace
  hypothesis), shifted/anchored unions.
- N233 (`targets/random-sparse-zygmund`): random sparse spectra; bad-subspace counts.

### 3.5 Literature status
STILL OPEN (`catalog/openness/E1_uncertainty.md`, block P005-Q4, searches of 2026-12-06): no improvement of $\beta^*\le2$ for the
whole Zygmund class; only subclasses (N95, Sartori 2023).

## 4. Case split / sub-questions
By the set $E$:
- (E1) arcs: settled, $\beta^*_{\rm arc}=1$ (upper: Mandelbrojt; lower: §3.3).
- (E2) unions of arcs of length $\ge\ell$, more generally sets whose $(C_\tau)$-scale $\tau_E$ is not tiny ("one-step sets").
  Constructor A, Theorem A [conditional on (N93-P)]: $\log C\le2n\log\frac{A''n^2}{\tau_E\mu}+\log(1+\frac{4(n+1)}\mu)$, $n=[8R/\mu]$. So exponent
  1 (up to logs) when $\log\frac1{\tau_E}=\mu^{-o(1)}$, e.g. unions of $K$ arcs: $\log C\le\frac{32R}\mu\log\frac{A_1R^3K}{\mu^5}+\log\frac{A_1R}{\mu^2}$.
- (E3) multi-scale sets ("Swiss cheese": holes of density $\asymp1/n$ at $\asymp n$ well-separated scales). Here the iteration,
  the one-step bound and the $K$-arc bound all give exactly $\exp(\Theta(n^2\log\frac n\mu))$ (constructor_A §5). This is the core; the
  bound $C(E_{\rm SC},\Lambda)\le e^{o(n^2)}$ ("(ML3)") is a necessary special case of $\beta^*<2$.
- (E4) general measurable $E$.
By the spectrum: Sidon ($R=1$); $D\Lambda\in\Lambda(p)$ (N95: $4/p$); Hadamard ($\log^{10}$); block/super-lacunary unions of finite blocks;
spectra of span $N$ (constructor_A Cor. A4 [conditional on (N93-P)]: $\log C\le\frac{32R}\mu\log\frac{A_1R^3N}{\mu^5}+\log\frac{A_1R}{\mu^2}$ for
every $E$, via bathtub and $\le N$ arcs). Consequence: a near-extremizer with $\log C\ge\mu^{-\beta}$, $\beta>1$, needs spectral span
$\ge e^{c\mu^{1-\beta}/R}$ and $\tau_E\le e^{-c\mu^{1-\beta}/R}$.
By the proof budget: (B1) dimension $n$ of the bad subspace; (B2) Turán cost $e^{O(n\log)}$ per step; (B3) gain per step / number of
steps (the $(C_\tau)$ union bound, l. 4087–4095).
By the goal: (U) $\beta<2$ for all $E$; (U1) $\beta^*=1$ via a doubling lemma; (L) $\beta^*>1$ via a non-arc example (E3 as a candidate).

## 5. Forbidden / false routes
- Proving $\beta<1$: impossible (§3.3).
- Lowering the bad-subspace dimension (the N080 mechanism; trace/Hanson–Wright/$\Lambda(p)$ counting): **impossible for the whole
  class** — for Sidon $\Lambda$ and arcs, $T_E$ has $\ge c/\mu$ eigenvalues $\le\mu/4$ (constructor_A §4); the $\Lambda(p)$ route needs
  $D\Lambda\in\Lambda(p)$, false in general ($\Lambda=\bigcup_j\{N_j,N_j+j\}$, $R\le2$, $D\Lambda\supset\mathbb N$).
- Changing absolute constants (Turán's $A$, $120$, $B$) does not change $\beta$.
- Weakening $(C_\tau)$ to $\mu(E_t)\ge\mu(E)^{A}$ or to "most $t$": circular (the dimension of the bad subspace of $E_t$ grows like
  $1/\mu(E_t)$), and on random/periodic dust the union bound is sharp (constructor_A §5).
- Single-scale spreading with $\mu(E)$ as the potential: cannot beat 2 on the multi-scale Swiss cheese (constructor_A §5).
- Shifts restricted to the lattices $d_{j+1}\mathbb Z$ (one per level of the Swiss cheese): they make a discrete $(C_\tau)$ hold at every level,
  but need one pass of the order-$n$ machinery per level, so again $e^{\Theta(n^2\log n)}$ (constructor_A §8, item 6).
- Density of $\Lambda$ in windows (Mandelbrojt) controls arcs only; it says nothing about fine-structured $E$.

## 6. Claim ledger (updated after constructor_A.md, first pass)
"[proved]" = complete proof written in the pointed file. Per `targets/ROLES.md` nothing is final until a hostile audit and a blind
reconstruction are recorded in `AUDIT.md`; none has been done yet. (N93-P) = the case $M\tau>1$ of N93's periodic Corollary 3.5
(l. 3854–3876), used by N93 inside a proof but not stated as a numbered result (statement in constructor_A §3).

| # | Claim | Tag | Pointer |
|---|---|---|---|
| K1 | N93 Thm 3.6: $C\le\exp\{B(\varepsilon,R)\mu^{-2-\varepsilon}\}$; proof gives $\exp\{B'R^2\mu^{-2}\log(BR/\mu)\}$ | source (+ reading) | §3.1 |
| K2 | $\beta^*\ge1$ (random $\Lambda$ + Mandelbrojt), arcs | source | §3.3 |
| K3 | $\beta^*_{\rm arc}\le1$ via Mandelbrojt's theorem (constants untracked) | source | §3.2 |
| K4 | $D\Lambda\in\Lambda(p)\Rightarrow 4/p+\varepsilon$; Hadamard $\log^{10}$ | source (N95, Sartori) | §3.2 |
| A1 | Budget: $\log C\le\log\frac{8R+2}{4R}+30720\frac{R^2}{\mu^2}\log\frac{BR}\mu$; $2=1$ (Turán exponent $n\asymp R/\mu$) $+1$ (gain $\frac\mu{4n}$ per step) | [proved] (bookkeeping of N93) | constructor_A §1 |
| A2 | $D_1(m)\ge e^{c_1/m}$, $c_1=\frac2{3\pi e^2}$, $m\le\frac1{9\pi e^2}$ (Sidon blocks $S_p$, arcs); one infinite Sidon set; so $\beta^*\ge1$ already for $R=1$ | [proved] | constructor_A §2 |
| A3 | Theorem A: $\log C\le2n\log\frac{A''n^2}{\tau_E\mu}+\log(1+\frac{4(n+1)}\mu)$ | [conditional on (N93-P)] | constructor_A §3 |
| A3a | Arcs: $\log C\le\frac{16R}\mu\log\frac{1024A''R^3}{\mu^5}+\log(1+\frac{36R}{\mu^2})$ | [conditional on (N93-P)] | Cor. A1 |
| A3b | Arcs of length $\ge\ell$; $K$ arcs: $\log C\le\frac{32R}\mu\log\frac{A_1R^3K}{\mu^5}+\log\frac{A_1R}{\mu^2}$ | [conditional on (N93-P)] | Cor. A2–A3 |
| A3c | Spectra in an interval of length $N$, every $E$: $\log C\le\frac{32R}\mu\log\frac{A_1R^3N}{\mu^5}+\log\frac{A_1R}{\mu^2}$ | [conditional on (N93-P)] | Cor. A4 |
| A3d | Near-extremizers for $\beta>1$: span $\ge e^{c\mu^{1-\beta}}$, $\tau_E\le e^{-c\mu^{1-\beta}}$, not $\le e^{c\mu^{1-\beta}}$ arcs ($c=\frac1{64R}$) | [conditional on (N93-P)] | Cor. A5 |
| A4 | Dimension route closed: for $S_p$ and arcs of length $\mu=\frac1{12\pi ep}$, $T_E$ has $\ge\frac1{24\pi e\mu}$ eigenvalues $\le\mu p4^{1-p}$ | [proved] | constructor_A §4 |
| A5 | Swiss cheese: $\tau_{E_{\rm SC}}\le\frac{d_L}{n+1}$; $M^{n-1}$ loss of N93 Lemma 3.2 sharp; all known bounds give $e^{\Theta(n^2\log)}$ on $E_{\rm SC}$ | [proved] (Lemma 5.1, Chebyshev); last part [heuristic] | constructor_A §5 |
| A6 | (ML1) doubling $\Rightarrow\beta^*=1$; (ML2) gain $c\mu(\mu/R)^\alpha$ at cost $e^{O(\frac R\mu\log)}$ $\Rightarrow\beta^*\le1+\alpha$ | implications [proved]; (ML1), (ML2) [open] | constructor_A §6 |
| A7 | (ML3) $C(E_{\rm SC},\Lambda)\le e^{o(n^2)}$ uniformly in $\Lambda\in\mathcal Z_R$; necessary for $\beta^*<2$ | [open] | constructor_A §6 |
| A8 | $\beta^*<2$ for general $E$ | [open] (not obtained) | — |
| N1 | Margins of A2 ($\ell_p\log C\approx0.175$ vs proved $0.057$) and A4 (count $\approx0.75p$ vs $p/2$), $p\le23$; Lemma 5.1 sharp up to factor $\approx2$ | [numerical] | constructor_A §7 |
| CB1, CB1r | (N93-P) proved (Theorem B): $\int_{\mathbb T}\lvert f\rvert^2\le(\frac{A''n^2}{\tau\gamma})^{2n}(\tilde\kappa^2+\kappa^2)$, $A''=5.3\cdot10^6$, from N93 Thm 1.4, Thm 1.5, Lemma 2.1 only; N93 repairs (l. 3138–3140 arc length; typos l. 3313, 3322, 3401, 3474, 3595) | [proved] | constructor_B §0–§1 |
| CB2, CB3 | Theorem A and Corollaries A1–A5 unconditional (constants $A''=5.3\cdot10^6$, $A_1\le1.8\cdot10^{11}$); this discharges the condition (N93-P) of rows A3, A3a–A3d | [proved] | constructor_B §2 |
| CB4 | Periodic Swiss cheese (centred or left-aligned holes): one $\kappa$ for all levels along the lattices $d_{j+1}\mathbb Z$ (Lemma B6); propagation algebra (Lemma B7); jump lemma (Lemma B8); near-annihilator at step $t_0$ ⇒ monic one at step $Kt_0$ with loss $(2K)^n$, by root reflection (Lemma B10) | [proved] | constructor_B §3.2–§3.4 |
| CB6 | Theorem B9: for $L\le n$, $\log C(E_{\rm SC},\Lambda)=O(\frac R\mu\log\frac R\mu)$ uniformly in $Q$ and $\Lambda\in\mathcal Z_R$: **(ML3) holds on the periodic Swiss cheese** (row A7 for this family), and the exponent there is 1. Hypotheses: $\rho\le\frac1{n+1}$, $4\mid\rho Q$ (not needed if $\rho\le\frac1{2(n+1)}$), $M\ge8$. No EP approximation is used | [proved] | constructor_B §3.5 |
| CB5 | (ML4) single-window fine Remez and (ML5) lattice EP approximation (earlier drafts of constructor_B): not needed for CB6 | [open] (as statements) | constructor_B §3.5, Remark B9a |
| CB8 | Random-dust Swiss cheese: the lattice method fails; it is now the smallest open case of (ML3) | [heuristic] | constructor_B §3.7 |
| CB9 | Progression form for any $E$ with $(C_\tau)$: if each $x\in F$ has a $\delta$-proportion of $t\in(0,\tau)$ with $x+iKt\in E$ ($0<\lvert i\rvert\le n$), then $\int_F\lvert f\rvert^2\le\frac{n+1}\delta(n+\frac{4(n+1)(2K)^{2n}}\mu)\int_E\lvert f\rvert^2$; whether general $E$ has large such $F$ (a route to (ML2)) is open | [proved]; use [open] | constructor_B §3.7 |
| NB1 | Single-window Remez numerics, $n\le12$ (not needed for Theorem B9): endpoint gap polynomial-extremal; centred gap extremal for wrapped polynomials, constants $\le8.1$ at $\rho=\frac1{n+1}$; jump-lemma bound attained for $n\le7$ | [numerical] | constructor_B §3.6, `code_B/` |

Rows CB1–CB6, CB8, CB9 and NB1 were appended by constructor B (2026-12-08; not audited); the IDs match the ledger in `constructor_B.md`.
