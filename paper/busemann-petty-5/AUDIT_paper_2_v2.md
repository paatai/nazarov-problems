# AUDIT_paper_2_v2 — paper/busemann-petty-5, version 2

Paper auditor 2, version 2. The report was written incrementally: the header first, then the sections below as the audit
proceeded.

## Header

- **Audited.** `paper/busemann-petty-5/main.tex`, md5 `d78577e08b2bade4102091f9a07f11a4` (checked; commit `dc6bb2cf`), and the
  working-tree `main.pdf`, md5 `9a99b874fb11c6ff9ea273e2f2ab295e` (checked; 25 pages; not committed — the committed PDF is
  version 1 and was neither overwritten nor deleted). `STATUS.md`, section "Version 2".
- **Date.** 2026-12-10 (UTC).
- **Read.** Version-2 `main.tex` in full; the version-2 PDF text; `STATUS.md`; version 1 (`git show 02ff9dc7:paper/busemann-petty-5/main.tex`)
  and its two audits `AUDIT_paper_1.md`, `AUDIT_paper_2.md`; `targets/busemann-petty-5-8/AUDIT.md` (first-pass verdict, note after the
  paper audits, "Coordinator's verdict, second pass"); `constructor_B.md`, `audit_hostile_B.md`, `blind_statements_B.md`,
  `blind_reconstruction_B.md`, `NOTE.md`; the scripts and outputs in `code/` that version 2 added, and their originals in `code_B/`,
  `code_hostile_B/`, `code_blind_B/`.
- **Literature consulted.** Alfonseca–Kim, Canad. J. Math. 67 (2015) (journal text, DOI 10.4153/CJM-2013-039-4, and arXiv:1304.3359);
  Alfonseca, arXiv:1303.3880 (LaTeX source); Coddington–Levinson 1955, Ch. 13 §4 (full-text search of the 1955 edition); Gardner,
  Cor. C.2.11 (through its citation in Alfonseca 2010); publisher and arXiv metadata for the bibliographic data.
- **Source md5s** (all equal to the values in `STATUS.md`): `AUDIT.md` `21342434…`, `NOTE.md` `0ca17982…`, `constructor_B.md`
  `37ccde3d…`, `audit_hostile_B.md` `d4b5cc60…`, `blind_statements_B.md` `fe69e47a…`, `blind_reconstruction_B.md` `289eeb41…`.
- **Scratch.** `paper/busemann-petty-5/code_audit2_v2/`, with my three scripts and their outputs (`theta_count.py`, `radon_slicing.py`,
  `jets_n6_check.py`, each with its `.txt` output). Reruns and builds were done in `/tmp/a2v2/`.
- **No git writes.** I did not edit `main.tex`, `main.pdf`, `STATUS.md`, `code/` or anything under `targets/`.
- **Independence.** I did not read `AUDIT_paper_1_v2.md` or `code_audit1_v2/`.
- **Record change during the audit.** Commit `9e7efddb` (2026-12-10 08:43 UTC) corrected the record while this audit was running.
  I noticed it only after the report was complete, including my ruling in §2 and the alternative wording C1–C5. I then read
  only the record part of that commit, the diffs of `targets/busemann-petty-5-8/AUDIT.md` and `NOTE.md`. Its effect on this report
  is stated in §2, in R3 and under "For the coordinator". Nothing else was changed because of it.

## Verdict

**PASS WITH FIXES.**

- **Mathematics: no error found.** I re-derived the new results of §5 and checked every proof line by line. This includes all of
  Theorem 5.14 and its smoothness step marked ‡ (l. 622), which is correct (§1.5 below). The changed version-1 statements are correct,
  the fixes of both version-1 audits are preserved, and the renumbering broke nothing in the paper.
- **Numerics: all quoted numbers confirmed.** I reran the 19 second-pass jobs of §8 from copies, and all outputs are byte-identical to
  the stored ones. I also wrote three independent checks by other methods, which agree with the paper:
  - an argument-principle count of the roots of Q_k for every k ≤ 64, with rigorous interval bounds;
  - a direct slicing test of (BP5) for Radon meridians in n = 3, …, 8;
  - an exact recomputation of the n = 6 jet example.
- **Scope.** "Every even n ≤ 130" is mathematically correct. I confirmed the root condition for every k ≤ 64 independently (§3.3).
  - Measured against the record as it stood when the audit began, the wording could stay, and that was my ruling (§2).
  - The record has since been corrected (commit `9e7efddb`). Under the two-pass protocol, the VERIFIED range is even n ≤ 122, and
    124 ≤ n ≤ 130 was checked by the blind reconstruction only. Against that record, the five unqualified statements of n ≤ 130
    claim more than is verified. R3 qualifies them and keeps n ≤ 130 as a disclosed extension.
- **Three required fixes, all wording only.** No proof changes. R3 changes the stated range of Theorems E(d) and 5.23.
  - **R1.** At l. 88, l. 539 and l. 176 the paper says that Alfonseca–Kim's Lemma 5.2 computes the equatorial second derivative for all
    n ≥ 5. In fact the lemma states only C² regularity; the second derivative is computed in its proof, and only for odd n.
  - **R2.** At l. 176 the paper understates what the blind reconstruction of the second pass had been shown.
  - **R3.** At l. 52, 161, 165, 685 and 708, state the range verified by both passes, n ≤ 122, and qualify the extension to
    n ≤ 130 as one-pass. This is the wording C1–C5 of §2.
- **Build and formalities.** The fresh build is clean, and all formal requirements are met (§5).

## 1. Mathematics

I re-derived the key statements from the definitions before reading the proofs in detail. Numbers refer to the version-2 PDF; the
label-to-number map was read from the `.aux` file of my fresh build.

### 1.1 Notation and constants (l. 465–473)

- **The constant C.** At s = 0 we have H(0) = Z and 𝒜_n[g](0) = c_n N_n R^{n−1}, so C = c_n N_n Z R^{n−1}.
- **The moment μ.** At s = 1 we have H(1) = R and 𝒜_n[g](1) = c_n μ, which gives (eq:muvalue): μ = N_n Z R^{n−2}.

### 1.2 The Euler form (Lemma 5.3, Proposition 5.4)

- **Lemma 5.3.** I checked d/dt(t^a F) = t^{a−1}(δ + a)F. Applied k times to t^{k−1/2}W, it gives t^{−1/2}P_k(δ)W, and multiplying by
  2s = 2t^{1/2} gives the identity. The kernel of D_k = 2s d^k/dt^k on C^k(0,1] consists of the polynomials in t of degree less than k.
- **Equation (eq:Ik).** It follows from s^{n−3}𝒜_n[g] = c_n I_k, since n − 3 = 2k − 1.
- **Proposition 5.4, forward direction.** H = C′s^{2k−1}/I_k is in C^k(0,1].
- **Proposition 5.4, converse.** D_k[I_k − C′s^{2k−1}/H] = 0, so the bracket is a polynomial in t of degree less than k. Both terms
  are O(t^{k−1/2}), so the polynomial vanishes. There is no factor (k−1)!; hostile finding F4 is fixed.
- **Angle form.** δ = (s/2) d/ds = (1/2) tan α d/dα.
- **Attribution.** The attributions in the paragraph after Proposition 5.4 match the record.

### 1.3 Endpoint expansions (Propositions 5.6 and 5.8, Corollary 5.9)

**Proposition 5.6.**
- I re-derived the main steps:
  - J ∈ C¹[0,1] by Tonelli's theorem, using p − 1 > −1, that is n > 4;
  - J′(1) = (n−4)μ′, and H′(1) = −R(3 − n + (n−4)μ′/μ) = R − r_e;
  - μ′ > μ, hence r_e > 0;
  - H(cos β) = R cos β + (r_e/2)β² + o(β²), using only H ∈ C¹ near 1.
- **Part (a).** A ridge would force h = R cos β near β = 0, which is incompatible with r_e > 0; strict convexity then follows from
  Corollary `cor:rev`.
- **Part (b).** It follows by Lemma `lem:curv`.
- **Part (c).** H_E′(1) = (R² − Z²)/R. For n = 6, μ = (2/3)ZR⁴, so (eq:ellcond) reads μ′ = (1/3)R²Z(2R² + Z²), as stated.

**Proposition 5.8.**
- **Hypotheses.** The expansion at the pole uses only twice differentiability of ∂M at (R,0), in graph form x = X(y). The relation
  r_e r_p = RZ needs, in addition, twice differentiability at (0,Z). The statement says exactly this.
- **Derivation.** I re-derived:
  - ρ² = R² + (1 − Rκ_e)y² + o(y²);
  - g(z) = R^{n−1}(1 + ½(n−1)(1 − Rκ_e)z²) + o(z²);
  - ∫x²w = N_n/(n−1);
  - H(s) = Z(1 − ½(1 − Rκ_e)s²) + o(s²);
  - h(α) = Z cos α + ½RZκ_e α² + o(α²).
- **Face argument.** A horizontal top segment of half-length r₀ > 0 would give h(α) ≥ Z cos α + r₀ sin α, which contradicts the
  O(α²) expansion.
- **Conclusion.** Lemma `lem:curv`, rotated, excludes κ_p = 0 and gives 1/(2κ_p) = ½RZκ_e. Hence κ_e > 0 and r_e r_p = RZ. For
  E_{R,Z}: (Z²/R)(R²/Z) = RZ.

**Corollary 5.9** follows directly.

### 1.4 Jets (Theorem 5.10, Corollary 5.11†, Remarks 5.12† and 5.15†)

**Theorem 5.10.**
- **Where the relations come from.** Relation (i)_j comes from the Volterra form near s = 0; relation (ii)_m comes from (eq:euler)
  near s = 1, with q = 1 − s².
- **Which coefficients enter.** The equatorial coefficient e_j depends on E_0, …, E_j only, and the polar coefficient p_m on
  P_0, …, P_m only.
- **(i)_j is affine in P_j.** Since [1/H]_{2j} = −P_j/Z² + (terms in P_1, …, P_{j−1}), the pivot is −C′/Z² ≠ 0.
- **(ii)_m is affine in E_{m+k}.** E_{m+k} enters only through the k-th q-derivative of 1/Σ_j E_j q^j, with a nonzero pivot.
- **The triangular solve.** In the order (i)_1; then (ii)_m and (i)_{m+k} for m = 0, 1, …, the data E_1, …, E_{k−1} are free and
  everything else is determined. So the jet space over (R,Z) has dimension k − 1.
- **Exact recomputation.** My code (§3.5) confirms all of this for k = 2 through E_5 and P_4: every relation is affine in its unknown,
  with a nonzero pivot, and it does not involve the coefficients not yet determined.

**Corollary 5.11†.**
- Both curvature radii are positive and finite (Propositions 5.6 and 5.8). So contact of infinite order at the two points is
  equivalent to equality of the Taylor series of the support functions at the two normals.
- "Order 2k − 2" is right, because E_j enters at order 2j in β.
- For n = 6, E_1 = (r_e − R)/2.

**Remark 5.12†.**
- From I_j′ = 2s(j−1)I_{j−1} I get μ_{k−1} = C′((2k−1)u(1) + u′(1))/(2(k−1)).
- In general μ_{k−i} is a combination of u(1), …, u^{(i)}(1), and the coefficient of u^{(i)}(1) is C′/(2^i (k−1)⋯(k−i)) ≠ 0.
- The passage between u^{(i)}(1) and E_1, …, E_{k−1} is triangular, since q^j vanishes to order j at s = 1.
- μ_k = C′/R for every solution, consistent with (eq:muvalue).
- The two forms of (eq:moments) agree under z = cos ψ (hostile finding F5 is fixed).

**Remark 5.15†.**
- At the ball, the linearization multiplies the degree-2m component by 1 + (n−1)λ_{2m}. This vanishes for m = 1 (λ_2 = −1/(n−1))
  and for no m ≥ 2, since |λ_{k+2}/λ_k| < 1 (l. 452).
- The transfer to E_{R,Z} uses the GL(n)-invariance.

### 1.5 Theorem 5.14, including the step marked ‡ (l. 613–623)

**Ruling: the smoothness step is correct**, and so is the rest of the proof.

- **Why the step is needed.** Theorem 5.10 concerns jets of g and H at the two points, so ∂M must be smooth near (R,0) and (0,Z).
  The theorem assumes only that h is real-analytic on a neighbourhood of [0, π/2].
- **The step.**
  - For a support function h ∈ C², the boundary point with outer normal n(α) = (sin α, cos α) is x(α) = h n + h′ n′, and
    x′(α) = (h + h″)(α) n′(α). Where h + h″ > 0, the map α ↦ x(α) is a regular parametrization, real-analytic when h is.
  - **At α = π/2.** Proposition 5.6 gives h(π/2 + β) = R cos β + (r_e/2)β² + o(β²). Since h ∈ C², this gives h′(π/2) = 0 and
    h″(π/2) = r_e − R, so h + h″ = r_e > 0. Hence ∂M is a regular C^∞ curve near x(π/2) = (R,0), with curvature 1/r_e. In
    particular it is twice differentiable there in the graph sense required by Proposition 5.8.
  - **At α = 0.** Proposition 5.8 gives h(α) = Z cos α + (RZ/(2r_e))α² + o(α²). Since h ∈ C², this gives
    h(0) + h″(0) = RZ/r_e > 0, so ∂M is a regular C^∞ curve near (0,Z).
- **The rest of the proof.**
  - **(a).** Theorem 5.10 determines all P_j from E_1, …, E_{k−1}. H = h∘arcsin is real-analytic on [0,1), so its Taylor
    coefficients at 0 determine H on [0,1) by the identity theorem. This determines h on [0, π/2), by continuity on [0, π/2], and
    by symmetry K. The moment form follows from Remark 5.12.
  - **(b).** E_{R,Z} has a real-analytic support function, the same R and Z, and free data E_j^ell. For n = 6, E_1 = E_1^ell is
    equivalent to r_e = Z²/R.
- **Labels.** The ‡ mark is accurate under its definition at l. 174 ("Arguments written for this paper and not checked by any of the
  passes described here"). The † mark on the theorem matches the record: only the hostile audit checked it.

### 1.6 Radon meridians (Lemmas 5.16–5.18, Theorem 5.19)

**Lemma 5.16.**
- I checked that "Radon" is equivalent to Hu = RZ, with the constant fixed at s = 0.
- With g = u^{n−1}, the Volterra form becomes u = T[u], and C = c_n N_n Z R^{n−1}.

**Lemma 5.17.**
- For the substitution y = x√(1+γ)/√(1+γx²): 1 − y² = (1 − x²)/(1 + γx²) and dy = √(1+γ)(1 + γx²)^{−3/2}dx.
- Hence ∫(1 + γx²)^{−(n−1)/2}w = N_n/√(1+γ), and u_b(sx)^{n−1} integrates to R^{n−2}N_n u_b(s).
- It is valid for every n ≥ 3 and γ > −1, including the hyperbolic continuation b < −R^{−2}, on the stated interval.

**Lemma 5.18.**
- **First case.** If b ≤ b(σ) = β on (0,σ], then u_β is defined on [0,σ] and u ≥ u_β there. Lemma 5.17 then gives
  T[u](σ) ≥ T[u_β](σ) = u_β(σ) = u(σ) = T[u](σ), so equality holds in the integral. Since w > 0, this forces u = u_β on [0,σ].
- **Second case.** The right-hand side R^{−2} + βt² is positive on [0,σ]: it decreases in t if β < 0 and is at least R^{−2}
  if β ≥ 0.
- **Support-line bound.** b ≥ −R^{−2} uses h_M(e_1) = R. This holds because the right boundary of M is even and concave in y, so its
  maximum is at y = 0.

**Theorem 5.19.**
- **Finite b₀.** If b(σ₀) > b₀, then the extension of b to [0,σ₀] attains its maximum at some σ ∈ (0,σ₀]. Lemma 5.18 then makes b
  constant on (0,σ], which is absurd.
- **Infinite b₀.** b₀ = +∞ is excluded by the minimum version of the same argument, and b₀ = −∞ by b ≥ −R^{−2}.
- **The twice-differentiable case.** From u²(1 − s²) = X(us)², I get u^{−2} = R^{−2}(1 − (1 − Rκ_e)s²) + o(s²), so
  b₀ = κ_e/R − R^{−2}. Hostile finding F9, that b₀ may be infinite, is handled.

### 1.7 Even dimensions without regularity (Proposition 5.20, Theorem 5.23, Remarks 5.24 and 5.25)

**Proposition 5.20.**
- **The ODE.** With G = u^{2k+1} and w = (1 − x²)^{k−1}: T[u] = s^{1−2k}I_k[G]/(N_n R^{2k}). Lemma 5.3 and D_k I_k[G] = (k−1)!G
  then give 2P_k(δ)u = (k−1)!u^{2k+1}/(N_n R^{2k}).
- **The constant.** N_n = β_{k,0} = (2k−2)!!/(2k−1)!! = (k−1)!/(2P_k(0)).
- **The limit δ^i u → 0.** The recursion δĨ_j = (j−1)Ĩ_{j−1} − (j − ½)Ĩ_j, together with the observation that for constant G the same
  combination is δ^i of a constant, gives δ^i u → 0.
- **Linearization.** It gives Q_k.
- **Roots.** The bound Re ν ≤ 2, with equality only at the simple root ν = 2, and the facts that 2 is the only real root greater than
  −1 and that −1 is not a root: all correct (hostile finding F6 is fixed).

**Theorem 5.23.**
- **Exponential decay.** Since Q_k(0) ≠ 0 and, by hypothesis, Q_k has no purely imaginary root, A has no eigenvalue on iℝ. Then:
  - CL55 Ch. 13 Theorem 4.1 gives the manifold S, and the alternative "on S, or leaves a fixed neighbourhood";
  - the decay bound is (4.12) — see §4.3 for the locator;
  - Y → 0 forces Y(τ₀) ∈ S.
- **Leading term.**
  - Theorem 4.3 needs limsup τ^{−1} log|Y| < 0, which the decay provides. The case Y(τ₀) = 0 is handled separately by uniqueness.
  - Prop. 5.20 gives μ ≥ −1.
  - Theorem 4.5 needs f = O(|Y|^{1+Δ}); here f = O(|Y|²).
  - The first component of Φ is not ≡ 0, because A is a companion matrix.
- **μ = −1.** The only eigenvalue with real part −1 is the simple eigenvalue −1. So v − 1 = ce^{−τ} + O(e^{−(1+η)τ}) with c ≠ 0,
  b → −2c/R², and Theorem 5.19 applies.
- **μ > −1.** These eigenvalues are non-real, because the real roots other than 2 are below −1. Then:
  - the leading part τ^d T(τ) contains a nonzero real trigonometric polynomial T with mean 0;
  - by almost periodicity, T ≥ ε₀ on a relatively dense set;
  - so b(e^{−τ_l/2}) ≤ −c′e^{(1+μ)τ_l} → −∞, which contradicts b ≥ −R^{−2}.
  - Jordan blocks are handled through τ^d (hostile finding F8 is fixed).

**Remark 5.24.**
- For k ≤ 11, S is a C¹ curve (Theorems 4.1 and 4.2). The orbits of u_{±1} are single orbits (u_b is a shift in τ), and they fill
  the two branches of S, so u = u_b near s = 0.
- The quoted roots are right. I checked by hand:
  - Q_2 = (ν−2)(ν+6);
  - Q_3 = (ν−2)(ν² + 11ν + 45);
  - Q_4 = (w − 20)(w + 42) with w = ν² + 8ν, which gives the roots 2, −10 and −4 ± i√26.
- The other quoted numbers of Remark 5.24 are confirmed in §3.

**Remark 5.25.** For n = 5, p = ½, so μ = ∫g√(1−z²), μ′ = ∫g(1−z²)^{−1/2} and r_e = R(μ′/μ − 1). The remaining items follow from
Propositions 5.6 and 5.8 and Theorem 5.19. The attribution "in substance [AK15, Lemma 5.2]" fits n = 5; see optional suggestion O1.

### 1.8 Two facts that hold for every k (information; see optional suggestion O3)

- **The roots of Q_k are simple for every k.**
  - A multiple root is a zero of F_k′, where F_k(ν) = ∏_{j<k}(ν + 2j + 1). By the Gauss–Lucas theorem it is a real point of
    [−(2k−1), −1].
  - There |F_k| ≤ 2^{k−2}(k−1)!. To see this, put the point between consecutive odd numbers, bound the product of the two nearest
    distances by 1, and bound every other distance by its maximum; this gives 2^{k−2}(m+1)!(k−m−1)! ≤ 2^{k−2}(k−1)!.
  - And 2^k(k−1)! < (2k+1)!!, because the ratio is k∏_{i≤k}(2i+1)/(2i) > k.
  - So F_k ≠ (2k+1)!! at every zero of F_k′, and no root is multiple. The parenthetical "which is the case for k ≤ 64" (l. 716) is
    therefore not needed, and in any case the proof handles Jordan blocks.
- **The real roots other than 2, for every k.** By the same bound there are none in [−(2k−1), −1]. On (−∞, −(2k−1)), F_k has the
  sign (−1)^k and |F_k| increases strictly from 0 to ∞. So there is exactly one real root below −(2k−1) if k is even, and none if k
  is odd. The restriction "for k ≤ 64" in Proposition 5.20 (l. 696) can therefore be dropped.

### 1.9 Changed version-1 statements, preserved fixes and renumbering

- **Diff.** The diff from version 1 (`02ff9dc7`) to version 2 touches only these lines (version-2 numbering):
  - l. 16 and l. 35 (macros);
  - l. 52 (abstract);
  - l. 88, l. 120 and l. 133;
  - l. 153–166 (Theorem E and the paragraph after it);
  - l. 168–176 and l. 179;
  - l. 333–334, l. 348 and l. 442;
  - §5 (l. 463–737);
  - l. 765–769 (§6.7), l. 778–786, l. 795 and l. 811–815;
  - four new bibliography items.

  All other lines are byte-identical to version 1. So every fix of `AUDIT_paper_1.md` and `AUDIT_paper_2.md` outside these lines is
  preserved. Inside them, I checked that no earlier fix was undone: the §6.4 values and the restart counts are unchanged, and the
  credits keep the version-1 corrections.
- **The changed version-1 statements are correct:**
  - **l. 120.** Lemma 3.5 "by the classical inversion formula" — consistent with l. 333.
  - **l. 133.** "for even n ≥ 6 it cannot close (Theorem E(b))" — true by Theorem 5.10.
  - **l. 333.** For even n the kernel (t² − x²)^{k−1} is a polynomial, and k of the n − 2 differentiations evaluate the integral.
    I checked this: ((1/t)d/dt)^k ∫_0^t f(x)(t² − x²)^{k−1}dx = 2^{k−1}(k−1)! f(t)/t.
  - **l. 348.** AK15 Theorem 5.4 for n ≥ 5; the direct proofs are Lemma 3.8 for n = 4 and Proposition 5.6 for n ≥ 5. Proposition 5.6
    does not use Theorem B.
  - **l. 442.** Remark 3.13(2) has the corrected pivot indices (m + k from ≤ m). This matches the solve order in the proof of
    Theorem 5.10 and in my code, and gives dimension k − 1 over (R,Z) and k + 1 in total.
  - **l. 778–786.** "Dimension three": Proposition 5.8 and Theorem 5.19 hold for n ≥ 3, while Proposition 5.6 needs n ≥ 5. In the
    Lemma M₆ paragraph, with R = Z = 1, r_e = 1 is equivalent to h″(π/2) = 0, because h ∈ C² by AK15 Lemma 5.2 (correctly used
    here, as C² regularity) and h + h″ = r_e; the unnormalized form is Proposition 5.6(c).
- **Renumbering.** The new §5 follows §4, so the old §§5–7 are now §§6–8, and their subsections keep their order.
  - The fresh build has no undefined or multiply defined references.
  - Every hard-coded number in `main.tex` (`\S1`, `\S9.2`, `Theorem~4.1`, …) is a locator in a cited work.
  - The result numbers in the `STATUS.md` table (Lemma 5.3 to Remark 5.25, §6.7, §§7–8) agree with the `.aux` map.
  - Seven docstrings in `code/` still give version-1 section numbers of the paper (optional suggestion O6).

## 2. The scope "n ≤ 130": ruling

**Ruling as first written, against the record as it stood when the audit began: keep "n ≤ 130" in the abstract (l. 52),
Theorem E(d) (l. 161), l. 165, l. 685, Theorem 5.23 (l. 708) and Remark 5.24. No change of wording is required.** This ruling is
superseded by the ruling against the corrected record at the end of this section.

- **The proof is uniform in k.** The only input that depends on k is that Q_k has no purely imaginary root. Everything else used in
  Theorem 5.23 is proved for every k: Proposition 5.20, the real roots, and Jordan blocks.
- **The input is a finite exact computation for each k.** For 61 ≤ k ≤ 64 (n = 124, …, 130) it is now established by three
  independent programs:
  - **The blind reconstruction** (`r4_roots_k64.txt`): exact Routh arrays without zero pivots, "no roots on iℝ" and squarefreeness,
    for every k ≤ 64.
  - **The program of the hostile audit, rerun with argument 64** (`roots_check_k64.txt`): exact Sturm counts and exact gcds. My
    rerun is byte-identical to the stored output.
  - **My own count** (§3.3): rigorous interval bounds on Θ_k. The distances of Θ_k from 2πZ for k = 61, …, 64 are at least 0.472,
    0.555, 0.636 and 0.717.
- **The record covers it (no longer true, see below).** The coordinator's second-pass verdict states the result "in every even
  n ≤ 130 (k ≤ 64; …)".
- **The provenance is disclosed accurately.** Both l. 176 and Remark 5.24 say which programs checked which range.

The coordinator may wish to add that the paper audits confirmed k ≤ 64 independently (optional suggestion O2, with exact text). The
paper should not go beyond 130: my extended scan to k ≤ 400 (§3.3) is not part of the record.

**Wording C1–C5, for a range held to n ≤ 122.** I wrote this as a contingency, before I knew of the record correction below. If
the stated range is held to what both passes checked, n ≤ 122, then the five claims below need changing. Lines 176 and 726 already
state the provenance accurately and stay as they are. The mark (†) should not be used here: l. 176 defines it as "checked by only
one of these two passes, the hostile audit", while for 124 ≤ n ≤ 130 the single pass was the blind reconstruction. Each Old occurs
exactly once (the l. 52 Old once with its full stop).

- **C1, l. 52.**
  - Old: `and in every even dimension $n\le130$ without regularity assumptions.`
  - New: `and in every even dimension $n\le122$ without regularity assumptions.`
- **C2, l. 161.**
  - Old: `or if $n$ is even and $n\le130$, then $K=E_{R,Z}$.`
  - New: `or if $n$ is even and $n\le122$, then $K=E_{R,Z}$. The same holds for even $n\le130$, by root computations checked in one pass only (Remark~\ref{rem:roots}).`
- **C3, l. 165** (two replacements).
  - Old: `for $26\le n\le130$ we use Perron's theorem`
  - New: `for $n\ge26$ we use Perron's theorem`
  - Old: `The bound $130$ comes from exact computations of the roots of an explicit polynomial $Q_k$,`
  - New: `The bound $122$ comes from exact computations of the roots of an explicit polynomial $Q_k$ that were checked in both passes (computations checked in one pass extend it to $130$, Remark~\ref{rem:roots}),`
- **C4, l. 685.**
  - Old: `at least for $n\le130$.`
  - New: `at least for $n\le122$, and by root computations checked in one pass for $n\le130$.`
- **C5, l. 708.**
  - Old: `In particular $K=E_{R,Z}$ for every even $n\le130$ (Remark~\ref{rem:roots}).`
  - New: `In particular $K=E_{R,Z}$ for every even $n\le122$, and, by root computations checked in one pass only, for every even $n\le130$ (Remark~\ref{rem:roots}).`

**The record was corrected during this audit.** Commit `9e7efddb` (2026-12-10 08:43 UTC) appended "Coordinator's correction to
the second-pass verdict" to `targets/busemann-petty-5-8/AUDIT.md`. It says that, "Under the protocol (both passes), the VERIFIED
range is **even n ≤ 122**; the cases 124 ≤ n ≤ 130 were checked by one verification pass (blind) only". In the claims table of
`NOTE.md` the status of the claim is now "VERIFIED (n ≤ 122)".

**Ruling against the corrected record: R3 is required.** The bullet "The record covers it" above no longer holds. The paper
labels a statement checked by one pass as such (l. 176), so the unqualified "n ≤ 130" at l. 52, 161, 165, 685 and 708 now claims
more than the record verifies. C1–C5 fix this. They state n ≤ 122 and keep n ≤ 130 as an extension resting on one-pass root
computations. Nothing more should be dropped: the proof is uniform in k, and the k ≤ 64 computations are exact and agree in three
independent programs, one of them this audit's own (§3.3). The coordinator may prefer one of two other forms:
- drop 124 ≤ n ≤ 130 from the statements, leaving it in Remark 5.24 only; or
- widen the definition of (†) at l. 176 to "checked by only one of the two passes" and use the mark here.

## 3. Numerics

### 3.1 Reruns

- **What I ran.** All 18 jobs listed in §8 (l. 811–815) with the stated arguments, plus `roots_check.py 64`, from copies of `code/`
  in `/tmp/a2v2/run/`. They ran with one thread per job, six jobs at a time, at lower priority.
- **Result.** All 19 outputs are byte-identical to the stored files. This includes `roots_check_k64.txt` and its "same minimal
  distance 0.0186".
- **Run times.** `roots_check.py 60` took 518 s and `roots_check.py 64` took 645 s. The paper's "about 6 minutes, and about 8
  minutes" is for single runs; my figures are consistent with that under parallel load.

### 3.2 Numbers quoted in the paper

| Claim | Stored output | Confirmed |
|---|---|---|
| (BP5) residual of E_{1,2}, E_{1.7,0.45}: ≤ 4e−31 (n = 4…12, 6.25), 4.3e−26 (n = 3.5), 1.6e−17 (n = 3) | `r2_r3_numerics.txt` §1 | yes |
| u_b = T[u_b] for five values of bR² and n ∈ {3,4,5,6,7.5,10}: 1.7e−29 (n ≥ 4), 1.4e−16 (n = 3) | `r2_r3_numerics.txt` §2 | yes |
| Closed form in Lemma 5.17: 6.3e−22, n = 3…12, seven γ ∈ [−0.99, 20] | `misc_checks.txt` (a): 6.31e−22 | yes |
| 𝒜′(1)/𝒜(1) identity ≤ 2e−22 (n = 5…10, superellipse, g not from a body) | `misc_checks.txt` (b): max 1.72e−22 | yes |
| The same identity to 6e−17 on the three perturbed ellipses, n = 5, 6, 7 | `check_endpoints.txt` (a): max 5.76e−17 | yes |
| r_e = Z²/R for ellipsoids, n = 5…14 | `r2_r3_numerics.txt` §3 | yes |
| Pole expansion, errors decreasing like s² (perturbed ellipses n = 3…7; ellipse and superellipse n = 3, 4, 5, 6, 8) | `check_endpoints.txt` (b), `misc_checks.txt` (c) | yes |
| Operator identity k ≤ 7, inversion k ≤ 6, (eq:euler) for ellipsoids k ≤ 12, all exact | `r1_euler.txt` (a)–(c) | yes |
| r_e = Z²/R and μ_k = C′/R to 1.2e−40, n = 6, 8, 10, 12 | `check_basic.txt` (c): max 1.15e−40 | yes |
| Radon curve: A, B, θ*; deviation 0.0355; planar Radon 2.0e−10; (BP5) violated by 0.0374, …, 0.1249 (n = 3…8) | `r3_radon_curve.txt` | yes; reproduced independently (§3.4) |
| Sign mechanism at 323 of 325 running extrema; b ≥ −R^{−2} | `r3_radon_curve.txt` §3: 322 + 1 of 324 + 1 | yes |
| Shooting 9e−14 (k = 2); stable manifold 1.04e−13 (k = 2, 3, 4) | `r4_ode_numerics.txt` | yes |
| Remark 5.24: Q_2, Q_3, Q_4; the k = 11 and k = 12 pairs; a second pair at k = 56; counts 1/3/5; minimum distance 0.0186 at k = 12 | `roots_check*.txt`, `r4_roots_k64.txt`, `radon_roots.txt` | yes; also by hand and by §3.3 |
| Example after Theorem 5.10: E_2, E_3, E_4 = 28/625, 13077/125000, 1292511/8750000; r_e = 14/25; r_p = 15/14; ellipse E_2, E_3 | `jets_even.txt` l. 32–34 | yes; recomputed independently (§3.5) |

### 3.3 Independent check 1: argument-principle count of the roots of Q_k (`code_audit2_v2/theta_count.py`)

**Method.** No Routh arrays, Sturm sequences or root finding.
- On iℝ, |F_k(iy)| increases strictly in |y|, so a root on iℝ can only be at ±y_k, and it exists if and only if Θ_k ∈ 2πZ.
- Following arg Q_k(iy) = arg F_k + arg(1 − c_k/F_k) for y from 0 to ∞, and closing with a large half-circle, gives
  N₊(Q_k) = 1 + 2⌊Θ_k/2π⌋ when Θ_k ∉ 2πZ. Here c_k/F_k runs clockwise around 0 and crosses (1, ∞) exactly ⌊Θ_k/2π⌋ times while
  its modulus exceeds 1.
- **Rigour.**
  - y_k² is bracketed between rationals by exact integer sign tests.
  - Θ_k is monotone in y, so it is enclosed by multiprecision interval arithmetic at the two ends of the bracket.
  - Each count is accepted only if the enclosure of Θ_k/2π contains no integer.

**Results (56 s).**
- Every k ≤ 64 is decided, and no Q_k has a root on iℝ.
- N₊ = 1 for k = 1…11, 3 for k = 12…55 and 5 for k = 56…64, exactly as in Remark 5.24.
- The minimum distance of Θ_k from 2πZ is 0.0186161, at k = 12.
- High-precision roots at selected k agree, including:
  - k = 11: −0.167638003 ± 4.94665771i;
  - k = 12: 0.011264709 ± 4.83591335i;
  - k = 56: second pair 0.0125914 ± 6.5598001i;
  - k = 64: 1.50998626 ± 3.0881046i, equal to the blind's 1.50998626193.
- Part 3 of the output checks the bound of §1.8.

**Information only, not in the record.** For 65 ≤ k ≤ 400 every case is decided. Θ_k ∉ 2πZ throughout, with minimum distance
0.00166 at k = 170, and N₊ becomes 7 at k = 171.

### 3.4 Independent check 2: direct slicing test of (BP5) (`code_audit2_v2/radon_slicing.py`)

**Method.**
- The volume V(a) of the central section with normal at angle a from the axis is computed by Cartesian slicing:
  V(a) = κ_{n−2}∫(w(t sin a)² − t² cos² a)_+^{(n−2)/2} dt, where w is the half-width of the meridian. This is not (eq:section).
- The support function h(a) is computed by direct maximization over the meridian.
- The residual is max_a |h(a)V(a)/(Zκ_{n−1}R^{n−1}) − 1|.
- The new Radon curves come from my own construction: an arc of X² + Y²/β² + εY⁴ = 1 up to its self-conjugate point P, completed by
  Zσ(arc°) with Z = |P| p(θ_P).

**Results.**
- **Ellipses (control).** Residual ≤ 4.7e−15 in n = 3…8.
- **The construction with ε = 0 (control).** It returns the ellipse with Z = β exactly, with (BP5) residual ≤ 6.7e−16.
- **Three new non-elliptic Radon curves** ((β,ε) = (0.8, 0.5), (1.0, 1.0), (1.3, 0.3)):
  - all are convex, with planar Radon residual ≤ 4.4e−16 and deviation 0.005–0.015 from E_{R,Z};
  - they violate (BP5) by 6.1e−3 to 6.4e−2 in every n = 3…8, as Theorem 5.19 requires (they are smooth at the equator).
- **The curve of §6.7.**
  - Residuals 3.7395e−2, 6.3871e−2, 8.4179e−2, 1.0038e−1, 1.1354e−1, 1.2492e−1 for n = 3…8. These are the paper's values to all
    five printed digits.
  - Deviation 0.0355, junction mismatch 3e−13, convex.

### 3.5 Independent check 3: the n = 6 jet example (`code_audit2_v2/jets_n6_check.py`)

**Method.**
- Exact rational truncated power series, with my own Legendre transforms from the support functions at the two normals
  (ρ² = h² + h′²).
- Relation (i)_j, and relation (ii)_m written with D_k = 2s(d/dt)^k rather than P_k(δ).
- Unknowns are solved one at a time, with affinity, nonzero pivots and independence from undetermined coefficients checked.

**Results (0.9 s).**
- **Ellipse (control).** E_1 = −8/25 returns the ellipse coefficients through E_5 and r_e r_p = RZ.
- **The example.** E_1 = −11/50 gives:
  - E_2, E_3, E_4 = 28/625, 13077/125000, 1292511/8750000;
  - r_e = 14/25, r_p = 15/14 and r_e r_p − RZ = 0;
  - also E_5 = 10247634879/53593750000.

## 4. Claims against the record, labels and literature

### 4.1 Labels

| Statement | Label in the paper (l. 160–176, §5) | Record (verdict, second pass; hostile table) | Agrees |
|---|---|---|---|
| r_e r_p = RZ (Theorem E(a), Proposition 5.8) | new | NEW AS FAR AS WE CAN TELL | yes |
| Jet space of dimension k − 1 (Theorem E(b), Theorem 5.10) | new | NEW AS FAR AS WE CAN TELL | yes |
| Analytic solutions (Theorem E(c)†, Theorem 5.14†) | new, † | NEW; checked by the hostile audit only | yes |
| Radon meridians, n ≥ 3 with b₀; even n ≤ 130 (Theorems 5.19, 5.23) | new | VERIFIED, NEW AS FAR AS WE CAN TELL; since commit `9e7efddb`, VERIFIED for even n ≤ 122 only | label yes; range no (R3) |
| r_e formula and strict convexity, n ≥ 5 (Proposition 5.6) | known in substance (AK15) | KNOWN IN SUBSTANCE (AK15 Lemma 5.2, Theorem 5.4) | yes; the description needs R1 |
| Inversion formula; Lemma 3.5 | known in substance; classical | KNOWN (Gar06 C.2.11, Alf10); regularity Alf10 Prop. 8 | yes |
| Euler form (eq:euler) | routine reformulation, not counted | (hostile §7 item 1) | yes |
| Remark 5.15† | in substance ANRY21 §9 | known in substance | yes |
| Theorem B for n ≥ 5 | also AK15 Theorem 5.4 | cite AK15 Theorem 5.4 | yes |

### 4.2 Provenance statements

- **l. 176, Remark 5.24 and §8.** They report correctly which pass checked which range: hostile k ≤ 60, blind k ≤ 64, and the
  writer's rerun for 61 ≤ k ≤ 64. They also report correctly which statements were checked by one pass only (the † items), and that
  the reruns are byte-identical.
- **One inaccuracy (R2).** l. 176 says the blind reconstruction "had seen the names of the claims and the ranges n ≤ 24 and n ≤ 122
  of the second pass, but no proofs". According to `blind_statements_B.md`, it had seen:
  - the full statements, with formulas: the Euler form with P_k and C′, r_e = (n−4)R(μ′/μ − 1), the expansions, and Q_k;
  - an optional hint for R3: "compare u with the family u_b(s) = (R^{−2} + bs²)^{−1/2}";
  - for R4, the outline of the method: "for k ≤ 11 … a stable manifold argument applies, while for larger k (up to 60) a Perron-type
    argument plus the support-line bound b ≥ −R^{−2} is used";
  - the reference to Coddington–Levinson "for the stable manifold theorem and Perron's theorem".

  It saw no proofs, so "but no proofs" is right. But the sentence, and "working from the statements only" before it, understate what
  it was given. This matters for how independent the reconstruction of Theorem 5.23 is.
- **Out of scope.** The third-pass files `constructor_C.md` and `code_C/` exist in the target folder. Neither the paper nor `STATUS.md`
  uses them, so they are not audited here.

### 4.3 Literature

**AK15** (Alfonseca–Kim, Canad. J. Math. 67 (2015)), read in the journal text:
- **Lemma 5.2 states only:** for n ≥ 5, if ρ_K has finite one-sided derivatives on (0, π/2), then ρ_IK ∈ C²(0, π).
- **Its proof:**
  - For even n it refers to [Alf10, Prop. 8] and computes nothing: "The part of this lemma corresponding to even values of n was
    proven in [1, Proposition 8] … We will thus assume that n is odd, n ≥ 5."
  - For odd n ≥ 7 it differentiates (2.3) twice and obtains ψ″_IK(0) = −(n−4)∫_0^∞ ψ_K(t)^{n−1}t² dt; n = 5 is treated separately,
    with the same result.
- **Theorem 5.4** (n ≥ 5: IK strictly convex at the equator, with equatorial power type 2) is proved from the C² regularity of
  Lemma 5.2, a comparison inequality and a second-derivative test. It does not use the formula.
- **Consequence for the paper.** The statements at l. 88 and l. 539 that the lemma "computes" the second derivative "for n ≥ 5"
  misdescribe the source (R1). At l. 176, "are in" is too strong for even n (R1c).
- **The label stays defensible.** "Known in substance for n ≥ 5" (record and paper) can still stand, because the computation does not
  really depend on parity:
  - for n ≥ 7 it applies verbatim to even n;
  - for n = 6 the second term in AK15's display has coefficient (n − 6) = 0, but the differentiation produces a boundary term
    2ψ_K(1/x)⁵/x³ = O(x²), which tends to 0, and the formula holds again.
- **The record has the same imprecision.** `audit_hostile_B.md` l. 103–105, adopted in `AUDIT.md` l. 68 and l. 95, puts the formula
  into the statement of Lemma 5.2 for all n ≥ 5. This is for the coordinator.
- **Other locators, correct:**
  - Theorem 3.5 (n ≥ 4, modulus of convexity of order ε² at the equator, l. 88 and l. 168);
  - Remark 5.3 (IK near the axis behaves like K near the equator, l. 557);
  - Lemma 5.2 as C² regularity at l. 786.

**Alf10** (Alfonseca, arXiv:1303.3880):
- Equation (8) is the inversion formula. I counted the eight numbered equations up to it in the source.
- Proposition 8 is the regularity statement for even n ≥ 4. I counted the shared theorem counter: Lemma 1, Theorem 2, Remark 3,
  Examples 4–5, Proposition 6, Remark 7, Proposition 8.
- The paper's uses at l. 88, l. 168, l. 333 and after Proposition 5.4 are accurate.

**Gar06**, Cor. C.2.11: Alf10 cites exactly "[G], Corollary C.2.11" for the same inversion formula. I could not open the book itself.

**CL55**, Ch. 13 §4, through a full-text search of the 1955 edition:
- **Confirmed.** Theorem 4.1 (stable manifold), Theorem 4.2 (C¹ manifold for C¹ f), Theorem 4.3 (Perron: the limit of
  t^{−1}log|x(t)| is the real part of an eigenvalue, under limsup < 0) and Theorem 4.5 (asymptotic form for f = O(|x|^{1+Δ})).
  Their hypotheses are as the proof of Theorem 5.23 uses them.
- **Not confirmed by me.** The bound "(4.12)" is the decay estimate in the proof of Theorem 4.1. I could not see the equation number
  itself; it rests on the two readings in the record (hostile and blind), which agree.

### 4.4 Bibliographic data (l. 822–873)

- **Whi43.** Whitney, Duke Math. J. 10 (1943), 159–160: correct.
- **CL55.** McGraw-Hill, New York, 1955: correct.
- **Alf10.** J. Math. Anal. Appl. 371 (2010), 146–157; arXiv:1303.3880: correct. The issue is no. 1, which is given for AK15 but not
  here (O5).
- **Gar06.** 2nd ed., Encyclopedia Math. Appl. 58, Cambridge Univ. Press, New York, 2006: correct; the 2006 edition carries the New
  York imprint.
- **AK15.** Canad. J. Math. 67 (2015), no. 1, 3–27; arXiv:1304.3359: correct (DOI 10.4153/CJM-2013-039-4).

## 5. Build and formalities

- **Fresh build.** In `/tmp/a2v2/bp5build`, from a copy of `main.tex`, four LaTeX passes, all with exit code 0.
  - The log has no warnings at all: no undefined or multiply defined references, no "Rerun", and no overfull or underfull boxes.
  - 25 pages. All 25 fonts are embedded Type 1 subsets.
  - The extracted text of the fresh PDF is identical to that of the working-tree `main.pdf`. The file md5 differs only because of
    build metadata.
- **Metadata.**
  - Title: "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution".
  - Author: exactly "Curated by Paata Ivanisvili".
  - Creator and Producer: empty.
- **Author line (l. 46).** Exactly "Curated by Paata Ivanisvili", in mixed case through `\NoCaseChange`.
- **Acknowledgment (l. 819–820).** The heading "Acknowledgments", followed by exactly the prescribed sentence. I compared it byte for
  byte with the sentence of the brief, and it is the only place where a company or product is named.
- **No other names, e-mails or affiliations.** `main.tex`, the PDF text and `code/` contain no e-mail address, no `\thanks`,
  `\address` or `\email`, and no other author or affiliation. The only personal names are those of cited authors.
- **My own scratch files.** `code_audit2_v2/` contains no names, e-mails or product names.
- **Test of the fixes below.** A script took every Old/New pair from this report: the 5 required, the 8 optional and the 6
  contingency pairs of §2. Each Old occurs exactly once in `main.tex`.
  - I applied the required fixes to a copy in `/tmp/a2v2/fixreq` and built it in four passes, all with exit code 0. There are no
    errors and no undefined references, and the PDF has 25 pages. The longer sentence of R2b moves one page break, and the log
    then shows one "Underfull \vbox (badness 10000) has occurred while \output is active" at page 5. I rendered that page, and it
    shows no visible gap.
  - With the optional fixes added as well (`/tmp/a2v2/fixtest`), the copy builds the same way, with one more warning of this
    kind.
  - With all 19 pairs applied (`/tmp/a2v2/fixall`), the copy also builds in four passes with exit code 0, with no errors, no
    undefined references and no overfull boxes, and the PDF has 25 pages.

## Required fixes

Each Old string occurs exactly once in `main.tex` (checked by fixed-string search).

**R1. Describe AK15 Lemma 5.2 accurately (l. 88, l. 539, l. 176).** The lemma states C² regularity for n ≥ 5. The second derivative
is computed in its proof, for odd n. The label "known in substance" is unchanged.

- **R1a, l. 88.**
  - Old: `For $n\ge5$ they also compute the second derivative at the equator of the radial function of such an intersection body \cite[Lemma~5.2]{AK15}, and they show that it is strictly convex at the equator, with power type~$2$ \cite[Theorem~5.4]{AK15}.`
  - New: `For $n\ge5$ they show that the radial function of such an intersection body is $C^2$ on $(0,\pi)$ \cite[Lemma~5.2]{AK15} (for odd $n$ the proof of that lemma computes its second derivative at the equator), and that the intersection body is strictly convex at the equator, with power type~$2$ \cite[Theorem~5.4]{AK15}.`
- **R1b, l. 539.**
  - Old: `For $n\ge5$, \cite[Lemma~5.2]{AK15} computes the second derivative at the equator of the radial function of the intersection body of a convex body of revolution; under \eqref{eq:IK}, that is $h_K=C/\rho_{IK}$, this is the coefficient $r_e$, and that lemma even gives $h\in C^2(0,\pi)$.`
  - New: `For odd $n\ge5$, the proof of \cite[Lemma~5.2]{AK15} computes the second derivative at the equator of the radial function of the intersection body of a convex body of revolution; under \eqref{eq:IK}, that is $h_K=C/\rho_{IK}$, this is the coefficient $r_e$. For every $n\ge5$ that lemma gives $h\in C^2(0,\pi)$.`
- **R1c, l. 176.**
  - Old: `the equatorial coefficient $r_e$ and the strict convexity for $n\ge5$ are in \cite[Lemma~5.2 and Theorem~5.4]{AK15}`
  - New: `the equatorial coefficient $r_e$ and the strict convexity for $n\ge5$ are in substance in \cite[Lemma~5.2 and Theorem~5.4]{AK15}`

**R2. Say what the blind reconstruction of the second pass had seen (l. 176).** Source: `blind_statements_B.md`.

- **R2a, l. 176.**
  - Old: `Its \emph{blind reconstruction}, working from the statements only, reproved Propositions~\ref{prop:euler}`
  - New: `Its \emph{blind reconstruction}, working from the statements, reproved Propositions~\ref{prop:euler}`
- **R2b, l. 176.**
  - Old: `it had seen the names of the claims and the ranges $n\le24$ and $n\le122$ of the second pass, but no proofs.`
  - New: `it had seen the statements of the claims with the ranges $n\le24$ and $n\le122$ of the second pass, an optional hint for Theorem~\ref{thm:radon}, the outline of the argument for Theorem~\ref{thm:radoneven} (the stable manifold theorem for $n\le24$, beyond that a Perron-type argument with the support-line bound) and the reference \cite{CL55}, but no proofs.`

**R3. State the range verified by both passes (l. 52, 161, 165, 685, 708).** This is required since the record correction of
commit `9e7efddb`, under which the VERIFIED range is even n ≤ 122. Apply the six Old/New pairs C1–C5 of §2, which are not repeated
here. They keep n ≤ 130 as an extension resting on one-pass root computations. Lines 176 and 726 stay. The coordinator's
alternatives are listed at the end of §2.

## Optional suggestions

Each Old string occurs exactly once.

- **O1. Put "proof of" into the remaining AK15 Lemma 5.2 locators** (l. 165, l. 172, l. 731), for consistency with R1.
  - l. 165:
    - Old: `a formula that is in substance due to Alfonseca and Kim \cite[Lemma~5.2]{AK15}`
    - New: `a formula that is in substance due to Alfonseca and Kim (proof of \cite[Lemma~5.2]{AK15})`
  - l. 172:
    - Old: `the equatorial coefficient $r_e$ for $n\ge5$ and the strict convexity it implies \cite[Lemma~5.2 and Theorem~5.4]{AK15}`
    - New: `the equatorial coefficient $r_e$ for $n\ge5$ and the strict convexity it implies (proof of \cite[Lemma~5.2]{AK15}, and \cite[Theorem~5.4]{AK15})`
  - l. 731:
    - Old: `in substance \cite[Lemma~5.2]{AK15}; $r_er_p=RZ$`
    - New: `in substance the proof of \cite[Lemma~5.2]{AK15}; $r_er_p=RZ$`
- **O2. Record the paper audits' independent check of k ≤ 64.** Only if the coordinator wants it.
  - l. 726:
    - Old: `it confirms all these facts for $61\le k\le64$, with the same minimal distance $0.0186$.`
    - New: `it confirms all these facts for $61\le k\le64$, with the same minimal distance $0.0186$. An audit of this paper recounted the roots with positive real part for every $k\le64$ from $\Theta_k$, with rigorous interval bounds, and found the same numbers.`
- **O3. Drop the unnecessary "k ≤ 64" restrictions** (§1.8). This adds two short arguments that are not in the record, so only with
  the coordinator's agreement.
  - l. 696:
    - Old: `(for $k\le64$ there is exactly one such root if $k$ is even and none if $k$ is odd).`
    - New: `(there is exactly one such root if $k$ is even and none if $k$ is odd), and all roots of $Q_k$ are simple.`
  - l. 704:
    - Old: `On $(-1,\infty)$ the product increases strictly from $0$ to $\infty$; so $2$ is the only real root greater than $-1$, it is simple, and $-1$ is not a root.`
    - New: `On $(-1,\infty)$ the product increases strictly from $0$ to $\infty$; so $2$ is the only real root greater than $-1$, it is simple, and $-1$ is not a root. On $[-(2k-1),-1]$ the modulus of the product is at most $2^{k-2}(k-1)!<(2k+1)!!$, and on $(-\infty,-(2k-1))$ the product has the sign $(-1)^k$ and its modulus increases strictly from $0$ to $\infty$; this gives the real roots less than $-1$. A multiple root would be a critical point of the product, hence would lie in $[-(2k-1),-1]$ by the Gauss--Lucas theorem, where the product has modulus less than $(2k+1)!!$; so all roots are simple.`
  - l. 716:
    - Old: `they are constant when the roots of $Q_k$ are simple, which is the case for $k\le64$ (Remark~\ref{rem:roots})`
    - New: `they are constant when the roots of $Q_k$ are simple, which is always the case (Proposition~\ref{prop:radonode})`
- **O4. Update the sentence on the paper audits.** l. 174 says "Two further independent audits, of a first version of this paper,
  led to …". After the version-2 audits the writer may wish to extend it. This is not required: the sentence is true as it stands.
- **O5. Alf10 issue number** (l. 824).
  - Old: `J. Math. Anal. Appl. \textbf{371} (2010), 146--157`
  - New: `J. Math. Anal. Appl. \textbf{371} (2010), no.~1, 146--157`
- **O6. Stale section numbers in `code/` docstrings.** These are not part of the PDF. The docstrings of `ls_followup_check.py` and
  `ls_restart.py` (Section 5.3), of `polytope3d_all.py`, `polytope3d_check.py`, `santalo3d_polytopes.py` and `smooth3d_check.py`
  (Section 5.4), and of `writer_checks.py` (Section 5) refer to the version-1 numbering. In version 2 these are §6.3, §6.4 and §6.
  Changing them would change no output.

## For the coordinator

1. **The record's description of AK15 Lemma 5.2.** `audit_hostile_B.md` l. 103–105, and with it `AUDIT.md` l. 68 and l. 95, put the
   formula into the statement of the lemma for all n ≥ 5. The journal text has the statement "ρ_IK ∈ C²(0, π)" and the formula in the
   proof, for odd n only (§4.3). The label KNOWN IN SUBSTANCE for n ≥ 5 is still defensible: the computation extends to even n,
   verbatim for n ≥ 8 and with one vanishing boundary term for n = 6. Decide whether to annotate the record. R1 fixes the paper
   without changing the label.
2. **The ‡ step of Theorem 5.14 (l. 622) is correct.** As defined at l. 174 the mark remains accurate, since no pass of the record
   checked the step. Decide whether to keep it as is, or to say that the paper audits checked it.
3. **The scope "n ≤ 130".** Mathematically it is correct (§2, §3.3).
   - My ruling against the record as it stood when the audit began was to keep the wording.
   - Against the record as corrected in commit `9e7efddb` (VERIFIED for even n ≤ 122), R3 is required, which applies C1–C5 of §2.
     Decide between R3 as written and the two alternatives listed at the end of §2.
   - Optionally record the independent confirmation of the paper audits (O2).
   - `STATUS.md` was not changed by that commit. Lines 94 and 190 still say "The verdict says n ≤ 130".
   - Its l. 195–197 lists the places to change for a full switch to n ≤ 122, which is the first alternative at the end of §2.
     R3 as written needs only l. 52, 161, 165, 685 and 708. Lines 176, 696, 716, 724 and 726 report computations, and l. 726
     discloses their provenance, so they can stay.
4. **Extended scan (information only).** For k ≤ 400, Θ_k ∉ 2πZ, with minimum distance 0.00166 at k = 170. So the hypothesis of
   Theorem 5.23 holds for every even n ≤ 802 according to my computation. This is not in the record and must not enter the paper
   without verification.
5. **CL55 (4.12).** I confirmed Theorems 4.1, 4.2, 4.3 and 4.5 of CL55 Ch. 13 myself. The equation number (4.12) rests on the two
   record readings, which agree.
6. **Third-pass files.** `constructor_C.md` and `code_C/` are unaudited, and the paper does not use them.

## Confirmation round (version 2, revision 1)

- **Audited.** Revision 1 of version 2, commit `23aa78be`. I compared it with version 2 (`git show dc6bb2cf:…/main.tex`).
  - `main.tex`: md5 `850fe1469e4d78235ab1b0834fdc783a` (checked), 876 lines, identical to the committed file.
  - Working-tree `main.pdf`: md5 `0901e3dea28e74b23d3c423b75e24f08` (checked), 25 pages. The committed PDF was neither
    overwritten nor deleted.
  - `STATUS.md`: md5 `b30eec81ba31255d7d15ddb205a0af98` (checked).
  - `targets/busemann-petty-5-8/AUDIT.md`: md5 `ccaa4ae9c040090784e125938497cb12`, as listed in `STATUS.md`.
- **Date.** 2026-12-10 (UTC).
- **Read.** I read the fix table at the top of `STATUS.md`. I now also read the other paper audit, `AUDIT_paper_1_v2.md` (md5
  `2d5864617318aa4833d8e7262046087a`), as permitted.
- **Scratch.** `/tmp/a2v2/conf/`.
- **No git writes.** Nothing other than this section was edited.

### Verdict: PASS

Every one of my required fixes is applied, either verbatim or merged in a correct form. The other audit's fixes and the merged
edits introduce no new error. The fresh build is clean and the formalities are met.

I found one labelling gap that already existed in version 2. Proposition 5.20 states a count of real roots (l. 696) that only
one verification pass checked, and only for k ≤ 60, but the count carries no mark (§C6 below). Revision 1 did not introduce it,
so under the criteria of this round it is not a reason to fail. I recommend fixing it before the paper is final, and I give exact
text for that.

### C1. What changed

- **Changed lines.** Exactly 18 lines differ from version 2: l. 3, 52, 88, 161, 165, 172, 176, 539, 610, 622, 627, 685, 708,
  714, 724, 731, 780 and 824. No line was added or removed, so the line numbers of both reports still apply.
- **Unchanged files.** `code/` is unchanged (80 files).
- **Old texts.** A script took every Old/New pair of both reports: my 19 pairs and the other audit's 14. Every Old text is gone
  from Revision 1, except those of the optional suggestions that were skipped on purpose: my O2 and O3, and the other audit's O1
  and O2.

### C2. My required fixes

| Fix | Line | How applied | Ruling |
|---|---|---|---|
| R1a | 88 | Verbatim | correct |
| R1b | 539 | My text verbatim, followed by the other audit's O5: "; for even $n$ its proof refers to \cite[Proposition~8]{Alf10}." | correct: the journal text of the proof of Lemma 5.2 begins "The part of this lemma corresponding to even values of n was proven in [1, Proposition 8]", and [1] is Alf10 |
| R1c | 176 | Merged with my O1: "are in substance in the proof of \cite[Lemma~5.2]{AK15} and in \cite[Theorem~5.4]{AK15}" | correct; matches the record's note of 00:51 PT |
| R2a | 176 | Verbatim ("working from the statements,") | correct |
| R2b | 176 | Verbatim | correct; agrees with `blind_statements_B.md` |
| R3 = C1 | 52 | Verbatim: the abstract states only n ≤ 122 | correct |
| R3 = C2 | 161 | Replaced by the other audit's R1 wording: "… $n\le122$, then $K=E_{R,Z}$. \onepass\ The same holds if $n$ is even and $124\le n\le130$." | equivalent; matches the ruling |
| R3 = C3, first pair | 165 | Verbatim ("for $n\ge26$ we use Perron's theorem") | correct |
| R3 = C3, second pair | 165 | Adapted to the † split | correct (§C4) |
| R3 = C4 | 685 | Adapted: "at least for $n\le122$ and, \onepass, for $124\le n\le130$ (Theorem~\ref{thm:radoneven})" | correct |
| R3 = C5 | 708 | Replaced by the other audit's R2 wording ("… $n\le122$ and, \onepass, for every even $n$ with $124\le n\le130$ …") | equivalent; matches the ruling |

Optional fixes:
- **O1.** Applied at l. 165 and 172 verbatim. At l. 731 the writer improved my text: I had proposed "in substance the proof of",
  and the text now reads "in substance in the proof of", which is better.
- **O5.** "no.~1" was added to the Alf10 entry (l. 824).

### C3. The other audit's fixes and the merged edits

Each one is correct, and none introduces an error.
- **R1–R3 (l. 161, 708, 176).** These are the † split and the extended definition (§C4).
- **R4 (l. 724).** "For $12\le k\le64$ this root condition fails". Nothing in the paper supports the claim beyond k = 64, so the
  restriction is right. The counts at l. 724 give N₊ ≥ 3 for these k.
- **R5 (l. 627).** Theorem C(d) does assume a real-analytic radial function (l. 128), so "Theorem C(d) gives K = E_{R,Z} when the
  radial function of M is real-analytic" is exact.
- **R6 (l. 627).** "is purely formal and does not use analyticity" is correct.
- **R7 (l. 165).** "For n = 4, Theorem C(a) and part (a) force both radii" is correct. Theorem C(a) gives r_e = Z²/R. Theorem
  E(a), under its hypothesis of twice differentiability at both points, then gives r_p = RZ/r_e = R²/Z.
- **O6 (l. 610), O7 (l. 780), O8 (l. 714).** Each is verbatim and correct. The new "whenever the meridian is twice differentiable
  there" at l. 780 is exactly Proposition 5.6(b).

### C4. The points the writer flagged

- **The † wording at l. 161, 165, 685 and 708: correct.**
  - The marks render where intended.
  - The † definition at l. 176 lists exactly the marked statements. These are Theorem E(c), the second sentence of E(d),
    Corollary 5.11, Remarks 5.12 and 5.15, Theorem 5.14, and the cases 124 ≤ n ≤ 130 of Theorem 5.23. The † at l. 165 and l. 685
    occur in prose that refers to these statements.
  - At l. 165, "the extension (†) to 124 ≤ n ≤ 130 rests on computations checked by the blind reconstruction only" is accurate in
    its frame. The same sentence contrasts the two checks of the second pass ("checked by both the hostile audit and the blind
    reconstruction of the second pass"). It also agrees with l. 176, which says the root computations "were made in the blind
    reconstruction only; for this paper the program of the hostile audit was rerun for these cases", and with Remark 5.24.
  - `\S\ref{sec:credits}` resolves to §1.4.
- **The † definition at l. 176: correct as far as it goes.**
  - It no longer names the hostile audit as the only possible single pass, which answers my remark in §2.
  - "and their versions in Theorem E" covers E(c) and E(d).
  - I checked the other statements of §5 against the record.
    - Theorem 5.10 is two-pass: the blind reconstruction proved it for every k ≥ 2 (`blind_reconstruction_B.md`, Theorem R5) and
      also checked it by computer algebra for n = 6, 8, 10.
    - The one exception is the count of real roots in Proposition 5.20 (§C6).
- **The merged text at l. 176: correct.**
  - The locator for the serious finding now matches the record's note on Lemma 5.2.
  - R2a and R2b say exactly what the blind reconstruction had seen. Nothing in §1.4 now claims more independence than that.
  - "In substance" stays on the credit for AK15, as in my R1c.
- **The smoothness step at l. 622, with the other audit's O3: correct.**
  - x(α) = h n + h′n′ is the boundary point with outer normal n(α) when h ∈ C¹. Its derivative is (h + h″)n′, so it is regular
    near π/2, where h + h″ = r_e > 0, and analytic because h is.
  - The pointer is right: Proposition 5.6(a), "the equator is not a ridge", says exactly that (R,0) has only one outer normal.
    Its proof treats a ridge as h(β) = R cos β near β = 0, which means a non-trivial normal cone at (R,0).
  - Upper semicontinuity of normal cones then gives the covering.
  - The covering at the pole is still implicit ("Hence … near (R,0) and (0,Z)"), as it was in version 2. It follows in the same
    way: h + h″ > 0 near α = 0 excludes a non-trivial normal cone at (0,Z). This is not an error.
- **The new note at l. 622 and the ‡ definition at l. 174: consistent and accurate.**
  - The note says "Both independent audits of the present version of this paper checked this argument". That is true: §1.5 of
    this report, and §2.3 of the other audit. I checked the spelled-out text in this round.
  - The ‡ definition at l. 174, which is unchanged, refers to "the passes described here". §1.4 calls the paper audits
    "independent audits" and never "passes", so the mark and the note do not contradict each other.
- **l. 539 (my R1b merged with the other audit's O5): correct.** See §C2.
- **The geometry option: harmless.**
  - A build with the verbose option reports `\textheight=646.0pt`, which is 10 pt + 53 × 12 pt, a whole number of lines, in
    place of 650.43 pt. The horizontal layout is unchanged.
  - The log has no underfull boxes, and the page count is still 25.
  - I inspected pages 5 and 24, the two that had warnings before the option; they show no gaps.

### C5. Build and formalities

- **Build.** In `/tmp/a2v2/conf/build`, from a copy of `main.tex` only, four LaTeX passes, all with exit code 0.
  - The log has no warnings, no undefined or multiply defined references and no overfull or underfull boxes. The only line that
    matches "warning" is the name of a package.
  - There is no "??" in the text.
  - 25 pages. All 25 fonts are embedded subsets.
  - The extracted text is identical to that of the working-tree `main.pdf`.
- **Metadata.** Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution"; Author exactly "Curated
  by Paata Ivanisvili"; Creator and Producer empty.
- **Author line and acknowledgment.** The author line (l. 46) is exactly "Curated by Paata Ivanisvili". The acknowledgment
  (l. 819–820) is exactly the prescribed sentence, and it is the only place that names a company or product.
- **No other names, e-mails or affiliations.** A scan finds no e-mail address, no `\thanks`, `\address` or `\email`, and no
  affiliation.
- **The rendered changes.** I read every changed passage in the extracted text.

### C6. Remaining change (recommended, not a condition of this PASS)

**Proposition 5.20, l. 696.** The statement says "every other real root is less than −1 (for k ≤ 64 there is exactly one such
root if k is even and none if k is odd)". The claim is true for every k; both paper audits proved it, in §1.8 here and in the
other audit's §2.5. In the verification passes, however:
- the hostile audit computed the count only for k ≤ 60, by Sturm counts (its check (D)), and its own fix F6 reads "for k ≤ 60";
- the blind reconstruction was not given the count (`blind_statements_B.md`), did not state it, and did not compute it: its
  output records only roots with positive real part, the imaginary axis and squarefreeness;
- for 61 ≤ k ≤ 64 the count rests only on the writer's rerun of the hostile program (`code/roots_check_k64.txt`, column (D)).

So under the † definition of version 2, and of revision 1, this parenthetical is checked by one pass for k ≤ 60, and by no pass
for 61 ≤ k ≤ 64. Yet it is unmarked and missing from the list at l. 176. No proof uses it: l. 720 uses only "less than −1",
which the proof of the proposition (l. 704) establishes for every k.

I missed this in my first report. Its "For the coordinator" item 3 grouped l. 696 with lines that "report computations", but
this parenthetical is part of the statement of the proposition.

- **Recommended: drop the count** (the Old text occurs exactly once).
  - Old: `every other real root is less than $-1$ (for $k\le64$ there is exactly one such root if $k$ is even and none if $k$ is odd).`
  - New: `every other real root is less than $-1$.`
- **Alternative: keep the count, marked, for k ≤ 60.**
  - l. 696:
    - Old: the same as above.
    - New: `every other real root is less than $-1$ (\onepass\ for $k\le60$ there is exactly one such root if $k$ is even and none if $k$ is odd).`
  - l. 176:
    - Old: `Corollary~\ref{cor:contact}, Remarks~\ref{rem:moments} and~\ref{rem:rigid}, and Theorem~\ref{thm:analytic}, checked by the hostile audit only,`
    - New: `Corollary~\ref{cor:contact}, Remarks~\ref{rem:moments} and~\ref{rem:rigid}, Theorem~\ref{thm:analytic} and the count of real roots in Proposition~\ref{prop:radonode}, checked by the hostile audit only,`

Each variant was applied to a copy of Revision 1 (`/tmp/a2v2/conf/fixA`, `fixB`) and built in four passes. Each builds cleanly at
25 pages, with no undefined references and no overfull or underfull boxes. Neither variant changes any other line.

### C7. For the coordinator

1. **The count at l. 696.** Decide between the recommended change, the alternative, or leaving the text as it is (§C6). Leaving
   it means that the † list at l. 176 does not cover this count.
2. **Nothing else is open.** I have no other required or recommended change for Revision 1.

## Confirmation round (version 2, revision 2)

- **Audited.** Revision 2 of version 2, commit `f825d04c`. I compared it with Revision 1 (`git show 23aa78be:…/main.tex`).
  - `main.tex`: md5 `d532c4f5f21ad5882051fa22880051ee` (checked), 876 lines, identical to the committed file.
  - Working-tree `main.pdf`: md5 `1c08ee832bb9f05894d79fffd4b66677` (checked), 25 pages.
- **Date.** 2026-12-10 (UTC).
- **Scratch.** `/tmp/a2v2/conf2/`.
- **No git writes.** Nothing other than this section was edited.

### Verdict: PASS

- **The only change.** The diff against Revision 1 is exactly one line, l. 696. In Proposition 5.20, "every other real root is
  less than $-1$ (for $k\le64$ there is exactly one such root if $k$ is even and none if $k$ is odd)." became "every other real
  root is less than $-1$.". This is the recommended text of §C6, verbatim.
- **Nothing refers to the dropped count.** I searched the whole source for real roots, "such root", "exactly one", "none if",
  even or odd k, "k ≤ 64" and Sturm counts.
  - **l. 176.** It credits the hostile audit's minor finding on "the real roots of $Q_k$ in Proposition 5.20". That finding (F6)
    concerned the false existence claim for odd k. Its fix, "every other real root is less than −1", is what the statement now
    says, so the credit stays accurate.
  - **l. 704.** The proof establishes that claim for every k: 2 is the only real root greater than −1, and −1 is not a root.
  - **l. 720.** It uses only "less than −1".
  - **l. 716, 724 and 726.** They concern simplicity, the counts of roots with positive real part and the provenance of the
    computations, not the count of real roots.
  - **§8.** It does not mention real roots.
  - **The † list at l. 176.** It is now complete. The dropped count was the only unmarked statement of §5 that it did not cover.
- **Fresh build.** In `/tmp/a2v2/conf2/build`, from a copy of `main.tex` only, four LaTeX passes, all with exit code 0.
  - The log has no warnings, no undefined references and no overfull or underfull boxes. The only line that matches "warning"
    is the name of a package.
  - There is no "??" in the text, and the dropped clause does not occur in it.
  - 25 pages. All 25 fonts are embedded subsets.
  - The extracted text is identical to that of the working-tree `main.pdf`.
- **Rendered text.** The extracted text differs from Revision 1 in the changed clause, and in one place where the extracted text
  only lists the same characters in another order.
  - That place is the display after "By Lemma 5.17" in the proof of Lemma 5.18, on the same page (p. 18). The display moved
    slightly on the page, and the superscripts n−2 and n−1 come out in another order.
  - Its source is unchanged. Page 18, rendered, shows the display correctly and no gap.
- **Formalities.**
  - Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution"; pdfauthor and the author line (l. 46)
    exactly "Curated by Paata Ivanisvili"; Creator and Producer empty.
  - The acknowledgment (l. 819–820) is exactly the prescribed sentence.
  - No e-mail address, `\thanks`, `\address`, `\email` or affiliation.

Nothing remains open.
