# Target abn-constant — the exponent in the Amrein–Berthier–Nazarov uncertainty inequality (P005-Q1)

Status: corrected question STILL OPEN; literal conjecture refuted by our observation (catalog/openness/E1_uncertainty.md).
Attack launched 2026-12-05 22:25 PT. Claim tags: [proved], [conditional on X], [numerical], [failed].

## 1. Source (verbatim)
F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle
type*, Algebra i Analiz 5 (1993), no. 4, 3–66 (St. Petersburg Math. J. 5 (1994) 663–717); draft `data/pdf/arch_paper.tex`
(lines ~2064–2078), Chapter 2, §2.2, remark after the proof of Theorem 2.2:

> Of course, the constant factor in the exponent is estimated very roughly. Analyzing the proof thoroughly one may observe that our
> method provides a possibility to estimate the constants $C$ and $C'$ from above by $A_\delta e^{(w+\delta)\mu(E)\mu(\Sigma)}$, [...]
> $w:=\inf_{\alpha\in(0,1)}\bigl(\frac2\alpha\log\frac{16e}\pi\frac1{1-\alpha}\bigr)<10.6$, which is nevertheless very far from the conjectured
> inequality $C\le A_\delta e^{(\frac\pi2+\delta)\mu(E)\mu(\Sigma)}$ (the latter cannot be essentially improved, which can be shown by the
> example $f=e^{-\pi x^2}$, $E=\Sigma=[-a,a]$, $a\to+\infty$).

Definitions: $\hat f(\lambda)=\int f(x)e^{-2\pi i\lambda x}dx$; $C=C(E,\Sigma)$ is the best constant in
$\|f\|_2^2\le C\bigl(\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2\bigr)$; $C'$ the best constant in
$\int_\Sigma|\hat f|^2\le C'\int_{\mathbb R\setminus\Sigma}|\hat f|^2$ for $\operatorname{supp}f\subset E$.

## 2. Observation to be proved rigorously
For $E=[-a,a]$, $\Sigma=[-b,b]$: $C=1/(1-\|P_EP_\Sigma\|)=1/(1-\sqrt{\lambda_0(c)})$ with Slepian's $c=2\pi ab=\frac\pi2|E||\Sigma|$, and
$1-\lambda_0(c)\sim4\sqrt\pi\,c^{1/2}e^{-2c}$ (Fuchs 1964; Slepian 1965), so $C\sim e^{\pi|E||\Sigma|}/(\pi\sqrt{2|E||\Sigma|})$: the exponent
constant is $\pi$, not $\pi/2$; the conjectured inequality is false. Same for $C'$ (check: $C'=\lambda_0/(1-\lambda_0)$).

## 3. Claims ledger
- AB1 [to prove] Rigorous refutation: for every $\eta<\pi$ there are intervals with $C(E,\Sigma)\ge e^{\eta|E||\Sigma|}$ (use a rigorous,
  non-asymptotic lower bound for $\lambda_0(c)$, e.g. Bonami–Jaming–Karoui 2021, or an explicit test function and an explicit estimate).
- AB2 [to check] Novelty: is this observation in the literature (Jaming 2007; Bonami–Jaming–Karoui; surveys on Nazarov's UP)?
- AB3 [open, stretch] Corrected conjecture $C\le A_\delta e^{(\pi+\delta)|E||\Sigma|}$; any improvement of $w\approx10.59$ for general sets.

## 4. Ledger updates
- 2026-12-06 00:12 PT — constructor A [claimed, audit pending]: AB1 with explicit bounds for intervals, L = |E||Σ| ≥ 4/π:
  e^{πL}/(5πL) ≤ C ≤ 39(1+πL/2)e^{πL} (two-projection identity with attainment; Kaiser–Bessel trial function: 1−λ_0 ≤ 10c e^{−2c},
  c ≥ 2; harmonic-measure upper bound); same for C′. AB2: new as far as we can tell but close to folklore (follows from Nazarov's own
  angle formula + Fuchs 1964; closest: Kulikov arXiv:2603.07407 Rem. 6.2; Jaming 2007 habilitation). AB3: if one set is an interval,
  exponent 2π unconditionally (via Erdélyi's Remez-type inequality); sharp π conditional on an unrefereed 2026 preprint.
  Hostile audit + blind reconstruction launched.
- 2026-12-06 01:30 PT — constructor A2 [claimed, audit pending]: AB3′ (sharp exponent π when one set is an interval, either side):
  C′ ≤ δ^{−1}cosh²(π(1+δ)T/2), C ≤ (2π/η + 3/2)e^{(π+η)T}; two proofs (Theorem 3 via Tikhonov–Yuditskii, "Sharp Remez inequality",
  Constr. Approx. 52 (2020) 233–246, arXiv:1809.09726, Thm 1.1; Theorem 4 via Nazarov's random periodization + their Thm 1.2).
  Novelty: new as far as we can tell (moderate folklore risk). Confirms blind reconstructor's C ≤ 2e^{πT}+3/2 (intervals) and π²/2 proof.
  Hostile audit + blind reconstruction launched.
