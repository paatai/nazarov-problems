STATUS (2026-12-08 10:25 UTC): pass 1 COMPLETE, all UNAUDITED. **C_*(β) ≤ 27.1β^{−2}** (exponent 2; §5). **For the
real-part form the order is exactly β^{−2}**: C_*^{Re}(β) ≥ 0.675β^{−2} − 0.451 (§7, elementary). So no real-sign argument can
beat β^{−2}. For the modulus form the exponent is in [1,2]. Numerics in §8; claims appended to NOTE §6 as B1–B12.

# Constructor B — the exponent of C_*(β) for "H^∞ is large in H²" (N140 / P014-Q2)

Read first: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, and the final paper
`paper/hinf-large/main.tex` (cited as "paper"; its numbering: Lemma 3.1 = properties of Φ, Lemma 3.2 = the functional I,
Lemmas 4.2–4.8 = partial minimization, splitting identity, sign maximization, Bregman term tested on H^∞, outer test function,
integral bounds, key estimate; Theorem 4.1 = finite form; Lemma 4.9 = countable systems; Theorem 5.1 = disc algebra;
Remark 9.2 = limits of the Bregman estimate; Remark 9.3 = conditional exponent 2).

Notation as in the paper: ⟨u,v⟩ = ∫_𝕋 u\bar v dm; K := \overline{H²_0} = L² ⊖ H²; P_± the orthogonal projections onto H² and
K; ‖ψ‖_* = sup{|⟨f,ψ⟩| : f ∈ H^∞, ‖f‖_∞ ≤ 1}; ν_ψ a norming function (‖ν_ψ‖_∞ ≤ 1, ⟨ν_ψ,ψ⟩ = ‖ψ‖_*); (B_ℝ), (N_β) the
hypotheses of Question 1.1 of the paper; C_*(β) the best uniform constant (paper, before Prop. 1.7). X_R(u) := ∫(u − R)_+ dm
for u ≥ 0 and R > 0.

---------------------------------------------------------------------------------------------------------------------

## §0. Results of this pass (all UNAUDITED)

| # | Claim | Tag | Where |
|---|---|---|---|
| B1 | **A priori estimate for the partial minimizers:** for g = f + k_λ(f), every O ∈ H^∞ with ‖O‖_∞ ≤ 1 gives ∫\|g\|φ'(\|g\|)(1 − Re O) ≤ M_φ‖f‖₂‖1 − O‖₂ + 4√λ‖f‖₂²; hence X_R(\|g\|) ≤ 2M_φ²‖f‖₂²/(φ'(R)²R) + 8√λ‖f‖₂²/φ'(R) for all R > 0 (weak-L² tails, uniformly as λ → 0) | [proved] — UNAUDITED | §3, Lemma B.1 |
| B2 | Moment bound for the new functional Φ_{α,s}: ∫Ψ_α(min(\|g\|,Y)/s) ≤ s^{−2}(σ_α + e(λ,Y)), e → 0 as λ → 0 | [proved] — UNAUDITED | §4, Cor. B.2 |
| B3 | **Main theorem: C_*(β) ≤ s m_α(1 + 2σ_α/s²) β^{−2} for every α ∈ (½,1), s > 0; with α = ¾, s = 5.1648: C_*(β) ≤ 27.09 β^{−2}; with α = 0.8407: C_*(β) ≤ 24.19 β^{−2}.** Real-part form. So the exponent of 1/β is between 1 and 2 | [proved] — UNAUDITED; constants [numerical evaluation of explicit integrals, 25 digits; independent check to 5 digits, §8.4] | §5, Thm. B.3 |
| B4 | Non-uniform version: ‖F‖_∞ ≤ 13.55 and \|Re⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*²/2 for every (B_ℝ) system (no lower bound on ‖ψ_j‖_*) | [proved] — UNAUDITED | §6, Cor. B.4 |
| B5 | Disc algebra: A is large with every C > 27.09 β^{−2} | [proved] — UNAUDITED (the paper's Thm. 5.1 argument with the new key estimate) | §6, Cor. B.5 |
| B6 | The paper's own functional (φ' = arctan) together with Lemma B.1 already gives C_*(β) ≤ (222 + 202 log(16/β))β^{−2} | [proved] — UNAUDITED | §6, Remark B.6 |
| B7 | Rescaling alone (Φ_s(z) = s²Φ(z/s), no Lemma B.1) gives C_*(β) ≲ β^{−5/2} | [sketch; superseded by B3, not used] | §6, Remark B.7 |
| B8 | The extremal weight of the paper's Remark 9.2 cannot come from minimizers (it violates Lemma B.1) | [proved] | §6, Remark B.8 |
| B9 | Hypothesis of the paper's Remark 9.3 (uniform L² bound on minimizers) | [open], but no longer needed: Lemma B.1 gives the weak-L² version, which suffices with α < 1 | §6 |
| B10 | **The real-part form is exactly of order β^{−2}:** C_*^{Re}(β) ≥ 1/(√2 sin(π/(2n))) ≥ 0.675β^{−2} − 0.451, n = ⌊3/(2β²)⌋, for all F ∈ H^∞ (Nazarov's two-dimensional system). Hence no argument that proves the real-part form (every real-sign maximization) can beat β^{−2}, and B3 is optimal up to the constant for what it proves | [proved] (elementary) | §7, Prop. B.10 |
| B11 | Modulus form: lower bound still 1.144/β (paper Prop. 1.7(a)), so κ ∈ [1, 2]. Local certificates (one-coordinate phase or sign comparisons + test-function bounds) give at most r_j ≥ a_j‖ψ_j‖₂², which is ≍ a_jβ² on Nazarov's system [proved]; κ < 2 needs a non-local estimate such as (ME_γ) | [open] | §7 |
| B12 | Numerics: Lemma B.1 on 11 adversarial inputs × 3 functionals (max ratio to the bound 0.16); full pipeline on 5 families, all sign patterns (every inequality of the chain holds, final ratio ≥ 1.97 against a prediction ≥ 1); check of B.10 | [numerical] | §8 |

Constants (`code_B/constants_B.py`, output `code_B/constants_B_out.txt`): for α = ¾,
m_α = 2.622058, p_α(1) = 0.830896, q_α(1) = 0.452482, A₁ = 1.105016, B₁ = 19.916860, ∫ = 11.943737, **σ_α = 13.337543**,
s_opt = √(2σ_α) = 5.164793, **C = 2m_α√(2σ_α) = 27.0848**.

---------------------------------------------------------------------------------------------------------------------

## §1. What is reused, and for which functionals

**Standing assumptions (G) on Φ.** Φ(z) = φ(|z|), Φ ∈ C²(ℝ²), φ(0) = φ'(0) = 0, ω := φ'' is continuous, nonincreasing on
[0,∞), 0 < ω ≤ 1, and M_φ := ∫_0^∞ ω(r) dr < ∞.

**Lemma 1.1 (consequences of (G)).** [proved]
- (G1) ∇Φ(z) = φ'(|z|) z/|z| (= 0 at 0), so |∇Φ(z)| = φ'(|z|) < M_φ, and φ' is increasing.
- (G2) ω(|z|) I ≤ ∇²Φ(z) ≤ I.
- (G3) 0 ≤ Φ(z) ≤ |z|²/2; |Φ(z) − Φ(w)| ≤ M_φ|z − w|.
- (G4) D_Φ(z',z) := Φ(z') − Φ(z) − Re(∇Φ(z)\overline{(z'−z)}) ≥ ½|z' − z|² ω((|z|² + |z'|²)^{1/2}).
- (G5) φ(r) ≥ φ(1) min(r, r²) for r ≥ 0.

*Proof.* (G1): gradient of a radial function; φ' = ∫_0^r ω ∈ (0, M_φ). (G2): the eigenvalues are φ''(r) = ω(r) (radial) and
φ'(r)/r = r^{−1}∫_0^r ω (tangential), and r^{−1}∫_0^r ω ∈ [ω(r), 1] because ω is nonincreasing and ≤ 1; at z = 0 the Hessian is
the identity. (G3): Taylor at 0 with ∇²Φ ≤ I; Lipschitz from (G1). (G4): D_Φ(z',z) = ∫_0^1(1−t)∇²Φ(z_t)[z'−z,z'−z]dt with
z_t = (1−t)z + tz', |z_t|² ≤ (1−t)|z|² + t|z'|² ≤ |z|² + |z'|², and ω nonincreasing. (G5): φ(r)/r² = ∫_0^1(1−t)ω(rt)dt is
nonincreasing, and φ(r)/r is nondecreasing (φ convex, φ(0) = 0); evaluate at r = 1. ∎

**What carries over from the paper verbatim** (with π/2 replaced by M_φ and the weight 1 + V² by 1/ω(V)): for g ∈ L² put
I(g) = ∫Φ(g) dm. Then
- paper Lemma 3.2: 0 ≤ I(g) ≤ ½‖g‖², I convex, M_φ-Lipschitz in L¹, Gâteaux differentiable with derivative Re⟨∇Φ(g),h⟩
  (difference quotients dominated by M_φ|h|), and Br(g',g) := I(g') − I(g) − Re⟨∇Φ(g), g'−g⟩ = ∫D_Φ(g',g) dm
  ≥ ½∫|g'−g|² ω(V) dm with V = (|g|²+|g'|²)^{1/2}; moreover I(g) ≤ ½ ⟹ ∫min(|g|,|g|²) ≤ 1/(2φ(1)) (by (G5));
- paper Lemma 4.2 (λ > 0): J_f(k) = I(f+k) + (λ/2)‖k‖² has a unique minimizer k = k_λ(f) ∈ K; with g = f + k, G = ∇Φ(g):
  F_λ := G + λk ∈ H², I(g) ≤ Ψ_λ(f) := J_f(k) ≤ ½‖f‖², |G| < M_φ, ‖P_−G‖ = λ‖k‖ ≤ √λ‖f‖;
- paper Lemma 4.3 (splitting identity), Lemma 4.4 (sign maximization: 2a_j ε̄_j Re⟨F_λ,ψ_j⟩ ≥ Br(g'_j,g)): unchanged;
- paper Lemma 4.5 (Bregman term tested on H^∞): for g'−g = −tψ + h, h ∈ K, and τ ∈ H^∞ \ {0},
  Br(g',g) ≥ (t²/2)|⟨τ,ψ⟩|² / ∫|τ|²ω(V)^{−1} dm (same Cauchy–Schwarz proof; the integral is finite since ω(V)^{−1} ≤ 1 + V²/s²
  in the cases below);
- paper Lemma 4.6(ii) (outer test function): τ = ν_ψO with O outer, |O| = min(1, Y/V): |⟨τ,ψ⟩| ≥ ‖ψ‖_* − ‖1−O‖₂‖ψ‖₂ and
  ‖1 − O‖₂² ≤ 2∫log⁺(V/Y) dm (does not involve Φ);
- paper §4.8 (λ → 0) and Lemma 4.9 (countable systems): unchanged, with π/2 replaced by M_φ.

Each of these proofs uses only (G1)–(G5) and the orthogonality H² ⊥ K; I re-read each of them for this purpose.

**The functionals used here.** For ½ < α < 1 and s > 0 let ω_{α,s}(r) := (1 + r²/s²)^{−α} and φ_{α,s}(r) := ∫_0^r∫_0^t ω_{α,s}.
In normalized form (s = 1): p_α(x) := ∫_0^x (1+t²)^{−α}dt = x·₂F₁(½, α; 3/2; −x²), q_α(x) := ∫_0^x p_α,
m_α := p_α(∞) = (√π/2)Γ(α − ½)/Γ(α). Then φ_{α,s}(r) = s²q_α(r/s), φ'_{α,s}(r) = s p_α(r/s), M_φ = s m_α.
(G) holds: ω_{α,s} is an even real-analytic function of r with ω(0) = 1, so φ_{α,s} is even and real-analytic and
Φ_{α,s}(z) = φ_{α,s}(|z|) is C^∞ on ℝ² (a real-analytic even function of r is a real-analytic function of r² near 0, and |z| is
smooth away from 0); ω is decreasing and ≤ 1; M_φ < ∞ because α > ½. Finally
  Ψ_α(x) := (1 + x²)^α − 1 = ω_{α,1}(x)^{−1} − 1,  so  ω_{α,s}(V)^{−1} = 1 + Ψ_α(V/s).
(For α = 1 this is the paper's functional with s = 1: p = arctan, m = π/2; α = 1 is excluded below only because the weight
(1+V²)¹ is not integrable against weak-L² tails — see Remark B.6.)

---------------------------------------------------------------------------------------------------------------------

## §2. Idea in one paragraph

The paper's key estimate (Lemma 4.8) uses only I(g) ≤ ½ about the minimizers, i.e. an L¹-type bound, and the paper's
Remark 9.2 shows that with this information alone the exponent 4 is optimal up to log². The Euler–Lagrange equation of the
partial minimization contains much more: it says that g − f is anti-analytic while ∇Φ(g) is (up to λk) analytic. Testing it
against the analytic function F_λ(O − 1), where O is the outer function with |O| = min(1, R/|g|), compares the first-order
decrease of ∫Φ* obtained by shrinking the dual variable G = ∇Φ(g) by the factor O (large, because ∇Φ*(G) = g is large where
|g| > R) with the first-order loss in Re⟨f, G⟩ (small, ≤ M_φ‖f‖‖1−O‖₂, because O is close to 1 in L²). The outcome is a
weak-L² tail bound X_R(|g|) ≲ 1/R (Lemma B.1). With the paper's weight 1 + V² this still leaves a log (Remark B.6); with
the weight (1 + V²/s²)^α, α < 1, belonging to a functional whose gradient is still bounded (α > ½), the weight is integrable
against weak-L² tails and the norming function alone (plus an outer cutoff far out, only to pass to the limit λ → 0) gives a
Bregman bound of order β², i.e. the same order as in Nazarov's real theorem.

---------------------------------------------------------------------------------------------------------------------

## §3. The a priori estimate

**Lemma B.1 (weak-L² tails of the partial minimizers).** [proved] Let Φ satisfy (G), λ > 0, f ∈ H², k = k_λ(f), g = f + k,
G = ∇Φ(g), F_λ = G + λk ∈ H² (paper Lemma 4.2). Then:
(a) for every O ∈ H^∞ with ‖O‖_∞ ≤ 1,
  ∫|g|φ'(|g|)(1 − Re O) dm + λ∫|k|²(1 − Re O) dm ≤ M_φ‖f‖₂‖1 − O‖₂ + 4√λ‖f‖₂²;
(b) for every R > 0, X_R := X_R(|g|) = ∫(|g| − R)_+ dm satisfies
  φ'(R) X_R ≤ M_φ‖f‖₂ (2X_R/R)^{1/2} + 4√λ‖f‖₂²,  hence  X_R ≤ 2M_φ²‖f‖₂²/(φ'(R)² R) + 8√λ‖f‖₂²/φ'(R).

*Proof.* (a) Let H := F_λ(O − 1). Since F_λ ∈ H² and O − 1 ∈ H^∞, H ∈ H². Since k ∈ K ⊥ H², ⟨k,H⟩ = 0, i.e.
  ⟨g, H⟩ = ⟨f, H⟩.   (3.1)
Expand the left side with F_λ = G + λk and g = f + k:
  ⟨g, H⟩ = ∫ g\bar G (\bar O − 1) dm + λ∫ f\bar k(\bar O − 1) dm + λ∫|k|²(\bar O − 1) dm.
By (G1), g\bar G = |g|φ'(|g|) ≥ 0. Taking real parts in (3.1),
  ∫|g|φ'(|g|)(1 − Re O) + λ∫|k|²(1 − Re O) = λ Re∫ f\bar k(\bar O − 1) − Re⟨f, H⟩.
Both terms on the left are nonnegative because Re O ≤ |O| ≤ 1. On the right, |O − 1| ≤ 2 gives
|λ∫f\bar k(\bar O−1)| ≤ 2λ‖f‖‖k‖, and
  |⟨f,H⟩| ≤ |⟨f, G(O−1)⟩| + λ|⟨f, k(O−1)⟩| ≤ ‖f‖‖G‖_∞‖O − 1‖₂ + 2λ‖f‖‖k‖ ≤ M_φ‖f‖‖O−1‖₂ + 2λ‖f‖‖k‖.
Finally λ‖k‖ ≤ √λ‖f‖, because (λ/2)‖k‖² ≤ J_f(k) ≤ J_f(0) = I(f) ≤ ½‖f‖² by (G3). This gives (a).

(b) Since |g| ∈ L¹, log⁺(|g|/R) ∈ L¹, so the outer function O with |O| = min(1, R/|g|) a.e. exists, ‖O‖_∞ ≤ 1 and
O(0) = exp(−∫log⁺(|g|/R)) > 0 (paper (F1)). Since Re O ≤ |O|, 1 − Re O ≥ (1 − R/|g|)_+, so by (G1) (φ' increasing)
  ∫|g|φ'(|g|)(1 − Re O) ≥ ∫φ'(|g|)(|g| − R)_+ ≥ φ'(R) X_R.
Also ‖1 − O‖₂² = 1 − 2O(0) + ‖O‖₂² ≤ 2(1 − O(0)) ≤ 2∫log⁺(|g|/R) ≤ 2∫(|g|/R − 1)_+ = 2X_R/R, using 1 − e^{−x} ≤ x and
log y ≤ y − 1. Insert into (a) and drop the λ∫|k|² term: φ'(R)X_R ≤ b√X_R + c with b = M_φ‖f‖(2/R)^{1/2},
c = 4√λ‖f‖². Then √X_R ≤ (b + (b² + 4φ'(R)c)^{1/2})/(2φ'(R)), and (x+y)² ≤ 2x² + 2y² gives
X_R ≤ (4b² + 8φ'(R)c)/(4φ'(R)²) = b²/φ'(R)² + 2c/φ'(R). ∎

*Remarks on Lemma B.1.*
- (a) is the Euler–Lagrange equation of the partial minimization tested against the analytic function F_λ(O − 1); in the dual
  picture it is the first-order condition of the maximization of Re⟨f,G⟩ − ∫Φ*(G) over analytic G, in the direction
  δG = −G(1 − O). The only properties of O used are O ∈ H^∞ and ‖O‖_∞ ≤ 1; the only property of f used is ‖f‖₂.
- For the paper's functional (φ' = arctan, M_φ = π/2): X_R ≤ π²‖f‖²/(2 arctan²(R) R) + 8√λ‖f‖²/arctan R; in particular
  X_R ≤ 8‖f‖²/R + o(1) for R ≥ 1 and X_R ≤ (2 + o_R(1))‖f‖²/R as R → ∞.
- Consequence: m{|g| > 2R} ≤ X_R/R ≤ 2M_φ²‖f‖²/(φ'(R)²R²) + o_λ(1), a weak-L² bound with a constant independent of f
  (only ‖f‖₂ enters). The information used in the paper (I(g) ≤ ½) gives only m{|g| > R} ≲ 1/R.
- The bound is sharp in shape: §8.1 shows tails with X_R ∝ R^{−1.02} (spike inputs) in the accessible range of R.

---------------------------------------------------------------------------------------------------------------------

## §4. The moment bound for Φ_{α,s}

**Corollary B.2.** [proved] Let ½ < α < 1, s > 0, Φ = Φ_{α,s}, ‖f‖₂ ≤ 1, λ > 0, g = f + k_λ(f), v := |g|/s, ε := s^{−2},
Y' ≥ 1. Define (all for s = 1)
  A₁ := 1/(2q_α(1)),  b_α(x) := 2m_α²/(p_α(x)² x),  B₁ := b_α(1),
  σ_α := (2^α − 1)A₁ + (1 − (1−α)2^α) min(A₁, B₁) + ∫_1^∞ Ψ_α''(x) b_α(x) dx.
Then
  ∫ Ψ_α(min(v, Y')) dm ≤ ε(σ_α + e),  e = e(λ, Y') := 8√λ (1 + Ψ_α'(Y'))/p_α(1).

*Proof.* Write N(x) := m{v > x} and X_x := X_x(v).
(i) *The bound from I(g) ≤ ½.* By paper Lemma 4.2(b), ∫s²q_α(v) = I(g) ≤ ½, and q_α(x) ≥ q_α(1)min(x,x²) by (G5). So
  ∫min(v,v²) = ∫_{v≤1}v² + N(1) + X_1 ≤ εA₁.   (4.1)
(ii) *The bound from Lemma B.1.* With R = sx: X_x(v) = X_{sx}(|g|)/s, φ'(sx) = s p_α(x), M_φ = s m_α, so Lemma B.1(b) gives
  X_x ≤ ε b_α(x) + 8ε√λ/p_α(x)  for all x > 0.   (4.2)
(iii) *Layer cake.* Ψ_α(x) = (1+x²)^α − 1 has Ψ_α' (x) = 2αx(1+x²)^{α−1} ≥ 0 and
Ψ_α''(x) = 2α(1+x²)^{α−2}(1 + (2α−1)x²) > 0. Since y ↦ (1+y)^α − 1 is concave and vanishes at 0, Ψ_α(x)/x² is
nonincreasing, so Ψ_α(x) ≤ Ψ_α(1)x² = (2^α−1)x² for x ≤ 1. For v > 1, Ψ_α(min(v,Y')) = Ψ_α(1) + ∫_1^{Y'}Ψ_α'(x)1_{x<v}dx;
integrating (Tonelli) and then integrating by parts with X_x = ∫_x^∞N (Lipschitz, X' = −N a.e.):
  ∫_{v>1}Ψ_α(min(v,Y')) = Ψ_α(1)N(1) + ∫_1^{Y'}Ψ_α'N dx = Ψ_α(1)N(1) + Ψ_α'(1)X_1 − Ψ_α'(Y')X_{Y'} + ∫_1^{Y'}Ψ_α''X_x dx.
With Ψ_α(1) = 2^α − 1 and Ψ_α'(1) = α2^α,
  ∫Ψ_α(min(v,Y')) ≤ (2^α − 1)(∫_{v≤1}v² + N(1)) + α2^αX_1 + ∫_1^{Y'}Ψ_α''(x)X_x dx.
(iv) By (4.1), the first two terms are at most (2^α−1)(εA₁ − X_1) + α2^αX_1 = (2^α−1)εA₁ + (1 − (1−α)2^α)X_1, where
0 < 1 − (1−α)2^α ≤ 1 and, by (4.1)–(4.2), X_1 ≤ min(εA₁, εB₁ + 8ε√λ/p_α(1)). In the integral use (4.2), p_α(x) ≥ p_α(1) for
x ≥ 1, Ψ_α'' > 0 and ∫_1^{Y'}Ψ_α'' ≤ Ψ_α'(Y'). Collecting terms gives the claim. ∎

**Numerical values** (`code_B/constants_B.py`, mpmath, 25 digits; quadrature of explicit integrals): see §0. Note B₁ > A₁ for
all α in the table, so min(A₁, B₁) = A₁.

---------------------------------------------------------------------------------------------------------------------

## §5. Main theorem

**Theorem B.3.** [proved — UNAUDITED] Let J be countable, 0 < β ≤ 1, and let ψ_j ∈ H² (j ∈ J) satisfy (B_ℝ) and (N_β).
Let ½ < α < 1 and s > 0. For every family (a_j) of positive numbers with Σa_j² = 1 there is F ∈ H^∞ with
  ‖F‖_∞ ≤ s m_α (1 + 2σ_α/s²) β^{−2}  and  |Re⟨F,ψ_j⟩| ≥ a_j for every j.
With s = √(2σ_α) the bound is 2m_α√(2σ_α) β^{−2}; for α = ¾ this is 27.09 β^{−2}, and the best α on a grid,
α = 0.8407, gives 24.19 β^{−2}. Hence **C_*(β) ≤ 27.1 β^{−2}** (and ≤ 24.2 β^{−2}), so the exponent κ of 1/β satisfies
1 ≤ κ ≤ 2.

The proof uses only: (H1) ‖Σ_jε_ja_jψ_j‖₂ ≤ 1 for all signs, (H2) ‖ψ_j‖₂ ≤ 1, (H3) ‖ψ_j‖_* ≥ β.

**Lemma B.4 (new key estimate; replaces paper Lemma 4.8).** Let ½ < α < 1, s > 0, Φ = Φ_{α,s}, θ ∈ (0,1), b₀ ∈ (0,1].
Put Y := max(√2 s, 8m_α/(p_α(1)θb₀)) and λ₀ := (3θ²b₀² s p_α(1) Y/(128√2))². Let λ ∈ (0, λ₀], let f, ψ ∈ H², t ∈ ℝ,
f' := f − tψ, with ‖f‖₂ ≤ 1, ‖f'‖₂ ≤ 1, ‖ψ‖₂ ≤ 1 and b := ‖ψ‖_* ≥ b₀, and let g = f + k_λ(f), g' = f' + k_λ(f'). Then
  Br(g', g) ≥ (t²/2)(1 − θ)² b² / (1 + 2s^{−2}(σ_α + e(λ, Y/s))).

*Proof.* We have g' − g = −tψ + h with h = k_λ(f') − k_λ(f) ∈ K. Let u₁ = |g|, u₂ = |g'|, V = (u₁² + u₂²)^{1/2}, let O be the
outer function with |O| = min(1, Y/V) (it exists: log⁺(V/Y) ≤ V/Y ∈ L¹), and τ := ν_ψO ∈ H^∞.

*Defect of O.* By paper Lemma 4.6(ii), ‖1 − O‖₂² ≤ 2∫log⁺(V/Y). Since V ≤ √2 max(u₁,u₂) and log⁺y ≤ (y − 1)_+,
log⁺(V/Y) ≤ Σ_i (√2u_i/Y − 1)_+, and ∫(√2u_i/Y − 1)_+ = (√2/Y)X_{Y/√2}(u_i). Lemma B.1(b) applies to g and to g' (each is the
λ-minimizer for a function of norm ≤ 1) with R = Y/√2 ≥ s, and φ'(Y/√2) ≥ φ'(s) = s p_α(1), M_φ = s m_α:
  X_{Y/√2}(u_i) ≤ 2√2 m_α²/(p_α(1)² Y) + 8√λ/(s p_α(1)).
Hence ‖1 − O‖₂² ≤ 16m_α²/(p_α(1)²Y²) + 32√2√λ/(s p_α(1) Y) ≤ θ²b₀²/4 + 3θ²b₀²/4 = θ²b₀², by the choice of Y and λ ≤ λ₀.
So |⟨τ,ψ⟩| ≥ b − ‖1−O‖₂‖ψ‖₂ ≥ b − θb₀ ≥ (1−θ)b > 0.

*Weight.* Pointwise, |τ|²ω_{α,s}(V)^{−1} ≤ 1 + Ψ_α(min(V,Y)/s): if V ≤ Y use |τ| ≤ 1; if V > Y use |τ|² ≤ Y²/V² and the fact
that x ↦ (1 + x²/s²)^α x^{−2} = (x^{−2/α} + s^{−2}x^{2−2/α})^α is nonincreasing (both exponents are negative since α < 1).
Next, y ↦ (1+y)^α − 1 is concave, increasing and vanishes at 0, hence subadditive, and
min(V,Y)² ≤ min(u₁,Y)² + min(u₂,Y)²; so Ψ_α(min(V,Y)/s) ≤ Ψ_α(min(u₁,Y)/s) + Ψ_α(min(u₂,Y)/s). By Corollary B.2 applied to g
and to g' (with Y' = Y/s ≥ √2 ≥ 1),
  ∫|τ|²ω_{α,s}(V)^{−1} dm ≤ 1 + 2s^{−2}(σ_α + e(λ, Y/s)).
*Conclusion.* Paper Lemma 4.5 (general form, §1): Br(g',g) ≥ (t²/2)|⟨τ,ψ⟩|²/∫|τ|²ω(V)^{−1}. ∎

**Proof of Theorem B.3.** *Finite J = {1,…,n}.* Fix θ ∈ (0,1), apply Lemma B.4 with b₀ = β, and let λ ∈ (0, λ₀]. Let ε̄, f,
f'_j, g, g'_j, F_λ be as in paper Lemma 4.4 for Φ = Φ_{α,s}; ‖f‖₂, ‖f'_j‖₂ ≤ 1 by (H1), ‖ψ_j‖₂ ≤ 1 by (H2), and
b_j := ‖ψ_j‖_* ≥ β by (H3). Lemma B.4 with ψ = ψ_j, t = 2ε̄_ja_j gives Br(g'_j,g) ≥ 2a_j²(1−θ)²b_j²/D_λ, where
D_λ := 1 + 2s^{−2}(σ_α + e(λ,Y/s)). By paper Lemma 4.4,
  ε̄_j Re⟨F_λ,ψ_j⟩ ≥ a_j(1−θ)² b_j² / D_λ   (1 ≤ j ≤ n).
Let λ_i → 0 (λ_i ≤ λ₀). As in paper §4.8 (with π/2 replaced by M_φ = s m_α): G_i = ∇Φ(g) satisfies |G_i| ≤ s m_α,
⟨G_i,ψ_j⟩ = ⟨F_{λ_i},ψ_j⟩, ‖P_−G_i‖₂ ≤ √λ_i, and a subsequence converges weakly in L² to F* ∈ H^∞ with ‖F*‖_∞ ≤ s m_α. Since
e(λ_i, Y/s) → 0, |Re⟨F*,ψ_j⟩| ≥ a_j(1−θ)²b_j²/(1 + 2σ_α/s²) ≥ a_j(1−θ)²β²/(1 + 2σ_α/s²). Put
F_θ := (1 + 2σ_α/s²)(1−θ)^{−2}β^{−2}F*.
*Countable J.* The bound for F_θ does not depend on n, so paper Lemma 4.9 gives F_θ for countable J with
‖F_θ‖_∞ ≤ s m_α(1 + 2σ_α/s²)(1−θ)^{−2}β^{−2} and |Re⟨F_θ,ψ_j⟩| ≥ a_j for all j.
*θ → 0.* By paper (F2), a subsequence of F_θ (θ = 1/i) converges weakly in L² to some F with ‖F‖_∞ ≤ s m_α(1+2σ_α/s²)β^{−2},
and Re⟨F,ψ_j⟩ is the limit of Re⟨F_θ,ψ_j⟩, so |Re⟨F,ψ_j⟩| ≥ a_j for every j. ∎

*Where each hypothesis enters.* (B_ℝ) gives ‖f‖, ‖f'_j‖, ‖ψ_j‖ ≤ 1, used in I(g) ≤ ½ (Cor. B.2(i)), in Lemma B.1 (through
‖f‖₂ only) and in the defect bound. (N_β) is used only through b_j ≥ β. Positivity of a_j is not used.

---------------------------------------------------------------------------------------------------------------------

## §6. Consequences and side results

**Corollary B.4 (non-uniform version; replaces paper Theorem 1.6).** [proved — UNAUDITED] Let J be countable, let ψ_j ∈ H²
satisfy (B_ℝ), let a_j ≥ 0 with Σa_j² ≤ 1, ½ < α < 1 and s > 0. There is F ∈ H^∞ with ‖F‖_∞ ≤ s m_α and
  |Re⟨F,ψ_j⟩| ≥ a_j‖ψ_j‖_*² / (1 + 2σ_α/s²)  for every j.
For α = ¾ and s = √(2σ_α): ‖F‖_∞ ≤ m_α√(2σ_α) = 13.543 and |Re⟨F,ψ_j⟩| ≥ a_j‖ψ_j‖_*²/2 (paper: π/2 and a_j‖ψ_j‖_*⁴/K₀).

*Proof.* Finite J: there is nothing to prove for a j with a_j = 0 or ‖ψ_j‖_* = 0. Fix θ ∈ (0,1). For each other j apply
Lemma B.4 with b₀ := ‖ψ_j‖_* (≤ ‖ψ_j‖₂ ≤ 1); this gives Y_j and λ₀(j), and we take λ ≤ min_j λ₀(j). The finite case of the
proof of Theorem B.3 gives ε̄_jRe⟨F_λ,ψ_j⟩ ≥ a_j(1−θ)²‖ψ_j‖_*²/D_λ(j), where D_λ(j) = 1 + 2s^{−2}(σ_α + e(λ, Y_j/s)) tends to
1 + 2σ_α/s² as λ → 0 (finitely many j). (H1) holds because Σa_j² ≤ 1. Let λ → 0 and then θ → 0 as there. Countable J: the
lower bounds c_j = a_j‖ψ_j‖_*²/(1 + 2σ_α/s²) and the bound s m_α do not depend on the finite subsystem, so paper Lemma 4.9
applies as in the paper's derivation of Theorem 1.6. ∎

**Corollary B.5 (disc algebra).** [proved — UNAUDITED] Under the hypotheses of Theorem B.3 the following holds for every
C > s m_α(1 + 2σ_α/s²)β^{−2}, in particular every C > 27.09β^{−2} (α = ¾) or C > 24.19β^{−2} (α = 0.8407): for every (a_j)
with Σa_j² = 1 there is F ∈ A with ‖F‖_∞ ≤ C and |Re⟨F,ψ_j⟩| ≥ a_j for all j.

*Proof.* Use the paper's proof of Theorem 5.1 with three changes. Write θ_w for the paper's weight exponent θ ∈ (0,½) and θ
for the parameter of Lemma B.4.
(1) Replace π/2 by M_φ = s m_α throughout: the Lipschitz constant of I and Ψ_λ, and the bounds for |G^{(k)}| and ‖H‖_∞.
(2) In Step 2, replace Lemma 4.8 by Lemma B.4 with b₀ := (1−η)β; then Y and λ₀ depend only on α, s, θ and (1−η)β, not on
j or k. For λ ≤ λ₀ and k ≥ k(j), Lemma B.4 applies to D_{r_k}f, D_{r_k}f'_j and ψ = D_{r_k}ψ_j: D_{r_k} is a contraction of
H², so all three have norm ≤ 1, and ‖D_{r_k}ψ_j‖_* ≥ (1−η)β. This gives
Br(g'^{(k)}_j, g^{(k)}) ≥ 2ã_j²(1−θ)²(1−η)²β²/D_λ with D_λ = 1 + 2s^{−2}(σ_α + e(λ,Y/s)), so the paper's (5.2) becomes
  ε̄_jRe⟨H_λ,ψ_j⟩ ≥ (1−2θ_w)^{1/2}(1−θ)²(1−η)²β² a_j / D_λ.
(3) In Step 3, take λ_i := min(1/i, λ₀). Then D_{λ_i} → 1 + 2σ_α/s², H ∈ A with ‖H‖_∞ ≤ s m_α, and
|Re⟨H,ψ_j⟩| ≥ (1−2θ_w)^{1/2}(1−θ)²(1−η)²β²a_j/(1 + 2σ_α/s²).
Rescale H and choose θ_w, θ, η small enough for the given C. ∎

**Remark B.6 (the paper's functional plus Lemma B.1: a logarithmic loss).** [proved — UNAUDITED; superseded by B3]
For φ' = arctan, Lemma B.1 gives X_x ≤ 8/x + 32√λ/π for x ≥ 1, since arctan x ≥ π/4. In the paper's Lemma 4.8, take the
cutoff R := 16/β in the outer test function. Then:
(i) ‖1−O‖₂² ≤ 2Σ_i(√2/R)X_{R/√2}(u_i) ≤ 64/R² + o_λ(1), so ‖1−O‖₂ ≤ β/2 + o_λ(1);
(ii) |τ|²(1+V²) ≤ 1 + min(V,R)² ≤ 1 + Σ_i min(u_i,R)², and the layer-cake computation of §4 gives
  ∫min(u,R)² ≤ [∫_{u≤1}u² + N(1) + X_1] + X_1 + 2∫_1^R X_x dx ≤ c₂ + 16 + 16 log R + o_λ(1).
Hence Br ≥ (t²/2)(b/2)²/(1 + 2c₂ + 32 + 32 log(16/β)) − o_λ(1). The rest of the proof gives
  C_*(β) ≤ 2π(33 + 2c₂ + 32 log(16/β))β^{−2} ≤ (222 + 202 log(16/β))β^{−2}.
So Lemma B.1 alone gives exponent 2 up to a logarithm with the paper's functional. The logarithm is genuine for this route:
when X_x ≍ 1/x, ∫min(u,R)² ≍ log R. This is the reason for α < 1.

**Remark B.7 (rescaling alone).** [sketch; superseded by B3, not used] With Φ_s(z) = s²Φ(z/s) and only the paper's
information I ≤ ½, optimizing s gives a bound of order β^{−5/2} (about 23.8β^{−5/2} for β ≲ 0.83). The details are omitted
because Theorem B.3 is better.

**Remark B.8 (the extremal weight of the paper's Remark 9.2 cannot come from minimizers).** [proved] In Remark 9.2,
u = H1_E with m(E) = ℓ and ℓφ(H) = ½, so H ≥ 1/(πℓ) and X_R(u) = ℓ(H − R)_+ ≥ 1/π − Rℓ. Suppose u = |g| for a paper
minimizer g = f + k_λ(f) with ‖f‖₂ ≤ 1. Then Lemma B.1(b) at R = 20 gives
X_20(u) ≤ π²/(40 arctan²20) + 8√λ/arctan 20 ≤ 0.10668 + 5.261√λ.
For ℓ ≤ 0.0105 and λ ≤ 9·10^{−8} this contradicts X_20(u) ≥ 1/π − 0.21 = 0.10831. Remark 9.2 needs ℓ → 0, so its
configuration (u₁ = u₂ = u) is excluded in the regime it is about. This is the "more information about the minimizers"
that Remark 9.2 asks for.

**Remark B.9 (the hypothesis of the paper's Remark 9.3).** [open; not needed] The uniform bound ‖g‖₂² + ‖g'_j‖₂² ≤ S is
neither proved nor disproved. Lemma B.1 is a weak-L² bound and gives only ∫min(|g|,R)² ≤ C log R. In §8.1 the tails behave
like X_R ∝ R^{−1.02} over the accessible range of R, but ‖g‖₂ ≤ 1.2 in every tested case [numerical, inconclusive].
Theorem B.3 obtains the conclusion of Remark 9.3 (order β^{−2}) unconditionally, by changing the functional.

---------------------------------------------------------------------------------------------------------------------

## §7. Limits: the real-part form is exactly of order β^{−2}

Let C_*^{Re}(β) be defined as C_*(β) (paper, before Prop. 1.7), with |Re⟨F,ψ_j⟩| ≥ a_j in place of |⟨F,ψ_j⟩| ≥ a_j. Then
C_*(β) ≤ C_*^{Re}(β). Theorem B.3 proves the real-part form. So does every argument based on maximization over real signs:
Nazarov's, the paper's Theorems 4.1 and 5.1, and Theorem B.3.

**Proposition B.10.** [proved] Let 0 < β ≤ √3/2 and n := ⌊3/(2β²)⌋ (so n ≥ 2). Then
  C_*^{Re}(β) ≥ 1/(√2 sin(π/(2n))) ≥ √2n/π ≥ (3/(√2π))β^{−2} − √2/π = 0.6752β^{−2} − 0.4502.
Together with Theorem B.3, 0.675β^{−2} − 0.451 ≤ C_*^{Re}(β) ≤ 27.09β^{−2}. **So the real-part form has exponent exactly 2.**
The upper bound is UNAUDITED.

*Proof.* Take the system of the paper's Prop. 1.7(b): ψ_j = (2/n)^{1/2}(cos α_j + z sin α_j), α_j = πj/n, 1 ≤ j ≤ n, and
let a_j = n^{−1/2}.
*(B_ℝ).* Let e_j = (cos α_j, sin α_j) ∈ ℝ². Since Σ_j cos 2α_j = Σ_j sin 2α_j = 0 (n ≥ 2), Σ_j e_je_j^T = (n/2)I. So for
real c, ‖Σc_jψ_j‖₂² = (2/n)|Σc_je_j|² ≤ (2/n)(n/2)|c|² = |c|².
*(N_β).* For x ∈ [0,1) and σ₁, σ₂ ∈ {±1}, the Möbius function h(z) = σ₁(x + σ₁σ₂z)/(1 + xσ₁σ₂z) has ‖h‖_∞ = 1,
h(0) = σ₁x and h'(0) = σ₂(1 − x²). Since ψ_j has real Taylor coefficients, ⟨h,ψ_j⟩ = (2/n)^{1/2}(h(0)cos α_j +
h'(0)sin α_j). Choosing the signs gives ‖ψ_j‖_* ≥ (2/n)^{1/2} sup_{0≤x<1}(x|cos α_j| + (1−x²)|sin α_j|).
- If |sin α| ≥ |cos α|/2, take x = |cos α|/(2|sin α|), or let x ↑ 1 if this equals 1. The value is (3/4)u + 1/(4u) ≥ √3/2,
  where u = |sin α|.
- Otherwise cos²α > 4/5, and x ↑ 1 gives |cos α| > 2/√5 > √3/2.
So ‖ψ_j‖_* ≥ (3/(2n))^{1/2} ≥ β.
*Lower bound.* Let F ∈ H^∞ with |Re⟨F,ψ_j⟩| ≥ n^{−1/2} for all j, and write (Re F̂(0), Re F̂(1)) = ρ(cos ϑ, sin ϑ). Then
Re⟨F,ψ_j⟩ = (2/n)^{1/2}ρ cos(α_j − ϑ). The α_j are spaced π/n apart modulo π, so some α_j lies within π/(2n) of ϑ + π/2
modulo π, and for it |cos(α_j − ϑ)| ≤ sin(π/(2n)). Hence ρ ≥ 1/(√2 sin(π/(2n))), and
‖F‖_∞ ≥ ‖F‖₂ ≥ (|F̂(0)|² + |F̂(1)|²)^{1/2} ≥ ρ. Finally use sin x ≤ x and n ≥ 3/(2β²) − 1. ∎

`code_B/lower_re_B.py` confirms that min_α d(α) = √3/2 and that ρ_min = 1/(√2 sin(π/(2n))) exactly, with
ρ_min·(3/(2n)) → 0.67524. This is the computation in the paper's Prop. 1.7(b), which is stated for the modulus and for F in
span{1,z} with real coefficients. The only new point is that the real-part form needs no restriction on F, because
Re⟨F,ψ_j⟩ depends only on (Re F̂(0), Re F̂(1)).

**Consequences.**

(a) [proved] No argument that proves the real-part form gives an order better than β^{−2}. This covers every variant of
real sign maximization, with any functional, any test functions and any a priori estimates. **So Theorem B.3 is optimal, up
to the constant, for what it proves.** The question of the exponent is now exactly the question for the modulus form.

(b) [proved] For the modulus form, an improvement must produce genuinely complex solutions. On the system of B.10, every F
with ‖F‖_∞ < √2n/π has some j with |Re⟨F,ψ_j⟩| < a_j. Yet F = (1+iz)/√2 solves the modulus problem with ‖F‖_∞ = √2
(paper Prop. 1.7(b)).

(c) [proved, except the last sentence] Local certificates are quadratic. Consider the method with complex phases
ε ∈ 𝕋^n: maximize Ψ_λ(f_ε) with f_ε = Σε_ja_jψ_j; by (B_ℝ), ‖f_ε‖₂ ≤ √2. Fix j and compare with ε_j ↦ ηε_j for η ∈ 𝕋.
Write w := ε̄_j⟨F_λ,ψ_j⟩ and t = a_j(1−η)ε_j. The splitting identity (paper Lemma 4.3) and maximality give
a_j Re((1−η̄)w) ≥ Br(g_η, g) ≥ 0 for every η. Letting η → 1 from both sides gives Im w = 0; then η = −1 gives w =: r_j ≥ 0.
The weighted Cauchy–Schwarz argument of paper Lemma 4.5, which also works for complex t, gives Br(g_η,g) ≥ (|t|²/2)Q_ω(ψ_j,V_η)
with Q_ω(ψ,V) := sup_{τ∈H^∞}|⟨τ,ψ⟩|²/∫|τ|²ω(V)^{−1}. Together these give r_j ≥ a_jQ_ω(ψ_j,V_η). Since ω ≤ 1, Cauchy–Schwarz gives
**Q_ω(ψ,V) ≤ ‖P_+ψ‖₂² ≤ ‖ψ‖₂².**
On the system of B.10, ‖ψ_j‖₂² = 2/n ≤ (4/3)·(3/(2n)), which is ≍ β² when β is taken as (3/(2n))^{1/2}. So certificates of
this kind (one-coordinate comparisons plus a test-function bound for the Bregman or Hessian term) prove at most r_j ≳ a_jβ²,
and with ‖F‖_∞ ≤ M_φ at best C ≍ β^{−2}.
The complex-phase maximizer itself is good on this system [heuristic, not computed]: for large s, Ψ_λ ≈ ½‖·‖² on these
small inputs, the maximizing phases are ε_j ∝ e^{∓iα_j}, f = (1 ∓ iz)/√2, and r_j ≈ a_j.

**The precise missing estimate.** [open] An exponent γ < 2 for the modulus form needs a *non-local* lower bound for the
coefficients of a selected bounded analytic function. For example, consider the scale-invariant estimate for the
complex-phase maximizer (λ → 0)
  (ME_γ)  |⟨F,ψ_j⟩| ≥ c a_j‖ψ_j‖_*^γ ‖F‖_∞  for every j,
which would give C_*(β) ≤ c^{−1}β^{−γ}. Its status on the known cases:
- On the two extremal examples, (ME_γ) holds with γ = 1. For ψ = β·1, ⟨G,ψ⟩ = βφ'(β) = β‖G‖_∞. On the system of B.10 with
  complex phases it holds even with γ = 0 (heuristic above).
- For real signs it fails for every γ < 2, by B.10.
- The local (Bang-type) certificate cannot give it, by (c).
Proving (ME_γ) for some γ < 2 would be the next step, even only for systems with ‖ψ_j‖₂ ≍ ‖ψ_j‖_*.

**Lower bounds for the modulus form.** [open] Nothing better than the paper's 1.144β^{−1} (Prop. 1.7(a)). By the paper's
Prop. 1.7(c), systems in a fixed span{1,…,z^{k−1}} give at most √k/β, and the two-dimensional block of B.10 is defeated by
phase rotation as in (b). A lower bound of order β^{−κ} with κ > 1 would need infinitely many blocks for which H^∞ cannot
rotate phases cheaply and simultaneously; I have no candidate [heuristic]. So 1 ≤ κ ≤ 2 for C_*(β), and κ_Re = 2.

---------------------------------------------------------------------------------------------------------------------

## §8. Numerics (evidence only; single-threaded, files < 1 MB)

**§8.1 Lemma B.1** (`code_B/apriori_B.py`; outputs `apriori_B_out_atan.txt`, `apriori_B_out_pow.txt`).
*Setup.* Grid M = 4096 (analytic frequencies 0..M/2), λ = 10^{−6}, L-BFGS-B with an analytic gradient.
*Inputs.* 11 adversarial inputs with ‖f‖₂ = 1: Szegő kernels (r up to 0.995), P₊ of spikes of width 2–32, multiscale kernels
and spikes with phases, and a random degree-40 polynomial.
*Functionals.* arctan; (α,s) = (¾,1); (¾,5.165).
*Results.*
- max_R X_R / (bound of Lemma B.1(b)) = 0.163 (arctan; P₊ spike of width 2), 0.106 (s = 1) and 0.042 (s = 5.165);
- the tail slope is X_R ∝ R^{−1.02} for spikes;
- the Euler–Lagrange residual is ≤ 6·10^{−8}.
So the bound holds with a margin of at least 6, and its 1/R shape is attained.

**§8.2 Full pipeline** (`code_B/pipeline_B.py`, output `pipeline_B_out.txt`; about 4 minutes on one core).
*Setup.* M = 512, λ = 10^{−4}, n = 6, all 64 sign patterns, α = ¾, s ∈ {1, 5.165}. Discrete dual norms by CLARABEL; the
test function of Lemma B.4 is projected onto the analytic frequencies, with the outer cutoff at ¾ of max V.
*Families.* Random degree-12 polynomials, nearby Szegő kernels, P₊ spikes, Nazarov's system of B.10, and clustered nested
spikes (β = 0.04).
*Results over 18 runs.*
- splitting-identity error ≤ 1.1·10^{−10}; Euler–Lagrange residual ≤ 1.5·10^{−8};
- Bang ratio 2a_jε_jRe⟨F,ψ_j⟩/Br ≥ 1.000, with equality on Nazarov's system;
- Br/(right side of Lemma B.4 with the actual weight) ≥ 1.013;
- ε_jRe⟨G,ψ_j⟩/(a_jb_j²/(1 + 2σ/s²)) ≥ 1.97 (prediction ≥ 1). The minimum occurs on Nazarov's system at s = s_opt, where
  the actual weight integral is ≈ 1 against the bound 1 + 2σ/s² = 2. So the chain is tight there except for the worst-case
  weight bound;
- ∫Ψ(|g|/s)/(σ/s²) ≤ 0.05, so Cor. B.2 is far from tight on these inputs;
- with C_meth := ‖G‖_∞/min_j(|⟨G,ψ_j⟩|/a_j): C_meth·β ∈ [0.42, 1.81] and C_meth·β² ∈ [0.017, 0.92].
On Nazarov's system C_meth = 3.36–3.59 ≥ 2.732 = 1/(√2 sin(π/12)), as B.10 forces at n = 6: real signs give real
coefficients, and the argument of B.10 is valid on the grid.

**§8.3 Proposition B.10** (`code_B/lower_re_B.py`, output `lower_re_B_out.txt`): see §7.

**§8.4 Independent check of the constants** (`code_B/constants_check_B.py`, output `constants_check_B_out.txt`). It uses
scipy quadrature of the defining integrals, with no hypergeometric closed form, and agrees with `constants_B.py` to about
5 digits: for α = ¾, σ = 13.33753 and C = 27.08475 (against 13.337543 and 27.08477); for α = 0.84067, σ = 17.06783 and
C = 24.18130 (against 17.06775 and 24.18133). The rounded-up values 27.09 and 24.19 used above are therefore safe.

---------------------------------------------------------------------------------------------------------------------

## §9. Open problems and what to audit

1. [open] The exponent κ of C_*(β): 1 ≤ κ ≤ 2 (B3 and paper Prop. 1.7(a)). For the real-part form, κ_Re = 2 (B3 and B.10).
2. [open] The missing estimate (ME_γ) of §7, a non-local coefficient bound for complex-phase maximizers. It is the smallest
   statement I can isolate that would give κ < 2.
3. [open] Lower bounds of order β^{−κ}, κ > 1, for the modulus form. These need systems that are not in a fixed
   finite-dimensional polynomial space and that defeat phase rotation.
4. [open; not needed] The uniform L² bound of the paper's Remark 9.3.
5. [open, minor] The constant. 2m_α√(2σ_α) is the value of a variational problem over the profile ω = φ''; only the family
   (1 + r²/s²)^{−α} was tried (best 24.18 at α ≈ 0.8407).
6. **Audit targets, in order of risk:**
   - (i) Lemma B.1(a): the test function F_λ(O − 1) ∈ H² and the identity (3.1);
   - (ii) Lemma B.4: the defect bound with R = Y/√2, the pointwise weight bound for V > Y, and subadditivity;
   - (iii) Corollary B.2: the layer cake and integration by parts, and the role of min(A₁,B₁);
   - (iv) the transfer of paper Lemmas 3.2, 4.2–4.6, 4.9 and §4.8 from arctan to Φ_{α,s} (§1);
   - (v) the constants: an independent recomputation of σ_{3/4} = 13.3375 and m_{3/4} = 2.62206;
   - (vi) the parameter bookkeeping in Corollaries B.4 and B.5;
   - (vii) Proposition B.10 (elementary).
