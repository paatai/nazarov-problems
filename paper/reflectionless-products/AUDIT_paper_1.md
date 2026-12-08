# Paper audit 1 — `paper/reflectionless-products/main.tex` / `main.pdf`

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read).
Audited version: `main.tex` md5 690cad7f7e1f4907bfd15428962ac43e, `main.pdf` md5 dfa7fc120695d11d3f95f74708f55f83
(both recomputed at the start of the audit; they match `STATUS.md`). 20 pages.
Scratch files: `paper/reflectionless-products/code_audit1/`.

Status: IN PROGRESS (saved incrementally).

## 1. Line-by-line check of the mathematics

### §2 (Theorem A)
- (2.1)–(2.3), closed form of c_{d,s}: checked (a − n/2 = (β+1)/2 with n = d−1, a = (s+1)/2).
- Lemma 2.4: checked. (i) the bound (|x'−y'|²+(t−τ)²)^{(1−s)/2} ≤ |x'−y'|^{1−s} uses 1−s<0; (ii) h(t) = c_{d,s}|t|^{−1−β}
  for |t| ≥ 1 and h bounded above and below on |t|<1: correct.
- Lemma 2.5: checked. Operator norm of DK(z) = max(1, s)|z|^{−s−1} = s|z|^{−s−1} since s > d−1 ≥ 1. The splitting into
  U×U, U^c×U, U×U^c, U^c×U^c and the identification of the mixed pieces with ∫_{U^c} ψ R(fμ) dμ are correct; the
  independence of ψ and U is correctly argued.
- Proposition 2.8: checked step by step (uniform bound C_f, limit of Λ_n for u ≠ 0 via the tail bound C_3(n−n_0)^{−β},
  the diagonal case u = 0 via oddness of K(·,0) on the shell, dominated convergence on the finite measure ν×ν on J×J).
- Proof of Theorem A (converse with f = a(x')G(t)): correct.
- Remark 2.9 (a)–(c): correct (c: uniqueness of Haar measure on bounded slices plus π–λ).

### §3 (one-dimensional tools)
- Absolute convergence of (1.3), Lemma 3.1, Lemma 3.2 (truncated field; (3.3) via |τ| − |t| ≥ |τ|/R for |t| < R−1 ≤ |τ|−1),
  Lemma 3.4 (pointwise criterion; the converse via the signed measure (W_ν − c)ν annihilating Lip_0), Corollary 3.5:
  checked.
- Lemma 3.6: checked. (i) the pairing of i = l with i = −l−1 and the count of the 2|j|+1 leftover terms; (ii) the
  shift identity; (iii) holomorphy on the strip D and the termwise derivative; (iv) the decomposition with the m-th
  bracket ≤ βP(mP)^{−1−β}; (v) the transport σ ↦ τ_1, τ_2 onto ν|(t−P,t), ν|(t,t+P), and the Fubini–Tonelli argument
  with symmetric partial sums. Corollary 3.7 and Remark 3.8: checked.

### §4 (Proposition B, Theorem C, Proposition 4.3, Theorem D, Corollary E)
- Proposition B: checked (E(q_0) = bΦ_{2h}(−h) = 0, E(q_1) = aΦ_{2h}(h) = 0; Lebesgue measure via ∫_0^1Φ_1 = 0).
- Theorem C: checked all four reductions Φ(−2+δ) = Φ(1+δ), Φ(2δ−1) = Φ(2+2δ), Φ(2−δ) = −Φ(1+δ),
  Φ(1−2δ) = −Φ(2+2δ), and E(q_0) = 0, E(q_1) = aA_1 + bA_2 = −E(q_2). Remark 4.1(a), (b): checked (limits δ → 1/2,
  δ → −1/4 included).
- Lemma 4.2: checked (Abel summation, Γ-integral, Fubini for ε > 0, denominator ≥ sin²θ, dominated convergence).
- **Proposition 4.3 (flagged item 2): fully verified.** The window Σ_{l=−nN}^{nN+N−1} differs from {|l−j| ≤ nN} by
  N−1 indices, all with |j−l| > nN (the paper's bound 2N+2|j| is loose but valid); the discrete Fourier expansion
  w_{j−m} − w_{j+m} = −2i Σ_r ŵ_r ω^{rj} sin(2πrm/N) is correct; partial sums along nN converge to S(2πr/N) because
  the series S converges (Lemma 4.2); S(2πr/N) ≠ 0 for 2r ≠ N by Lemma 4.2 and S(2π−θ) = −S(θ), and S(π) = 0. The
  converse direction (w_{l+2} = w_l ⇒ only r ∈ {0, N/2} occur) is also correct. So the exact characterization is
  proved in the paper; no weakening is needed.
- Theorem D: checked. (i) disjoint windows (i−1/4, i+1/4); (ii) arguments r−σ+x_r−x_σ stay in a compact subset of
  ℝ∖Nℤ; J circulant symmetric with λ_0 = 0, λ_j < 0 (term u = 1); ker(ΠJ) ∩ {ξ_0 = 0} = {0}; IFT; (iii) gaps sum to N;
  dimension count 3 (N even, including N = 2) or 2 (N odd, including N = 1); (iv) projection argument for N ≥ 3 and
  uniqueness for N = 2. One cosmetic point: to get U_0 ⊂ U one should shrink V_0' (or choose it small in the IFT)
  before shrinking V_0; the text says only "Shrinking V_0". Not a required fix.
- Corollary E: checked (Lindelöf cover, H^{N+1} of Lipschitz images of subsets of ℝ^{M_j}, M_j ≤ N, is 0; the
  projection (x,y) ↦ (x_0,y) is 1-Lipschitz). The paragraph after Corollary E overstates for countable lists (see
  fix F3 below).
- **Remark 4.4(a): inaccurate (fix F2 below).**
- Remark 4.4(b): explicitly "not claimed"; the identity Σ_r c_r E(q_r) = 0 and the convexity of −|t|^{1−β}/(1−β) on
  (0,∞) are correct. Acceptable as stated.

### §5 (Lemma 5.1, Theorem F)
- Lemma 5.1: checked ((a) the four-piece splitting; (b) e_n, c_n → ∫g dν/ν(ℝ), Q_ν(e_n) → 0, and the extension to
  bounded Lipschitz g by g e_n with Lip(g e_n) ≤ Lip(g) + ‖g‖_∞).
- Theorem F: checked. Nonpositivity of k(t−τ)[φ_R(τ) − φ_R(t)], countably many R, ν×ν concentrated on the diagonal,
  hence a single atom. No moment, energy or (H1) hypothesis is used: the stronger form is proved. The slab statement
  is correct (a product measure supported in {|x_d| ≤ T} has ν supported in [−T,T]).

### §6 (Proposition G)
- (i): both Beta-function evaluations checked (τ = tu and τ = t/u), strict monotonicity of a ↦ B(a,1−β).
- (ii): W^{(J)} = C'_J on (0,R−1); W_ε^{(J)} = C'_J − E_ε (the excised set lies in J since ε < 1 and t < R−1);
  scaling E_ε(εx) = ε^{1−β+λ}e(x) and 2 − β + 2λ = 0; the bounds 0 < e ≤ 2/β on (0,1), ≤ B(1−β, β/2) on [1,2],
  ≤ 2|λ|2^{1−λ}x^{λ−1} on [2,∞); the antisymmetric part over {x,y > δ} is absolutely convergent (x^λy^λ ≲ x^{2λ},
  2λ < −1) and vanishes; the δ-rescaling (power 2 − β + 2λ = 0); Y = Xu with 1 − β + 2λ = −1; ∫_1^{1/u} dX/X = log(1/u);
  −∂_aB = B[ψ(a+b) − ψ(a)] and ψ(1−z) − ψ(z) = π cot πz. Θ = π cot(πβ/2) B(β/2, 1−β) is correct.
- (iii): checked. Remark 6.1(a): ∫_1^∞(u−1)^{−β}u^λ du = B(β/2, 1−β) by u = 1/v, so the total is 2B(β/2,1−β): correct.

### §7 (Proposition H)
- Admissibility a.e., F̂(m) = Φ̂_1(m)ν̂_0(m) (Fubini), Φ̂_1(m) via L¹ convergence (Lemma 3.6(iv)) and
  ∫_0^∞ y^{−β} sin(ωy) dy = Γ(1−β) cos(πβ/2) ω^{β−1}; uniqueness of Fourier–Stieltjes coefficients: checked.
- Remark 7.1(a), (b): checked (W_{ν_{1/P}}(t) = P^β W_ν(Pt) + const; the change of cutoff gives a finite constant).

(continued below)
