# AUDIT — analytic-upper-tail (N095(a), the upper tail for white-noise fields beyond Bargmann–Fock)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 03:55 PT)
`constructor_A.md` (md5 3da34340…, 760 lines, final 03:55 PT) and `code_A/`, by bc-0b578ce3 (seventh pass, rank 5).
STATUS: all claims [proved]; nothing for items (a)–(c) is conditional.

**Class 𝒜:** q real, q ≢ 0, holomorphic on a tube T_τ = {x + iy : |y| < τ} with |q(x + iy)| ≤ A(1 + |x|)^{−β}, β > 2. Only the
bound for q itself is assumed (Lemma 0 gives the derivative bounds on T_{τ/2}), so 𝒜 lies inside the sheet's (W1)–(W3).
Examples: Bargmann–Fock, e^{−xᵀMx}, sech x₁ sech x₂, and (1 + |x|²)^{−γ} with γ > 1, whose covariance decays only like |x|^{−2γ}.

**Claims** (F = q*W, S bounded open convex with 0 ∈ S, ν the Nazarov–Sodin constant):
- Theorem AU (q ∈ 𝒜): P{N_S(R;F) > (ν+ε)vol(RS)} ≤ C exp(−c√vol(RS)), speed R.
- Theorem AL (q ∈ 𝒜): P{N^{≥δ}_S(R;F) > (ν+ε)vol(RS)} ≤ 7 exp(−c vol(RS)), speed R² for components of diameter ≥ δ;
  Corollary AL′: only components of diameter < δ can obstruct speed R² for the full upper tail.
- Corollary AC (q ∈ 𝒜): two-sided concentration at speed R (with the verified lower tail, sheet item (1)).
- Theorems GU, GL (Gevrey kernels |∂^α q(x)| ≤ A B^{|α|}(|α|!)^𝔰(1 + |x|)^{−β}, 𝔰 ≥ 1, β > 2; for 𝔰 > 1 this includes compactly
  supported kernels, i.e. finite-range fields): the upper tail at speed R^{1/𝔰}, large components at speed R^{2/𝔰};
  Corollaries GC, GL′.
- Not claimed: the upper tail at speed R² for any q ∈ 𝒜 (open for Bargmann–Fock too; Remark 9.2 transfers the conditional
  route of sheet items (4) and (7) as a sketch).

**Route:** the mechanism of the verified Bargmann–Fock Theorems B and B′ (`targets/nodal-concentration-bf/constructor_B.md`),
with a dictionary of 26 replacements: complexification only on T_{τ/2}; Jensen and Cauchy at a fixed small radius, with
subdivided segments and big boxes tiled by small boxes plus grid edges; Gaussian decay replaced by sums of (1 + |·|)^{−β} over
separated or bounded-density sets; rotation invariance dropped. No analytic cut-off: independence is used only for the
finite-range piece F_r = (qχ_r)*W, analyticity only for F itself. For Gevrey kernels: a random Gevrey constant, Taylor and
interpolation remainders, and a summation lemma for tails e^{−ck^γ}.

**Novelty:** new as far as the constructor can tell; McAuley (arXiv:2601.04002, Corollary 2.5) gives two-sided superpolynomial
bounds only for fields whose covariance decays faster than every power, and polynomial bounds for power-law kernels.

**Numerics (evidence only):** Lemma P, the convolution bound, Lemma 0 on the examples and the power-law covariance of (E3).

**Checks launched (2026-12-21 about 03:57 PT):**
- hostile audit A (bc-f5e9a055), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-e35ea72a), level 1, from `blind_statements_A.md` (claims Y1–Y5), writing
  `blind_reconstruction_A.md` and `code_blind_A/`.

## Blind reconstruction A (bc-e35ea72a; level 1; final 2026-12-21 04:26 PT)
`blind_reconstruction_A.md` (md5 96b14082…, 502 lines) and `code_blind_A/` (one covariance check, evidence only). Reading record:
the brief, ROLES.md, the N095 sheet, the final paper `paper/nodal-concentration-bf/` and the verified
`targets/nodal-concentration-bf/constructor_B.md` with its `AUDIT.md`; no forbidden file opened (a read-only `git status` showed the
names of the auditor's new files, none opened).

**Verdicts:**
- **Y1 VALID** (Theorem 7.1). The verified Bargmann–Fock Theorem B is rerun with two replacements. Proposition E becomes Proposition
  5.1: Jensen on discs of radius h ≤ τ/4 inside the tube, finite Schur row sums because β > 2, Gershgorin after a q-dependent
  separation, and the smallest eigenvalue of Cov(F, ∇F) in place of unit variances. Proposition J becomes Proposition 6.1: Lemma T on
  sub-squares of side at most τ/8, Cauchy estimates on small polydiscs, and sub-grid zeros counted by Proposition 5.1. The finite-range
  piece F_r = (qχ_r)*W is used only for Hoeffding's inequality; the power-law remainder enters only through the paper's remainder
  bound and one Borell–TIS bound, whose variance proxy is finite because β > 2.
- **Y2 VALID** (Theorem 8.1): Theorem B′ with mesh h ≤ min(δ/2, τ/4).
- **Y3 VALID** (Corollary 9.1): Y1 and the paper's Theorem 1.1, whose hypotheses (W1)–(W3) hold on 𝒜.
- **Y4 VALID** (Theorem 10.7), by a real-variable route: a Gevrey norm of F on boxes (Morrey and Borell–TIS), an interpolation bound
  for many zeros on a segment, Taylor expansion on sub-squares of side about d^{1−𝔰}, and Lemma H extended to joint tails e^{−ck^a}.
  This gives the speeds R^{1/𝔰} and R^{2/𝔰}, including compactly supported Gevrey kernels (𝔰 > 1). Since 𝒜 lies in the Gevrey class
  𝔰 = 1 (Lemma 2.1), it is also a second proof of Y1 and Y2 that uses no complex analysis.
- **Y5 NEW AS FAR AS WE CAN TELL** (38 arXiv queries; citing works of Lakshmi Priya, arXiv:2012.10302, and McAuley,
  arXiv:2601.04002). The closest prior results: eigenfunction ensembles (Nazarov–Sodin 2009, Rozenshein, Lakshmi Priya), McAuley's
  super-polynomial two-sided bound, and the one-dimensional zero-count analogue of Basu–Dembo–Feldheim–Zeitouni (arXiv:1709.06760).

**Weakest points (blind's own list):** the verified Lemma T, Lemma C, stability lemma and measurability (B11) are used without being
re-derived; Proposition 6.1's bookkeeping and Lemma 10.6 are new and checked by nobody else yet; N^{≥δ} is handled by outer
probability, as in constructor B; the literature search is keyword-based.

**Comparison with constructor A (coordinator):** the routes for Y1–Y3 agree in outline (the Bargmann–Fock mechanism with Jensen and
Cauchy estimates at a fixed radius inside the tube, separated-set row sums in place of Gaussian decay, and independence used only for
the finite-range piece). For the Gevrey claims both use a random Gevrey bound for F with Taylor and interpolation estimates and a
summation lemma for stretched-exponential tails; the blind's details (sub-squares of side about d^{1−𝔰}, the truncated grid term) are its
own, and its Gevrey route at 𝔰 = 1 gives a second proof of Y1 and Y2 without complex analysis. Coordinator verdict after hostile
audit A (bc-f5e9a055, running).

## Hostile audit A (bc-f5e9a055; final 2026-12-21 04:38 PT)
`audit_hostile_A.md` (md5 e1e4b329…, 408 lines) and `code_audit_A/` (all checks pass; the constructor's `code_A/`, rerun from a copy
in /tmp, reproduces its saved output exactly). Audited version: `constructor_A.md` md5 3da34340…, 760 lines (unchanged). The auditor did
not read the blind files.

**Verdict: VALID WITH FIXES; no mathematical gap in any proof.**
- Theorem AU, Corollary AC, Theorem AL, Corollary AL′: **VALID**. Corollaries GC, GL′ and Theorem GL: **VALID**. Theorem GU: **VALID WITH
  FIXES** (F2, the finite-range sentence only).
- Lemma 0, Remark 1.1 and examples (E1)–(E3): VALID WITH FIXES (F1, a typo in the proof of Remark 1.1, which no proof uses; (E3) is
  correct for τ < 1 with the principal branch, and τ < 1 is sharp because of the singularity at z = (0, i)). Lemmas A1, A2, P, D, Col,
  Proposition E^τ, Corollary E′^τ, Lemma J₀, Proposition J^τ, and §§7–8 with every reused BF-B step and paper lemma: VALID.
- Decoupling for power-law kernels (the point flagged in the task): the remainder G_r, of size about r^{1−β}, never touches the speed.
  It enters only through single-tile quantities, which tend to 0 by the paper's remainder lemma (r is chosen after M, δ, μ and before
  R), and through the exponent of the few-bad-tiles lemma, whose variance proxy is uniform in r. Propositions E^τ and J^τ are applied to
  F itself, with no independence, so no analytic cut-off is needed.
- §10 (Gevrey kernels): speeds correct, and consistent with sheet item (3): speed R^a for a finite-range field forces single-square tails
  e^{−ck^{a/2}}, and GU's a = 1/𝔰 matches Proposition J_𝔰.
- Remark 9.2 is a sketch and is not covered; Remark 9.3 is not claimed.

**Required fixes** (all minor):
- F1: in the proof of Remark 1.1 the contour shift must be imaginary (g(x + ity) for g(x + ty)).
- F2: Theorems GU, GL cover finite-range fields only when the kernel is a compactly supported Gevrey function (Lemma G0); a compactly
  supported C^∞ kernel need not be Gevrey.
- F3: literature details in §2 (McAuley's Theorem 2.4 needs n ≥ 2, so for (E3) with 1 < γ ≤ 3 only Chebyshev's O(R^{−2}) follows; two
  conflated central-limit-theorem papers, McAuley arXiv:2403.03033 and Cheng–Liu–Shao–Xu arXiv:2610.37240; Feldheim–Feldheim–Lakshmi
  Priya is arXiv:2303.14808 (2023); authors and numbers for Hegde arXiv:2612.12353 and Ancona–Gass–Letendre–Stecconi arXiv:2501.10226).
- F4: credit the low-degree approximation behind Lemma J₀ and Propositions J^τ, J_𝔰 to Diatta–Lerario (Theorem 8, arXiv:1812.10137) and
  Ancona (Theorem 1.5, arXiv:2009.11951), and exponential rarefaction to Gayet–Welschinger (Theorem 1), as the sheet already does for
  items (5)–(6).

**Novelty:** NEW AS FAR AS WE CAN TELL for all eight results (31 arXiv keyword queries, author queries for 18 authors, citation lists of
seven papers; McAuley and Lakshmi Priya read in the source). McAuley's Corollary 2.5 gives two-sided super-polynomial bounds only under
covariance decay faster than every power, so it covers Gaussian kernels and compactly supported C^∞ kernels but not power-law kernels
such as (1 + |x|²)^{−γ}; exponential upper tails were known only for eigenfunction fields. The auditor's proposed sheet text is §11 of
its file.

## Coordinator verdict (2026-12-21 04:40 PT)
**VERIFIED: Theorems AU, AL, Corollaries AC, AL′ (class 𝒜) and Theorems GU, GL, Corollaries GC, GL′ (Gevrey kernels).** Hostile audit A:
VALID WITH FIXES (F1–F4: a typo in an unused remark, the finite-range wording, literature details and one credit sentence; none touches
a proof). Blind reconstruction A (level 1): Y1–Y4 VALID with complete proofs of its own, and Y5 NEW AS FAR AS WE CAN TELL. For the Gevrey
claims its route has its own details, and its Gevrey argument at 𝔰 = 1 re-proves Y1 and Y2 without complex analysis. Both checks pass.
- Recorded on the N095 sheet as item (9), with F2's wording (some finite-range fields: those with a compactly supported Gevrey kernel)
  and F4's credit, and in `problems.yaml`. The disk stays half: the question asks for speed R² for all components, which remains open,
  as do any exponential speed for kernels outside every Gevrey class and the optimality of the speeds R and R^{1/𝔰}.
- Credit: the mechanism of the verified Bargmann–Fock items (5)–(6); Basu–Dembo–Feldheim–Zeitouni for zeros on edges; Diatta–Lerario,
  Ancona and Gayet–Welschinger for the box count by low-degree approximation.
- Fixes F1–F4 sent to the constructor (bc-0b578ce3) for version 2.

Constructor A version 2 (2026-12-21 04:43 PT): `constructor_A.md` md5 4a92c13e…, 769 lines (bc-0b578ce3, 04:42 PT), applying F1–F4 in the audit's
wording (with the optional §10 title change of F2) and nothing else, per the constructor. Confirmation requested from the hostile auditor
(bc-f5e9a055). The verified record above is unchanged.

Constructor A version 2 CONFIRMED by the hostile auditor (bc-f5e9a055) at 04:45 PT ("Confirmation of version 2" in `audit_hostile_A.md`,
now md5 d948da2f…, 426 lines): applying the audit's §1 replacements verbatim to version 1 (commit 56da91c8), plus the constructor's
one-line version note, reproduces version 2 byte for byte (20 insertions, 11 deletions). With the fixes, AU, AC, AL, AL′, GU, GC, GL and
GL′ are all VALID. Target closed.
