# Paper audit 2 — paper/haar-lp-two-weight

**Status: COMPLETE. First audit (finished 14:16 UTC): PASS WITH MINOR REVISIONS. Re-review round 1 (finished 14:21 UTC): PASS — no required changes remain.**

Auditor: paper auditor 2 (independent of paper auditor 1). Paper audited: `main.tex` / `main.pdf` as committed at the start of
the audit (md5 recorded in §5).

## 1. Blind checks, items 7–12 of STATUS.md

Procedure: for items 7, 8 and 10, the derivation below was written from the statements in `STATUS.md` (and the
definitions of §1.2 of the paper) **before** reading Remarks 10.1–10.3; the comparison with the paper's text follows each
derivation. For item 9, `constructor_C.md` §§1–3 was read before Remark 8.4. For items 11 and 12 the sources were read first.

### Item 7 (Remark 10.1, whole-line testing) — blind derivation
Whole-line testing: for all J ∈ 𝒟, finite 𝒜, σ: ∫_ℝ |T^𝒜_σ(χ_J w)|^p v ≤ C^ℝ_{A1} w(J), ∫_ℝ |T^𝒜_σ(χ_J v)|^{p′} w ≤ C^ℝ_{A2} v(J).
(1) (E_p) ⇒ whole-line testing with C^ℝ_{A1} ≤ 𝔑^p: take f = χ_J, ‖χ_J‖^p_{L^p(w)} = w(J).
(2) Swapped: the adjoint of T^𝒜_σ(·w): L^p(w) → L^p(v) is T^𝒜_σ(·v): L^{p′}(v) → L^{p′}(w) (T^𝒜_σ is a finite symmetric
    operator, ∫ T^𝒜_σ(fw)·gv = ∫ fw·T^𝒜_σ(gv)), so its norm is 𝔑 and C^ℝ_{A2} ≤ 𝔑^{p′}.
(3) ∫_J ≤ ∫_ℝ, so C_{A1} ≤ C^ℝ_{A1}, C_{A2} ≤ C^ℝ_{A2}.
(4) Theorem 1.1: 𝔑 ≤ C(p)𝒦 ≤ (C(p)/c(p))(C_{A1}^{1/p} + C_{A2}^{1/p′}).
Hence C_{A1}^{1/p}+C_{A2}^{1/p′} ≤ (C^ℝ_{A1})^{1/p}+(C^ℝ_{A2})^{1/p′} ≤ 2𝔑 ≤ (2C(p)/c(p))(C_{A1}^{1/p}+C_{A2}^{1/p′}): the local, the
whole-line and the global constants are all comparable. Nothing beyond Theorem 1.1 is needed. (For untruncated operators the
same holds once they are defined as limits of truncations: by (E_p), for f ∈ L^p(w) the series Σ_I σ_I(fw,h_I)h_I has all
finite partial sums with all signs bounded in L^p(v), hence is unconditionally convergent there (L^p(v) contains no c_0); and
Fatou gives the converse bounds. This is only needed if "whole-line testing" is read with untruncated operators.)

### Item 8 (Remark 10.3) — blind derivation (structure of the upper bound for p > 2)
Writing (fw,h_I) with the w-disbalanced decomposition (Δ_I(fw) = Δ_Iw·E^w_I f + (w-martingale difference of f)) and θ_I
= (θ_I − ½r^v_Iχ_I) + ½r^v_Iχ_I gives four sums: Σ_1 (difference × v-mean-zero part; Burkholder in L^p(v) and the quadratic
A_p constant), Σ_2 (paraproduct with symbol Δ_Iw into v-mean-zero parts; testing (B2) plus the adjoint condition (LT_p) when
p/2 > 1), Σ_3 (difference × ½r^v_Iχ_I; by duality a paraproduct of the swapped problem with symbol Δ_Iv; (B3) with the
embedding for exponents p′ ≤ 2), Σ_4 = Σσ_I ¼r^v_Ir^w_I⟨fw⟩_Iχ_I (dominated by ¼T_0(|f|w); (B4), (B5) through the two-weight
theorem for positive dyadic operators). The bounds of Theorem 1.3 for [w,v]_{p,p} and C_LT use only (B1), (B3), (B5). So for
p > 2, (B2) can enter only through the paraproduct bound for Σ_2 and (B4) only through the bound for Σ_4 — both are applications
of the positive-operator theorem. Growth as p ↓ 2: γ_p² = 2^{2/p}p(p−2)^{−2}(p²/(p−1)+(p+2)(p(p−1))^{1/(p−1)}) → 2·2·(4+4·2)/(p−2)²
= 48/(p−2)², so γ_p ~ √48/(p−2) = 4√3/(p−2), of order (p−2)^{−1}. The remark is correct provided the coefficient of
C_LT^{(p−2)/(2p)} in the upper bound (6.1) does not tend to 0 as p ↓ 2 (checked in the comparison below), and provided it is
phrased as a statement about the constant of the proof only (not about the true dependence on p, which is unknown; at p = 2
itself the bound is finite).

### Item 10 (Remark 10.2, bounded sequences a) — blind derivation
Let 0 < m = inf a ≤ M = sup a < ∞ and T^𝒜_{σa}u = Σ_{I∈𝒜}σ_Ia_I(u,h_I)h_I; let 𝔑^a, C^a_{A1}, C^a_{A2} be the best constants
in (E_p), (A1), (A2) with T^𝒜_σ replaced by T^𝒜_{σa}. For fixed finite 𝒜, f (or J) the map λ ↦ ‖Σ_{I∈𝒜}λ_I(fw,h_I)h_I‖_{L^p(v)}
(or the L^p(χ_Jv) norm) is a convex function of λ ∈ ℝ^𝒜, so its maximum on a box Π_I[−c_I, c_I] is attained at a vertex.
- Upper: (σ_Ia_I)_{I∈𝒜} ∈ [−M,M]^𝒜 = conv{Mε: ε ∈ {±1}^𝒜}, so 𝔑^a ≤ M𝔑, C^a_{A1} ≤ M^pC_{A1}, C^a_{A2} ≤ M^{p′}C_{A2}.
- Lower: (σ_I)_{I∈𝒜} = m^{−1}(σ_Ia_I·(m/a_I))_I with m/a_I ∈ (0,1], so (mσ_I)_I ∈ conv{(ε_Iσ_Ia_I)_I: ε ∈ {±1}^𝒜}, and
  m𝔑 ≤ 𝔑^a, m^pC_{A1} ≤ C^a_{A1}, m^{p′}C_{A2} ≤ C^a_{A2}.
- Hence, by Theorem 1.1 (𝔑 ≤ (C(p)/c(p))(C_{A1}^{1/p}+C_{A2}^{1/p′})):
  𝔑^a ≤ M𝔑 ≤ (M/m)(C(p)/c(p))((C^a_{A1})^{1/p}+(C^a_{A2})^{1/p′}), i.e. the L^p Sawyer-type theorem for {T_0(σa)}_σ with constant
  depending only on p and M/m (the necessity direction is trivial, constant 2). The constants c, C of "c𝔑 ≤ 𝔑^a ≤ C𝔑" are
  inf a and sup a. Nothing is obtained for unbounded a or inf a = 0 (then one side of the comparison is lost).
VALID as stated (pending comparison with the written remark).

### Comparison with the written remarks (read after the derivations above)

**Item 7, Remark 10.1 — VALID.** The written argument is exactly (1)–(4) above: (E_p) and its dual with f = χ_J give
(A1)_ℝ, (A2)_ℝ with constants 𝔑^p, 𝔑^{p′}; these imply (A1), (A2); Theorem 1.1 closes the loop. (A1)_ℝ, (A2)_ℝ are
defined with the truncations T^𝒜_σ, consistently with the rest of the paper; [NTV99] uses untruncated operators, and Remark 2.1
covers the passage (optional O3).

**Item 8, Remark 10.3 — VALID.** In the §9 display for p > 2, C_B2 occurs only in β_pC_Tr(p/2)^{1/2}C_B2^{1/p} (from K_par,
Lemma 4.5(b)) and C_B4 only in ¼C_Tr(p)C_B4^{1/p} (from K_0, Lemma 4.5(a)); [w,v]_{p,p}, C_LT and the Σ_3 term use only (B1),
(B3), (B5). The coefficient of γ_pK_3 in that display is 2β_pC_Tr(p/2)^{1/2} ≥ 2 (C_Tr ≥ 1 because C_2 ≤ C_1), so the proof's
C(p) ≥ 2γ_p ~ 4√3/(p−2) → ∞ as p ↓ 2 — the remark's reason is a correct sufficient reason (C_Tr(p/2) itself may also blow up as
p/2 ↓ 1, which the remark does not need). The remark speaks only of "the constant C(p) that our proof gives", notes that p = 2 is
handled without (LT_p), and says "We do not know whether this growth is necessary": correctly hedged.

**Item 9, Remark 8.4 — VALID.** Checked against `constructor_C.md` §§1–3 and its Theorem 3 (§3.4): Y-coronas with stopping when
⟨w⟩ doubles or halves, so ⟨w⟩_I ∈ [½Y_G, 2Y_G] inside a corona ("coronas on which ⟨w⟩_I is roughly constant" ✓); the packing
estimate (P_a) for the Λ-stopping intervals, Lemma 1/Corollary 2, bounded by C_B1^{a−1/(p−1)}∫_R(M_Rv)^{p′}w, i.e. from (e:MS)
and (B1) ✓; moments of the corona count by Dubins' upcrossing inequality for nonnegative (super)martingales ✓; the bound
C_LT ≤ c_1(p)C_B1^{2/(p−2)}(1+κ)^{9/8}, κ = C_MS/C_B1^{1/(p−1)} ✓, with C_MS identical to the paper's C_M. Normalization:
constructor C's C_LT has no factor ¼ inside (its §0), so the paper's C_LT equals 4^{−s} times it; the quoted bound therefore
holds for the paper's C_LT with the same c(p) (a fortiori). "Constants much larger" ✓ (constructor C §7: c_1(p) ≈ 2.5·10^{37},
9.3·10^{19} at p = 2.5, 3). The remark says the route is not reproduced, so the bound is clearly marked as not proved in the
paper. Optional O4: say "from (B1) and (e:MS)".

**Item 10, Remark 10.2 — VALID.** Identical to the derivation above, with c = inf a, C = sup a: (σ_Ia_I/C) ∈ [−1,1]^𝒜 gives the
upper bounds; (cε_I/a_I) ∈ [−1,1]^𝒜 writes T^𝒜_ε as c^{−1} times a convex combination of operators T^𝒜_{τa}; the norms and
the functionals F ↦ (∫_J|F|^pv)^{1/p} are convex. The conclusion 𝔑^a ≤ C(p)(C/c)((C^a_{A1})^{1/p}+(C^a_{A2})^{1/p′}) is right
(the C(p) here is C(p)/c(p) of Theorem 1.1, and the letter C is used both for sup a and for constants — optional O5).
The scope sentence ("nothing about sequences that are unbounded or not bounded away from 0", §1.4(a)) is correct.

**Item 11, §1.4(a) and the reading of [NTV99] — VALID (one optional wording change).** Source: the published full text of
[NTV99] (J. Amer. Math. Soc. 12 (1999), 909–928), obtained through the DOI landing text by a web search and read in a scratch file
outside the repository (a direct download of the publisher's PDF is refused, as `STATUS.md` also reports). Checked:
- p. 911 (introduction): "We will restrict ourselves to the L²-case exclusively. Our methods allow us to treat the L^p-case as
  well, but since the main result of our paper – Sawyer type theorem for Haar multipliers – fails in any L^p with p ≠ 2, we decided
  not to include the corresponding pieces." The paper's quotation is verbatim (the text extraction loses only the ≠ sign). The
  introduction also says that the Sawyer type theorem on Haar multipliers "is formulated and proved in Section 4" ✓.
- §4: "Let a = {a_J} be any sequence of real numbers. Define the operator T_0(a) ..." ; "At the present moment we are unable to
  answer this question for an individual operator T_0(a). We are quite sure that in general the answer is negative ... it surely
  holds when all a_J = 1 (the identity operator)"; "fix some sequence a = {a_J}_{J∈𝒟} of positive numbers and consider all the
  operators T_0(σa) ... σ is an arbitrary sequence of signs"; the theorem's testing condition (*) is
  ∫_ℝ|T_0(σa)(wχ_I)|²v ≤ C∫_I w and ∫_ℝ|T_0(σa)(vχ_I)|²w ≤ C∫_I v for all I ∈ 𝒟 and all σ — whole-line testing ✓. "All a_J = 1
  (the identity operator)" confirms the normalization "T_0(a) multiplies (f,h_J) by a_J", so a ≡ 1 is the family {T_σ} ✓.
- [NTV08] (individual Haar multipliers, well localized operators, p = 2): positive answer; consistent with [Vu16, §1], which
  states that [NTV08] proved the Sawyer-type testing conditions necessary and sufficient for well localized operators at p = 2,
  Haar multipliers included ✓.
- The logical claim "Theorem 1.1 contradicts the sentence if it is read as a statement about {T_σ} (or about a bounded above and
  below); it does not if the sentence refers to other a" is correct: the L^p version of the §4 theorem "for every fixed positive
  a" fails iff it fails for some a, and Theorem 1.1 with Remark 10.2 excludes bounded-above-and-below a. Both readings are given
  neutrally, and the summary paragraph says "it may refer to other sequences a" ✓.
- Optional O1: "expect a negative answer in general" is slightly weaker than the source ("We are quite sure that in general the
  answer is negative"); and "called there the main result" — it is so called in the introduction (p. 911), not in §4.
- Optional O2: "sequences a that are not bounded above and below" (§1.4(a), and question 2 of §10) can be misread as "neither
  bounded above nor bounded below"; "sequences a that are unbounded or not bounded away from 0" (the wording used two sentences
  earlier) is unambiguous.

**Item 12, citations to [Vu17] — VALID.** Source: arXiv:1504.05759v2 TeX (`\numberwithin{theorem}{section}`, lemmas share the
theorem counter). Numbering: Theorem 1.1 (introduction; single shift, quadratic A_{p,q} assumed, quadratic testing); §2: Lemmas
2.1, 2.2; §3: Lemma 3.1 "[σ,w]_{p,q} ≃ [w,σ]_{q′,p′}", Lemma 3.2 "𝒮 ≃ [σ,w]_{p,q}" (two-weight Stein inequality, proof via Stein's
inequality, originally [St]), Lemma 3.3 (p ≤ 2 ≤ q: quadratic = simple); Theorem 4.1 (dyadic square function: bounded ⟺ global
quadratic testing ⟺ local quadratic testing + quadratic A^b_{p,q}); Theorem 5.1 (under the quadratic A_{p,q} condition, a family
of shifts is ℛ-bounded ⟺ the direct and dual quadratic testing conditions hold). All four citations in Remark 6.3 and §1.4(e)
are correct, including the identification of the paper's [w,v]_{p,p} with Vuorinen's [σ,w]_{p,p} for σ = w dx (input), output v dx,
and hence [v,w]_{p′,p′} ↔ Vuorinen's [w,σ]_{p′,p′} (Lemma 3.1). Remark 6.3's alternative estimate of Σ_1 is a side remark and not
used. Also checked: [Vu17, §1] reports Nazarov's unpublished example "of a Haar multiplier ... and a pair of weights" for "some
exponent p ≠ 2", referring to [Vu16, §4] for the precise statement — consistent with "see also [Vu17, Section 1]" in §1.4(b).

## 2. The verified core as written

Read line by line: §2 (Remark 2.1, Lemma 2.2, the cited results, Theorem 2.3), §3 (Lemmas 3.1–3.2), §4 (Lemmas 4.1–4.5),
§5 (Theorem 5.1, Propositions 5.2–5.3), §6 (Propositions 6.1–6.2, proof of Theorem 1.2 including the duality for p < 2,
Remark 6.3), §7 (Lemmas 7.1–7.4, proof of Theorem 1.3(i), Remark 7.5), §8 (Lemmas 8.1–8.3, proof of Theorem 1.3(ii)),
§9. Every inequality and constant was recomputed by hand. Findings:

**Correct as written (constants rechecked):**
- Lemma 3.1 (a)–(d), the bound |θ^μ_I| ≤ 2χ_I, and the four-term splitting and duality identity of Lemma 3.2.
- Lemmas 4.1–4.4. In Lemma 4.5, K_0 = C_Tr(p)max(C_B4^{1/p}, C_B5^{1/p′}) and K_par = C_Tr(p/2)^{1/2}max(C_B2^{1/p}, 2C_LT^{(p−2)/(2p)}).
  The step in (b) is right: α_Iv(I) = |Δ_Iw|²⟨v⟩_I/⟨w⟩_I and (p/2)′ = s, so Treil's second condition is (LT_p) with C_2^s = 4^sC_LT.
- Theorem 5.1 and Propositions 5.2–5.3:
  - C_B1 ≤ 2^p min(C_A1, C_A2^{p−1}), including the swap.
  - C_B2 ≤ (2/A_p)^pC_A1, by averaging over σ with Khintchine.
  - C_B4^{1/p} ≤ 4(C_A1^{1/p} + β_pC_B2^{1/p}).
  - Conversely C_A1^{1/p} ≤ C_B1^{1/p} + β_pC_B2^{1/p} + ¼C_B4^{1/p}. The ancestors of J contribute at most ⟨w⟩_J on J, and
    ⟨w⟩_J^p v(J) ≤ C_B1w(J).
  - The duals of all of these.
- Proposition 6.1: constants 4β_p², β_pK_par, 2^{1+1/p′}pβ_p and ¼K_0; for p = 2, Σ_2 ≤ 4√2C_B2^{1/2} via Lemma 4.3.
- Proposition 6.2: K_1 and K_2; the bound C_LT^{1/(2s)} ≤ (s/4)^{1/2}K_2𝔑 via Lemma 4.4 with t = p/2.
- The p < 2 case: the constants of the swapped problem are permuted exactly as stated, and 𝔑_p(v,w) = 𝔑_{p′}(w,v).
- Lemma 7.1 (apart from R1 below): the drift ¼V_Ir^v_Ir^w_I; the martingale increments ½Δ_Iv(1−½r^w_I) on I_− and
  −½Δ_Iv(1+½r^w_I) on I_+, both of modulus ≤ |Δ_Iv|; Doob with constant (p′)′ = p and Burkholder with constant β_{p′} = β_p at
  the exponent p′; ρ = (v(J)/w(J))^{1/p′}; V_J ≤ C_B1^{1/p}ρ. Hence C_M ≤ Λ_p^{p′}. The proof uses nothing specific to p > 2.
- Lemmas 7.2–7.4 and the proof of Theorem 1.3(i):
  - C_MT ≤ C_B1^{p/((p−1)(p−2))}C_M.
  - The L^{p/2}-duality step, giving [w,v]² ≤ pC_B1^{1/(p−1)}Λ^{(p−2)/(p−1)}.
  - The second inequality of Theorem 1.3(i) uses C_B1^{1/p} ≤ Λ, and the exponents add up to 1.
- Lemma 8.1:
  - c_1 = β(β−1)2^{β−3} = (p−1)(p−2)/(2^{2/p}p²), because g″ ≥ β(β−1)(2^{β−2}+1) ≥ β(β−1)2^{β−1} for β < 2.
  - c_2 = 2αβ = 4(p+2)(p−1)/p², because 0 ≤ ∂_x∂_yF ≤ 2αβ.
- Lemma 8.2 (apart from R2 below): the telescoping bound C_B1^{2/p}v(J); the bound V_I^{2/p}W_I^{(p−2)/p} ≤ C_B1^{(p−2)/(p(p−1))}V_I^{p′−1};
  Hölder with (B5) and (e:MS).
- Lemma 8.3: the bootstrap C_LT ≤ ((s/4)K_Φ)^s on finite subtrees, with no circularity.
- Theorem 1.3(ii) in closed form, using C_M ≤ Λ^{p′} from Lemma 7.1:
  - (s/4)(4/c_1) = 2^{2/p}p³/((p−2)²(p−1));
  - (s/4)c_2/c_1 = 2^{2/p}p(p+2)/(p−2)².
- §9:
  - Λ ≤ p(p−1)K_3, the exponent count (p−2)/(p−1) + 1 + 1/(p−1) = 2, and γ_p;
  - the final display and the lower bound max(2, β_p)𝒦;
  - the p = 2 constants 4, 4√2, 4√2, ¼C_Tr(2).

**Errors found (both are typographical slips in labels, neither affects a statement or a constant):**
- **Lemma 7.1, proof (main.tex line 546).** The labels I_± are interchanged. Since Δ_If = ⟨f⟩_{I−} − ⟨f⟩_{I+}, the correct
  formulas are W_{I−} = W_I(1+½r^w_I), W_{I+} = W_I(1−½r^w_I), V_{I−} − V_I = +½Δ_Iv and P(I_−|I) = ½(1+½r^w_I). The paper
  writes the opposite signs. The displayed drift ½Δ_Iv(P(I_−|I) − P(I_+|I)) = ¼Δ_Iv r^w_I and the increments of Z_n in the next
  sentence are the correct ones, so the written sentence contradicts the display that follows it. This is fix F1 of hostile
  audit C (`AUDIT.md`: "in Prop. 2.1 step 1 replace I_± by I_∓ in both formulas"), which was not carried into the paper. → R1.
- **Lemma 8.2, proof (line 642).** "V_{I±} = V_I(1 ± x_I) and W_{I±} = W_I(1 ± y_I)" with x_I = ½r^v_I, y_I = ½r^w_I has the
  same interchange. It is harmless here, because ½(Φ_{I−}+Φ_{I+}) is symmetric and F(x,y) = F(−x,−y). With the correct labels
  the identity ½(Φ_{I−}+Φ_{I+}) − Φ_I = Φ_IF(x_I,y_I) holds directly. → R2.

**Numerical checks (evidence only).** I copied `code/check_lemmas.py` to `/tmp` and ran it single-threaded
(OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1, Python 3.12.3, NumPy 2.5.5): 20 checks, 0 failed, 4.4 s. Its output is
byte-identical to `code/check_lemmas.txt`. `code/` was not modified.

Own independent checks are in `code_audit2/audit2_checks.py`, with output in `audit2_checks.txt` (20 KB in total;
single-threaded; 42 s). They were written from the statements and do not reuse the authors' code. Weights are constant on
dyadic cells of [0,1), and all constants are the local constants over the tree. All six checks pass:
- the labels behind R1: ⟨w⟩_{I−} = ⟨w⟩_I(1+½r^w_I) and P(I_−|I) = ½(1+½r^w_I);
- Lemma 7.1, C_M ≤ Λ_p^{p′}:
  - for 9 values of p in [1.25, 6], including p < 2, and 6 structured weight pairs on depth-7 trees: the largest ratio is
    1.000, reached in trivial sharp cases such as v ≡ 1;
  - by an adversarial search over the weights on depth-3 trees: largest ratios 0.714, 0.999 and 1.000 at p = 1.25, 1.5 and 3;
- Theorem 1.3(ii) in closed form: largest ratio 0.033;
- Theorem 1.3(i): numerical lower bounds for [w,v]_{p,p} by L-BFGS-B over the coefficients. I validated this optimizer
  separately on small trees against random search; it does find values above the single-interval value C_B1^{1/p}.
  - Structured weights: the largest ratio to the bound is 0.674 = 1/√2.2.
  - Adversarial weights on depth-3 trees: largest ratios 0.671, 0.561 and 0.363 at p = 2.2, 3 and 6.

This is evidence only. It cannot exercise asymptotic regimes, and it does not test Theorem 5.1 or Theorem 1.2, which the
authors' script and the earlier audits cover.

## 3. Wording versus status

- **Main claims.** The abstract and §1 claim Theorems 1.1–1.3, which `STATUS.md` records as VERIFIED, with Theorem 1.3(ii) in
  the verified route. The explicit constants of §9 (BEYOND item 1) are not advertised anywhere. The abstract says only "with
  constants depending only on p".
- **Novelty.** §1.3, "Credits and novelty", is correct: "Theorem 1.2 is assembled from known tools … We did not find the
  statement in the literature … As far as we can tell, Theorems 1.1, 1.3 and 5.1 are new." The **abstract, however, says "with
  two new estimates showing that the copied list implies both extra conditions"**. This is an unhedged novelty claim and breaks
  the rule that novelty is phrased only as "new as far as we can tell". → R3.
- **BEYOND items.**
  - Remarks 10.1–10.3 are phrased as remarks with their (short) arguments.
  - Remark 8.4 says that the second route is not reproduced.
  - Remark 7.5 and the p ≤ 2 case of Lemma 7.1 are proved in the text (audit 1's items).
  - The paper never uses the word "verified" and makes no numerical claims.
  - The §10 questions are posed as open.
- **Scope.** All three parts of the scope are stated where they belong:
  - The family {T_σ} (signs, a ≡ 1) is in the abstract and §1.1.
  - The reading of the copied list is in §1.2 ("literal L^p copies"; the Carleson conditions "copied in square-function form")
    and in Remark 1.4(i)–(iii), including "we do not consider other ways of copying the Carleson conditions".
  - Sequences a are in §1.4(a) and Remark 10.2 (bounded above and below only; "nothing about sequences that are unbounded or not
    bounded away from 0").
- **Neutrality and overclaiming.**
  - §1.4 opens with "runs against the expectation … We have not found any proved statement in the literature that it
    contradicts".
  - It reports each source's own assertions, gives both readings of the [NTV99] p. 911 sentence conditionally, and ends with a
    summary that does not dismiss the counterexamples ("it may refer to other sequences a").
  - No source is described as wrong. The remark of [NTV97] is called an expectation, which is what it is ("strong
    indications").
  - The independent expert reading recommended by the hostile audit is respected: the paper claims no external validation, and
    the strongest sentence, "Thus Theorem 1.1 contradicts the sentence of [NTV99, p. 911] if that sentence is read as a statement
    about the family {T_σ}", is conditional and accurate.
- **Minor wording.** O1, O2 (§1.4(a)) and O6 (§1.1, parenthesis) are optional.

## 4. Citations and quotations

Sources were downloaded to `/tmp/hlp_audit2/` only: arXiv TeX sources of [Tr], [Vu16], [Vu17], [LT] and [ALSU]; the arXiv PDF of
[NTV97] v1; the published text of [NTV99]; arXiv API metadata; Crossref.

- **[NTV97] quote (§1.1).**
  - Compared character by character with `data/src/P011/main.tex` lines 2430–2437: verbatim, including "sufficient for two
    weight boundedness of our family $T_{\pm}$", "(which can be actually copied from the ``$p=2$'' case)" and "two weights
    estimate".
  - The location is right. The source uses `\setcounter{section}{-1}`, so "Concluding remarks" is §10. It is on p. 35 of the
    arXiv v1 PDF (36 pages).
  - The next sentence is the Cotlar–Sadosky reference ([CS2] in the source), as the paper says.
- **[NTV99] quote (p. 911).** Verbatim (see item 11).
- **[NTV97] Theorems 0.1–0.3 (§1.1, §1.2).**
  - Theorem 0.1: local testing (1/|J|)∫_J|T_σ(χ_Jw)|²v ≤ C⟨w⟩_J and the dual, sup over σ. This is (A1), (A2) at p = 2 ✓.
  - Theorem 0.2: (1) joint A_2; (2) Σ_{I⊆J}|Δ_Iv|²⟨w⟩_I|I| ≤ C v(J); (3) the same with v and w exchanged; (4) T_0 bounded.
    Together with Theorem 0.3 (testing for T_0f = Σ|I|^{−1}⟨f⟩_Iχ_Iα_I, α_I = |r^v_Ir^w_I||I|), this gives (B1)–(B5) at p = 2
    after multiplying by |J|. The paper's identification "for p = 2 the left side of (B2) equals Σ|Δ_Iw|²⟨v⟩_I|I|" is NTV97's
    condition 3 ✓.
  - The family is T_σ with signs, called T_± in §10 ✓.
- **[Tr] Theorem 2.1** (arXiv:1201.1455v3): Radon measures, dyadic cubes in ℝ^N, local testing with one constant,
  C_2 ≤ C_1 ≤ C(p)C_2 ✓. The attribution to [LSU] for general t ✓ (arXiv:0911.3437, "Two weight inequalities for discrete
  positive operators", which states that it includes the bilinear embedding of NTV 1999).
- **[LT]** (arXiv:1507.05570v1):
  - Theorem 1.8: p ≤ 2, one testing condition ✓.
  - Theorem 1.9: p > 2, direct plus "adjoint" testing condition for an auxiliary positive operator ✓.
  - §3: the counterexample (triadic; Lebesgue input measure, Cantor output measure) ✓.
- **[Vu16]** (arXiv:1412.2127v2):
  - The §1 quote "an example of a certain operator related to Haar multipliers for which the Sawyer type testing conditions
    with the exponent $p$ do not imply the corresponding quantitative two weight estimate" is verbatim ✓.
  - The §4 remark matches the paper's description, including T^μ_λf = Σλ_I⟨f,h_I⟩_μh_I with finitely many λ_I ≠ 0 and the
    testing constants 𝒯, 𝒯* ✓.
- **[ALSU]** (arXiv:2301.10046v2):
  - Remark 2: "for general Haar multipliers, the two weight T1 theorem fails for all p≠2, and a Bellman proof can be found in an
    unpublished note of F. Nazarov", citing "[NTV, page 911]", where their [NTV] is the JAMS 1999 paper ✓. So "relay [NTV99,
    p. 911]" is exact.
  - Remark 1 (unboundedness derived from the failure of the quadratic Muckenhoupt condition of [HV]) ✓.
  - Abstract and §1 (two-tailed A_p and both testing conditions) ✓.
- **[HV]** (arXiv:1608.07199): a positive dyadic operator L^p(σ;ℓ²) → L^p(ω) that arose in attempts at a two-weight L^p
  theory for H ✓. The "quadratic conjecture" is attributed to them by [ALSU, Remark 1] ✓.
- **[Hä]**: operator-valued (positive operators between Banach lattices) coefficients, characterized by L^∞ testing ✓. The
  published title (Crossref) is the one the paper uses; the arXiv title says "vector-valued".
- **[Vu17]**: see item 12 ✓.
- **Classical results.**
  - Burkholder [Bu88, Theorem 3.1] (numdam full text): "(p*−1)^{−1}‖S(f)‖_p ≤ ‖f‖_p ≤ (p*−1)‖S(f)‖_p", for Hilbert-space-valued
    martingales, p* = max(p, p′) ✓. The paper's (Bu), with F_0 = 0, is the special case d_0 = 0 ✓.
  - [Bu66] is the original square-function inequality ✓.
  - Doob's inequality with constant t′ ✓.
  - Khintchine: A_t = 1 for t ≥ 2 and B_t = 1 for t ≤ 2 by Hölder; optimal constants in [Haa] ✓.
  - The Sawyer maximal theorem [Sa] is cited only as the origin of Lemma 7.3 ✓.
- **Bibliographic data.**
  - Checked on Crossref and correct: [ALSU] J. Anal. Math. 156 (2025) no. 1, 27–33; [Bu66] Ann. Math. Statist. 37 (1966)
    1494–1504; [Haa] Studia Math. 70 (1981) no. 3, 231–283; [Hä] Israel J. Math. 219 (2017) no. 1, 71–114; [HV] Mathematika 64
    (2018) no. 1, 284–302; [LT] J. Funct. Anal. 275 (2018) no. 1, 45–72; [NTV99] J. Amer. Math. Soc. 12 (1999) no. 4, 909–928;
    [NTV08] Math. Res. Lett. 15 (2008) no. 3, 583–597; [Sa] Studia Math. 75 (1982) no. 1, 1–11; [Tr] Abel Symposia (2015)
    185–195; [Vu16] J. Fourier Anal. Appl. 22 (2016) no. 5, 1059–1075; [Vu17] Studia Math. 237 (2017) no. 1, 25–56.
  - Checked elsewhere and correct: [Du] Illinois J. Math. 6 (1962), 226–241 (Project Euclid / DML); [Bu88] Astérisque 157–158
    (1988), 75–94 (numdam); [CS] matches the reference lists of [NTV99] and of Trans. AMS 308 (1988) (MR 730075), including
    "versions"; [LSU] arXiv:0911.3437 title ✓.
  - **One error.** The title of [NTV97] in the bibliography, "*The* Bellman functions and two weight inequalities for Haar
    multipliers", is the title of the MSRI Preprint 1997-103 as cited in [NTV99]. The cited arXiv:math/9711209v1 is titled
    "Bellman functions and two weight inequalities for Haar multipliers" (arXiv listing, PDF title page, and `\title` in
    `data/src/P011/main.tex`). → R4.
  - Every bibliography item is cited, and every citation resolves.

## 5. Build and writing rules

- **Files audited.** These are unchanged from HEAD throughout the audit: `main.tex` md5 94153950ad0ffc69a6bacbca1f8d290d
  (790 lines); `main.pdf` md5 9dd7f9abfee28b5d719eeb213a92062d.
- **Build.** `main.tex` was copied to `/tmp/hlp_audit2/build/` and pdflatex (TeX Live) was run three times; all three exited
  with 0.
  - `main.log` contains no "Warning", no undefined references or citations, and no Overfull/Underfull boxes.
  - The rerunfilecheck reports that `main.out` is unchanged.
  - The PDF has 16 pages.
- **Committed PDF matches the source.**
  - `pdftotext -layout` of the rebuilt and the committed PDF are identical (empty diff).
  - The files have the same size (473812 bytes). The binary difference is limited to /CreationDate, /ModDate and /ID
    (68 bytes).
- **Metadata (pdfinfo, committed PDF).** Author "Curated by Paata Ivanisvili"; Creator and Producer empty; Title set; no
  Subject or Keywords.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, rendered exactly as "Curated by Paata Ivanisvili"
  (not upper-cased) on p. 1 and in the even-page running heads ✓.
- **Last line before the bibliography.** Lines 726–728: `\subsection*{Acknowledgments}`, then the prescribed acknowledgment
  sentence (line 727, identical character for character to the sentence fixed in the task, with no trailing text), then a
  blank line and `\begin{thebibliography}` ✓. I do not repeat the sentence here because of the writing rule.
- **Names.** I searched `main.tex` and the PDF text for company, lab, product and agent names and for e-mail domains,
  case-insensitively, with patterns for the usual technology-company, lab and product names plus "agent", "AI", "LLM", "@"
  and ".com". The only real hits are on line 727, the required acknowledgment line. The other matches (lines 173, 765,
  768) are "llm" inside "Bellman". ✓
- **Repository hygiene for this audit.** Downloads went to `/tmp/hlp_audit2/` only. I wrote this file and nothing else in the
  repository, apart from the optional `code_audit2/` described in §2. I ran no git write commands.

## Verdict

**PASS WITH MINOR REVISIONS.**

- **Items 7–12.**
  - Item 7 (Remark 10.1): VALID.
  - Item 8 (Remark 10.3): VALID.
  - Item 9 (Remark 8.4): VALID.
  - Item 10 (Remark 10.2): VALID.
  - Item 11 (§1.4(a), reading of [NTV99] §4): VALID, with optional wording changes O1 and O2.
  - Item 12 ([Vu17] citations): VALID.
- **The core.** Theorems 1.1–1.3, Theorem 5.1 and §§3–9 are correct as written, with the constants checked. There are two
  typographical label slips in proofs (R1, R2). They affect no statement and no constant.
- **The authors' checks** reproduce exactly.
- **Build, metadata, author line, acknowledgment line and names** are all in order.
- **Required changes.** One wording change in the abstract (the novelty rule) and one bibliographic title.

### Required changes
- **R1.** Lemma 7.1, proof, main.tex line 546 (labels interchanged; this is hostile audit C's fix F1).
  - Replace `For $I\in\cD_n(J)$ we have $W_{I_\pm}=W_I(1\pm\frac12r^w_I)$ and $V_{I_\pm}-V_I=\pm\frac12\Delta_Iv$. Hence
    $P(I_\pm\,|\,I)=\frac12(1\pm\frac12r^w_I)$,`
  - by `For $I\in\cD_n(J)$ we have $W_{I_\pm}=W_I(1\mp\frac12r^w_I)$ and $V_{I_\pm}-V_I=\mp\frac12\Delta_Iv$. Hence
    $P(I_\pm\,|\,I)=\frac12(1\mp\frac12r^w_I)$,`
  - The rest of the proof is unchanged and is then consistent with this sentence.
- **R2.** Lemma 8.2, proof, line 642.
  - Replace `$V_{I_\pm}=V_I(1\pm x_I)$ and $W_{I_\pm}=W_I(1\pm y_I)$` by `$V_{I_\pm}=V_I(1\mp x_I)$ and
    $W_{I_\pm}=W_I(1\mp y_I)$`.
  - The displayed identity is then literally true with F as defined in Lemma 8.1.
- **R3.** Abstract, line 47 (novelty only as "new as far as we can tell").
  - Replace `with two new estimates showing that the copied list implies both extra conditions`
  - by `with two estimates, new as far as we can tell, showing that the copied list implies both extra conditions`.
- **R4.** Bibliography, [NTV97], line 765: the title of arXiv:math/9711209v1 has no article.
  - Replace `\emph{The Bellman functions and two weight inequalities for Haar multipliers}, preprint (1997), arXiv:math/9711209.`
  - by `\emph{Bellman functions and two weight inequalities for Haar multipliers}, preprint (1997), arXiv:math/9711209.`
  - The [NTV99] entry keeps "The …", which is the published title.

After R1–R4, recompile (three passes) and recommit the PDF with the same metadata.

### Optional changes
- **O1.** §1.4(a), line 171.
  - Replace `the Sawyer-type theorem, called there the main result of the paper, is formulated` by `the Sawyer-type theorem,
    which the introduction of \cite{NTV99} (p.~911) calls the main result of the paper, is formulated`.
  - Replace `and expect a negative answer in general` by `and write that they are ``quite sure that in general the answer is
    negative''`. This is the source's wording, which is slightly stronger.
- **O2.** §1.4(a), line 171: replace `if the sentence refers to sequences $a$ that are not bounded above and below` by `if the
  sentence refers to sequences $a$ that are unbounded or not bounded away from $0$`. Likewise in §10, question 2 (line 720):
  replace `for some $a$ that is not bounded above and below` by `for some $a$ that is unbounded or not bounded away from $0$`.
  This avoids the reading "neither bounded above nor bounded below".
- **O3.** Remark 10.1, line 701: after "as in \cite{NTV99}" add ` (there with untruncated operators; see
  Remark~\ref{r:trunc})`. This makes explicit that (A1)_ℝ and (A2)_ℝ keep the truncations T^𝒜_σ.
- **O4.** Remark 8.4, line 674: replace `proves a packing estimate for the stopping intervals from \eqref{e:MS}` by `proves a
  packing estimate for the stopping intervals from \eqref{B1} and \eqref{e:MS}`. This matches constructor C, Lemma 1.
- **O5.** Remark 10.2: write the bounds of a as $0<m\le a_I\le M<\infty$ instead of $c$, $C$, and the conclusion as
  $\NN^a\le\frac{C(p)}{c(p)}\frac Mm\big((C^a_{A1})^{1/p}+(C^a_{A2})^{1/p'}\big)$ with $C(p)$, $c(p)$ as in
  Theorem~\ref{t:main}. At present the letters $C$, $c$ and $C(p)$ are reused with other meanings.
- **O6.** §1.1, line 66: the parenthesis `(Section~10, ``Concluding remarks'', item~1), p.~35 of arXiv:math/9711209v1)` reads
  as unbalanced. Suggested: `(Section~10, ``Concluding remarks'', first item, p.~35 of arXiv:math/9711209v1)`.

### Note on public claims
The paper's wording is neutral and claims no outside validation. The hostile audit's recommendation of an independent expert
reading before any public claim is a process matter outside the paper, and it still applies. Nothing in this audit replaces it.

## Re-review (round 1)

**Inputs.**
- `REVISIONS.md` (round 1).
- The pre-revision source `/tmp/hlp_main_before_rev.tex`, whose md5 94153950… equals the version audited above.
- The revised `main.tex`, md5 4ba251285e303b0e294b368172d04d6a, and `main.pdf`, md5 427405a6f1a2b0f6c857443b26f1221b. Both md5
  sums match `REVISIONS.md`.

`diff` shows exactly 17 changed lines: 47, 66, 106, 171, 193, 239, 546, 642, 674, 694, 701, 705, 707, 709, 720, 722 and 765.
Each one is listed in `REVISIONS.md`, and nothing else changed. In particular the preamble, the author line, every statement
and every proof outside lines 546 and 642, and the acknowledgment line are byte-identical.

### (1) Changes requested by this audit
- **R1 (l. 546). Applied verbatim.**
  - With W_{I±} = W_I(1∓½r^w_I), V_{I±} − V_I = ∓½Δ_Iv and P(I_±|I) = ½(1∓½r^w_I), the following display is now literally
    correct: E[X_{n+1}−X_n|𝓕_n] = ½Δ_Iv(P(I_−|I) − P(I_+|I)) = ¼Δ_Iv r^w_I.
  - The increments of Z, ½Δ_Iv(1−½r^w_I) on I_− and −½Δ_Iv(1+½r^w_I) on I_+, also agree with the sentence. The sentence and
    the display are now consistent.
- **R2 (l. 642). Applied verbatim.** V_{I−} = V_I(1+x_I) and W_{I−} = W_I(1+y_I), so ½(Φ_{I−}+Φ_{I+}) − Φ_I = Φ_IF(x_I,y_I)
  holds directly with F as in Lemma 8.1.
- **R3 (abstract). Applied verbatim:** "with two estimates, new as far as we can tell, showing that …".
- **R4 ([NTV97]). Applied:** the title is now "Bellman functions and two weight inequalities for Haar multipliers", the arXiv
  title. The [NTV99] entry keeps its published title.
- **O1. Applied.**
  - "which the introduction of [NTV99] (p. 911) calls the main result of the paper" ✓.
  - "quite sure that in general the answer is negative" is verbatim from [NTV99, §4] ("We are quite sure that in general the
    answer is negative, but there may exist …") ✓.
- **O2. Applied twice** (§1.4(a) and §10, question 2): "unbounded or not bounded away from 0" ✓.
- **O3. Applied:** "(there with untruncated operators; see Remark 2.1)" ✓.
- **O4. Applied:** "from (B1) and (e:MS)" ✓.
- **O5. Applied and checked.** The bounds are 0 < m ≤ a_I ≤ M < ∞.
  - Upper bounds: (σ_Ia_I/M) ∈ [−1,1]^𝒜, so 𝔑^a ≤ M𝔑 and (C^a_{A1})^{1/p} ≤ MC_{A1}^{1/p}, and similarly for C^a_{A2}.
  - Lower bounds: m/a_I ≤ 1, so (mε_I/a_I) ∈ [−1,1]^𝒜. This gives m𝔑 ≤ 𝔑^a and mC_{A1}^{1/p} ≤ (C^a_{A1})^{1/p}, and
    similarly for C^a_{A2}.
  - Theorem 1.1 gives 𝔑 ≤ C(p)𝒦 and c(p)𝒦 ≤ C_{A1}^{1/p} + C_{A2}^{1/p′}, hence 𝔑 ≤ (C(p)/c(p))(C_{A1}^{1/p} + C_{A2}^{1/p′}).
  - Combining these: 𝔑^a ≤ M𝔑 ≤ M(C(p)/c(p))(C_{A1}^{1/p} + C_{A2}^{1/p′}) ≤ (C(p)/c(p))(M/m)((C^a_{A1})^{1/p} + (C^a_{A2})^{1/p′}).
    This is exactly the stated conclusion, with c(p) and C(p) as in Theorem 1.1 ✓.
  - The closing sentence, "bounded above and bounded away from 0 … depending on p and M/m", is correct.
  - The letters m and M do not clash locally. Elsewhere M denotes subscripted maximal operators, and m an index in the proof
    of Lemma 4.1.
- **O6. Superseded** by audit 1's R2. The parenthesis on l. 66 now reads "(Section 10, "Concluding remarks", item 1, p. 35 of
  arXiv:math/9711209v1)" and is balanced ✓.

### (2) Changes requested by audit 1
- **R1** is the same change as my R4 ✓.
- **R2** is the parenthesis on l. 66 ✓.
- **O1 (Remark 2.1, l. 193). Correct.** The converse now fixes σ′ and σ″ on all of 𝒟∖𝒜, independently of n.
  - Since 𝒜 is finite and (𝒜_n) exhausts 𝒟, we have 𝒜 ⊆ 𝒜_n for large n. Then σ′ and σ″ equal +1 and −1 on 𝒜_n∖𝒜, so the
    identity of the first sentence applies with 𝒜′ = 𝒜_n.
  - Passing to the limit (which exists by assumption, a.e. or in L^p(v)) gives T^𝒜_σ(fw) = ½(T_{σ′}(fw) + T_{σ″}(fw)), hence
    𝔑 ≤ sup_σ‖T_σ(·w)‖.
  - The earlier wording left the dependence of σ′ and σ″ on 𝒜′ implicit. This is an improvement and introduces no error.
- **O2 (l. 106). Correct, checked against `data/src/P011/main.tex`.**
  - [NTV97, Theorem 0.2] condition (1) is "⟨v⟩_J⟨w⟩_J ≤ C < ∞". This is (B1) at p = 2, with no factor |J|; the old text had
    "(B1)–(B5) … multiplied by |J|", which was inexact for (B1).
  - Theorem 0.2 conditions (2) and (3), multiplied by |J|, are (B3) and (B2) at p = 2.
  - Theorem 0.3 conditions (1) and (2), with α_I/|I| = |r^v_Ir^w_I|, multiplied by |J|, are (B4) and (B5).
  - "The remaining conditions of [NTV97, Theorems 0.2 and 0.3]" is to be read as the remaining four of the five conditions,
    as in §1.1 ("five explicit conditions … [NTV97, Theorems 0.2 and 0.3]") and in [NTV97, §10, item 2] ("the 5 conditions in
    our list"). Condition (4) of Theorem 0.2, the boundedness of T_0, is replaced by the two conditions of Theorem 0.3.
    Accurate; see optional P3 for a more explicit wording.
- **O3 (§9, l. 694)**, "a quantitative form" ✓.
- **O4 (l. 239)**, "proved in [LSU]" ✓.
- **O5 (§10, question 4)**, "is reported not to suffice (Nazarov's unpublished example …)". The content is correct; see the
  optional polish P2.
- Audit 1's O6 and O7 were not applied, which is acceptable: they are optional, and audit 1 itself states that the constant
  4√2 is correct.

### (3) Build and writing rules
- **Build.** The revised `main.tex` was copied to `/tmp/hlp_audit2/build_r1/` and pdflatex was run three times; all exited
  with 0.
  - The log has no warnings (the only match for "warning" is the infwarerr package banner), no undefined references, and no
    Overfull/Underfull boxes. `main.out` is unchanged.
  - The PDF has 16 pages.
- **Committed PDF matches the source.**
  - `pdftotext -layout` of the rebuilt and the committed PDF are identical, and the sizes are equal (474677 bytes).
  - The binary difference is limited to /CreationDate, /ModDate and /ID (68 bytes).
- **Metadata (committed PDF).** Author "Curated by Paata Ivanisvili"; Creator and Producer empty; title unchanged.
- **Unchanged lines.**
  - `\hypersetup` (l. 6) and `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 41) are unchanged.
  - The acknowledgment sentence (l. 727) is unchanged and is still the last line before the bibliography.
  - The name search finds only l. 727.
- **Code.** `code/` is unchanged since the first audit (files dated 13:37; last commit 13:42, before the audit). The rerun of
  `check_lemmas.py` (single-threaded, in `/tmp`) is identical to `code/check_lemmas.txt`: 20 checks, 0 failed.

### Optional polish (not required; the paper is correct without these)
- **P1 (l. 171).** "the authors write that they cannot decide … and write that they are ``quite sure …''" repeats "write".
  Suggested: "… (at $p=2$) and that they are ``quite sure that in general the answer is negative''." The repetition comes from
  the wording of my O1.
- **P2 (l. 722).** "is reported not to suffice (Nazarov's unpublished example, as reported in \cite{Vu16})" repeats
  "reported". Suggested: "is reported not to suffice (Nazarov's unpublished example; see \cite{Vu16})".
- **P3 (l. 106).** Optionally name the conditions: "\eqref{B2}, \eqref{B3} are conditions (3), (2) of
  \cite[Theorem~0.2]{NTV97} and \eqref{B4}, \eqref{B5} are conditions (1), (2) of \cite[Theorem~0.3]{NTV97}, multiplied by
  $|J|$".

### Verdict (round 1)
**PASS.** All required changes of both audits are applied correctly. The optional changes that were applied are correct and
introduce no error. The build is clean, the committed PDF matches the source, and the metadata, author line and acknowledgment
are unchanged. No required changes remain, and the paper may be marked final. The note on public claims above still applies.
