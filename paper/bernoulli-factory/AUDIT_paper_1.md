# AUDIT_paper_1 — paper/bernoulli-factory (independent paper audit 1)

Audited files: `main.tex` (md5 74f1f059df5602b8655a07071d4bf760, 672 lines), `main.pdf` (md5 3fec4720a6747ba95c4a988cffccdf05,
14 pp.), `STATUS.md`, `code/`. Verified list: `targets/bernoulli-factory/AUDIT.md` (Theorem A = HNP Conjecture 34 for every integer
α = r + 1 with (ii′); Corollary B; required fixes: Lemma 0, dependence of C, fair-coin converse of Result 3, rewording of the
positivity remark). Underlying target files: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`.
Primary source: arXiv:0808.1936v3 (TeX source and PDF fetched to /tmp/pa1_bf/hnp, not into the repository). The other paper
audit was not read.

## Summary

The paper proves Holtz–Nazarov–Peres Conjecture 34 for every integer α = r + 1, in the fair-coin form (ii′), together with the
characterisation Corollary 1.2. I checked every definition, lemma, proposition, theorem and remark line by line, recomputed the
constants, and before reading the paper's proofs derived Lemma 3.1 (boundedness and continuity of f^{(r)} from HNP's literal
"r times differentiable") and Proposition 2.4 (fair-coin Result 3, both directions) myself. Both derivations agree with the
paper's proofs in substance (the paper's Baire step is slightly cleaner than mine). **No mathematical error was found.** The
dyadic assembly, the filling of all degrees, the rounding to (ii′), the uniformity of all constants in n and p, and the claim
that C depends only on r, δ, M are all correct. External results are used within their exact hypotheses. All four fixes
required by `AUDIT.md` are implemented. Quotations of Definition 31, Conjecture 34 and Result 3 are verbatim, with correct
numbering and page numbers (arXiv v3). Bibliographic data match Crossref and the arXiv API, and the novelty claim matches
`AUDIT.md`. The build is clean, the committed PDF is current, the metadata and author line are as prescribed, and the
acknowledgment line is the only mention of companies or agents. `check_lemmas.py` and all three `check_factory.py` runs reproduce
the shipped outputs exactly, apart from timing lines.

Three small textual inaccuracies need fixing (R1–R3): a miscount of the conjecture's sentences, an inaccurate section range of
HNP, and a rounded non-integer constant printed as an equality.

## FINAL VERDICT: **PASS WITH MINOR REVISIONS** (R1–R3 below; all are one-line textual edits, none affects any proof)

## Detailed checks

### 1. Mathematics, line by line

**§1 Introduction (lines 42–119).**
- Line 44, the definition of "simulated at the rate": HNP Definition 1 writes P_p(N>n) = O(ψ_n(p)). The paper makes the constant
  uniform in n and p, which is the reading of the "Precisely" clauses of HNP Theorems 8 and 13 ("uniformly in [0,1]"). Fine
  (optional O2).
- Line 48, HNP Theorem 8: stated correctly (Definition 5 of HNP: r = ⌊α⌋ times differentiable, ω(f^{(r)},h) = O(h^{α−r})).
- Lines 66–81: Result 3 conditions (i)–(iv) and (ii′) are quoted correctly (p. 3, p. 4). Bound (7) is the display in HNP
  Lemma 9 (p. 6). Theorems 8 and 13 of HNP are indeed stated with (i), (ii′), (iii), (iv).
- Line 84, the literal statement: the argument is correct. g_n(0) = a(n,0) and h_n(0) = b(n,0). (i) and (ii) force values in
  {0,1}, and 0 < f(0) < 1 then forces a(n,0) = 0 and b(n,0) = 1, so the gap at 0 is 1, while Δ_n(0)^α = n^{−α}. **But "the second
  sentence of Conjecture 34" is a miscount.** The conjecture has four sentences, and the second is the hypothesis "Let
  f ∈ C^α*[0,1] be a function bounded strictly between 0 and 1"; the failing sentence is the last one ("Precisely, …"), which
  line 66 itself calls "the last sentence". → **R1.**
- Theorem 1.1 (lines 88–94) and Corollary 1.2 (lines 98–104): the statements are exactly what Sections 3 and 7 prove (see below).
- Line 108: "**proved in Sections 4–6 there**" is inaccurate. In arXiv v3, Section 4 ("Lorentz operators and simultaneous
  approximation") opens with "In the following three sections, we restrict attention to α ∉ ℕ" (p. 10). Section 5 ("The
  iterative construction") opens with "The goal of this section is to prove the suffiency part of Theorem 8". Section 6
  ("Revisiting the claim of Lorentz") is the counterexample to Claim 10, not part of the sufficiency proof. → **R2.**
- Lines 108–113, the method sketch: consistent with the body (Lemma 3.3 constant M/r!, (Loc) radius Δ_n(k/n)/2, Lemma 4.1,
  Proposition 5.3(B) and Lemma 6.1 at the dyadic degrees, Remark 7.4).

**§2 Preliminaries.**
- Lemma 2.1: (a) both expressions for H_{n,m}(k,j) agree (factorials checked); the elevation formula follows from
  p_{m,j}·(x+1−x)^{n−m}; the hypergeometric description, total mass and mean are correct. (b), (c) (factorial moments
  E C(X,i) = C(n,i)x^i) and (d) are correct.
- Lemma 2.2: (a) correct. (b): y(1−y) − x(1−x) = (y−x)(1−x−y), then Δ_n(y)² ≤ Δ_n(x)² + |y−x|Δ_n(x), using 1/n ≤ Δ_n(x).
  Correct. (c) correct. "One-sided form of HNP Lemma 12" is accurate (HNP Lemma 12 is the two-sided bound with factor 2).
- Lemma 2.3: (2.1) is the case ℓ = 0 of HNP Lemma 17 ("for any integer ℓ ≥ 0 and any β ≥ 0"; "the proof for ℓ = 0 is due to
  Lorentz [Lemma 1]"), cited correctly. The self-contained cumulant proof is correct: the cumulants of order ≥ 2 of Ber(x)
  vanish at x ∈ {0,1}, hence are divisible by x(1−x); then E(X−nx)^{2s} ≤ c_s max{nx(1−x),(nx(1−x))^s} ≤ c_s n^{2s}Δ_n^{2s}
  in both cases, and Lyapunov gives all β ∈ [1,2s]. (2.2): Hoeffding (1963) Theorem 4 (continuous convex φ; sample of size m
  without replacement from a population of n items with k ones, versus the binomial(m, k/n)) is applied within its hypotheses
  (theorem number confirmed from secondary sources quoting it verbatim).
- Proposition 2.4: see the comparison with my derivation 2(b) below. Correct in both directions.

**§3 Zygmund derivatives.**
- Line 226: f^{(r)} is ‖f‖_{C^α*}-Zygmund (sup over t < h, let h ↓ t). Correct.
- Lemma 3.1: see the comparison with my derivation 2(a) below. Correct, including the constants in (c): J_0 = ⌊1/(2t)⌋ ≥ 2,
  d_j ≥ d_1 − (j−1)Mt, 2B ≥ Jd_1 − J²Mt/2, and the three cases giving (2BMt)^{1/2}, (8BMt)^{1/2} and 16Bt.
- Lemma 3.2: (a) is a maximum-principle argument for g − ℓ_I (one of y_0 ± t is an endpoint), giving m ≤ Mt ≤ M|I|/2;
  (b) follows. Correct (continuity of g is needed for the maximum and is supplied by Lemma 3.1).
- Lemma 3.3: I_{x,Δ} ⊂ [0,1] for Δ ≤ 1/2, and x is an endpoint of I. The r = 0 estimate (3.4) holds inside I by
  Lemma 3.2(a), and outside I via K ⊇ I ∪ J with |K| ≤ Δ + R and Lemma 3.2(b) twice. The Taylor integral identities (Beta
  integrals) are correct, as is the final bound (3.3), (M/r!)Δ^{r+1}(1+R/Δ)^{r+2}, and so is |s| ≤ 2‖f^{(r)}‖_∞/Δ.
- Lemma 3.4: with Δ = 1/2, (1+2|y−x|)^{r+2} ≤ 3^{r+2}, so |P_{x,1/2}| ≤ K_r(M) on [0,1]. Markov's inequality on an interval of
  length 1 gives ‖P'‖ ≤ 2(r+1)²‖P‖, iterated. Correct; it makes all constants depend on r, M only (with |f| ≤ 1).

**§4 Lemma 4.1.** Formula (4.3): checked via c_k^{(n)}(y^l) = C(k,l)/C(n,l), the identity C(n,j)C(j,l)/C(n,l) = C(n−l,j−l) and
Vandermonde. μ_{n,0}, …, μ_{n,3}: checked (e_2 = −p_2/2 and e_3 = p_3/3 when p_1 = 0). Bound (4.4): |p_m| ≤ nx(1−x) for m ≥ 2;
Newton's identities in the form e_j = Σ_λ ε_λ z_λ^{−1} p_λ (Macdonald I.2) with Σ z_λ^{−1} = 1, so |e_j| ≤ max_{ℓ≤j/2} s^ℓ ≤
(nΔ_n)^j in both cases s ≥ 1 and s < 1. The factor Π_{i<j} n/(n−i) ≤ 2^{j−1} for n ≥ 2(j−1). Correct. The constant 2^{j−1}j!
agrees with the blind reconstruction recorded in `AUDIT.md`.

**§5 Quasi-interpolant.**
- Definition 5.1: the nodes lie in [0,1] (one-sided, span h_{n,k} ≤ Δ_n/2 ≤ 1/2). (5.1) follows from (4.2) applied to
  L_{n,k}g. Correct.
- Lemma 5.2: (R) and (Loc) clear. (Λ): the j = 0 terms contribute 1, the j = 1 terms vanish (μ_{n,1} = 0), and for 2 ≤ j ≤ q
  the factor (q/h)^j|μ_{n,j}|/j! ≤ (4q)^j2^{j−1}, using n ≥ 2q − 2 ≥ 2(j−1). For q = 1, λ_{n,k}(g) = g(k/n). Correct. (For q ≥ 2,
  positivity of λ_{n,k} is indeed impossible at interior k, since λ_{n,k}((y−x_k)²) = μ_{n,2}(k) < 0; so "not available" at
  line 384 is accurate.)
- Proposition 5.3: ν_q = max{4, 2q−2} ≥ max{q, 2q−2}, and Δ ≤ n^{−1/2} ≤ 1/2 makes Lemma 3.3 applicable.
  - (A): (R) and P(x) = f(x); Δ_n(k/n) ≤ (1+u_k)Δ; nodes satisfy 1 + |z−x|/Δ ≤ (3/2)(1+u_k); (1+u)^{q+1} ≤ 2^q(1+u^{q+1});
    then (2.1) with β = q+1. This gives exactly C_A M.
  - (B): reproduction in degrees n and m and exact elevation; the nodes of λ_{n,k} lie within Δ/2 of x; the λ_{m,j} are handled
    by (2.2); Δ_m ≤ 2Δ_n. This gives exactly C_B M.
  - (C): the two terms are bounded through Lemma 3.4 and (4.4); all powers Δ^j (j ≥ 2), Δ^r (r ≥ 1) and Δ^q are ≤ Δ ≤ n^{−1/2}.
    This gives exactly C_C.

**§6 Barrier.**
- (6.1) is HNP (47) (p. 22). (6.2) is correct for θ ≥ 1.
- Lemma 6.1 is HNP (49) (stated p. 22, "This proves (49)" p. 24); HNP's proof indeed nowhere uses α ∉ ℕ. I checked the
  paper's explicit-constant proof line by line:
  - the case k ∈ {0, 2m}, using 1+γ ≤ 2^{α/2};
  - the symmetry j ↦ k − j of H_{2m,m}(k,·), |T| ≤ μ, and E T² = x(1−x)/(2m−1) (hypergeometric variance);
  - the claim: x(1−x)/8 ≤ ξ(1−ξ) ≤ 3x(1−x) on [x/2, 3x/2], the formula for Υ'', C'_α u^{α/2−2}, c''_α, the factor 4/μ²,
    and the trivial range t > μ/2 (c_α ≥ 4);
  - E T²/μ² ≤ 2/κ; 1 − (1+γ)2^{−α/2} = η; and the two cases κ ≥ K_* and κ < K_*, the latter using θ ≥ θ_0(α).
  All correct for every α > 0. Recomputed independently: θ_0 ≈ 15183.6, 32768, 69789.3, 65536 for α = 1, 2, 3, 4 (paper:
  "θ_0(1) ≈ 1.5·10^4").
- Lemma 6.2 (cf. HNP Lemma 25): convexity (α ≥ 1) and (2.1). Correct. The remark that no lower bound for B_nφ_n is needed is
  correct, since (iii) comes from Proposition 7.1(c).

**§7 Assembly.**
- Parameters: θ = θ_0(α), D = C_B M/γ, and n_0 the least power of 2 with n_0 ≥ max{16, 4q} and (7.1). The conditions are
  monotone in n_0, so n_0 exists; n_0 ≥ ν_q. All parameters depend only on r, δ, M.
- Proposition 7.1:
  - (a): δ − δ/4 − δ/4 = δ/2.
  - (b): the k-th degree-2n coefficient of g_{2n} − g_n is d_{2n,k} + D[Σ_j H φ_n(j/n) − φ_{2n}(k/2n)] ≥ −C_B MΔ^α + DγΔ^α = 0;
    for h the defect enters with the opposite sign.
  - (c): chaining dyadic consistency gives g_n ≤ g_N, and |g_N − f| ≤ (C_A M + DC_φ)N^{−α/2} → 0.
  - (d): Lemma 6.2.
  All correct.
- Lemma 7.2 (filling; cf. HNP Lemma 9): (i) holds by averaging with H_{n,n'}(k,·). (iii) is clear. (iv) is checked in all cases:
  n < n_0; m < n_0 ≤ n; m' = n'; and n' = 2^i m' (telescoping the dyadic steps in B^+_{n'} ⊂ B^+_n). The gap: 1 ≤ n_0^αΔ_n^α
  for n < n_0, and 2^{α+1}DC_φΔ_n^α for n ≥ n_0 (via Lemma 2.2(c)). Correct. Consecutive consistency of the filled sequence holds
  (equality inside blocks, a dyadic step at n = 2n'), which is what the rounding lemma and Proposition 2.4(b) need.
- Lemma 7.3 (rounding): the floors preserve A(n+1,k) ≥ A(n,k) + A(n,k−1), because the right side after rounding is a multiple of
  2^{−n−1}; likewise the ceilings for h. (i) uses that C(n,k) is an integer. The change is ≤ 2^{−n}Σ_k x^k(1−x)^{n−k} ≤ 2^{−n}
  per side. Correct. (HNP p. 4 state this rounding in one sentence without checking (iv); the lemma supplies that check.)
- Proof of Theorem 1.1: c'_α = sup_n 2^{1−n}n^α < ∞ and 2^{1−n} ≤ c'_αΔ_n^α. The constant list (line 571) is complete. The
  algorithm comes from Proposition 2.4(b) with S = [0,1]. Correct. **Quantifiers:** the bound (1.2) holds for all n ≥ 1 and all
  x ∈ [0,1] with one C = C(r, δ, M); every intermediate bound ((A), (B), (C), Lemmas 6.1, 6.2, 7.2, 7.3) is uniform in n
  (from ν_q, respectively n_0, on) and in x or k.
- Proof of Corollary 1.2:
  - (a)⇒(b): Theorem 1.1. (b)⇒(c): Proposition 2.4(b). (c)⇒(b): Proposition 2.4(a), with P(N>n) ≤ CΔ_n^α.
  - (b)⇒(a): HNP Theorem 13. Its hypothesis is exactly (b) for f: [0,1] → (0,1); its proof gives f ∈ C^r, and its conclusion is
    the Zygmund bound for all 0 ≤ x−δ < x+δ ≤ 1, i.e. ω*(f^{(r)},h) = O(h).
  - I re-derived the terse tail step of HNP's proof (p. 10), which has two slips. First, "choose N minimal so that
    δ ≤ Δ_{2^N}(x)" should say maximal. Second, the display bounding the S_1 part writes S_1^{(r)}(x+δ) twice, where the second
    should be S_1^{(r)}(x−δ). With N maximal, the tail S_2 is bounded by Σ_{n>N}(Δ_{2^n}(x) + √(δ2^{−n})) = O(δ), using
    Δ_k(x±δ) ≤ Δ_k(x) + √(δ/k) (from |y(1−y) − x(1−x)| ≤ |y−x|) and 2^{−N} < 2δ (from maximality). So the cited theorem holds
    as stated.
- Remark 7.4: f = 1/2 + c|y−1/2| is 2c-Zygmund. The middle coefficient f(1/2) − ½(f((m−1)/n) + f(m/n)) = −c/(2n) was checked.
  The barrier term φ_n(m/n) − φ_{n+1}(1/2) = θ/(n(n+1)) + (1+o(1))/(4n^{3/2}) was checked by expansion, so D ≥ (2c+o(1))√n.
  Correct; it agrees with the discrepancy recorded by the blind reconstruction in `AUDIT.md`.

**§8 Remarks and computations.**
- Remark 8.1:
  - max_{|u|≤1/2} u²|log|u|| = (log 2)/4, attained at u = 1/2 (u²|log u| increases on (0, e^{−1/2})).
  - Second differences of u log|u| scale as t·[bounded function of u/t].
  - E U² = 1/(4n), E U⁴ = (3n²/16 − n/8)/n⁴ ≤ 3/(16n²), and n^{1/2}E U⁴ ≤ 1/(8n) for n ≥ 3; hence the lower bound
    (c/32)(log n)/n.
  All correct. It now claims the loss only for B_n ("We have not examined other positive operators"), as `AUDIT.md` required.
- Test functions:
  - ψ' = 1/2 − 3s + 3s² is continuous at the integers, ψ'' ∈ [−3,3], and |ψ| ≤ 1/(12√3).
  - The Zygmund constant is ≤ 6t + 2t/(3√3) < 6.4t.
  - ψ_1' = ψ, ψ_2' = ψ_1, and the jump 1/120 is compensated by ⌊y⌋/120.
  - δ ≥ 0.40, 0.417, 0.35 respectively.
  All correct.

### 2. Statements beyond the verified list of `AUDIT.md` (checked with particular care)

These are new or strengthened relative to `constructor_A.md`, `audit_hostile.md` and `blind_reconstruction.md`. All are correct:
- Lemma 3.1: boundedness of f^{(r)} for r ≥ 1 via Baire, and an explicit modulus. The verified fix was only "bounded Zygmund ⇒
  continuous".
- Proposition 2.4: both directions with full proofs. `AUDIT.md` asked only to cite or sketch the converse.
- Lemma 2.2(b) (sharper one-sided Lemma 12), the cumulant proof in Lemma 2.3, and the Hoeffding route to (2.2).
- Lemma 3.4 (explicit derivative bounds via Markov) and the explicit constants C_A, C_B, C_C, Λ_q, θ_0, γ, η, c_α, K_*, C_φ, C', c'_α.
- The node choice of Definition 5.1: one-sided nodes starting at k/n with span h_{n,k} ∈ [Δ_n/4, Δ_n/2]. In `constructor_A.md`
  the nodes are equispaced on an interval of length Δ_n(k/n)/2 that contains k/n. Both choices satisfy (Loc) and (Λ).
- Remark 7.4 with an exact coefficient, Remark 8.1 with an explicit lower bound, the test functions with explicit Zygmund
  constants, and Table 1.
- The "literal statement" paragraph (one-line proof, NOTE §2(b)), apart from R1.

The constants were re-verified independently with my own code: Λ_q = 1, 513, 58753 for q = 1, 2, 3, but **Λ_4 = 26779651/3 ≈
8926550.33, which is not the integer 8926550 printed at line 621** (the shipped script prints it with format `.0f`). → **R3**
(harmless: it is only an upper bound for the observed 158939).

### 3. Quotations (arXiv:0808.1936v3; theorem counter shared, computed from the TeX and confirmed in the PDF)

- Definition 31 and Conjecture 34 (lines 51–64): verbatim (bold-italic rendered as italics; "\eqbd" as ":="), Section 7,
  p. 28. Correct.
- Result 3 (i)–(iv) (lines 71–76): verbatim, p. 3. (ii′) (line 79): verbatim, p. 4. Definition 1 (simulation rate), Definition 2
  (⪯_n), Lemma 9 / bound (7) (p. 6), Lemma 12, Theorem 13 (p. 9), Lemma 17, Lemma 25 and (47) (p. 22), (49) (pp. 22–24), and
  "we restrict attention to α ∉ ℕ" (p. 10): all numbers and pages correct. The only problem is the section range (R2).
- Discussion of the literal condition (ii): correct and consistent with `AUDIT.md` and NOTE §2(b). The conclusion sentence
  "can be simulated at the rate" is, by HNP's Definition 1, about rounds containing a p-toss and a fair toss, so reading
  "Precisely" with (ii′) is the only consistent reading. The miscount "second sentence" is R1.
- The reading "O(h) as h → 0" (line 84) is the weakest one, and Lemma 3.1 shows it is equivalent to ‖f‖_{C^α*} < ∞.
- Published version (Constr. Approx. 33 (2011) 331–363): the publisher's page could not be retrieved (it requires interactive
  JavaScript), so its numbering was not checked. The paper explicitly states (line 48) that all numbers and pages refer to
  arXiv v3, which is the correct practice.

### 4. References

- Crossref (api.crossref.org/works/<doi>) confirms:
  - HNP: 10.1007/s00365-010-9108-5, Constr. Approx. 33(3) 331–363, print 2011.
  - Hoeffding: 10.1080/01621459.1963.10500830, JASA 58(301) 13–30.
  - Keane–O'Brien: 10.1145/175007.175019, ACM TOMACS 4(2) 213–219.
  - Lorentz: 10.1007/BF01398235, Math. Ann. 151 239–251.
  - Nacu–Peres: 10.1214/105051604000000549, Ann. Appl. Probab. 15(1A) 93–115.
  All entries agree. (The arXiv metadata of HNP misprints the volume as "333"; the paper correctly has 33.)
- The arXiv API confirms:
  - 2510.01941v2: Koskela, Karvonen, Łatuszyński, Spanò, "A debiased Bernoulli factory and unbiased estimation of a
    probability"; v1 2025-10-02, v2 2026-09-01. Line 152 of its source reads "As discussed in [HNP, Section 7], the natural
    extension of Theorem … to integer ρ should involve generalised Lipschitz spaces …". The phrase quoted at line 116 of the
    paper is verbatim, and the description "refers to the integer case only through [HNP, Section 7]" is accurate.
  - 2610.38964v1: Jessica Taylor, "Dice enterprises and polynomial approximation: uniform query tails", 2026-10-28. It does
    characterise sup_p P(N>n) = O(n^{−q}) by E_k(f) = O(k^{−2q}), and states explicitly (its lines 234–237) the different
    counting convention for fair coins and the contrast with the bias-dependent envelope Δ_n(p)^s.
  - The deduction O(n^{−(r+1)/2}) for Zygmund f^{(r)} (via HNP Result 33, E_n(f) = O(n^{−(r+1)})) and "weaker because
    Δ_n ≤ n^{−1/2}" are correct.
- Occil's notes: the online page is dated "2026-12-05" (matches line 666) and does not mention Conjecture 34 or any resolution
  ("record no resolution" is accurate).
- Neutral citation of preprints: KKLS "preprint", Taylor "unrefereed preprint", Occil "online notes". Fine. Calling KKLS "a 2026
  preprint" (line 116) rests on the cited v2; v1 is from 2025 (optional O3).
- Novelty: "As far as we can tell, … are new" and "None of the works citing [HNP] that we found proves Conjecture 34" are
  consistent with `AUDIT.md` ("NEW AS FAR AS WE CAN TELL").

### 5. Build and metadata

- Fresh build in /tmp/pa1_bf/build with three pdflatex passes (TeX Live 2023): exit 0. The final log has no warnings, no
  undefined references or citations, and no over- or underfull boxes (the only grep hit is the package name `infwarerr`).
- 14 pages. After normalising CreationDate, ModDate and the trailer /ID, the fresh PDF is **byte-identical** to the committed
  `main.pdf` (same size 428212 bytes, identical text), so the committed PDF is current.
- Metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty, Title correct.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 31). It renders uncapitalised on p. 1 and in the running head.
- The last line before `\begin{thebibliography}` (line 646, after `\subsection*{Acknowledgments}`) is exactly the prescribed
  acknowledgment sentence. A case-insensitive search of `main.tex`, `STATUS.md`, `code/` and the PDF text for company, lab,
  product and agent terms finds no other occurrence.
- `STATUS.md` is accurate (page count, contents, code timings, reproducibility claim).

### 6. Code

- `check_lemmas.py` rerun from a copy in /tmp: exit 0, 11.2 s. The output is **identical** to `check_lemmas.txt` apart from the
  timing line (11.0 s shipped).
- Additionally, `check_factory.py 0|1|2` was rerun in /tmp: each output is identical to `check_factory_r{0,1,2}.txt` apart from
  timing lines.
- Every number in §8.2 and Table 1 matches these outputs: D = 1.07, 5.43, 3.25; defect maxima 0.50, 4.40, 17.0; barrier ratios
  0.448, 1.006, 1.822; gap maxima 6.14, 65.0, 82.7 for all n and 3.79, 21.7, 15.4 for dyadic n. The total is
  6265 + 525825 + 1051648 + 26650 ≈ 1.61·10^6 inequalities per r. The bullets on Lemmas 4.1, 5.2, 3.3 and 6.1 and Remarks 7.4
  and 8.1 also match (10563 = Σ_{m≤96}(2m+1) + 257 + 385 + 513).

## Derivations made before reading the paper's proofs

### 2(a) Lemma 3.1: what Definition 31 literally assumes, and whether f^{(r)} is bounded and continuous

**HNP's text (arXiv v3, p. 28, Definition 31).** "Let α ∈ ℕ. A function f is said to be in the smoothness class C^α*[0,1] if f
is r := α−1 times differentiable and the following condition holds: The symmetric modulus of continuity of f^{(r)},
ω*(f^{(r)},h) := sup_{t<h, x∈[t,1−t]} |f^{(r)}(x+t) − 2f^{(r)}(x) + f^{(r)}(x−t)|, is of order O(h). In that case, we use the
notation ‖f‖_{C^α*} := sup_h ω*(f^{(r)},h)/h." Conjecture 34 adds that f is "bounded strictly between 0 and 1".

So the literal hypothesis has three parts.
- (H1) f^{(r)} exists at every point of [0,1] (one-sided at 0 and 1). Nothing is said about continuity or boundedness of
  f^{(r)}; for r = 0, (H1) is void.
- (H2) There are C_0, h_0 > 0 with ω*(f^{(r)},h) ≤ C_0 h for 0 < h ≤ h_0 ("O(h)" read as h → 0; this is the weakest reading).
  Since the sup defining ω* runs over t < h, (H2) gives |Δ²_t f^{(r)}(x)| ≤ C_0 h for every t < h_0 and every h ∈ (t, h_0],
  hence |Δ²_t f^{(r)}(x)| ≤ C_0 t whenever 0 ≤ x−t < x+t ≤ 1 and t < h_0.
- (H3) 0 < f < 1 on [0,1].

**Claim.** Under (H1)–(H3), g := f^{(r)} is bounded and continuous on [0,1] (with modulus O(t log(1/t))). Hence f ∈ C^r[0,1],
‖f‖_{C^α*} < ∞, and by compactness δ := min_{[0,1]} min(f, 1−f) > 0. In particular, the reading "O(h) as h → 0" and the reading
"‖f‖_{C^α*} < ∞" of Definition 31 coincide.

*Step 0 (local boundedness somewhere).*
- If r = 0, g = f is bounded by (H3).
- If r ≥ 1, g = F' where F := f^{(r−1)} is differentiable, hence continuous, on [0,1]. Extend F to [0,2] by F(1) + F'(1)(x−1),
  which is still differentiable. Then g(x) = lim_m m(F(x+1/m) − F(x)) on [0,1] is a pointwise limit of continuous functions,
  i.e. of Baire class 1. By Baire's theorem a Baire-1 function on [0,1] is continuous at the points of a dense G_δ set, and at
  such a point x_0, g is bounded on a neighbourhood.
- Some regularity input of this kind is unavoidable: a discontinuous additive function a satisfies Δ²_t a ≡ 0 but is unbounded
  on every interval (it is not a derivative).

So in all cases g is bounded, say by K, on an interval [a,b] ⊂ [0,1] with ℓ := b − a > 0.

*Step 1 (propagation of boundedness).* Let s := min(ℓ, h_0)/2. For y ∈ (b, min(b+s,1)] put t := y − b < h_0. Then x := y − t = b
and x − t = 2b − y ≥ b − s ≥ a, so x, x−t ∈ [a,b] and |g(y)| ≤ 2|g(b)| + |g(2b−y)| + C_0 t ≤ 3K + C_0. The same works on
[max(a−s,0), a). So g is bounded on an interval of length ≥ ℓ + s (or reaching an endpoint). Since ℓ only grows and s stays
≥ min(ℓ_initial, h_0)/2, finitely many steps give sup_{[0,1]}|g| =: G < ∞.

*Step 2 (continuity).* Put A(t) := sup_{0≤x≤1−t} |g(x+t) − g(x)| ≤ 2G. Let t ≤ min(1/3, h_0/2) and x ∈ [0, 1−t]. If x ≤ 1−2t,
then g(x+t) − g(x) = ½(g(x+2t) − g(x)) − ½Δ²_t g(x+t). If x > 1−2t, then x ≥ t (as t ≤ 1/3) and the mirror identity with x−t
applies. Hence A(t) ≤ ½A(2t) + ½C_0 t (the second difference has step t < h_0). Iterating from t_1 ∈ (τ/2, τ], where
τ := min(1/3, h_0/2), gives A(2^{−k}t_1) ≤ 2^{−k}·2G + ½ k C_0 2^{−k} t_1, i.e. A(t) ≤ (4G/τ) t + ½ C_0 t log_2(τ/t) → 0. So g
is uniformly continuous (modulus O(t log 1/t)).

*Step 3 (global Zygmund constant).* For t ≥ h_0, |Δ²_t g| ≤ 4G ≤ (4G/h_0) t. Hence g is M-Zygmund on the whole range
0 ≤ x−t < x+t ≤ 1 with M := max(C_0, 4G/h_0), and ‖f‖_{C^α*} = sup_h ω*(g,h)/h ≤ M < ∞. (For h > 1/2, ω*(g,h) = ω*(g,1/2+),
since [t,1−t] = ∅ for t > 1/2.)

*Conclusion for 2(a).* Boundedness really does follow from the literal hypothesis: for r = 0 from 0 < f < 1, and for r ≥ 1
because f^{(r)} is a derivative (Baire class 1 ⇒ a point of continuity ⇒ bounded near it ⇒ bounded everywhere by Step 1).
Continuity then follows from boundedness by Step 2. A Baire argument (or a measurability/Steinhaus argument) is genuinely needed
for r ≥ 1: boundedness of f alone does not control f^{(r)} a priori.

**Comparison with the paper (Lemma 3.1, lines 230–254).** The paper's statement and proof agree with mine in every essential
step. Differences:
1. The Baire step is done directly: E_K = {x ∈ [0,1/2] : |N(F(x+1/N) − F(x))| ≤ K for all N ≥ 2} are closed and cover
   [0,1/2], so one contains an interval, on which |g| ≤ K. This is correct and slightly more elementary than invoking
   "Baire-1 ⇒ continuity point".
2. The propagation uses step τ = min{b−a, h_0/2} with the bound 3B_1 + M_0. This is correct (t ≤ τ < h_0 and b − t ≥ a).
3. Continuity is proved with an explicit Hölder-½ modulus max{16B|y−x|, (8BM|y−x|)^{1/2}} instead of my O(t log 1/t). I
   checked all three cases. It is weaker than mine but sufficient, since only continuity is used.
4. The final paragraph correctly derives the hypothesis of the lemma from "O(h) as h → 0" (h ↓ t) and gets ‖f‖_{C^α*} ≤ M from
   (b).

Verdict on Lemma 3.1: **correct**. Theorem 1.1 genuinely covers HNP's literal "r times differentiable".

### 2(b) Proposition 2.4: the fair-coin form of Result 3

**Model** (HNP Definition 1: "Each input is a toss of a p coin and a toss of a fair coin"). Round i reveals ω_i = (X_i, U_i),
with X_i ~ Ber(p), U_i ~ Ber(1/2), all independent. An algorithm is given by sets T^1_n, T^0_n ⊂ ({0,1}²)^n of histories after
which it has stopped with output 1 / 0, with T^1_n ∩ T^0_n = ∅ and T^ε_n × {0,1}² ⊂ T^ε_{n+1}. A history (x,u) of length n has
probability p^{|x|}(1−p)^{n−|x|}2^{−n}. Write #_k(T) := #{(x,u) ∈ T : |x| = k}; note #_k(({0,1}²)^n) = C(n,k)2^n.

**(⇒, simulability ⇒ polynomials; the converse direction).** Suppose P_p(output 1) = f(p) for p ∈ S. Put
- g_n(p) := P_p(N ≤ n, out 1) = Σ_k #_k(T^1_n) 2^{−n} p^k(1−p)^{n−k},
- h_n(p) := 1 − P_p(N ≤ n, out 0) = Σ_k (C(n,k) − #_k(T^0_n)2^{−n}) p^k(1−p)^{n−k}.

Thus C(n,k)a(n,k) = #_k(T^1_n)2^{−n} and C(n,k)b(n,k) = C(n,k) − #_k(T^0_n)2^{−n}. Then:
- (ii′): both are integer multiples of 2^{−n} (C(n,k) is an integer).
- (i): a ≥ 0, b ≤ 1, and a ≤ b ⟺ #_k(T^1_n) + #_k(T^0_n) ≤ C(n,k)2^n, which holds by disjointness.
- (iii) on S: g_n ≤ P(out 1) = f ≤ 1 − P(out 0) ≤ h_n (no a.s. termination is needed for this).
- (v): h_n − g_n = 1 − P(N ≤ n) = P(N > n).
- (iv): for m < n, every length-n extension of a history in T^1_m lies in T^1_n. So g_n − g_m is the sum of
  p^{|x|}(1−p)^{n−|x|}2^{−n} over T^1_n minus the extensions of T^1_m, and has nonnegative coefficients in the basis
  p^k(1−p)^{n−k}. By uniqueness of that representation, these are the degree-n Bernstein coefficients of g_n minus those of the
  elevated g_m, so g_m ⪯_n g_n. Likewise h_m − h_n = P(m < N ≤ n, out 0) gives h_n ⪯_n h_m.

Only counting is involved; the integrality (ii′) is exactly the statement that each x-word carries 2^n equally likely u-words.

**(⇐, polynomials ⇒ algorithm).** Suppose g_n, h_n (n ≥ 1) satisfy (i), (ii′), (iv), g_n ≤ f ≤ h_n and h_n − g_n → 0 on S.
Build T^ε_n inductively with #_k(T^1_n) = 2^n C(n,k)a(n,k) and #_k(T^0_n) = 2^n C(n,k)(1 − b(n,k)), which are integers by
(ii′). Start from T^ε_0 = ∅, i.e. g_0 := 0 and h_0 := 1; then g_0 ⪯_1 g_1 and h_1 ⪯_1 h_0 hold by (i).

Step n−1 → n:
- The extensions of T^1_{n−1} with |x| = k number 2(#_k(T^1_{n−1}) + #_{k−1}(T^1_{n−1})) = 2^n(C(n−1,k)a(n−1,k) +
  C(n−1,k−1)a(n−1,k−1)). This is 2^n times the k-th unnormalised degree-n coefficient of g_{n−1}, hence ≤ 2^n C(n,k)a(n,k) by
  (iv) with m = n−1. The same holds for T^0 with h.
- The extensions of T^1_{n−1} and of T^0_{n−1} are disjoint. The numbers still to be added, 2^nC(n,k)a(n,k) − #ext¹_k and
  2^nC(n,k)(1−b(n,k)) − #ext⁰_k, sum to at most the size C(n,k)2^n − #ext¹_k − #ext⁰_k of the remaining pool, which is
  equivalent to a(n,k) ≤ b(n,k), i.e. (i). Choose them arbitrarily.

Then P_p(N ≤ n, out 1) = g_n(p), P_p(N ≤ n, out 0) = 1 − h_n(p), and P_p(N > n) = h_n − g_n → 0 on S. So N < ∞ a.s. and
P(out 1) = lim g_n = f, since g_n ≤ f ≤ h_n and h_n − g_n → 0. Only consecutive consistency (m = n−1) is used; the hypothesis
"for all m < n" is equivalent to it by transitivity (degree elevation preserves nonnegativity of coefficients).

Remarks I had noted for the comparison:
1. Part (⇒) needs no a.s. termination.
2. The model must exclude extra randomness beyond one fair toss per round (with an auxiliary uniform variable the coefficients
   would be arbitrary reals), consistent with HNP's Definition 1.
3. "Simulated at the rate ψ_n" (HNP Definition 1, "P_p(N>n) = O(ψ_n(p))") must be read with a constant uniform in p for the
   equivalence with HNP Theorem 13, whose "Precisely" clause asks for h_n − g_n = O(Δ_n^{r+1}) uniformly in [0,1].

**Comparison with the paper (§2.4, lines 184–218).**
- The model is the same (line 185), including the characterisation of algorithms by nested disjoint families T^1_n,
  T^0_n, so remark 2 is respected.
- (a) is my (⇒), written with T(x) = {u : (x,u) ∈ T}. The paper obtains consecutive consistency from
  #T^1_{n+1}(x') ≥ 2#T^1_n(x), summed over |x'| = k and translated by Lemma 2.1(d), and then chains it with Lemma 2.1(b);
  (iii) is proved without a.s. termination (remark 1).
- (b) is my (⇐): the same counts 2^nA(n,k) and 2^nA'(n,k), the same free-pool count F_k, the same greedy choice, and the same
  equivalence e^1_k + e^0_k ≤ F_k ⟺ A(n+1,k) + A'(n+1,k) ≤ C(n+1,k). In addition, the paper proves the identity
  {N ≤ n, out 1} = {history ∈ T^1_n}, which I had used implicitly.
- Line 44 states the uniform reading of "simulated at the rate", so remark 3 is respected.

Verdict on Proposition 2.4: **correct in both directions**. It is exactly what Theorem 1.1 (algorithm) and Corollary 1.2
((b)⇔(c)) need.

## Required changes

**R1 (line 84).** Replace "With condition (ii), the second sentence of Conjecture~34 fails for every $f$ with $0<f<1$." by
"With condition (ii), the last sentence of Conjecture~34 fails for every $f$ with $0<f<1$."
*Reason:* Conjecture 34 has four sentences. Its second sentence is the hypothesis "Let f ∈ C^α*[0,1] be a function bounded
strictly between 0 and 1"; the sentence that fails with (ii) is the last one ("Precisely, there exist polynomials …"), which
line 66 already calls "the last sentence".

**R2 (line 108).** Replace "The sufficiency part of \cite[Theorem~8]{HNP} is proved in Sections~4--6 there, where ``we restrict
attention to $\alpha\notin\N$'' \cite[p.~10]{HNP}." by "The sufficiency part of \cite[Theorem~8]{HNP} is proved in Sections~4
and~5 there; Section~4 opens with the sentence ``In the following three sections, we restrict attention to $\alpha\notin\N$''
\cite[p.~10]{HNP}."
*Reason:* in arXiv v3, Section 5 begins "The goal of this section is to prove the suffiency part of Theorem 8", while Section 6
("Revisiting the claim of Lorentz") constructs the counterexample to Claim 10 and is not part of the sufficiency proof.

**R3 (line 621).** Replace "against $\Lambda_q=1$, $513$, $58753$, $8926550$ for $q=1,\dots,4$" by "against $\Lambda_q=1$,
$513$, $58753$, $26779651/3\approx8.93\cdot10^6$ for $q=1,\dots,4$".
*Reason:* by the definition of Λ_q (line 354), Λ_4 = 26779651/3 is not an integer (recomputed exactly; the script prints it
rounded with format `.0f`). The comparison with 158939 is unaffected. Optionally, also change the format in
`code/check_lemmas.py` line 114 to print the exact fraction; the shipped output would then have to be regenerated.

## Optional suggestions

- O1 (line 89): "Then $f$ is continuous" could read "Then $f\in C^r[0,1]$ (in particular $f$ is continuous)". This states the
  full content of Lemma 3.1 in the theorem.
- O2 (line 44): add after "with $C$ independent of $n$ and $p$" a parenthesis such as "(\cite[Definition~1]{HNP} writes
  $O(\psi_n(p))$; the uniform reading is the one used in the `Precisely' clauses of \cite[Theorems~8 and~13]{HNP})".
- O3 (lines 116, 656): KKLS v1 was posted on 2 October 2025 and v2 on 1 September 2026. Consider "A preprint \cite{KKLS}
  (2025, revised 2026)" in the text and "arXiv:2510.01941v2 (2025; v2 2026)" in the bibliography. Consider also using the same
  neutral label ("unrefereed preprint" or "preprint") for both KKLS and Ta.
- O4 (bibliography): add the DOIs verified above (HNP 10.1007/s00365-010-9108-5; Hoeffding 10.1080/01621459.1963.10500830;
  Keane–O'Brien 10.1145/175007.175019; Lorentz 10.1007/BF01398235; Nacu–Peres 10.1214/105051604000000549).
- O5 (line 37, abstract): "for consecutive degrees it fails with any fixed constant" could read "for consecutive degrees this
  construction fails with any fixed constant $D$". Remark 7.4 is a statement about the family f_n ∓ DB_nφ_n.
- O6 (line 310): state the form of Markov's inequality that is used, ‖P'‖_{[a,b]} ≤ 2m²‖P‖_{[a,b]}/(b−a) for deg P ≤ m, and
  give the theorem number in \cite[Chapter~4]{DL} instead of "see, e.g.".
- O7 (line 243): "Each such step lengthens the interval by $\min\{b-a,h_0/2\}$ on each side that has not yet reached $0$ or
  $1$" could add "(or up to that endpoint)"; also note that the bound becomes 3B_1 + M_0 at each step.
- O8 (line 583): add "(for fixed $\theta$)" after the asymptotic expansion, since the o(1) depends on θ.

## Re-review (round 1)

**Version checked.**
- `main.tex`: md5 7bb4bb3da4d710c255bd8bdad71b770b, 672 lines.
- `main.pdf`: md5 3e910bc8dec192580d5c42997437454d, 14 pp.
- `code/check_lemmas.py`: md5 5bb9c2138786dc4240905f2075fbc6b3.
- `code/check_lemmas.txt`: md5 70a67e2d38950d6c2e3e7fa64b3e7b43.

I read `REVISIONS.md` in full and `AUDIT_paper_2.md` (now permitted). I compared the revised `main.tex` with the audited one
(md5 74f1f059…) word by word. Exactly 24 lines changed: 37, 44, 84, 89, 108, 116, 243, 310, 333, 348, 506, 567, 583, 620, 621,
624, 625, 650, 652, 654, 656, 658, 660 and 664. Every change is listed in `REVISIONS.md`, nothing else changed, and the line
numbers are unchanged.

### Verdict: **PASS WITH MINOR REVISIONS**

All required changes from both audits are applied correctly. Every optional change is correct, and no new mathematical claim
was added. The build, the metadata and the writing rule are fine. One required one-line change remains (RR1, l. 620). The
revision introduced it: the restructured sentence overstates the range of n tested in the Lemma 4.1 check. With RR1 applied
exactly as specified below, I consider the paper a PASS.

### 1. My required changes R1–R3

- **R1 (l. 84): applied correctly.** The new text uses audit 2's wording: "the last sentence of Conjecture~34 (the one
  beginning ``Precisely'') fails". I checked this against the arXiv v3 source (`smooth.tex`, l. 1819–1824). The conjecture
  has four sentences: "Let α ∈ ℕ." / "Let f ∈ C^α*[0,1] be … between 0 and 1." / "Then f can be simulated at the rate
  (Δ_n(x))^α on [0,1]." / "Precisely, there exist polynomials g_n and f_n …". The fourth is the last, and the parenthesis is
  accurate.
- **R2 (l. 108): applied correctly**, with my wording. The quotation is verbatim: it is the first sentence of HNP Section 4,
  "Lorentz operators and simultaneous approximation" (source l. 741, p. 10). The first sentence of Section 5 states the
  sufficiency goal (source l. 1247). Section 6 is "Revisiting the claim of Lorentz".
- **R3 (l. 621): applied correctly** as "$26779651/3\approx8.93\cdot10^6$". I recomputed Λ_q from scratch with a new exact
  script, building the Lagrange basis on the nodes 0, …, q and taking A_{q,j} = Σ_i |ℓ̂_i^{(j)}(0)|. For q = 4 this gives
  A_{4,2} = 80/3, A_{4,3} = 32 and A_{4,4} = 16. Hence Λ_4 = 1 + 2·16²·(80/3) + 4·16³·32 + 8·16⁴·16 = 26779651/3
  = 8926550.33…, and Λ_1, Λ_2, Λ_3 = 1, 513, 58753. The script now prints "Lambda_q = 26779651/3 = 8926550.33"
  (`check_lemmas.txt` l. 23).

### 2. Audit 2's required items

- **R3 (l. 333 and l. 348): applied correctly.**
  - (4.4) is now stated "if j ≥ 1 and n ≥ 2(j−1)".
  - The new proof sentence is correct: j!n^j/(n(n−1)⋯(n−j+1)) = j!·Π_{i=0}^{j−1} n/(n−i). The factor with i = 0 is 1, and
    n/(n−i) ≤ 2 for 1 ≤ i ≤ j−1 ≤ n/2.
  - The restriction is necessary: at j = 0 the right side would be 1/2 < 1 = μ_{n,0}. I missed this in round 1.
  - The first inequality is still true at j = 0 (with equality). Attaching the condition to the whole display only narrows what
    is claimed.
  - (4.4) is cited only at l. 381 (Lemma 5.2, 2 ≤ j ≤ q), at l. 428–430 (Proposition 5.3(C), 2 ≤ j ≤ q; the term j = q needs
    q ≥ 2, which holds since r ≥ 1 there) and at l. 620 (evidence, 2 ≤ j ≤ 8). Nothing downstream changes.
- **R5 (l. 624): the new statement is correct.** I checked it in two ways.
  - I reran `code/check_lemmas.py` from a fresh copy in /tmp: exit 0, 17.0 s wall time. The output is byte-identical to the
    regenerated `check_lemmas.txt`, including the timing line ("total time 16.9 s").
  - I also ran an independent exact scan with my own code (`/tmp/pa1_bf/rr1/defect_scan.py`, 8.4 s). It does not use
    `bfexact.py` or `check_lemmas.py`. It computes d_{2m,k} = f(k/2m) − Σ_j H_{2m,m}(k,j) f(j/m) for f = 1/2 + |y−1/2|/4 from
    the binomial form of H, over all k ≤ m (the defect is symmetric in k ↔ 2m−k). It compares squared ratios as rationals.
  - Results for all m ≤ 512:
    - The ratio max_k |d_{2m,k}|/Δ_{2m}(k/2m) lies in [1/6, 1/4]. The minimum 1/6 occurs exactly, and only, at m = 2; the
      maximum 1/4 occurs exactly, and only, at m = 1.
    - The values at m = 8, 32, 128, 512 are 0.190365, 0.197148, 0.198888 and 0.199325; the paper says 0.190, 0.197, 0.199,
      0.199.
    - The ratio is ≥ 1/5 for exactly the 118 odd m ≤ 235 (for example 0.213790 at m = 9, 0.200709 at m = 101 and 0.200002 at
      m = 235, against 0.199998 at m = 237). This confirms audit 2's finding and the script's printed statement.
    - The maximum over k is attained at k = m, uniquely, for every m.
  - The old false sentence ("stays below 0.2") is gone.
- **R1, R2 and R4** of audit 2 coincide with my R1, R2 and R3 (see above).

### 3. Optional changes (all lines checked for correctness and for new errors)

- **Audit 1, O1 (l. 89 and l. 567): correct.** f ∈ C^r[0,1] was already proved (Lemma 3.1 and the regularity paragraph at
  l. 498: "Thus $f\in C^r[0,1]$"). The theorem now restates proved content; this is not a new claim.
- **Audit 1, O2 (l. 44): correct.** HNP Definition 1 (source l. 211–217) writes "P_p(N>n) = O(ψ_n(p))". Both "Precisely"
  clauses say "uniformly in [0,1]": Theorem 8 (source l. 445–448) and Theorem 13 (source l. 688–690).
- **Audit 1, O3 (l. 116 and l. 656): correct.** On arXiv, v1 is dated 2025-10-02 and v2 2026-09-01. The quoted phrase is in the
  cited v2, so "still" keeps its meaning. Leaving the two neutral labels as they are is fine.
- **Audit 1, O4 (DOIs at l. 652, 654, 658, 660, 664): correct.** I rechecked all five against Crossref today. Authors, titles,
  journals, volumes, issues, pages and years agree:
  - HNP 33(3) 331–363 (2011);
  - Hoeffding 58(301) 13–30 (1963);
  - Keane–O'Brien 4(2) 213–219 (1994);
  - Lorentz 151(3) 239–251 (1963);
  - Nacu–Peres 15(1A) 93–115 (2005).
  The DOIs render as working doi: links.
- **Audit 1, O5 (abstract, l. 37): correct.** "For consecutive degrees this matching fails with any fixed multiple of the
  barrier" is exactly what Remark 7.4 shows: for fixed θ and fixed D, the family f_n ∓ DB_nφ_n is not consistent between
  degrees n and n+1 for large n, for the example f.
- **Audit 1, O6 (l. 310): correct.** The bound max_{[a,b]}|P′| ≤ (2m²/(b−a))·max_{[a,b]}|P| for deg P ≤ m is the classical
  Markov inequality rescaled from [−1,1]. The derivatives of P_{x,1/2} have degree ≤ r+1, so applying it i times on [0,1] with
  m = r+1 gives the factor (2(r+1)²)^i. Keeping "see, e.g., [DL, Chapter 4]" without a theorem number is acceptable.
- **Audit 1, O7 (l. 243): correct.**
- **Audit 1, O8 (l. 583): correct, and the placement is better than my suggestion.** In the expansion
  θ/(n(n+1)) + (1+o(1))/(4n^{3/2}), the θ term is exact and the o(1) does not involve θ. θ enters only in
  D ≥ 2c√n/(1 + o(1) + 4θ√n/(n+1)), so "as n → ∞, for fixed θ" belongs after the bound on D, where it now stands. My round-1
  wording ("the o(1) depends on θ") was imprecise on this point.
- **Audit 2, O5 (l. 650 and l. 660): correct.** The series "Grundlehren Math. Wiss. 303" is right for [DL], and Crossref
  confirms issue 3 for [Lo]. No publisher names appear in the bibliography.
- **Audit 2, O7 (l. 506): correct.** n_0 occurs at l. 113, 502–506, 537–547 and 571, and in Table 1. The bound max{16, 4q}
  enters only through n_0 ≥ ν_q, which makes Proposition 5.3 apply at the levels of 𝓛. Lemma 7.2 uses n_0 only as the first
  level and in C′, and Lemma 7.3 does not use it. So "used only in this way" is true.
- **Audit 2, O8 (l. 625): correct.** The values in `check_lemmas.txt` run from 0.0387 (n = 128) to 0.1777 (n = 16), which lies
  inside [0.038, 0.178].
- **l. 620 (the edit that follows from audit 2's R3): the count is right, but the sentence now overstates the tested range.**
  - The count is right. 20804 is exactly the number of triples (n, k, j) with 2 ≤ j ≤ min(8, n) and n ≥ 2(j−1) over the
    script's values of n (I recounted; including j = 0, 1 would give 26834).
  - The restructured sentence now says that formula (4.3) and the values of μ_{n,0}, …, μ_{n,3} were checked "for $j\le8$ and
    $n\le256$". This reads as all n ≤ 256, but the script uses only n ∈ {1, …, 64, 100, 127, 128, 255, 256}: code l. 63, printed
    in `check_lemmas.txt` l. 8.
  - The audited wording ("… in $20804$ cases with $j\le8$ and $n\le256$") did not make this claim. → **RR1.**
- **No new mathematical claim was added.** The new statements are of the following kinds, and each was checked above:
  - a restatement of a proved result (Theorem 1.1, C^r);
  - a weaker form of (4.4);
  - the classical Markov inequality written out;
  - a remark on how n_0 is used;
  - statements about HNP's text;
  - computational statements in §8.1, verified by my rerun and my independent scan.
  The declined items (audit 2's O1 upper bound and O6 metadata command, and the asymptotic c√(2/π) in its R5) were declined
  precisely to avoid new claims or metadata changes. That is appropriate.

### 4. Build, metadata, writing rule, companions

- **Build.** Three pdflatex passes (TeX Live 2023) in /tmp/pa1_bf/rr1/build each exited 0. The final log has no warnings (the
  only grep hit is the package name `infwarerr`), no undefined references or citations, and no overfull or underfull boxes;
  `rerunfilecheck` reports `main.out` unchanged.
- **Committed PDF current.** The fresh PDF has 14 pages and 430133 bytes. After normalising CreationDate, ModDate and /ID it is
  byte-identical to the committed `main.pdf`. The extracted text is identical and contains no "??".
- **Metadata.** The Title is unchanged, the Author is exactly "Curated by Paata Ivanisvili", and Creator and Producer are empty.
  l. 6 (`\hypersetup`) and l. 31 (`\author{\NoCaseChange{Curated by Paata Ivanisvili}}`) are unchanged.
- **Writing rule.** l. 646 is the prescribed acknowledgment sentence, unchanged, and it is still the last line before
  `\begin{thebibliography}`. A case-insensitive search of `main.tex`, `STATUS.md`, `REVISIONS.md`, `code/` and the PDF text finds
  no other mention of companies, AI labs, products or agents; `REVISIONS.md` refers to them only generically.
- **Companions.** The `STATUS.md` edits are accurate. `bfexact.py`, `check_factory.py` and the three `check_factory` outputs are
  byte-identical to the round-1 versions, so my round-1 reruns of `check_factory.py 0|1|2` still apply.

### Required change

**RR1 (l. 620).** Replace "formula \eqref{eq:muformula} against the formula in its proof and the values of
$\mu_{n,0},\dots,\mu_{n,3}$, for $j\le8$ and $n\le256$, and the bound \eqref{eq:mubound} in $20804$ cases with $2\le j\le8$ and
$n\le256$." by "formula \eqref{eq:muformula} against the formula in its proof and the values of $\mu_{n,0},\dots,\mu_{n,3}$, for
$n\in\{1,\dots,64,100,127,128,255,256\}$, all $k$ and $j\le\min\{8,n\}$, and the bound \eqref{eq:mubound} in the $20804$ of these
cases with $2\le j\le8$ and $n\ge2(j-1)$." Leave the rest of the line unchanged.
- *Reason:* these 69 values of n are the only ones tested (code l. 63; `check_lemmas.txt` l. 8). "For $j\le8$ and $n\le256$"
  claims all n ≤ 256.
- *Build check:* with this exact replacement, a test build in /tmp (three passes) is clean, with no warnings or boxes, 14 pages
  and still 672 lines.

## Re-review (round 2)

**Version checked.**
- `main.tex`: md5 9a815943d5f890c36c7b65781b80a061, 672 lines.
- `main.pdf`: md5 62d6b9b74ab1bb8db557623ee5beb618, 14 pp.
- Round-1 reference: `main.tex` md5 7bb4bb3da4d710c255bd8bdad71b770b. This is both my saved round-1 copy and
  `HEAD~1:paper/bernoulli-factory/main.tex`.

### Verdict: **PASS**

1. **RR1 is the only change, and it is correct.**
   - `diff` of the round-1 `main.tex` against the new one shows exactly one changed line, l. 620.
   - The new file is byte-identical to the test file I built in round 1 (the round-1 `main.tex` with exactly my RR1 replacement;
     md5 9a815943… in both cases). So RR1 was applied verbatim, and nothing else in `main.tex` changed.
   - The new wording matches the script, as verified in round 1: n ∈ {1, …, 64, 100, 127, 128, 255, 256} (code l. 63), all k and
     j ≤ min{8, n}. The bound is checked in 20804 of these cases, those with 2 ≤ j ≤ 8 and n ≥ 2(j−1). In the PDF, the sentence
     renders correctly in §8.1.
2. **The build is clean and the committed PDF is current.**
   - Three pdflatex passes (TeX Live 2023) in /tmp/pa1_bf/rr2/build each exited 0. The final log has no warnings, no undefined
     references or citations, and no overfull or underfull boxes; `rerunfilecheck` reports `main.out` unchanged.
   - The fresh PDF has 430306 bytes and 14 pages. After normalising CreationDate, ModDate and /ID it is byte-identical to the
     committed `main.pdf`. The extracted text is identical and contains no "??".
3. **Metadata and writing rule are unchanged.**
   - The Title is unchanged, the Author is exactly "Curated by Paata Ivanisvili", and Creator and Producer are empty.
   - l. 6 (`\hypersetup`), l. 31 (`\author{\NoCaseChange{Curated by Paata Ivanisvili}}`) and l. 646 (the prescribed
     acknowledgment sentence, still the last line before `\begin{thebibliography}`) are unchanged.
   - The 'Round 2' section of `REVISIONS.md` agrees with these findings.

No required changes remain.
