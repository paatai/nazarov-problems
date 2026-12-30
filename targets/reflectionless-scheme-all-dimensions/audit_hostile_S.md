Curated by Paata Ivanisvili

# Hostile audit of `targets/reflectionless-scheme-all-dimensions/constructor_S.md` (N051)

Target md5 f23f0d05ebdc4a7b3d80de88c52813cd (version 2). Started Tuesday 29 December 2026, 20:45 PT.
Status: FINAL. This version 20:53 PT.
[Flat] = `paper/flat-reflectionless-measures` (main.tex 78e12486…). [Tol15] = X. Tolsa, J. London Math. Soc. 92 (2015), arXiv:1310.0658. JN14 = arXiv:1307.1156. UR26 = DOI 10.83295/x64v-efgw.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| 1.1, 1.2 (limits, semicontinuity of b_μ) | **VALID** |
| Theorem B, (F2) | **VALID**; rests on [Flat, Theorem 3], whose proof I re-read completely (Sections 2 and 3 of [Flat]): correct |
| Theorem B, (F1) | **VALID**; the step does **not** need μ(S)=0 (see 3.1) |
| Lemma 1 (large oscillation is rare) | **VALID**; only the L²-bound is used, no theorem of Nazarov–Tolsa–Volberg |
| Lemmas 2 and 3 | **VALID** |
| Proposition 4 (non-flat cells are Carleson) | **VALID**; both halves of b_μ are controlled |
| Theorem A for unbounded supports | **VALID** (with the theorem of David and Semmes) |
| Theorem A for bounded supports | **VALID WITH FIX S1**: in the source that was compared the criterion is stated for unbounded supports; a better reference or one paragraph is needed |
| Circularity | **none**: Sections 2, 3 of [Flat] use no result on uniform rectifiability, neither NToV14 nor UR26 |
| "Theorem A is known (UR26)" | **correct**; the plan *and* the counting are also known (S2) |
| Does it answer the printed sentence of JN14? | a **fair, but not the only** reading (Section 4). The precise restatement on the sheet (classification of the AD-regular reflectionless measures) is not answered for 2≤n≤d−2, and the text says so |
| Section 8 (sheet text) | usable after S3 |

No fatal error. The proof is complete modulo two classical results: dyadic cells, and "bilateral weak geometric lemma ⇒ uniformly rectifiable".

## 1. Issues and exact corrections

**S1 (to be fixed; end of Section 4). Bounded supports and the criterion of David and Semmes.** In [Tol15] ((1.2), Theorem 2.5) the criterion is stated for measures with c₁^{-1}rⁿ≤μ(B(x,r))≤c₁rⁿ for **all** r>0, so for unbounded supports. (I had no access to the monograph.) Theorem A allows D_E<∞. *Correction, two possibilities.* (a) Quote the criterion in the form of D. Bate, M. Hyde, R. Schul, arXiv:2306.12933, Definitions 1.0.1–1.0.3 and Theorem 1.0.4: there regularity, big pieces of Lipschitz images, bβ (the same sum of two suprema) and the Carleson condition are all stated for 0<r<diam E, so bounded sets are included; this is exactly what the end of Section 4 provides. (b) Or reduce to the unbounded case (add before "By the theorem of David and Semmes"):
> Let D=D_E<∞. Choose a∈E and an affine n-plane P with dist(a,P)=2D, and put ν=μ+ℋⁿ|_P, E₁=E∪P. Every x∈E has D≤dist(x,P)≤3D. *ν is regular at all scales:* for x∈E and r<D, ν=μ in B(x,r); for D≤r≤6D, ν(B(x,r))≥μ(B(x,D/2))≥c₀12^{−n}rⁿ; for r≥6D, P∩B(x,r) contains an n-ball of radius r/2; for x∈P the lower bound comes from P; the upper bounds are clear. *BWGL for ν:* let 0<ε<1. If x∈E and r≤D, then E₁∩B(x,r)=E∩B(x,r), so b_ν(x,r)≤b_μ(x,r). If x∈P and r≤D, then b_ν(x,r)=0. If x∈E₁ and r>3D/ε, the plane P gives b_ν(x,r)≤3D/r<ε. The radii D<r≤3D/ε contribute at most log(3/ε)·ν(B(x₀,R)) to the Carleson integral. So ν satisfies the bilateral weak geometric lemma with constants that depend only on those of μ, and ν is uniformly rectifiable. For x∈E and 0<r<D we have ν=μ in B(x,r); so the Lipschitz images for ν serve for μ. ∎

**S2 (to be fixed; Section 5, credit). The counting argument is not new.** Section 5 says "The one new element is the counting argument". It is new only in comparison with JN14. The complete plan is that of [Tol15] for n-uniform measures: flat balls in every ball by touching points (Lemmas 3.1–3.4), "flat at infinity ⇒ flat" (Theorem 2.4(b), Preiss) turned by compactness into persistence of flatness (Lemmas 3.5–3.7), transfer to measures that are close to uniform ones at most scales (Lemmas 4.2–4.4), counting, bilateral weak geometric lemma. UR26 has the same counting (Lemma 7.1, Proposition 7.2) for the Riesz transform. *Correction:* "The counting argument does not occur in JN14; it is that of Tolsa [Tol15, Section 4] and UR26 (Lemma 7.1). What is new is that (F2), that is [Flat, Theorem 3], takes the place of Preiss' theorem for uniform measures, so that the persistence of flatness for measures with small oscillation follows by compactness from a statement on reflectionless measures."

**S3 (to be fixed; Section 8, sheet text).** (i) (F1) and (F2) are written without saying for which μ. *Insert* "for every n-AD-regular reflectionless measure μ with given regularity constants". (ii) λ∈(0,¼). (iii) "hence the theorem of David and Semmes" → "hence that every n-AD-regular measure with bounded Riesz transform is uniformly rectifiable (the problem of David and Semmes)". (iv) *Credits to add:* "(F1) is the argument with touching balls of Vihtilä and of Nazarov, Tolsa and Volberg [NToV14, Sections 10 and 15]; the mechanism behind (F2) is that of UR26, Proposition 6.3 and Theorem 6.4; the plan is that of Tolsa's theorem on uniform measures [Tol15]." (v) Keep the last sentence (the classification is open). (vi) Both properties are on the sheet already: (F1) in "Previous results", as a consequence of the known David–Semmes theorem; (F2) is contained in Theorem B there (one flat blow-down is enough). So the new information for the sheet is: *Theorem B alone, for every 1≤n<d, is enough to run the scheme of JN14 and to prove the David–Semmes theorem; (F1) has a direct proof.* I suggest to say it in this form.

**S4 (cosmetic).** (i) "known for n=1": JN14 treats d=2 and assumes the L²-bound (no restriction by Jaye–Nazarov I, Lemma 7.1, and T(1)); for d≥3 it is stated by Tolsa without proof ([Flat, Section 1.3]). (ii) 1.2: say that sup∅=0; if P∩B(x,r)=∅, the first supremum is ≥r. (iii) 2.1: Christ's cells have generations δ^k; repeat a generation to get all 2^{−k} (this is why pairs (set, generation) are needed). (iv) Lemma 1: |φ_Q|≤A suffices. (v) In 1.3 the bound ε₀≤⅛ is not used.

## 2. Step table

Order of the constants in Proposition 4: ε → (A₀,η₁) by Lemma 3 → A₁ → ε′=ε₀/(4A₁) → (λ,A₂,η₂) by Lemma 2 → (A*,η*) → 𝒪, 𝓛 → N, N′. No constant depends on a later one.

| Step | What I checked | Result |
|---|---|---|
| (0.1) | absolute convergence, independence of B, sign ⟨φ⟩=−∫φR_μ1 | correct, same as [Flat, (2.2), (2.3)] |
| Upper bound for r≥D_E | cover E by C_d balls of radius D_E/2 | correct |
| 1.1, tails | for fixed f_j: ∫_{\|x\|≥ϱ}O(\|x\|^{−n−1})dμ_j≤C/ϱ, diagonal part O(τ), uniformly in j also if E_j is bounded | correct |
| 1.1, pairing small instead of 0 | f_j=f−κ_jψ has support in a fixed ball, \|⟨f_j⟩\|≤Lip(f_j)ε_j | correct |
| 1.1, regularity of the limit | for fixed r only j with diam E_j>2r are used | correct, for all r>0 |
| 1.2(a) | needs σ<tr′; radii r′<r close to r | correct; both suprema |
| 1.2(b) | planes P_j meet a bounded set; dist(p,E)≤liminf dist(p_j,E_j) | correct |
| 1.3 (F2) | E(x₀,R)≤C₀^{1/2}b_μ(x₀,R)≤ε_B/2 | correct |
| 1.4 | minimal dimension k; k=n: [Flat, 2.5]; k>n: supp ν≠W; blow-up at a touching point lies in W∩e^⊥ | correct; blow-ups stay in 𝒳_ε by 1.2(a) |
| (2.1) | min{1,r/r′}φ is admissible for (x′,r′) | correct, factor max{(r′/r)ⁿ,(r′/r)^{n+1}} |
| Lemma 1(a) | Schur's test with the weights ℓ^{n/2}; both sums are geometric with ratio ½ | correct |
| Lemma 1(b) | see 3.2 | correct |
| Lemma 2 | negation with λ=1/j, A=j, η=1/j; W_j(0,1)≤1/j is the hypothesis of 1.1 | correct |
| Lemma 3 | negation: A_j≥j arbitrary, η=1/j; b_μ(0,R)≤2ε₀ for all R≥1 by 1.2(b); r′∈(1,2) | correct; η does not depend on A |
| Scales near D_E | cells with ℓ(Q)≥D_E/A* are in 𝓛; Lemmas 2, 3 are used at radii ≤ℓ(Q)<D_E/A* | correct |
| (4.1) | A*≥A₁+A₂+C₁; factors c₁^{−n−1}, 2^{n+1} | correct |
| Seeds | S(Q)⊂B(z,s/8)∩E′⊂B(z_Q,c₁ℓ(Q))∩E′⊂Q; depth ≤N | correct |
| (P_i) | s/(2^mϱ₀)≤4A₁; ℓ(T)<s/(2A₁)≤s/(32C₁)<ℓ(S(Q)); ℓ(T)≥1.5ℓ(Q′) | correct; T lies between Q′ and S(Q) |
| End of the induction | ϱ_i<2(H+1)ℓ(Q′), 2(H+1)/H≤8/3<3 | correct |
| Counting | blocks of at most N+N′+1 indices; T_k strictly decreasing, all contain x and lie in P | correct, also for infinitely many Q_i |
| BWGL | every (x,r), x∈E′, r≤D_E/2, with b_μ≥6Hε lies over a cell of 𝒩_ε; for every ε | correct; E∖E′ is a null set |

## 3. The points that decide the validity

**3.1 (F1) without μ(S)=0.** On the sheet N051 (codimension one) flat balls are used to *prove* μ(S)=0. Here nothing about S is used. The chain is: truncated transforms of μ∈𝓡 are bounded at every point of the support ([Flat, 2.2]: test with φ_r/∫φ_r−φ_R/∫φ_R); at a point a touched by a ball of the complement, with normal e, the e-component has one sign up to an integrable error, so ∫_{B(a,ϱ)}|(y−a)·e||y−a|^{−n−1}dν<∞ ([Flat, 2.3]); this integral is scale invariant, so it vanishes for blow-ups at a, and these lie in e^⊥. As W∩e^⊥ has smaller dimension than W, a measure of 𝒳_ε with minimal dim W>n is impossible. For dim W=n the measure is flat ([Flat, 2.5]). The uniform λ comes from compactness (1.1, 1.2(a)): a failing sequence has a limit with b_μ≥ε at *all* small scales near 0, and one more blow-up puts it into 𝒳_ε. No statement "at almost every point" occurs.

**3.2 The L²-bound enters only through R_{μ,ε}1_S.** For φ=φ_Q, supp φ⊂B(z_P,½·4(A+C₁)ℓ(P)), oddness of K gives ½∬_{S×S,|x−y|>ε}K(x−y)(φ(y)−φ(x))dμdμ=−∫φR_{μ,ε}1_Sdμ, and ε→0 is allowed because the integrand is O(|x−y|^{1−n}). The outer part is ≤C_Aℓ(Q)ⁿ·ℓ(Q)/ℓ(P) by ∫φdμ=0. With ψ_Q=ℓ(Q)^{−n/2}φ_Q and Σ_Q|⟨u,ψ_Q⟩|²≤C_A‖u‖²: v²Σℓ(Q)ⁿ≤C_A(C_R²μ(S)+Σ_{Q⊆P}ℓ(Q)ⁿ(ℓ(Q)/ℓ(P))²)≤Cμ(P). This is JN14, Sections 5 and 7. No lower bound for ‖R_μ1‖, no maximum principle and no variational argument (the hard part of NToV14) is used anywhere.

**3.3 [Flat, Theorem 3] (the analytic core), re-derived.** Let b(x) be the component of x normal to an optimal plane at the scale 1. Exactly π K(x−y)=(b(x)−b(y))|x−y|^{−n−1}. Testing ⟨·⟩_μ=0 with Φ=η²(b−b̄) and (p−q)·(s²p−t²q)=|sp−tq|²−(s−t)²p·q gives
½∬|ηβ(x)−ηβ(y)|²|x−y|^{−n−1}=½∬(η(x)−η(y))²β(x)·β(y)|x−y|^{−n−1}+τ, β=b−b̄,
with the first term on the right ≤C_R∫_{B_{4R}}|β|²dμ and τ≤C_Rδ² (the part −|β(y)|²η(y)² of τ has the good sign; in the other part ∫Φdμ=0 gains one power of |x|). So the heights divided by δ have bounded energy, converge strongly in L², and the limit solves (−Δ)^{1/2}h=const with growth |x|^{3/2}, hence is affine. The form is positive for every number d−n of normal directions; this is the reason why no maximum principle is needed. The weight (r/R)^{1/2} in 𝓔 gives the growth. From E(x₀,R_i)<ε_B, R_i→∞, one gets E(x₀,s)≤C(s/R_i)^{1/2}→0. I found no gap. The limit measure is flat by Lemma 2.5 (Σ=L by touching balls inside L; the density is constant by the Liouville theorem for (−Δ)^{1/2}).

**3.4 A test.** Two parallel n-planes at a small distance h: the normal component of R_μ1 is +c on one plane and −c on the other. For r≥h, b_μ(x,r)≈h/r, and W_A(x,r)≈h/r (a test function with Lip φ≤1/r differs by at most h/r between the planes; the normal coordinate divided by r, times a cut-off, attains this order). So for r≫h both are small, and flatness is lost at the scale r≈h, exactly where the oscillation is of order 1. This is what Lemma 3 and "between a seed and a non-flat cell there is a cell of 𝒪" say.

## 4. The printed sentence, and the credits

*Reading.* The sentence of JN14 is a remark, not a question: "To find the analogous generalization of the proof we carry out here would answer a longstanding problem of David and Semmes." (R1) Narrow reading: generalize the key step, Proposition 8.5, that is, classify the AD-regular reflectionless measures. This is the closest analogue of Mattila–Preiss (their substitute for Mattila's classification is that AD-regular symmetric measures are flat; Mattila's survey, quoted on the sheet N059), it is the precise restatement on the sheet, Question 1.2(b) of Jaye–Nazarov II and the AD-regular case of Question 4.10 of Tolsa; it stays open for 2≤n≤d−2. (R2) Wide reading: carry the scheme through in all dimensions so that it proves the David–Semmes theorem. The target does this: steps (1) and (2) of JN14 are kept; in step (3) the classification is replaced by (F1), (F2); in step (4) the criterion for sets in the plane is replaced by counting and the bilateral weak geometric lemma. The text describes JN14 correctly (Lemma 7.1, (8.4), Lemma 8.4, Proposition 8.5) and states both objections itself. *My recommendation for the panel:* record the result on the sheet as "the scheme works for all 1≤n<d without the classification; it gives a proof of the (known) theorem", and keep the status of the precise restatement as partial/open. The label "solved" would be right only for (R2), and then with the remark that the theorem itself was known (sheet N046).

*Credit.* "Theorem A is known: n=1 Mattila–Melnikov–Verdera, n=d−1 Nazarov–Tolsa–Volberg, all n UR26 (unrefereed)" is right and agrees with the sheet N046. UR26 states 2≤n≤d−2; its proof works for 1≤n<d. The difference to UR26 is real but small: there a quantitative step (flatness δ, oscillation δ³) for measures with small oscillation; here an exact theorem for reflectionless measures plus compactness. To add: S2 (Tolsa 2015, UR26 for the counting) and S3(iv).

## 5. Not checked

The monograph of David and Semmes (statement compared only with [Tol15, Theorem 2.5], with Bate–Hyde–Schul, Theorem 1.0.4, and with `deep_check_N046_A.md`, Section 5); the construction of dyadic cells; UR26 itself (only the two project checks and the numbers quoted there); Sections 4–8 of [Flat], which are not used here. Files with "blind" in the name were not opened.
