# Paper audit 2 — version 2 of `paper/reflectionless-growth/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1_v2.md` not read).
Audited version: "Power growth of reflectionless measures for Riesz transforms", 25 pp.,
`main.tex` md5 197bbc325e48643e7dba015c0ccb0772, `main.pdf` md5 e88870248c097b67c08643f2d0941833 (both checked at the start).
Scratch scripts: `paper/reflectionless-growth/code_audit2_v2/`.

Status of this file: IN PROGRESS (saved incrementally).

## 1. Build, metadata, author line, acknowledgment

- Rebuilt from a copy of `main.tex` in `/tmp/audit2v2`, four pdflatex passes, each exit code 0. The final log contains no
  warning, no undefined reference or citation, no over- or underfull box (the only match of "warning" in the log is the
  package banner of `infwarerr`). 25 pages, 551212 bytes, the same size as the committed `main.pdf`.
- Byte comparison with the committed `main.pdf`: 62 differing bytes, all inside `/CreationDate`, `/ModDate` and the
  document `/ID`; `pdftotext -layout` of the two files is identical. So the committed PDF is the output of the committed
  `main.tex`, as `STATUS.md` says.
- PDF metadata (`pdfinfo`): Title "Power growth of reflectionless measures for Riesz transforms", Author "Curated by Paata
  Ivanisvili", Creator and Producer empty. `main.tex` l. 5 sets `pdfauthor={Curated by Paata Ivanisvili}`; l. 59 is
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; the PDF title page shows "Curated by Paata Ivanisvili" in mixed
  case, with no affiliation, address or e-mail.
- Acknowledgment: `main.tex` l. 1129–1130, unnumbered subsection "Acknowledgments" whose only sentence is the required line,
  verbatim (checked character by character in the tex and in the PDF text). A case-insensitive search of `main.tex`, the PDF
  text, `STATUS.md`, `REVISIONS.md` and `code/` for company, product and lab names (and for generic terms for such systems)
  finds only that line. (This report deliberately does not reproduce the line.)
- Version-1 material: `git show 69e1c47f:paper/reflectionless-growth/main.tex` is the version-1 file (md5 00953388…, as
  recorded in `STATUS.md`). A line diff of §§2–8 (from `\section{Preliminaries}` to the start of §9) against version 2
  shows exactly the three changes `STATUS.md` lists: the integration variable of (M2) renamed from τ to u, Remark 8.1(d)
  added, and one sentence added at the end of Remark 8.2(c). Every sentence of the version-1 credits paragraph of §1.6 is
  kept verbatim except the last literature sentence, which became "Apart from µ(ℝ^d) = ∞, we found no lower bound for the
  growth of reflectionless measures in the literature, and no work on Question 10.4 itself." (correct, and consistent with
  the new result). The version-1 results (Proposition A, Theorems B, C, Corollary D, Theorem E, §7) and their credits are
  intact.

## 2. Independent re-derivation of the analytic core (§§9–12)

I re-derived every step below from the hypotheses, before comparing with the written proofs. "Agrees" means my derivation
gives the printed inequality with the printed constant (or a better one, as indicated).

### 2.1 Cut lemmas (§9)
- **Lemma 9.4 (dyadic decomposition).** Pairs with |x−y| ≥ L give ≤ ‖ν‖²L^{−s}. If δ_{k+1} ≤ |x−y| < δ_k, then
  0 ≤ t − r_x < r_y − r_x ≤ |x−y| < δ_k and 0 < r_y − t ≤ r_y − r_x < δ_k, so both points lie in the open shell
  {|r_z − t| < δ_k}, and |x−y|^{−s} ≤ 2^sδ_k^{−s}: this gives (9.5). Under ν(B(x,r)) ≤ Λr^s, integrating
  ν(B(x,δ_k)) ≤ Λδ_k^s over x in the shell gives the term 2^sΛn_k(t), hence (9.6). (9.3) is Tonelli. Agrees.
- **Lemma 9.2 (s < 2).** With c_k = (1−2^{−γ})2^{−γk}, if Y_ν(t) > A_s‖ν‖²L^{−s} then some k has
  2^sδ_k^{−s}n_k(t)² > c_k(A_s−1)‖ν‖²L^{−s}, i.e. n_k(t) > α_k. Chebyshev and (9.3) give
  |E_k| ≤ 2δ_k‖ν‖/α_k = 2^{1+s/2}2^{−γk/2}L/((A_s−1)(1−2^{−γ}))^{1/2} (using δ_k^{1−s/2} = 2^{−γk}L^γ, γ + s/2 = 1), and
  summing the geometric series gives exactly L/2 for the printed A_s = 1 + 2^{4+s}/((1−2^{−γ})(1−2^{−γ/2})²). Agrees. No
  density bound and no lower bound on s are used; atoms are harmless because r_x ≤ t < r_y forces x ≠ y. Borel
  measurability of Y_ν: Tonelli. Numerically A_{1.5} = 4.129·10⁴ and (2−s)³A_s → ≈ 6·10³, so A_s ≍ (2−s)^{−3} (§1.4,
  Remark 9.7(a)): correct.
- **Remark 9.7(a).** n_k(t) ≤ 2δ_kσ^*(t) and Σ_k δ_k^{2−s} = L^{2−s}/(1−2^{s−2}) give the pointwise bound; with
  A − 1 = 9·2^{s+4}/(1−2^{s−2}) the level is α = 6‖ν‖/L and the weak (1,1) bound with constant 3 (Vitali for finite
  subcovers of compact subsets of the open set {σ^* > α}) gives L/2. Correct (constant 2 would also be valid). The segment
  example: Y = (‖ν‖/L)²(v₁^{2−s} + v₂^{2−s} − L^{2−s})/((s−1)(2−s)) is right; v_i ≥ L/8 gives the factor 2·8^{s−2} − 1,
  which is ≥ ½ iff s ≥ 1.8617, so the threshold 15/8 is right, and since these t form an interval of length 3L/4 > L/2 the
  constant must be ≥ (2·8^{s−2}−1)/((s−1)(2−s)) ≥ 1/(2(2−s)). Correct.
- **Remark 9.7(b) (failure for s ≥ 2).** N equally spaced atoms: adjacent pair gives N^{s−2}‖ν‖²L^{−s} on a set of measure
  (N−1)L/N > L/2. For s = 2 and N/8 ≤ j₀ ≤ 7N/8 − 1, each h ≤ N/8 gives h counted pairs at distance hL/N, all inside the
  chain (i ≥ j₀−h+1 > 0, i+h ≤ N−1), so Y ≥ ‖ν‖²L^{−2}Σ_{h≤N/8}h^{−1} ≥ log(N/8)‖ν‖²L^{−2}; the number of admissible j₀
  exceeds 3N/4 − 2, so these t have measure > (3/4 − 2/N)L ≥ L/2 for N ≥ 8. Correct.
- **Lemma 9.8 (s = 2).** ∫H′ = 16Λ‖ν‖δ_{k_*} ≤ 16‖ν‖²/L since 2^{k_*} ≥ ΛL²/‖ν‖; Chebyshev at level Y₀/4 gives ≤ L/4. On
  E = {Y_ν > Y₀, H′ ≤ Y₀/4}, H > ¾Y₀ − ‖ν‖²L^{−2} ≥ ½Y₀, so some k(t) < k_* has 4δ_k^{−2}n_k² > Y₀/(2k_*), i.e.
  n_k > ((256+12800k_*)/(8k_*))^{1/2}‖ν‖δ_k/L ≥ 40‖ν‖δ_k/L. The Vitali 5r-covering (radii ≤ L) and disjointness of the
  shells {r_z ∈ J_{t_j}} give outer measure of E ≤ 10Σδ_{k(t_j)} < L/4. Agrees.
- **Lemma 9.9 (s > 2).** δ_* ≤ L because ‖ν‖ ≤ ΛL^s; the identities Y₀ = A′_s‖ν‖²δ_*^{2−s}L^{−2} = A′_sΛδ_*‖ν‖/L and
  ‖ν‖²L^{−s} ≤ Y₀/A′_s check; ∫H′ ≤ 2^{s+2}LY₀/A′_s gives ≤ L/4 because A′_s ≥ 2^{s+6}; H > Y₀/2 forces k_* ≥ 1; with the
  weights c_k (sum ≤ 1), Chebyshev gives, for each k < k_*, measure ≤ 2^{(s+3)/2}‖ν‖/(c_k^{1/2}Y₀^{1/2}δ_k^γ). My own
  evaluation gives the factor 2^{(3s+4)/4}2^{−γ(k_*−k)/2}; the paper drops the factor 2^{−γ/2} ≤ 1 and gets 2^{s+1/2}, which
  is larger for s ≥ 2, so its bound is valid. Summing and the second entry of A′_s give ≤ L/4. Agrees.
- **Remark 9.10 (sharpness).** (a) Sector: ‖ν‖ = (3/(2π))ΛLw; |x−y|² ≤ (r₂−r₁)² + r₁r₂Δφ² ≤ (r₂−r₁)² + 4w²; for
  t ∈ [9L/8, 15L/8] and u ∈ [2w, L/8] the admissible r₁ form an interval of length u; dH² ≥ L dr dφ; the value
  (Λ²w²/(2π²))log(L/(16w)) = (2/9)log(3ΛL²/(32π‖ν‖))‖ν‖²/L² is right. (b) Chain of k-discs: the density bound for r ≤ w
  (one disc, w^{s−k}r^k ≤ r^s) and for r > w (at most (r+w)/(2w)+1 < 2r/w discs) is right; ‖ν‖ ≤ (5/32)ΛLw^{s−1};
  Δ_j^± ⊂ Δ_j, radii ≤ R_j − w/4 and ≥ R_j + w/4; R_{N−1} > 2L − 4w ≥ 7L/4; in both cases the counted pairs have
  |x−y| ≤ 11w/2, and Y ≥ (2/11)^s4^{−2k−1}Λ²w^s ≥ (2/11)^s4^{−2k−1}Λ^{(s−2)/(s−1)}‖ν‖^{s/(s−1)}L^{−s/(s−1)} on an
  interval of length 3L/4. Both sharpness claims are correct.
- **Corollary 9.12.** k_* ≤ 1 + log₂(ΛL²/‖ν‖) gives 256 + 12800k_* ≤ 13056 + 12800log₂(ΛL²/‖ν‖); the derivative
  m(26112 + 25600log₂(X/m) − 12800/ln 2) is positive (26112 − 18466 > 0). Correct.

Numerical checks (`code_audit2_v2/cut_lemma_global.py`, output next to it). I computed, for atomic measures on a ray (the
worst case), the exact optimal constant of Lemma 9.2 over **all** t ∈ ℝ and optimized over L, C_sup(ν) =
sup_L L^s Y^*(L/2)/‖ν‖² (Y^* the decreasing rearrangement); this is stronger than the median over one interval used in the
paper's §13.2(d), which only gives a lower bound for the needed constant. For s = 0.5, 1.2, 1.5, 1.8, 1.95: 400 random
measures, a 16-atom hill climb, Cantor sets (ratios 1/3, 0.45, 2^11 atoms), geometric clusters, and equally spaced atoms up
to N = 3000: the largest value is 7.8 (s = 1.95). The continuous uniform measure gives 19.34 at L = its length (the value
printed in §13.2(d)) and 62.1 when L is also optimized (s = 1.95); all far below A_s (4.8·10⁷ at s = 1.95) and below the
constant 1.6·10⁴ of Remark 9.7(a). For s = 2, 2.5, 3, equally spaced atoms give constants 7.5, 115, 3367 at N = 2048,
above log(N/8) and N^{s−2} as Remark 9.7(b) says. The pointwise bound (9.5) held for random atomic measures in ℝ³
(with dense clusters), s ∈ {0.5, 1.5, 1.9, 2.5, 3.5}, with ratio ≤ 0.10.

