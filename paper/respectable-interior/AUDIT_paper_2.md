# AUDIT_paper_2 — paper/respectable-interior (independent paper audit 2)

Audited version: `main.tex` md5 16aa988f47c4d93b53e6a199ca776408 (819 lines), `main.pdf` md5 d134a56012a6a679c8d7fb8107f1a51a (16 pp.).
Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read). Started 2026-12-07 06:34 UTC.
Sources used: the paper itself (main line re-derived from its definitions and lemmas), BNP TeX `data/src/P045/newestlpap.tex`
(+ v1 PDF `data/pdf/ax_0805.4366.pdf` for page numbers), `STATUS.md`, `code/`, `targets/respectable-interior/AUDIT.md` (verified list only).
Scratch work: `/tmp/audit2_build` (build), `/tmp/audit2_code` (reruns), `/tmp/audit2_scratch` (independent checks).

Progress log (UTC): 06:40 derivations D1–D2 below written into this file (before reading main.tex l. 722–765); 06:43 §§1–9 read and
checked; 06:44 build; 06:44–06:57 reruns and independent numerics; 06:47–06:49 references; 06:58 report completed; 06:59 line references re-verified, p = 2 note added.

## Summary
The paper answers both questions of the Remark closing §5 of Baratchart–Nazarov–Peller (BNP) negatively. For m, n ≥ 2 and
2 ≤ p < ∞, the weird functions are open and dense in L^p(M_{m,n}), and diag(z̄, 0) is not an interior point of the respectable set.
It also proves BNP's relative-interior claim with radius ½ (Theorem C), plus the side results of §§7–9. I re-derived the whole main
line independently: Möbius covariance, the distance and Hankel-norm limits for p > 2 and p = 2, Theorem A, Corollary B and
Theorem C. Everything is correct as written; I found no mathematical error and no gap in any quantifier, inequality or limit
interchange.

The statements beyond the verified list are all VALID. For Lemma 9.1 and Proposition 9.2, my own derivations, written down
before reading the paper's proofs, agree with the paper in every step. Proposition 7.2 and Proposition 8.2 are VALID on a second
reading. The minor items (ρ* ≤ 1, Remark 6.4, Remark 5.2, the Remark 4.10 sketch) are also VALID.

Other checks:
- **Quote and citations.** The BNP quotation is verbatim (word-level diff against the TeX source), and every BNP location cited
  is correct (numbering recomputed from the source).
- **BNP's Theorem 5.4.** The two additions to its proof and the implicit step `F ∈ H^∞` are accurately described and credited.
- **References.** All 12 match Crossref.
- **Build and metadata.** Three pdflatex passes give a clean log. The committed PDF is current (its extracted text is identical
  to a fresh build). Metadata and the acknowledgment line follow the rules.
- **Numerics.** Reruns reproduce the committed outputs exactly. An independent mpmath computation of Λ(r) reproduces every
  Λ value printed in the paper to 6 digits.

Only two wording precisions are required: the threshold of the block family is a *sufficient* one, and Λ(r) is not literally
"a one-dimensional integral".

## FINAL VERDICT
**PASS WITH MINOR REVISIONS** (two wording fixes R1–R2 below; no mathematical change, no re-audit of the mathematics needed).

## Detailed checks

### 1. Mathematics of the main line (task 1)
I first derived the main line myself from the paper's definitions (§2) and the statements of §3 (derivation D0 below), then read
the paper's proofs line by line. Verdicts are on the paper's text.

| Item | What was checked | Verdict |
|---|---|---|
| Lemma 2.1 (a) | annihilator of H^p is exactly H^{p'}_0 (⟨Cz^j, Θ⟩ = tr(C Θ̂(−j)), both inclusions); Hahn–Banach with attained max; reflexivity (finite-dim. values) | VALID |
| Lemma 2.1 (b)–(d) | Qf ∈ H² for Q ∈ H^p, f ∈ H^q (1/p + 1/q = 1/2); Lipschitz bounds; complement of weird set = R_p ∪ H^p | VALID |
| Lemma 2.1 (e) | trig. polynomial Φ_η = Σ_{abs(j)≤N}: Φ_η(g − S_N g) has no negative frequencies, so H_{Φ_η} has finite rank; q = ∞: L^1 separable ⇒ weak-* sequential compactness, H^∞ weak-* closed; maximizing vector incl. q = ∞ | VALID |
| Lemma 2.2, rank constancy (minors in H^{p'/k}) | compression argument; constant unitaries | VALID |
| Thm 2.5 (BNP U) | U*U = I; AU* = zQ; ‖Θ_U(ζ)‖_{S₁} = tr A = 1, rank 2; d_U = 1; BNP Lemma 5.3 (C = C* analytic ⇒ constant); f with ‖f‖_q = 1, ‖H_Uf‖ = 1 ⇒ abs(f) = 1, Uf ∈ H²₋; ff*U* ∈ H^∞₀; F = (z̄ff*U*)Q^{−1} ∈ H^∞; AF* = ff* = FA; tr(BC) = (c₁₁−c₂₂)α + c₂₁β + c₁₂β̄ + c₂₂ ≡ 1 ⇒ C = I (rank 2), contradiction; example α = ½ + a cos2θ, β = be^{iθ}, a²+b² < ¼ satisfies the hypotheses | VALID |
| Example 2.7 | Θ = zE₁₁, H_{Φ₀}e₁ = z̄e₁ | VALID |
| Lemma 3.1 (a)–(e) | φ_r′, φ_r^{−1} = φ_{−r}; branch identity (c) (1 − rφ_{−r}(w) = (1−r²)/(1+rw), Re(1+rw) > 0); (d); abs(φ_r′) = P_r and ζφ_r′/φ_r = P_r; change of variables; (e) via abs(1−rζ) ≥ δ/2 | VALID |
| Lemma 3.2 (i)–(vi) | isometries; V^s_{−r}V^s_r = id; H^t → H^t (polynomials + closedness), H^∞ via V⁰ = V^{1/2}·(φ_r′)^{−1/2}, (φ_r′)^{−1/2} = (1−r²)^{−1/2}(1−rz); V^{1/2} unitary, commutes with P₋; V_{−r} = RV_rR | VALID |
| Prop 3.3 (a)–(d), Remark 3.4 | H_{V_rΦ}V^{1/q}_r = V^{1/2}_rH_Φ (uses 1/p + 1/q = 1/2; for q = ∞ read V⁰); V^# isometric, onto H^{p'}_0, inverse zV^{1/p'}_{−r}(z̄·); tr(V_rΦ·V^#_rΘ) = tr(ΦΘ)∘φ_r·P_r; general automorphisms ψ = λφ_r(μ̄z) | VALID |
| Def 4.1, Lemmas 4.2–4.3 | 1_E = 1_{φ_k(E)}∘φ_k; φ_k(E) ⊂ {abs(w+1) ≤ 4(1−r_k)/δ}; (a) for t > 1; (b): the error bound t(2C′)^{t−1}(‖u_k‖_J + ω) + ω^t + ‖u_k‖_J^t recomputed | VALID |
| remark before Lemma 4.4 | ∫abs(1+ζ)^t dm = 2^tΓ((t+1)/2)/(√π Γ(t/2+1)) ≠ 2 for t ≥ 1, t ≠ 2 (log-convex in t, increasing on t ≥ 1) | VALID |
| Lemma 4.4 (two-frame) | K ∩ φ_k^{−1}(L) = ∅ for large k; ∫_{φ_k^{−1}(L)} abs(f_k)^t = ∫_L abs(g_k)^t; weak l.s.c. on K and L separately; monotone convergence. Sanity: f_k = 1 + V_k1 gives equality; f_k = 1 + z^k gives g = 0 | VALID |
| (4.1) Hölder pair | exponents p/2, q/2 conjugate since 2/p + 2/q = 1; equality cases (a^{p−1}, b^{p−1}) and (a^{p/q}, b^{p/q}) using 2 + 2p/q = p | VALID |
| Prop 4.5 (distance) | upper: Q₁ + εV_kQ₂ ∈ H^p and norm splitting; lower: Ξ_k = αΘ₁ + βV^#_kΘ₂, both cross terms → 0 (t = p and t = p′), ‖Ξ_k‖^{p′} → α^{p′}‖Θ₁‖^{p′} + β^{p′}‖Θ₂‖^{p′} ≤ α^{p′} + β^{p′}; optimal weights; degenerate cases (Θ_j = 0 iff d = 0; α = d_Φ^{p−1} = 0 then) | VALID |
| Prop 4.6 (Hankel upper) | near-maximizers; joint subsequence for f_k and g_k = V^{1/q}_{−r_k}f_k; compactness gives strong L² convergence; cross term → 0 (t = 2); p = 2: x, y ≤ 1 gives exactly the claimed (h_Φ² + ε²h_W²)^{1/2}; p > 2: Lemma 4.4 with t = q applies (weak conv. in L^q) | VALID |
| Prop 4.7 (Hankel lower, p > 2) | F_k = αf₁ + βV^{1/q}_kf₂; H_{V_kW}f₁ = V^{1/2}_kH_W(V^{1/q}_{−r_k}f₁) → 0 and H_Φ(V^{1/q}_kf₂) → 0 (weak nullity + compactness); ‖F_k‖_q^q → α^q + β^q; weights (h_Φ^{p/q}, (εh_W)^{p/q}) | VALID |
| Thm 4.8, Remarks 4.9–4.10 | sequential ⇒ continuous limits; 4.10 sketch: ⟨Ψ, fgᵗ⟩ = (H_Ψf, ḡ), W-term by compactness × weak conv., Φ_k-term localized, three-term Hölder, bookkeeping (1 + ‖f‖_{L^q(I)}^q)^{1/q} | VALID (4.10 a correct sketch, not used) |
| **Theorem A** | liminf(d^p − h^p) ≥ ε^p(d_W^p − h_W^p) > 0; then h < d ⇒ d > 0 ⇒ ∉ H^p; quantifiers ∀W, Φ, ε ∃r₀ ∀r ∈ (r₀,1); ‖εV_rW‖_p = ε‖W‖_p | VALID |
| **Corollary B** (i)–(iii) | W = U ⊕ 0 weird with ‖W(ζ)‖ = 1; density at distance ρ/2; closure of R_p ⊂ R_p ∪ H^p = complement of an open dense set; Φ₀ respectable p.b.a., Φ₀ + εV_r(U⊕0) weird at distance exactly ε | VALID |
| Remark 5.1 | pointwise norm εP_r^{1/p}; sup at ζ = 1 is ε((1+r)/(1−r))^{1/p}; off-arc bound (true for all r ∈ (0,1), since abs(1−rζ)² = (1−r)² + r·abs(1−ζ)²); gap expansion (ε^p/p)(1 − h_U^p) + O(ε^{2p}) | VALID |
| Lemma 6.1, Lemma 6.2, **Theorem C** | SVD of B, equality forces A*Ax_j = ‖A‖²x_j for two orthonormal x_j; equality a.e. in the trace-Hölder chain for p.b.a. Φ; rank Θ ≠ 0, ≠ 1 (Thm 2.3) ⇒ ≥ 2; Weyl: max(abs(ρ−1), ρ) ≥ ½; ‖·‖_p ≥ ‖·‖_{L¹}; consequence (Φ ∉ H^p since ‖Φ‖_p > ½) | VALID |
| Corollary 6.3 | ‖Q‖ ≥ ‖X−Q−Φ₀‖ − ‖X−Φ₀‖ ≥ δ | VALID |

**D0 (my main-line derivation, before reading Props 4.5–4.7).** I derived the distance limit exactly as in Prop. 4.5: the upper
bound with the competitor Q_Φ + εV_rQ_W plus norm splitting, and the lower bound with the test function αΘ_Φ + βV^#_rΘ_W. The
cross terms vanish because V_rW concentrates in L^p and V^{1/p′}_r(z̄Θ_W) concentrates in L^{p′}; the weights
(d_Φ^{p−1}, (εd_W)^{p−1}) are optimal. For the Hankel upper bound I used near-maximizers f_k and their transports
g_k = V^{1/q}_{−r_k}f_k. By compactness, H_{X_k}f_k = H_Φf + εV^{1/2}_kH_Wg + o(1), the cross term vanishes, and
x^q + y^q ≤ 1 follows by splitting T into a neighbourhood of 1 and the preimage of the complement of a neighbourhood of −1. The
p/2, q/2 Hölder inequality then gives (h_Φ^p + ε^ph_W^p)^{1/p}. For p = 2 no splitting is needed, since ‖f‖_∞, ‖g‖_∞ ≤ 1 already
gives (h_Φ² + ε²h_W²)^{1/2}. For the lower bound (p > 2) I used the test vector αf₁ + βV^{1/q}_rf₂. Theorem C was obtained as in §6.
The paper's proofs coincide with these derivations; nothing in them is weaker or stronger than needed.

**Cited BNP results.** Thm 2.3 = BNP Thm 4.4 (iii)⇒(i). BNP prove (iv)⇒(i) by factoring a rank-one dual extremal function
Ψ = fgᵗ with f ∈ H^q, g ∈ H²₀ (their Thm 3.6); (iii)⇒(iv) is rank constancy. The paper's statement that the p = 2 adjustment
concerns the H^q factor becoming bounded is accurate. Thm 2.4 = BNP Thm 6.1. Both are used only in Theorem C and §§7–8, as
the paper states (l. 216); Theorem A and Corollary B do not depend on them. Confirmed by tracing every reference in §§4–5.

I also checked the p = 2 case of (iv)⇒(i) myself, because Theorem C at p = 2 depends on it.
- A rank-one Ψ ∈ H²₀(M_{n,m}) can be written Ψ = s·αβᵗ, where α and β are inner vector functions (column and row of Ψ divided
  by outer functions) and s is a scalar outer function divided by an inner function.
- Removing the greatest common inner divisors of the components of α and of β moves that inner denominator into α and β.
- This gives Ψ = fgᵗ with f ∈ H^∞, abs(f) = 1 a.e., and g ∈ H², abs(g) = ‖Ψ‖_{S₁}. A factor z moves from f to g if f(0) = 0,
  so that g ∈ H²₀.
- Then d_Φ = ⟨Φ, fgᵗ⟩ = (H_Φf, ḡ) ≤ h_Φ.

This is consistent with the paper's remark.

### 2. Statements beyond the verified list (task 2)

**Lemma 9.1** — my derivation D1 (below, written before reading the proof) and the paper's proof (l. 723–733) are the same
argument: coordinatewise splitting, (abs(f₁)²)^{q/2} + (abs(f₂)²)^{q/2} ≤ abs(f)^q for q/2 ≥ 1, and Hölder with p/2, q/2; for p = 2,
‖f_j‖_∞ ≤ ‖f‖_∞. **VALID.**

**Proposition 9.2** — my derivation D2 agrees with the paper (l. 735–749) in every step. The paper's weights (a, b) are my (β, α):
the paper's G = diag(bV^#_{−r}z, aΘ_U) is my Ξ, and its optimal (a, b) = (ε^{p−1}, 1) is my λ = β/α = ε^{p−1}. Also checked:
⟨V_{−r}z̄, V^#_{−r}z⟩ = ⟨z̄, z⟩ = 1 by Prop 3.3(d), and ‖G(ζ)‖_{S₁} = a + bP_{−r}^{1/p′} (orthogonal blocks). Since
P_{−r}(ζ) = P_r(−ζ) and the L^{p′} norm is rotation invariant, the ratio may be written with P_r. The max is attained (continuous
on a compact quarter circle, positive denominator). The upper bound Λ ≤ (1+ε^p)^{1/p} holds for every r, via
(a + bu)^{p′} ≥ a^{p′} + b^{p′}u^{p′} and ∫P_r = 1. Also V_{−r}(Φ₀ + εV_r(0⊕U)) = Ψ_r. It is a second proof of non-interiority for
m, n ≥ 3: it uses only Lemma 9.1, Prop 3.3, Thm 2.5 and Lemmas 4.2–4.3, not Lemma 4.4 or Props 4.5–4.7. The perturbation is
0 ⊕ U (lower-right block), not the U ⊕ 0 of Corollary B(iii); the paper says so correctly (l. 740, 751, 771). My caveat D2.5
(h_asc ≤ h_U, so the tabulated crossings are not proven thresholds) is stated by the paper itself (l. 751). **VALID.**
Two wording issues remain (R1, R2 below): "the threshold" should be "a sufficient threshold", and Λ(r) is a maximum of quotients
of a 1-D integral rather than a 1-D integral.

**Proposition 7.2 (with Lemma 7.1, Remark 7.3)** — second reading.
- vec: M_{n,k} → C^{nk} is a pointwise isometry (Hilbert–Schmidt to Euclidean) with vec(ΦF) = (I_k⊗Φ)vec F, and it commutes with
  P₋, so ‖H^{k}_Φ‖ = h_{I_k⊗Φ}.
- d_{I_k⊗Φ} = d_Φ, using I_k⊗Q for "≤" and compression to the upper-left n×n block for "≥".
- Order > k iff ‖H^{k}_Φ‖ < d_Φ, by monotonicity in k and the BNP definition (checked: Definition after BNP Thm 6.6;
  H^{k} defined as in BNP l. 1661–1665).
- Hence O_{>k} = {Φ : I_k⊗Φ weird}, the preimage of an open set under a linear isometry, so it is open.
- I_k⊗(Φ + εV_rW) = I_k⊗Φ + εV_r(I_k⊗W) since V_r acts entrywise, and Theorem A (any size) applied to the weird I_k⊗W gives
  Φ + εV_rW ∈ O_{>k} for r near 1. Density follows, and O_{>n} = ∅ by Thm 2.4, consistent with "empty or open dense".
- Remark 7.3: compressing to F with rows 3..n equal to 0 gives ‖H^{2}_{U⊕0}‖ ≥ ‖𝐇_U‖ = d_U = 1 = d_{U⊕0} (BNP 6.1 with n = 2),
  together with ≤ d always. So the order is exactly 2.

**VALID** (Lemma 7.1, Prop 7.2, Remark 7.3).

**Proposition 8.2** — second reading, re-derived step by step.
- Lemma 6.2 for the 2×2 G gives G*G = ρ²I.
- 𝐇_G ≅ H_{I₂⊗G} has a maximizing F by Lemma 2.1(e) (q = ∞ included), and ‖𝐇_G‖ = d_G by BNP 6.1.
- The chain d_G ≤ ‖GF‖_{L²(S₂)} ≤ ‖G‖_p‖F‖_q = d_G (p.b.a.) forces P₊(GF) = 0, so both columns lie in
  K_G = {x ∈ H^q : Gx ∈ H²₋}.
- If dim K_G = 1, then F = x₀cᵗ and ‖H_Gx₀‖₂ = d_G‖x₀‖_q, so h_G ≥ d_G, contradicting weirdness.
- The combination y₁(0)x − x₁(0)y is nonzero (x, y independent and x₁(0) ≠ 0) and has first coordinate vanishing at 0.
- Then Φ₀x = (z̄x₁, 0)ᵗ ∈ H² and Qx ∈ H², so Yx = P₊((Y−G)x), and (c − δ)‖x‖₂ ≤ ‖Yx‖₂ ≤ δ‖x‖₂.
- The consequence follows with G = Φ − Q.
- The paragraph after the proposition is also correct: ∫ρ²abs(x)² ≤ 4δ²∫abs(x)² follows from ‖Gx‖ ≤ ‖Yx‖ + δ‖x‖; BNP Cor 2.2
  says exactly "abs(φ) = ω for some p.b.a. φ iff log ω ∈ L¹"; ρ = 1 for U.

**VALID.** It is correctly presented as a necessary condition, not a solution of Question 8.1.

**Other short items beyond the list.**
- ρ* ≤ 1 (l. 587, l. 770): t(U⊕0) is p.b.a. (d = t = ‖·‖_p) and weird (h = th_U < t), with distance ≤ 1 + t → 1. **VALID**.
  "Largest radius" (l. 587) and "infimum of distances" (l. 770) are the same number.
- Remark 6.4: ‖X_r‖_p^p → 1 + ε^p and d_{X_r}^p → 1 + ε^p, while all best approximants have norm ≥ ½ − ε. The uniform-convexity
  remark is correct: in a uniformly convex space, near-best approximants are uniformly close to the best one (midpoint argument),
  and M_{m,n} embeds isometrically as constants. **VALID**.
- Remark 5.2: BNP's definition of "regularly approximable" (l. 818 of the source) matches; regularly approximable ⊂ closure ⊂ R_p
  (BNP Thm 4.4 (ii)⇒(i)), so the set is nowhere dense by Cor B(ii). **VALID**.
- Remark 4.10: see the table above. **VALID (sketch)**.

**Numerics (evidence only; the paper says so at l. 671, 714, 751).** Reruns in /tmp, single core:

| Program | Result |
|---|---|
| `block_family.py` | output **identical** to `block_family.txt` (0.8 s; 17 991 quadrature calls, so a genuine recomputation) |
| `weird_U.py` | **identical** to `weird_U.txt` (Table 1, all 15 values; eigenvalue minima 0.0159 / 0.0757 / 0.2172 also match the closed form (1 − 2√(a²+b²))/2) |
| `transport_check.py` | **identical** (max error 6.3e-13) |
| `family_2x2.py` | **identical** to `family_2x2.txt` in every number (Table 2, all 6 rows, plus the U and Φ₀ header lines); only the wall-clock column differs (379 s vs 383 s); total 12 min 48 s |

Independent check of Λ(r) (my own code `/tmp/audit2_scratch/lambda_check.py`: mpmath, 30 digits, tanh-sinh with geometric
breakpoints, golden-section search in log(b/a)). For p = 4, ε = 1, I get Λ = 1.13784016, 1.17016386, 1.18269499, 1.18706452 at
1 − r = 10^{−2..−5}, which matches l. 751 to all six printed digits. The same agreement holds for (p, ε) = (3, 1), (4, ½), (3, ½)
at 1 − r = 10^{−2..−5}, i.e. all 16 values I computed agree with the `LB(r)` column of `block_family.txt`. The crossings in
Table 3 are consistent with the bracketing values. The T and lim Λ columns of Table 3, the limits quoted in §9.2 (1.189207,
1.178960, 2.030543, 1.997220), the K and M values of Table 2, and the `focus_r090.txt` claims (32 runs, h_asc = 1.283547,
d_dual = 1.283742) were all recomputed or checked.

Observation (not an error): for ε = 1 the maximizer is exactly a = b. The substitution ζ = φ_{−r}(w) gives
∫(λ + P_r^{1/p′})^{p′}dm = ∫(1 + λP_r^{1/p′})^{p′}dm, so the ratio is invariant under λ ↔ 1/λ, and it is quasi-concave. Hence
Λ(r) = 2/‖1 + P_r^{1/p′}‖_{p′} when ε = 1. The mpmath optimizer returned b/a = 1.0 in all eight ε = 1 cases.

### 3. Openness, novelty phrasing, credit to BNP (task 3)
- **The quotation (l. 68–76) is verbatim.** A word-level diff against BNP TeX l. 1392–1402 shows 146 words and no differences
  after normalizing macros. BNP's display (5.5) is the fifth numbered display of BNP §5. Page 24 (the Remark) and page 3 (the
  p = 2 remark) are confirmed in the v1 PDF. The garbled last sentence is flagged and its reading stated (l. 77), which is fair.
- **Answers.** The paper says "both answers are negative" and "both questions of the quoted Remark have negative answers"
  (l. 53, 105). This is correct and limited to m, n ≥ 2, 2 ≤ p < ∞, and the L^p norm topology (l. 81). The L^∞ version is
  stated as open (Question 8.1, l. 631, abstract), with no hint of a solution.
- **Novelty.** The paper says "new as far as we can tell" and "we found no treatment" (l. 127), which is appropriately hedged.
  OpenAlex lists 7 citing records of BNP, 6 distinct works (Fedorovskiy's Sbornik paper appears in two language versions): Condori
  2009, Bessonov 2013, Chiotis–Lykova–Young 2021, and three on other topics (Abakumov–Fedorovskiy 2018, Tan–Qian–Chen 2015,
  Fedorovskiy 2018). This matches "[Co], [Be], [CLY], and three papers on scalar problems or other topics". A related-looking 2008
  paper by Peller ("Analytic approximation of matrix functions and dual extremal functions") concerns bounded matrix functions,
  not this question.
- **Credit.** U is credited to BNP §5 (Lemma 5.2 and Thm 5.4, l. 232). Lemma 2.1's known parts are credited (l. 171), and Lemma
  6.1 is called a variant of BNP Lemma 4.6 (checked: BNP 4.6 is the one-dimensional-maximizing-space ⇒ rank-one statement).
- **The two patches to BNP's Theorem 5.4 are accurately described.**
  - First (l. 241): for q = ∞ the maximizing vector needs weak-* compactness. BNP Cor 4.2 is derived from compactness, and BNP
    write their proofs for p > 2 (p. 3).
  - Second (l. 253): BNP Lemma 5.1 writes C = (a b; b̄ a⁻¹abs(b)²) with a ≠ 0, which omits c₁₁ = 0 (that is, C = cE₂₂). The paper's
    computation covers every C.
  - The implicit step (l. 249): BNP apply Lemma 5.3 to F = ff*A⁻¹ without checking F ∈ H^∞. The paper supplies
    F = (z̄ff*U*)Q⁻¹.
  - All three are labelled as additions or implicit steps and do not take credit for the construction.

### 4. References and company names (task 4)
All 12 bibliography items were checked against Crossref: authors, title, journal, volume, issue, pages and year. BNP: JAT 158(2)
242–278 (2009), doi 10.1016/j.jat.2008.08.009. BS: JFA 191(1) 52–122. Be: JAT 174, 113–120. BL: PAMS 88(3) 486–490. CLY: Trans.
LMS 8(1) 299–412. Co: JFA 257(3) 659–682. Fo: Canad. J. Math. 16, 721–728. Li: Ann. IHP Anal. Non Linéaire 1(2) 109–145, part 1
correctly chosen (part 2 is no. 4). Ne: Ann. of Math. (2) 65, 153–162. Pe: Springer Monographs in Math. 2003; Ch. 1 is the
introduction (Nehari) and Ch. 2 "Vectorial Hankel operators", as cited. Pr: JAT 116(2) 380–396. WM: Acta Math. 98, 111–150.
**All correct.** Every bibitem is cited at least once and there are no undefined citations. No company, lab or product names
appear in `main.tex`, `STATUS.md` or `code/`, apart from the required acknowledgment sentence (l. 777).

### 5. Build and rules (task 5)
- **Build.** Three passes of `pdflatex -interaction=nonstopmode` on a copy in `/tmp/audit2_build` exit with status 0. The log has
  no LaTeX or package warnings, no undefined references or citations, and no over- or underfull boxes. The PDF has 16 pages and
  is 462 610 bytes, the same as the committed file.
- **Committed PDF current.** The `pdftotext -layout` output of the committed PDF and of the fresh build are identical. The binary
  files differ in 66 bytes (CreationDate/ModDate and /ID only). The committed PDF (06:31:34) postdates the last `main.tex` edit
  (06:29:19).
- **Metadata.** Author is exactly "Curated by Paata Ivanisvili" (pdfauthor set; `\author{\NoCaseChange{...}}`, no address,
  e-mail or `\thanks`). Creator and Producer are empty in both the committed and the fresh PDF. The title metadata is correct.
- **Acknowledgment.** The last line before the bibliography (l. 777, under `\subsection*{Acknowledgments}`) is exactly the
  required sentence, and it is the only mention of companies, labs or agents (checked in the tex and in the PDF text).
- **Rendering.** I rendered pp. 1 and 15 (title, author, abstract, quote; Lemma 9.1, Prop 9.2, equation references) and found no
  layout problems.

## Derivations made before reading the paper's proofs (Lemma 9.1, Proposition 9.2)
Written at about 06:40 UTC, after reading the statement of Lemma 9.1 (main.tex l. 719–721) and the one-line description of
Proposition 9.2 in the task and STATUS.md, and before reading main.tex l. 722–765. Notation of the paper: 1/p + 1/q = 1/2,
p' = p/(p−1), V_r = V_r^{1/p}, V^#_r Θ = z V_r^{1/p'}(z̄Θ).

**D1 (Lemma 9.1: h_{diag(Ψ₁,Ψ₂)} ≤ (h₁^p + h₂^p)^{1/p}).** Let Ψ = diag(Ψ₁, Ψ₂) and f = (f₁, f₂) ∈ H^q(C^{n₁}) ⊕ H^q(C^{n₂}) = H^q(C^{n₁+n₂}).
Then Ψf = (Ψ₁f₁, Ψ₂f₂) and P₋ acts coordinatewise, so ‖H_Ψ f‖₂² = ‖H_{Ψ₁}f₁‖₂² + ‖H_{Ψ₂}f₂‖₂² ≤ h₁²x² + h₂²y², x = ‖f₁‖_q, y = ‖f₂‖_q.
- p > 2 (q < ∞): pointwise |f|^q = (|f₁|² + |f₂|²)^{q/2} ≥ |f₁|^q + |f₂|^q, because q/2 ≥ 1 and (a+b)^s ≥ a^s + b^s for s ≥ 1, a, b ≥ 0;
  integrating, x^q + y^q ≤ ‖f‖_q^q. Hölder in R² with exponents p/2, q/2 (2/p + 2/q = 1):
  h₁²x² + h₂²y² ≤ (h₁^p + h₂^p)^{2/p}(x^q + y^q)^{2/q} ≤ (h₁^p + h₂^p)^{2/p}‖f‖_q².
- p = 2 (q = ∞): x, y ≤ ‖f‖_∞ since |f_j| ≤ |f| pointwise, so ‖H_Ψ f‖₂² ≤ (h₁² + h₂²)‖f‖_∞².
In both cases ‖H_Ψ f‖₂ ≤ (h₁^p + h₂^p)^{1/p}‖f‖_q. **Verdict on my derivation: VALID** (elementary; no limit, holds for every pair of blocks).

**D2 (Proposition 9.2: block family in M₃).** Fix ε > 0, r ∈ (−1, 1), and put Y_r := diag(y_r, εU) ∈ L^p(M₃), y_r := V_{−r}z̄ (scalar).
1. *Hankel bound, uniform in r.* Scalar z̄: P₋(z̄f) = f(0)z̄, so ‖H_{z̄}f‖₂ = |f(0)| ≤ ‖f‖₂ ≤ ‖f‖_q, with equality at f = 1: h_{z̄} = 1.
   By Möbius covariance (Prop. 3.3(a)) h_{y_r} = h_{z̄} = 1, and h_{εU} = εh_U. By D1, **h_{Y_r} ≤ (1 + ε^p h_U^p)^{1/p} for every r.**
2. *Distance lower bound by a constant-weight dual test function.* z is a dual extremal function of z̄ (⟨z̄, z⟩ = 1, |z| = 1), so by
   Prop. 3.3(d) θ_r := V^#_{−r}z = z(φ'_{−r})^{1/p'} ∈ H^{p'}_0 satisfies ⟨y_r, θ_r⟩ = 1; pointwise y_rθ_r = z·conj(φ_{−r})·φ'_{−r} = P_{−r} > 0 (Lemma 3.1(a)),
   and |θ_r| = P_{−r}^{1/p'}. Θ_U = AU* = zQ is dual extremal for U with ‖Θ_U(ζ)‖_{S₁} = tr A = 1. For α, β ≥ 0, Ξ := diag(αθ_r, βΘ_U) ∈ H^{p'}_0(M₃),
   ⟨Y_r, Ξ⟩ = α + εβ, and ‖Ξ(ζ)‖_{S₁} = αP_{−r}(ζ)^{1/p'} + β (trace norm is additive over orthogonal blocks). Hence
   **d_{Y_r} ≥ Λ(r) := sup_{λ ≥ 0} (1 + ελ) / N_r(λ)^{1/p'}, N_r(λ) := ∫_T (P_{−r}^{1/p'} + λ)^{p'} dm** (α = 1, β = λ; α = 0 gives only ε),
   a one-dimensional integral (P_{−r}(e^{iθ}) = (1−r²)/(1 + 2r cos θ + r²)) and a one-dimensional maximization.
3. *Limit.* Upper: (a+b)^{p'} ≥ a^{p'} + b^{p'} gives N_r(λ) ≥ ∫P_{−r} + λ^{p'} = 1 + λ^{p'}, so Λ(r) ≤ sup_λ (1+ελ)/(1+λ^{p'})^{1/p'} = (1+ε^p)^{1/p}
   (equality case of Hölder at λ = ε^{p−1}). Lower: P_{−r}^{1/p'} concentrates at −1 in L^{p'} (Lemma 4.2), so N_r(λ) → 1 + λ^{p'} for fixed λ
   (Lemma 4.3(b) with A = λ); with λ = ε^{p−1}, liminf Λ(r) ≥ (1+ε^p)/(1+ε^p)^{1/p'} = (1+ε^p)^{1/p}. So **Λ(r) → (1+ε^p)^{1/p} as r → 1**
   (also d_{Y_r} ≤ ‖Y_r‖_p = (∫max(P_{−r}, ε^p)dm)^{1/p} ≤ (1+ε^p)^{1/p}, so d_{Y_r} → (1+ε^p)^{1/p} as well).
4. *Consequence.* Y_r is weird as soon as Λ(r) > (1 + ε^p h_U^p)^{1/p}; since h_U < 1 (Thm. 2.5) this holds for all r close to 1. As V_r
   preserves weirdness and V_rV_{−r} = id (Lemma 3.2(ii)), V_rY_r = diag(z̄, εV_rU) = Φ₀ + εV_r(0 ⊕ U) (U in the lower right 2×2 block) is weird,
   at L^p-distance ε‖U‖_p = ε from Φ₀; padding with zeros (Lemma 2.2(a)) gives the same in L^p(M_{m,n}) for m, n ≥ 3. This is a second
   proof that Φ₀ is not an interior point of R_p (for m, n ≥ 3), with the perturbation 0 ⊕ U ⊕ 0 instead of U ⊕ 0, and with a
   sufficient threshold "Λ(r) > (1 + ε^p h_U^p)^{1/p}" that involves only h_U and the 1-D quantity Λ(r).
5. *Caveat to check in the paper.* The threshold is explicit only modulo h_U. The numerics give h_asc, a **lower** bound for h_U, and
   (1 + ε^p h_asc^p)^{1/p} ≤ (1 + ε^p h_U^p)^{1/p}; so the crossing of Λ(r) with the level computed from h_asc is not a proven sufficient
   threshold (it is an estimate; a rigorous threshold would need a rigorous upper bound for h_U).
**Verdict on my derivation: VALID** (every step is Lemma 3.1–4.3 or Prop. 3.3; no use of BNP Thm. 4.4/6.1).

**Comparison with the paper (after reading l. 722–765).** The paper's statement says "Λ(r) := max_{a,b≥0} (aε + b)/‖a + bP_r^{1/p′}‖"
(my Λ with P_{−r} replaced by its rotation P_r, and a sup that is attained). Its proof is my D2.1–D2.4 with (a, b) = (β, α). It
includes the upper bound Λ ≤ (1+ε^p)^{1/p} for every r (my D2.3), and it addresses my caveat D2.5 explicitly (l. 751: "since
h_asc ≤ h_U, these values of r₀ are evidence only"; §10 item 3 asks for a rigorous upper bound for h_U). No discrepancy.

## Required changes
Both are wording precisions in the spirit of "never overclaim"; the statements of the theorems are already exact.

- **R1 (sufficient, not exact, threshold).** Prop 9.2 gives a sufficient condition for weirdness, hence an admissible r₀ in
  Theorem A. It does not give "the threshold". Change:
  - **l. 121**, "and an explicit block-diagonal family for which the threshold $r_0$ of Theorem~A is determined by $h_U$ and a
    one-dimensional integral." → "and an explicit block-diagonal family for which an admissible value of $r_0$ in Theorem~A
    (a sufficient condition for weirdness) is given in terms of $h_U$ and one-dimensional integrals."
  - **l. 717**, "For block-diagonal functions, the threshold in Theorem~A can be expressed through $h_U$ and a one-dimensional
    integral." → "For block-diagonal functions, an admissible value of $r_0$ in Theorem~A can be expressed through $h_U$ and
    one-dimensional integrals."
- **R2 (what Λ(r) is).** Λ(r) is a maximum over the ratio a/b of a quotient involving the one-dimensional integral
  ∫_T (a + bP_r^{1/p′})^{p′} dm. It is not itself a one-dimensional integral. Change:
  - **l. 751**, "and $\Lambda(r)$ is an explicit one-dimensional integral." → "and $\Lambda(r)$ is computed from the
    one-dimensional integrals $\int_\T(a+bP_r^{1/p'})^{p'}\,dm$ by a maximization over $a/b$."
  - **l. 771**, "since $\Lambda(r)$ is a one-dimensional integral." → "since $\Lambda(r)$ is computed from one-dimensional
    integrals."

  (If O2 below is adopted, l. 751 may add: "for $\eps=1$ the maximum is at $a=b$, so
  $\Lambda(r)=2/\|1+P_r^{1/p'}\|_{L^{p'}}$.")

After R1–R2, recompile (three passes) and update the md5s in STATUS.md. No other file needs to change.

## Optional suggestions
- **O1 (notation clash, recommended).** The letters (a, b) denote both the parameters of U (l. 223, 680, 696, 751: "(a,b) =
  (0.3,0.38)") and the weights in Λ(r) (l. 738, 744–748). The sentence at l. 751 uses both meanings within two lines. Rename the
  weights in Prop 9.2 and its proof to (x, y), matching their role in the first inequality of (4.1):
  - Λ(r) := max_{x,y≥0,(x,y)≠(0,0)} (xε + y)/‖x + yP_r^{1/p′}‖_{L^{p′}};
  - G = diag(yV^#_{−r}z, xΘ_U);
  - "Choosing (x, y) = (ε^{p−1}, 1)";
  - "(x + yu)^{p′} ≥ x^{p′} + y^{p′}u^{p′}".
- **O2 (ε = 1 closed form).** By the substitution ζ = φ_{−r}(w) the quotient is invariant under b/a ↔ a/b when ε = 1. It is
  also quasi-concave, so Λ(r) = 2/‖1 + P_r^{1/p′}‖_{p′} for ε = 1. This is a genuinely one-dimensional integral, confirmed
  numerically above, and could be mentioned in a footnote or after l. 751.
- **O3 (l. 751, crossing point).** "the crossing point $r_0$, where $\Lambda(r_0)=T$" presumes a unique crossing, i.e. that Λ is
  monotone. Λ is numerically increasing, but this is not proved. Write "the (numerically unique) crossing point" or define
  r₀ := sup{r: Λ(r) ≤ T}.
- **O4 (l. 694).** "So the gap $1-h_U$ appears to be between $0.004$ and $0.024$": since h_asc ≤ h_U, the computation bounds
  1 − h_U only from above, by 1 − h_asc ∈ [0.0045, 0.0237]. Suggest: "So $1-h_U\le1-h_{\rm asc}$, which lies between $0.0045$
  and $0.0237$ for these parameters; if the ascent finds the maximum, $1-h_U$ is in this range." The current wording ("appears")
  is already hedged.
- **O5 (abstract, l. 53).** "decouple as $\ell^p$ sums": for the Hankel norm this is a limit only for p > 2 and an upper bound
  for p = 2. One may add "(for the Hankel norm, as an upper bound when $p=2$)". Theorem 4.8 is exact.
- **O6 (l. 771, §10 item 3).** Make explicit that an explicit r₀ obtained from Prop 9.2 would be for the family
  Φ₀ + εV_r(0⊕U) (m, n ≥ 3), not for the family of Corollary B(iii).
- **O7 (MSC, l. 49).** 30J10 (Blaschke products) and 41A10 (approximation by polynomials) fit only loosely. Consider 41A50 (best
  approximation) and 30E10 (approximation in the complex plane) or 47A56.
- **O8 (PDF info).** The Info dictionary still contains the engine-banner key /PTEX.Fullbanner. This does not violate the
  Creator/Producer rule; it can be suppressed with `\pdfsuppressptexinfo=-1` if a fully clean Info dictionary is wanted.
- **O9 (context for Lemma 4.4).** The two-frame lemma is a profile decomposition for the Möbius dislocation group. A reference to
  the dislocation framework of concentration compactness (e.g. Tintarev–Fieseler, *Concentration Compactness*, Imperial College
  Press, 2007) would place it, in addition to [Li]. Optional; the paper claims no novelty for the lemma itself.

Status: COMPLETE (see verdict above).

## Re-review (round 1)
Checked 2026-12-07, 07:36–07:56 UTC.

**Files.**
- `main.tex` md5 bc7af58d49deeb668b170bf19b36c3f1 (819 lines) and `main.pdf` md5 afcd015320de914d8ad439d66d4b49ce (16 pp.).
- `REVISIONS.md`, `STATUS.md` and `code/`.

**Method.**
- I compared `main.tex` word by word with the audited version (md5 16aa988f…, kept in /tmp from round 0).
  - Exactly 18 lines changed: l. 49, 53, 121, 318, 364, 540, 548, 650, 656, 680, 694, 717, 738, 744, 746, 748, 751 and 771.
  - The line count is unchanged, and every change is listed in `REVISIONS.md`.
- I still have not read `AUDIT_paper_1.md`. I checked audit 1's required changes against their description in `REVISIONS.md`
  and `STATUS.md` and on their merits, searching the whole paper for other places with the same issue.

### FINAL VERDICT (round 1)
**PASS.** No required change remains.

### 1. Required changes (all applied correctly and completely)
- **Audit 2 R1 (l. 121, 717).**
  - New text at l. 121: "a sufficient condition for weirdness, and hence an admissible value of $r_0$ in Theorem~A, is given in
    terms of $h_U$ and one-dimensional integrals". New text at l. 717: "For a block-diagonal family, an admissible value of $r_0$
    in Theorem~A can be expressed through $h_U$ and one-dimensional integrals."
  - Both are correct. Prop 9.2 gives "Ψ_r is weird whenever Λ(r) > T", and Λ(r) → (1+ε^p)^{1/p} > T. So sup{r : Λ(r) ≤ T} < 1 is
    an admissible r₀ in Theorem A for Φ = Φ₀ and W = 0 ⊕ U.
  - Working my parenthesis into the sentence reads better than my wording. No other "the threshold" claim remains.
- **Audit 2 R2 (l. 751, 771).**
  - l. 751 now says that Λ(r) is "a maximum, over the ratio $x/y$, of quotients built from the one-dimensional integrals
    $\int_\T(x+yP_r^{1/p'})^{p'}\,dm$". This is exact, since the quotient is homogeneous of degree 0 in (x, y).
  - l. 771 now says "computed from one-dimensional integrals".
  - The docstring of `block_family.py` and `STATUS.md` agree. No other "is a one-dimensional integral" remains.
- **Audit 1 R1 (abstract, l. 53).**
  - The new text says three things. The distance tends to the ℓ^p sum of d_Φ and εd_W for every p. The Hankel norm tends to the
    ℓ^p sum for p > 2. For p = 2 it is asymptotically at most that sum.
  - This matches Theorem 4.8 (Props 4.5–4.7) and Remark 4.9 exactly.
  - The intro display (l. 107–111), Theorem 4.8 (l. 495–501) and §10 were already exact. A search for "decoupl" and "\ell^p"
    finds no other statement of the limits. This change also settles my O5.
- **Audit 1 R2 (Remark 5.2, l. 548).**
  - The new wording is "a function Φ ∉ H^p(M_{m,n}) is respectable if and only if it lies in the L^p-closure of the regularly
    approximable functions". This is exactly BNP Thm 4.4 (i)⟺(ii), whose standing hypothesis is Φ ∈ L^p ∖ H^p (BNP TeX
    l. 892–897). BNP's definition of "regularly approximable" (TeX l. 818) also requires Φ ∉ H^p.
  - The old wording was indeed false: εΦ₀ is regularly approximable and tends to 0 ∈ H^p as ε → 0.
  - The following sentence is unchanged and still correct.
  - The other paraphrases of BNP Thm 4.4 (l. 67, l. 81, and Theorem 2.3 at l. 206–208) are generic or already assume Φ ∉ H^p.
- **Audit 1 R3 (l. 671 and `code/`).** The claim at l. 671 that each program "runs on one core" is now true; see the code checks
  below.

**Code checks.** I used at most 2 cores. Every run was pinned with `taskset` to cores 0 and 1. Midway through, I moved the
single-threaded `family_2x2.py` run to the idle core 2, because processes from other jobs were saturating cores 0 and 1.
- *Diff against my round-0 copy of `code/`.*
  - `weird_U.py`, `block_family.py`, `family_2x2.py` and `focus_r090.py` gain `import os` and
    `os.environ.setdefault(v, "1")` for `OMP_NUM_THREADS` and `OPENBLAS_NUM_THREADS`, placed before `import numpy`.
  - `block_family.py` also renames its local weights from a, b to x, y and updates its docstring. `weird_U.py` updates its
    docstring timing.
  - `bnp_weird.py`, `transport_check.py` and all five `.txt` outputs are unchanged.
- *Thread test.*
  - My session presets these variables, so I unset `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS`.
    I used a 2-core affinity, under which an unfixed script starts BLAS worker threads.
  - I ran only the import header of each script. The revised versions each have 1 thread (all five). The round-0 versions have
    2 threads (`weird_U.py`, `family_2x2.py`, `focus_r090.py`) and 3 (`block_family.py`); `transport_check.py` has 1.
  - Full runs of the revised scripts also report 1 thread at exit.
- *Reruns of the revised scripts (in /tmp).*
  - `block_family.txt` and `transport_check.txt` are byte-identical.
  - `weird_U.txt` is identical except its wall-clock line (3 s → 6 s on the shared machine).
  - `focus_r090.txt` is identical except its two wall-clock entries (45 → 98 s and 48 → 95 s; user time 92 s); all 32 values
    are 1.283547.
  - `family_2x2.txt`: every number in all six rows and the header lines is identical, with 1 thread at exit. Only the `sec`
    column differs (for example 90 → 273 s, because core 1 was shared until the run was moved); user time was 12 min 50 s.

### 2. Applied optional changes (all correct; none adds an unconditional mathematical claim)
- **S3 (l. 650), "isometrically equivalent".** Correct: vec is an isometry of H^q(S₂) onto H^q(C⁴), which is not a Hilbert space
  for q ≠ 2, and it is unitary on L².
- **S4 (l. 364), V^#_ψ := c̄R_μ̄V^#_rR_λ.** This satisfies every clause of Prop 3.3(d).
  - It is an isometry of L^{p′}(S₁) onto itself that maps H^{p′}₀ onto itself, since rotations multiply the j-th Fourier
    coefficient by ν^j.
  - The pairing is preserved: ⟨V_ψΦ, V^#_ψΘ⟩ = cc̄⟨R_μ̄V_rR_λΦ, R_μ̄V^#_rR_λΘ⟩ = ⟨Φ, Θ⟩, by bilinearity, rotation invariance
    of m, and Prop 3.3(d).
  - The remark still says that only V_r is used.
- **S5 (l. 540), "for 0 < δ ≤ 2 and 1 − r < δ/2".** These are exactly the hypotheses of Lemma 3.1(e), with
  I_δ(1) = {ζ : abs(ζ − 1) < δ} (l. 274).
- **S6 (l. 318), "φ_r and φ_r^{−1} = φ_{−r} map null sets to null sets".** Correct, and both directions are what
  ‖F∘φ_r‖_∞ = ‖F‖_∞ needs.
- **S9 (l. 656), c renamed to w.** Consistent in all three places, which leaves c free for ess inf ρ in the next sentence.
- **S10 (l. 680), "of order 10^{−13} or smaller".** Weaker than before, and true for the committed outputs (2.2e-13 and 3.8e-14).
- **O1 (l. 738–751), (a, b) renamed to (x, y).**
  - The renaming is consistent in the statement, the proof and l. 751. The last step is now literally the first inequality of
    (4.1) with (a, b) = (ε, 1).
  - In §9–10, (a, b) now denotes only U's parameters (l. 680, 685, 697, 751), and x, y occur only in Prop 9.2 and l. 751.
- **O3 (l. 751).**
  - The claim "At the sampled radii $\Lambda(r)$ increases with $r$" holds in `block_family.txt`: the values increase strictly
    over all seven radii, for each of the four (p, ε) pairs.
  - The inference is marked "suggests", and the sentence ends with "these values of $r_0$ are evidence only", naming both gaps.
- **O4 (l. 694).** Correct: 1 − h_U ≤ 1 − h_asc, and the extremes of 1 − h_asc in `weird_U.txt` are 0.004552 and 0.023622.
- **O6 (l. 771).** The item now names both families, correctly.
- **O7 (l. 49).** 41A50 (best approximation) and 47A56 (operator- and matrix-valued functions) fit; the primary codes are
  unchanged.
- **O5.** Settled by audit 1 R1.

### 3. Declined items (all reasons sound)
- **S1 (a better constant in Prop 8.2).** It would be a new claim, so it is correctly left out.
- **S2 (an explicit maximizing vector in Remark 7.3).** The present proof is complete (Remark 7.3 was VALID in round 0), and the
  vector would be new content.
- **S8 for Q.** I checked every theorem, lemma, proposition, corollary, remark and proof environment; no environment uses both
  meanings.
  - Q as the factor: Theorem 2.5's proof, Remark 2.6, §9.1 and Θ_U = zQ in Prop 9.2.
  - Q as an approximant: Lemma 2.1 and its proofs, Prop 4.5's proof, Remark 5.2, Corollary 6.3 and its proof, Lemma 7.1's
    proof, and Prop 8.2 and its proof.
- **O2 (closed form for ε = 1).** It would be a new claim, and my round-0 report asserted the quasi-concavity without writing out
  its proof, so declining it is right.
- **O8 (/PTEX.Fullbanner).** The rules do not require it, since Creator and Producer are empty.
- **O9 (a reference for the dislocation framework).** This was optional context, and the paper claims no novelty for the idea.

### 4. Build, PDF, metadata and rules (all pass)
- **Build.** Three `pdflatex -interaction=nonstopmode` passes on a copy in /tmp each exit with status 0.
  - The log has no warning; the only matches of "warning" and "rerun" are the package names `infwarerr` and `rerunfilecheck` and
    one info line.
  - There are no undefined references or citations, no overfull or underfull boxes, and no "??" in the text.
  - Auxiliary files were removed afterwards, and the paper directory contains none.
- **Committed PDF current.** Both PDFs have 16 pages and 464 130 bytes, and their `pdftotext -layout` outputs are identical. The
  68 differing bytes are only in CreationDate/ModDate and /ID.
- **Metadata.**
  - The title is correct, and the Author is exactly "Curated by Paata Ivanisvili".
  - Creator and Producer are empty, as are Subject and Keywords, and there is no XMP stream.
  - The author line is unchanged.
- **Writing rule.**
  - The last line before `\begin{thebibliography}` (l. 777) is exactly the required acknowledgment sentence.
  - A scan of `main.tex`, `STATUS.md`, `REVISIONS.md`, `code/` and the PDF text finds no other company, lab or product name and
    no e-mail domain. `STATUS.md` and `REVISIONS.md` say only "software agents", generically.
- **Rendering.** Every revised sentence appears correctly in the PDF text.

### 5. Optional notes (no change required)
- **N1 (`STATUS.md`, §9 row).** It says "block family crossing 1 − r₀ ≈ 1.5e-5 … 2.6e-4". The smallest tabulated value is
  1.43e-5, so "1.4e-5 … 2.6e-4" is more accurate.
- **N2 (l. 751).** Strictly, the tabulated r₀ is admissible only if Λ is monotone and also h_asc = h_U. The closing clause
  already names both gaps. A possible variant: "… which suggests that $r_0$ is the only crossing point; if moreover
  $h_{\rm asc}=h_U$, it is an admissible value in Theorem~A for this family; …".
- **N3 (l. 257, Remark 2.6).** "The computed values of $1-h_U$": these are values of 1 − h_asc, which are upper bounds for
  1 − h_U (as l. 694 now says). Harmonizing the two is optional.

Status (round 1): COMPLETE. **PASS.**
