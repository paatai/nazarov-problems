STATUS (2026-12-08 10:10 UTC): pass 1 IN PROGRESS. §0–§5 written: **C_*(β) ≤ 27.1β^{−2}** (exponent 2), proof complete
but UNAUDITED. Numerics for Lemma B.1 done (§8.1). Still to do: pipeline numerics, lower-bound section, ledger entry.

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
| B1 | **A priori estimate for the partial minimizers:** for g = f + k_λ(f), every O ∈ H^∞ with ‖O‖_∞ ≤ 1 gives ∫\|g\|φ'(\|g\|)(1 − Re O) ≤ M_φ‖f‖₂‖1 − O‖₂ + 4√λ‖f‖₂²; hence X_R(\|g\|) ≤ 2M_φ²‖f‖₂²/(φ'(R)²R) + 8√λ‖f‖₂²/φ'(R) for all R > 0 (weak-L² tails, uniformly as λ → 0) | [proved] | §3, Lemma B.1 |
| B2 | Moment bound for the new functional Φ_{α,s}: ∫Ψ_α(min(\|g\|,Y)/s) ≤ s^{−2}(σ_α + e(λ,Y)), e → 0 as λ → 0 | [proved] | §4, Cor. B.2 |
| B3 | **Main theorem: C_*(β) ≤ s m_α(1 + 2σ_α/s²) β^{−2} for every α ∈ (½,1), s > 0; with α = ¾, s = 5.1648: C_*(β) ≤ 27.09 β^{−2}; with α = 0.8407: C_*(β) ≤ 24.19 β^{−2}.** Real-part form. So the exponent of 1/β is between 1 and 2 | [proved] — UNAUDITED; constants [numerical evaluation of explicit integrals, 25 digits] | §5, Thm. B.3 |
| B4 | Non-uniform version: ‖F‖_∞ ≤ 13.55 and \|Re⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*²/2 for every (B_ℝ) system (no lower bound on ‖ψ_j‖_*) | [proved] — UNAUDITED | §6, Cor. B.4 |
| B5 | Disc algebra: A is large with every C > 27.09 β^{−2} | [proved] — UNAUDITED (the paper's Thm. 5.1 argument with the new key estimate) | §6, Cor. B.5 |
| B6 | The paper's own functional (φ' = arctan) together with Lemma B.1 already gives C_*(β) ≤ (222 + 202 log(16/β))β^{−2} | [proved] — UNAUDITED | §6, Remark B.6 |
| B7 | Rescaling alone (Φ_s(z) = s²Φ(z/s), no Lemma B.1) gives C_*(β) ≲ β^{−5/2} | [proved] (elementary; superseded by B3) | §6, Remark B.7 |
| B8 | The extremal weight of the paper's Remark 9.2 cannot come from minimizers (it violates Lemma B.1) | [proved] | §6, Remark B.8 |
| B9 | Hypothesis of the paper's Remark 9.3 (uniform L² bound on minimizers) | [open], but no longer needed: Lemma B.1 gives the weak-L² version, which suffices with α < 1 | §6 |
| B10 | Limits: the architecture (Bang inequality + test-function bound + ‖∇Φ‖_∞) cannot certify an order better than β^{−2} | [heuristic, with a precise sub-statement proved] | §7 |
| B11 | Lower bound: nothing better than 1.144/β; exponent κ ∈ [1, 2] | [open] | §7 |
| B12 | Numerics: Lemma B.1 on 11 adversarial inputs × 3 functionals (max ratio to the bound 0.16); full pipeline | [numerical] | §8 |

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
