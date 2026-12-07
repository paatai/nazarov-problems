# N163 / P138-Q1 — Schwartz-convergent interpolation formula for supercritical pairs (locked note)

Author: Curated by Paata Ivanisvili. Locked note (note-writer, first version 2026-12-07). Catalogue: `problems/N163-*/problem.tex`,
`catalog/papers/P138.md` (P138-Q1), `catalog/openness/E2_approx_fourier.md` (block "P138-Q1", PARTIALLY SOLVED).

## 1. Source (verbatim)
A. Kulikov, F. Nazarov, M. Sodin, *Fourier uniqueness and non-uniqueness pairs*, J. Math. Phys. Anal. Geom. 21 (2025), no. 1,
84–130; arXiv:2306.14013 [KNS]. Location: §2.2 "Interpolation formula", paragraph after Corollary 2, p. 8 of arXiv v1
(`data/src/P138/main.tex`, lines 539–540):

> On the other hand, it is important to note that the functions $a_\lambda, b_\mu$ depend on $s$ and that we do not know whether
> there exists a similar interpolation formula convergent in the topology of the Schwartz space $\mathcal S$.

The same question is restated as a conjecture by G. Cassese, J. P. G. Ramos, *On the regularity of Fourier interpolation formulas*,
arXiv:2503.15733 (2025) [CR], Conjecture "KNS-frame" (remark after the proof of their Theorem 1.3): "Every $\mathfrak s$-frame for
$\mathcal S$ induced by a pair of sequences as in Theorem 2 of [KNS] is a strong frame" (strong = the range of the sampling map is
complemented). They write that it "seems to be out of reach with our current methods".

## 2. Precise statement
Fourier transform $\hat f(\xi)=\int f(x)e^{-2\pi i x\xi}dx$. $1<p,q<\infty$, $1/p+1/q=1$. $\Lambda=(\lambda_j)_{j\in\mathbb Z}$,
$M=(\mu_j)_{j\in\mathbb Z}$ strictly increasing, $\to\pm\infty$ as $j\to\pm\infty$.
- Supercritical: $\limsup_{|j|\to\infty}|\lambda_j|^{p-1}(\lambda_{j+1}-\lambda_j)<\tfrac12$ and
  $\limsup_{|j|\to\infty}|\mu_j|^{q-1}(\mu_{j+1}-\mu_j)<\tfrac12$ (KNS Def. 2, lines 283–303).
- $p$-separated: $\lambda_{j+1}-\lambda_j\ge c(1+\min(|\lambda_j|,|\lambda_{j+1}|))^{1-p}$ (KNS Def. 4).
- $H_s:=\mathcal H_{s,p,q}$, $\|f\|_{H_s}^2=\int(1+|x|^{2ps})|f(x)|^2dx+\int(1+|\xi|^{2qs})|\hat f(\xi)|^2d\xi$.
  **Typo fixed:** KNS (line 412) define the set by $f\in H_{qs},\hat f\in H_{ps}$ but print the norm as
  $\|f\|_{H_{ps}}^2+\|\hat f\|_{H_{qs}}^2$; the frame weights of Theorem 2 and the last display of §6.1 (lines 1683–1686) show that
  the norm above is the intended one. Only $s\ge s_0:=1/\min(p,q)$ is used (then $H_s\subset\mathcal H=H_{1/2}$ for $p=q=2$).
- $\Gamma:=\Lambda\sqcup M$, weights $w_s(\lambda)=(1+|\lambda|)^{(2s-1)p+1}$, $w_s(\mu)=(1+|\mu|)^{(2s-1)q+1}$,
  $\ell_s:=\ell^2(\Gamma,w_s)$, $E:=\bigcap_s\ell_s$ (Fréchet), $T f:=((f(\lambda))_\lambda,(\hat f(\mu))_\mu)$, $X:=T(\mathcal S)$.

**Question (Q).** For every supercritical pair, are there $a_\lambda,b_\mu\in\mathcal S$, independent of $s$, with
$f=\sum_{\lambda}f(\lambda)a_\lambda+\sum_\mu\hat f(\mu)b_\mu$ for all $f\in\mathcal S$, the series converging in $\mathcal S$?

**Interpretation fixed.** We attack the strongest natural form (Q+): the series converges *absolutely* in $\mathcal S$ for every
$f\in\mathcal S$, and $x\mapsto\sum_\gamma x_\gamma a_\gamma$ is a continuous linear map $E\to\mathcal S$ (equivalently, $X$ is
complemented in $E$; [CR, Cor. 4.2] for separated pairs). Non-separated pairs reduce to separated ones by KNS Claim 1 (a
supercritical pair contains a separated supercritical sub-pair; put $a_\lambda=0$, $b_\mu=0$ on discarded points).

## 3. Known results (verified in the sources)
- KNS Theorem 1: supercritical ⟹ uniqueness pair for $\mathcal S$ (even for $\mathcal H$); subcritical ⟹ non-uniqueness.
- KNS Theorem 2 (lines 474–486): separated supercritical, $s\min(p,q)\ge1$ ⟹ for $f\in\mathcal H$,
  $c_s\|f\|_{H_s}^2\le\|Tf\|_{\ell_s}^2\le C_s\|f\|_{H_s}^2$; moreover $f\in\mathcal H$, $Tf\in\ell_s$ ⟹ $f\in H_s$ (lines 487–489,
  proved at lines 1754–1758). Constants depend on $s$; the lower bound uses a non-quantitative Duffin–Schaeffer step (§6.2).
- KNS Corollary 1 (lines 497–503): $f\in\mathcal H$ with $f|_\Lambda,\hat f|_M$ rapidly decreasing ⟹ $f\in\mathcal S$.
- KNS Corollary 2 (lines 510–527): $s$-dependent formula in $H_s$, $\|a_\lambda\|_{H_s}\le C(1+|\lambda|)^{(s-\frac12)p+\frac12}$.
- Radchenko–Viazovska (Publ. IHES 129 (2019)): $\mathcal S$-convergent formula for the critical pair $\{\pm\sqrt n\}$, $p=q=2$
  (even functions; extra values $f'(0),\hat f'(0)$ in general).
- Ramos–Sousa (Anal. PDE 16 (2023)): perturbations of RV nodes, fixed Sobolev regularity.
- [CR] Thm 1.2: $\mathcal S$-convergent formulas for $\sqrt{n+\varepsilon_n}$, $|\varepsilon_n|<c(1+n)^{-5/4-\delta}$; Thm 1.3: even
  sequences with gaps $\le c|x|^{-D}$, $D>7/2$; Prop. (prelim-frame-KNS): $T:\mathcal S\to E$ is an isomorphism onto the closed
  subspace $X$; Cor. 4.2: absolutely $\mathcal S$-convergent formula ⟺ $X$ complemented in $\mathfrak s\oplus\mathfrak s$.
- [CR, subsection "Conjecture … and topological aspects of complementedness"]: frame bounds at every level do **not** suffice in
  general: for $\mathcal D([0,2\pi])$ and Fourier coefficients, the range is $\cong\mathfrak s$, frames at all levels $H^s_0$, but
  the range is not complemented (quotient $\cong\mathbb C^{\mathbb N}$). They also note that a claim in a paper on Fréchet frames (S. Pilipović, D. T. Stoeva, N. Teofanov, *Frames for Fréchet
  spaces*, Bull. Cl. Sci. Math. Nat. Sci. Math. 32 (2007), 69–84, Thm 5.3 / Cor. 5.4, as cited in [CR] §4)
  ("[FFS], Cor. 5.4") is false.
- Related: Berghaus–Bondarenko–Radchenko–Seip–Sun arXiv:2512.18677; Lysen arXiv:2509.17600; Radchenko 9ECM survey.

## 4. Case split / plan (constructor A mechanism: (DN)–(Ω) splitting + interpolation)
(a) Formula (Q+) ⟸ $X$ complemented in $E$. (b) Complemented ⟸ the quotient $E/X$ has (DN) (Vogt–Wagner splitting theorem;
$X\cong\mathcal S\cong\mathfrak s$ has (Ω)). (c) (DN) of $E/X$ ⟸ two-level K-closedness: $K(\tau,u;H_{k_0},H_m)\le
C\,K(\tau,Tu;\ell_{k_0},\ell_m)$. (d) K-closedness ⟸ KNS frame argument run with the *convex* weights uniformly equivalent to the
K-functional weights $\min(t^{\theta_0},\tau^2t^{\theta_1})$ (uniformity in $\tau$) + a whole-line phase-space cutoff lemma for the
K-functional of $(H_{k_0},H_m)$ + treatment of the finitely many auxiliary points by the fixed level $k_0$.
Tractability: all steps look tractable; the delicate points are the uniformity in (d) and the exact hypotheses in (b).

## 5. Forbidden / false routes
- "$X\cong\mathcal S\cong\mathfrak s$ has (DN) and (Ω), hence complemented" — false in general (exact sequences
  $0\to\mathfrak s\to\mathfrak s\to\omega\to0$ exist, Vogt–Wagner; [CR]'s $\mathcal D([0,2\pi])$ example). The quotient must be studied.
- Frame bounds at each level alone are not enough ([CR] example). Needed extra input: structure of the scale (no boundary
  conditions) and a quantitative two-level estimate.
- Canonical dual frame at one level $s$: reproducing kernels of $H_s$ have finite smoothness, so this does not give $\mathcal S$-valued
  $a_\lambda$.
- Neumann series with a level-uniform contraction built from local reconstructions: the aliasing error is of order one.
- Perturbation of RV (Ramos–Sousa, [CR]): limited to dense/perturbed sequences; cannot reach general supercritical pairs.

## 6. Claims ledger (constructor A; see `constructor_A.md`)
| # | Claim | Status |
|---|---|---|
| C1 | (Q+) ⟸ $X$ complemented in $E$ (with polynomial bounds on $a_\gamma$; formula also valid on $H_{s'}$ with convergence in $H_s$) | [proved] §2, Prop. 2.2 (unaudited) |
| C2 | $E/X$ is nuclear Fréchet–Hilbert with a continuous norm; $X$ has (Ω) | [proved] §2, Lemma 2.3 (unaudited) |
| C3 | (DN) of $E/X$ ⟹ $X$ complemented (Vogt 1977 / Vogt–Wagner, Studia Math. 67 (1980) 225–240; Vogt's survey Thms 6.1–6.2; Meise–Vogt Ch. 30) | [proved, cited theorem] §2, Thm. 2.4 |
| C4 | Two-level K-closedness ⟹ (DN) of $E/X$ | [proved] §2, Prop. 2.5 (unaudited) |
| C5 | Uniform weighted lower frame bound for all convex weights of growth $\le\theta$ (KNS §6.1 with uniform constants) | [proved] §3, Lemma A (unaudited) |
| C6 | K-functional of $(H_{k_0},H_m)$ ≲ min-weight norm (phase-space box cutoff) | [proved] §4, Lemma B (unaudited) |
| C7 | Two-level K-closedness of $T(H_{k_0})$ in $(\ell_{k_0},\ell_m)$, all $s_0\le k_0<m$ (via the convex model, Lemma 5.1) | [proved] §5, Thm 5.2 (unaudited) |
| C8 | **Main theorem: (Q+) holds for every supercritical pair** (proves [CR] Conjecture KNS-frame) | [proved] §6 — **pending hostile audit + blind reconstruction** |
| C9 | Tame version (controlled loss of levels $s'-s$) | [open] constructor §7.3 |

## 7. Verification progress (2026-12-07 02:25 PT)
- Hostile auditor 2 (§3–§5; `audit_hostile_2.md`): Lemma A, Lemma B, Lemma 5.1, Theorem 5.2 all VALID, statements exactly as §2 and §6 use them;
  seven cosmetic remarks. Pending: hostile auditor 1 (§2 splitting architecture, literature), blind reconstruction (level 1).
- 2026-12-07 02:31 PT: hostile auditor 1 (§1, §2, §6, §7, literature; `audit_hostile_1.md`): no fatal gap; C1, C4 VALID; C2, C3 VALID WITH FIXES (F5, F3);
  C5–C7 VALID as used; C8 (main theorem) VALID WITH FIXES (F1–F5, all minor, none changes a statement or proof step); in the Cassese–Ramos
  𝒟([0,2π]) example the proof breaks exactly at its two analytic inputs (the KNS closedness clause and Lemma B), both valid on ℝ; the false
  Fréchet-frame route is never used. Novelty: NEW AS FAR AS WE CAN TELL. F2 applied above; F1, F3–F5 recorded as post-audit fixes in
  `constructor_A.md`. Ledger numbering (F1): this note's C7 = constructor's C8 (Thm 5.2), this note's C8 = constructor's C9 (main theorem).
  Pending: blind reconstruction (level 1).
- 2026-12-07 03:09 PT: blind reconstruction level 1 INCONCLUSIVE, level 2 VALID (all statements reconstructed) ⇒ **main theorem VERIFIED** (C8 of this
  ledger = C9 of the constructor's). C9/C10 (tame version) open.

