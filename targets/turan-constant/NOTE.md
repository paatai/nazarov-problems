# Target turan-constant — sharp constant in Turán's lemma for exponential sums (P004-Q5, problem N129)

Status (literature): STILL OPEN (catalog/openness/E1_uncertainty.md, block P004-Q5). Launched 2026-12-06 (note-writer + constructor A).
Claim tags: [proved] (with pointer), [conditional on X], [numerical] (evidence only), [failed], [to prove].

## 1. Source (verbatim)
F. L. Nazarov, *On the theorems of Turán, Amrein–Berthier and Zygmund*, Zap. Nauchn. Sem. POMI 201 (1992), 117–123 (Russian);
J. Math. Sci. (N.Y.) 78 (1996), no. 2; no arXiv. Russian original p. 119 (bottom), sentence before inequality (*):

> Основным препятствием к доказательству неулучшаемого (если не интересоваться точным значением постоянной, а она неизвестна
> даже для двух отрезков) неравенства $\sup_I|p|\le\bigl(\frac{A|I|}{|E|}\bigr)^{n-1}e^{|I|\max_j|\mathrm{Im}\lambda_j|}\sup_E|p|$ (*) …

"(… if one is not interested in the exact value of the constant, which is unknown even for two intervals) …". Havin's question 1
(p. 117) recalls Turán's lemma $\sup_I|p|\le(4e|I|/|J|)^{n-1}\sup_J|p|$ for real frequencies and intervals $J\subset I$.
Catalogue: catalog/papers/P004.md (P004-Q5); problem file problems/N129-sharp-constant-in-tur-n-s-lemma/problem.tex.

## 2. Precise statements (notation fixed here)
$\mathcal E_n$: functions $p(t)=\sum_{k=1}^n c_ke^{i\lambda_kt}$, $c_k\in\mathbb C$, $\lambda_k\in\mathbb R$; spread
$\Lambda(p)=\max\lambda_k-\min\lambda_k$ (over $k$ with $c_k\ne0$). Intervals $J\subset I\subset\mathbb R$, $r=|I|/|J|\ge1$.
- $M_n(r)=\sup\{\sup_I|p|/\sup_J|p|:\ p\in\mathcal E_n\setminus\{0\},\ J\subset I,\ |I|=r|J|\}$.
- $A_n=\sup_{r\ge1}M_n(r)^{1/(n-1)}/r$ = least $A$ with $\sup_I|p|\le(A|I|/|J|)^{n-1}\sup_J|p|$ for all $p\in\mathcal E_n$; $A_\infty=\limsup_nA_n$.
- Regime-restricted versions: $M_n(r;\kappa)$, $A_n(\kappa)$, $A_\infty(\kappa)$: same sups over $p$ with $\Lambda(p)\,|I|\le\kappa(n-1)$.

(S1) Main question: determine $A_\infty$; is $A_\infty=4$ (the Chebyshev–Remez value)? Equivalently: is
$M_n(r)\le e^{o(n)}(4r)^{n-1}$ uniformly in $r\ge1$?
(S2) Sharp asymptotic constant in the polynomial-like regime: is $\lim_{\kappa\to0}A_\infty(\kappa)=4$?
(S3) Exact conjecture (EC, our formulation, not the author's): $M_n(r)=T_{n-1}(2r-1)$ for all $n,r$ ($T_m$ = Chebyshev polynomial).
**S3 (EC): FALSE for every $n\ge3$** (audit_hostile.md §6: certified counterexample $n=3$, $r=1.025$; Proposition H for all
$n\ge3$ and $1<r<1+0.08(n-1)^{-6}$, under independent check); true for $n=2$ (TC1).
(S3′) [open] Replacement question (audit_hostile.md §6.6): is $M_n(r)=T_{n-1}(2r-1)$ for all $r\ge r_*$, with $r_*$ absolute?
Proposition H forces $r_*(n)\ge1+0.08(n-1)^{-6}$. The audit found no violation for $r\ge1.075$ ($n=3$) or $r\ge1.06$
($n=4$) in its families.
(S4) Measurable $E\subset I$ in place of $J$: out of scope for this pass.
Ambiguity: the source only says the constant is unknown "even for two intervals"; "$A_\infty=4$" is a natural reading, not a
conjecture of the author. We attack the interval case, real frequencies.

## 3. Known results (checked in sources)
- **Turán's inequality (exact statement and source).**
  - *Where it is quoted.* F. L. Nazarov, *Local estimates for exponential polynomials and their applications to
    inequalities of the uncertainty principle type*, Algebra i Analiz 5:4 (1993); English transl. St. Petersburg
    Math. J. 5 (1994). See §1.1, the Lemma with eq. (1.2); TeX source `data/pdf/arch_paper.tex`, lines 627–643.
  - *Statement.* For $|z_j|\ge1$, $b_j\in\mathbb C$, $S_k=\sum_{j=1}^nb_jz_j^k$ and $m\in\mathbb Z_+$:
    $$|S_0|\le n\Bigl\{\frac{2e(m+n-1)}n\Bigr\}^{n-1}\max_{m<k\le m+n}|S_k|\le\Bigl\{\frac{4e(m+n-1)}n\Bigr\}^{n-1}\max_{m<k\le m+n}|S_k|.$$
  - *Attribution.* Nazarov attributes it to P. Turán, *Eine neue Methode in der Analysis und deren Anwendungen*,
    Akadémiai Kiadó, Budapest, 1953 (his ref. [11], no page given). English edition: *On a New Method of Analysis and
    its Applications*, Wiley-Interscience, New York, 1984.
  - *Classical Turán lemma, constant $4e$ for every $n$.* The second form, applied along an arithmetic progression,
    gives $\sup_I|p|\le(4e|I|/|J|)^{n-1}\sup_J|p|$, i.e. $A_n\le4e$ (Nazarov 1993 §1.1, lines 689–702; Nazarov 1992,
    p. 117, see §1).
  - *First form, $A_\infty\le2e$.* Take $t_k=x_0+k\delta$ with $t_{m+1}$ the endpoint of $J$ nearest to $x_0$ and
    $\delta\le|J|/n$. Then $t_{m+1},\dots,t_{m+n}\in J$ and $m+n-1<rn$. With $z_j=e^{i\lambda_j\delta}$ and
    $b_j=c_je^{i\lambda_jx_0}$ this gives $\sup_I|p|\le n(2er)^{n-1}\sup_J|p|$. So $A_n\le2e\,n^{1/(n-1)}$, hence
    $A_\infty\le2e$.
  - *Primary-source check (partial).* Turán's first main theorem is Satz VII of the 1953 book. For complex $b_j,z_j$ and
    an integer $m$ there is an integer $\nu\in[m+1,m+n]$ with
    $|\sum_jb_jz_j^\nu|\ge\bigl(\frac{n}{2e(m+n)}\bigr)^n|\sum_jb_j|\min_j|z_j|^\nu$. Source: J. M. Geijsel, *On generalized
    sums of powers of complex numbers*, report ZW 1968-013, Mathematisch Centrum, Amsterdam, 1968, p. 1; the page image
    was read.
  - *Exponent.* Satz VII has exponent $n$, so by itself it does not give a bound $(Ar)^{n-1}$ uniform in $r$. The
    exponent-$(n-1)$ forms are:
    - (1.2) above;
    - Dancs (1958), with factor $\frac1{2e}(\frac{n}{2e(m+n)})^{n-1}$;
    - the sharp constant $\{\sum_{j=0}^{n-1}2^j\binom{m+j}{j}\}^{-1}$ of Makai (1959) and de Bruijn (1960) (Geijsel, p. 1).

    Each of these gives $A_\infty\le2e$; the last two give $A_n\le2e(2e)^{1/(n-1)}$.
  - *Not verified.* The page numbers in Turán's book, and whether (1.2) with exponent $n-1$ appears there verbatim.
- Lower bound: $\sum_ja_j(\varepsilon)e^{ij\varepsilon t}\to T_{n-1}(t)$ uniformly on compacts as $\varepsilon\to0$, so
  $M_n(r)\ge T_{n-1}(2r-1)$ and $A_n\ge\lim_{r\to\infty}T_{n-1}(2r-1)^{1/(n-1)}/r=4\cdot2^{-1/(n-1)}$; $\liminf A_n\ge4$.
  The examples have $\Lambda(p)\to0$, so they also give $A_\infty(\kappa)\ge4$ for every $\kappa>0$.
- Langer's lemma (Nazarov 1993, Lemma 1.3): if $0=\lambda_1<\dots<\lambda_n=\Lambda$, $p\not\equiv0$, then $p(z)$ has at most
  $(n-1)+\Lambda\Delta/(2\pi)$ zeros in any open vertical strip of width $\Delta$. Its proof gives: along any zero-free vertical
  segment, $|\Delta\arg p|\le\pi(n-1)$.
- Nazarov 1993, Thm 1.5: measurable $E$, constant 316; Case 1 of its proof ($\Lambda|I|\le n-1$) gives 154 via Hadamard
  factorisation + Langer + Cartan. Thm 1.4: integer frequencies on $\mathbb T$, $16e/\pi$.
- Friedland, arXiv:2606.24823 (2026): measurable inequality with sharp exponent; "No sharpness is claimed for the absolute constant".
- Best known before this target: $4\le\liminf A_n\le A_\infty\le2e$. For every $n$: $A_n\le4e$ (classical Turán lemma) and
  $A_n\le2e\,n^{1/(n-1)}$ (first form of (1.2)).

## 4. Case split / sub-questions
- Regime A (polynomial-like): $\Lambda|I|=o(n)$. Tractable: refine Nazarov's Case 1 (Hadamard + Langer), replacing Cartan by
  Chebyshev's inequality for the near-zero polynomial and pushing the window to infinity.
- Regime B (few outliers): all but $s=o(n)$ frequencies in a window of length $o(n)/|I|$; candidate reduction by the identity
  $e^{i\lambda_1t}(e^{-i\lambda_1t}p)'-e^{i\lambda_nt}(e^{-i\lambda_nt}p)'=i\Lambda p$ (order reduction, Nazarov §1.4 Case 2).
- Regime C (hard core): $\Lambda|I|\gtrsim n$ with $\Theta(n)$ frequencies spread at scale $\gtrsim n/|I|$.
- Small $n$: $n=2$ explicit; $n=3,4,5$ numerically (test EC).

## 5. Forbidden / false routes
- Any argument that uses only $n$ consecutive points of an arithmetic progression (Turán's recurrence, any $m$) cannot beat $2e$:
  in the polynomial limit it is Lagrange extrapolation from $n$ equispaced nodes, whose norm is $(2er)^{n-1}e^{o(n)}$.
- Bounds through $\sum|c_k|$: useless (coefficients are unbounded relative to $\sup_J|p|$ when frequencies coalesce).
- Hadamard factorisation that charges every zero of the window individually: costs $e^{c\Lambda|I|}$; fine only in Regime A.
- Harnack / Poisson–Jensen in a disc with crude boundary bounds: error terms carry $\log r$, not uniform in $r$.
- Replacing $p$ by $\mathrm{Re}(\bar\xi p)$ doubles the order ($2n$ frequencies): yields only $T_{2n-1}$-type bounds.

## 6. Claims ledger
- TC1 [to prove] $M_2(r)=2r-1$, hence $A_2=2$.
- TC2 [to prove] Regime A theorem: $\sup_I|p|\le(4r)^{n-1}e^{\varepsilon(\kappa)(n-1)}\sup_J|p|$ when $\Lambda|I|\le\kappa(n-1)$,
  with explicit $\varepsilon(\kappa)\to0$, uniformly in $r$; hence $\lim_{\kappa\to0}A_\infty(\kappa)=4$ (answers S2).
- TC3 [to prove/compute] Polynomials are local maximisers: second-order perturbation of the extremal value away from the
  polynomial limit is negative.
- TC4 [numerical] EC for $n=3,4,5$ on grids of frequencies and ratios. (Superseded: EC is false for every $n\ge3$; see §2 (S3) and §7.)
- TC5 [open] Regime C; smallest missing lemma to be isolated by constructor A.

## 7. Ledger updates (2026-12-06; proofs in constructor_A.md; audit verdicts from AUDIT.md, 12:40 PT)
- TC1 → [proved; VERIFIED (hostile + blind)] (constructor_A.md §1): $M_2(r)=2r-1$, $A_2=2$.
  - Approached as $\Lambda|I|\to0$ with $J$ at an end of $I$, e.g. by $\sin(\omega t/2)$ with $\omega|J|\to0$.
  - Strictly smaller for every $\Lambda>0$. The exact fixed-spread value is in blind_reconstruction.md, Theorem A2.
- TC2 → [proved; VERIFIED (hostile + blind)] (constructor_A.md §2, Theorem A + Corollary A1).
  - For all $n$, $r$ and $\theta\in(0,\frac12]$ (self-contained proof):
    $\sup_I|p|\le(4r)^{n-1}\exp\{6.4\theta(n-1)+\Lambda|I|(2.3+\frac2\pi\log(1+\frac1{4\theta}))\}\sup_J|p|$.
  - For $\theta\in(\frac12,1]$ the same bound follows from the classical Turán lemma (end of constructor_A.md §2.7).
  - Hence $A_n(\kappa)\le4\exp\{\kappa(8.7+\frac2\pi\log(1+\frac1{4\kappa}))\}$ and $\lim_{\kappa\to0}A_\infty(\kappa)=4$, with
    $\sup_{r\ge1}$ inside $A_\infty$. This answers S2.
  - With $\theta\approx\kappa/10$ the constant is below $2e$, and hence below the first-form Turán bound $2e\,n^{1/(n-1)}$,
    when $\Lambda|I|\le0.057(n-1)$.
- TC2′ [proved; VERIFIED (hostile + blind)] (constructor_A.md §3, Theorem A′). For each fixed $r>1$:
  $\lim_{\kappa\to0}\limsup_nM_n(r;\kappa)^{1/(n-1)}=2r-1+2\sqrt{r^2-r}$, the sharp Remez growth rate for every ratio.
- TC3 → [proved; hostile audit VALID WITH FIXES, fixes F1–F3 applied; blind check pending] (constructor_A.md §4,
  Theorem B).
  - Two-sided: $V(\lambda;x)=T_{n-1}(x)-\gamma_n(x)\sigma^2+O(\sigma^4)$, with $\gamma_n(x)=x(x^2-1)U_{n-2}(x)/(2n(n+1))$.
    The lower bound uses the interpolant of $T_{n-1}$ (F1), and the $O(\sigma^4)$ remainder comes from evenness in
    $\lambda$ (F3).
  - Hence $\sup_I|p|\le T_{n-1}(2r-1)\sup_J|p|$ whenever $\sigma(\lambda')|J|\le\epsilon_0(n,r)$, where $\lambda'$ are the active
    frequencies and $\epsilon_0=\min_{m\le n}\epsilon'_0(m,r)$ (F2). This is a local statement only.
- TC4 → [numerical, corrected after audit] (constructor_A.md §5).
  - EC holds in every run for $n=3..6$ and $r\in\{1.1,2,5\}$; the audit's searches agree at those $r$.
  - EC fails for $r$ close to 1: violations are certified up to $r=1.06$ for $n=3$.
  - In our runs the large-spread optimum is "cluster + one outlier".
- TC5 [proved, partial; hostile audit VALID; blind check pending] (constructor_A.md §6.1, Proposition 6.1).
  - One far outlier ($\omega|J|\ge(2n-1)\pi+\delta|J|$) costs at most the factor $2M+1$.
  - The threshold is conservative by about a factor 2.
  - The factor cannot be reduced to $M$, by Proposition H.
- TC5 [open]: the regime $\Lambda|I|\ge\kappa(n-1)$.
  - The best bounds there are still those from Turán's inequality (§3): the classical lemma gives $A_n\le4e$ for every
    $n$, and the first form gives $A_n\le2e\,n^{1/(n-1)}$, hence $A_\infty\le2e$.
  - Smallest open case: Lemma O (constructor_A.md §6.2), one outlier at intermediate distance.
  - General missing statement: Lemma Z (§6.3), a Remez inequality for the class $\mathcal Z_m(\Lambda)$ defined by
    Langer's strip count and the vertical-argument bound. Theorem A is Lemma Z restricted to $\Lambda|I|\le\kappa m$.
  - Neither lemma is contradicted by the EC counterexamples (audit_hostile.md §6.5).
- Proposition H (the auditor's claim, audit_hostile.md §6.3) [proved by the auditor; under a blind check].
  - $M_3(1+\frac h2)\ge1+\frac34h^{2/3}$ for $0<h\le10^{-2}$.
  - $M_n(r)>T_{n-1}(2r-1)$ for every $n\ge3$ and $1<r<1+0.08(n-1)^{-6}$.
  - [numerical] Constructor A's float64 spot check: the sample maximum of $|p_h|$ on $J$ is below 1 for
    $h=10^{-2},\dots,10^{-5}$ ($4\cdot10^6$ points), and $p_h(1+h)=1+G$. The certified $n=3$, $r=1.025$ ratio was
    re-run at 40 digits: $\ge1.0174077\,T_2$.
- Status of S1: still open, $4\le A_\infty\le2e$, the upper bound from the first form of Turán's inequality (§3).
- S3 (EC): FALSE for every $n\ge3$ (audit_hostile.md §6: certified counterexample $n=3$, $r=1.025$; Proposition H for all
  $n\ge3$ and $1<r<1+0.08(n-1)^{-6}$, under independent check); true for $n=2$ (TC1). Replacement question S3′ (§2): open.
