# Paper audit 2 — `paper/bernoulli-factory/` (independent)

- Audited version: `main.tex` md5 74f1f059df5602b8655a07071d4bf760 (672 lines); `main.pdf` md5 3fec4720a6747ba95c4a988cffccdf05 (14 pp.).
- Auditor: paper auditor 2, working independently (`AUDIT_paper_1.md` was not read). Scratch work: `/tmp/paper_audit2_bf/`.
- Date: 2026-12-07.
- Sources used: the paper, `STATUS.md`, `code/`, and `targets/bernoulli-factory/AUDIT.md` (only for the verified list). The original
  HNP paper (arXiv:0808.1936v3, source and PDF) was fetched to `/tmp`. Crossref, the arXiv API and OpenAlex were queried for references
  and novelty.

## Summary

The paper proves Holtz–Nazarov–Peres Conjecture 34 for every integer α = r + 1. It uses the fair-coin condition (ii′), as HNP's
Theorems 8 and 13 do, and combines the result with HNP Theorem 13 to obtain a characterization (Corollary 1.2).

I re-derived the whole argument from the paper's own definitions:
- Section 2: degree elevation, Δ_n, moments, and the fair-coin form of Result 3;
- Section 3: the log-free local approximation;
- Section 4: the Bernstein coefficients of powers μ_{n,j};
- Section 5: the quasi-interpolant and the estimates (A), (B), (C);
- Section 6: the barrier;
- Section 7: the dyadic family, filling, rounding, Theorem 1.1 and Corollary 1.2.

Every inequality, constant and quantifier checks out. All constants are uniform in n and p and depend only on r, δ and M. **I found no
gap in the proof of Theorem 1.1 or Corollary 1.2.**

Before reading the proofs I derived the two remarks assigned to me (the derivations are below):
- **Remark 8.1 is correct.** For f′ Zygmund, sup_x |B_n f − f|/Δ_n² is O(log n) for every such f. For the paper's example it is
  (c/2) log n + 0.328 + o(1). The remark proves only the lower bound; the true order is log n, so B_n loses exactly one logarithm.
- **Remark 7.4 is correct.** For f = 1/2 + c|y − 1/2|, consistency of g_n = f_n − D B_n φ_n between degrees n and n+1 forces
  D ≥ (2c + o(1))√n, so no fixed D works.

The rest also checks out:
- The quotation of Definition 31 and Conjecture 34 is verbatim (arXiv v3, Section 7, p. 28, with the same numbering).
- The explanation of why the literal condition (ii) fails at p = 0, and why (ii′) is the intended reading, is correct and fair.
- The bibliographic data agree with Crossref and the arXiv API.
- The novelty claim is phrased "as far as we can tell" and is consistent with `AUDIT.md`.
- The build is clean, the committed PDF is current, and the metadata and acknowledgment rules are met.
- `check_factory.py 1` reproduces `check_factory_r1.txt` exactly, apart from the timing lines.

**Five small corrections are needed, none of which touches the theorems:**
- a wrong sentence reference ("second" instead of "last" sentence of Conjecture 34, line 84);
- an inaccurate description of HNP's sections (line 108);
- an inequality stated also for j = 0, where it is false (line 333);
- two numerical misstatements in the computations section (lines 621 and 624).

## FINAL VERDICT

**PASS WITH MINOR REVISIONS.** The mathematics is correct, complete and independently re-derived. Required changes R1–R5 below are
wording and numerical corrections, each fully specified.

## Detailed checks

### 1. Mathematics: independent re-derivation

**Section 2.**
- **Lemma 2.1.**
  - (a): both expressions for H_{n,m}(k,j) agree (rearranging factorials), H_{n,m}(k,·) is hypergeometric, and its mean is k/n.
  - (b): follows from (a).
  - (c): follows from E C(X,i) = C(n,i)x^i.
  - (d): multiply by x + (1 − x).
- **Lemma 2.2.**
  - (a): holds because x(1−x) ≤ 1/4.
  - (b): y(1−y) − x(1−x) = (y−x)(1−x−y) ≤ |y−x| and 1/n ≤ Δ_n(x) give Δ_n(y)² ≤ Δ_n(x)² + |y−x|Δ_n(x). HNP Lemma 12 (p. 8) bounds
    both ratios Δ_n(ξ)/Δ_n(x) and Δ_n(x)/Δ_n(ξ) by 2(1 + |x−ξ|/Δ_n(x)). So (b) is indeed a one-sided form of it, with constant 1 in
    place of 2.
  - (c): holds because 1/m ≤ 2/n.
- **Lemma 2.3.**
  - Binomial moments: the cumulant bound E(X−nx)^{2s} ≤ c_s max{nx(1−x), (nx(1−x))^s} holds. Only partitions into blocks of size ≥ 2
    contribute, and Bernoulli cumulants of order ≥ 2 are divisible by x(1−x). The two cases nx(1−x) ≥ 1 and < 1 then give the bound,
    and Hölder's inequality gives the other β.
  - Hypergeometric moments: these follow from Hoeffding (1963, Theorem 4) applied to the convex function φ(s) = |s/m − x|^β, with
    Y ~ Bin(m, k/n). The attribution of the binomial case to HNP Lemma 17 (ℓ = 0) and Lorentz Lemma 1 matches HNP's own text.
- **Proposition 2.4** (fair-coin Result 3).
  - (a): formula (2.3) for P_p((x,u) ∈ T) gives (ii′); disjointness gives (i); and #T¹_{n+1}(x,s) ≥ 2#T¹_n(x), summed over |x′| = k,
    gives A(n+1,k) ≥ A(n,k) + A(n,k−1), i.e. (iv).
  - (b): in the greedy induction, the free count F_k, the required counts e¹_k, e⁰_k ≥ 0 (integers) and the feasibility condition
    e¹_k + e⁰_k ≤ F_k ⟺ (i) at level n+1 are all correct. The identification {N ≤ n, output 1} = {(ω_1..ω_n) ∈ T¹_n} uses nestedness
    and disjointness, and it gives P_p(N > n) = h_n − g_n.
  - The proof is complete. It supplies a proof that HNP only indicate (p. 4).

**Section 3.**
- **Lemma 3.1.**
  - Baire step: the Φ_N are continuous, the sets E_K are closed and cover [0,1/2], so some E_K contains an interval, on which
    |g| ≤ K.
  - (a): propagation with τ = min{b−a, h_0/2} gives the bound 3B_1 + M_0, and each step gains at least min{b_0 − a_0, h_0/2}.
  - (b): trivial.
  - (c): the case analysis d_1 < Mt, J_1 ≤ J_0, J_1 > J_0 is correct, with J_0 = ⌊1/(2t)⌋ ≥ 2 and ⌊z⌋ ≥ z/2 for z ≥ 1. It gives
    |g(y) − g(x)| ≤ max{16B|y−x|, (8BM|y−x|)^{1/2}}.
  - The closing statement (reading O(h) as h → 0) follows. I also checked independently that a merely bounded f with
    ω*(f,h) = O(h) as h → 0 is continuous, so "continuity is part of the conclusion" (line 96) is right.
- **Lemma 3.2.**
  - (a): by the maximum argument at an interior maximum y_0, 2m ≤ m + Mt.
  - (b): follows from (a) applied to J.
- **Lemma 3.3.**
  - Inside I the bound is MΔ/2. Outside I, K ⊇ I ∪ J with |K| ≤ Δ + R, and Lemma 3.2(b), applied twice, gives
    R|σ(J) − σ(I)| ≤ M|K|(1 + R/Δ) ≤ MΔ(1 + R/Δ)².
  - Both Taylor identities are correct (Beta integrals). R^r ≤ Δ^r(1 + R/Δ)^r gives the constant M/r! in (3.3).
- **Lemma 3.4.** Lemma 3.3 with Δ = 1/2 gives |P_{x,1/2}| ≤ K_r(M); Markov's inequality on an interval of length 1 gives the factor
  2(r+1)² per derivative.

**Section 4 (Lemma 4.1).**
- Formula (4.3) follows from C(n,j)C(j,l)/C(n,l) = C(n−l, j−l) and Vandermonde's identity. The sum is e_j(v) with p_1 = 0 and
  |p_m| ≤ nx(1−x).
- Newton's identities with Σ_λ z_λ^{−1} = 1 leave only partitions with parts ≥ 2 and ℓ ≤ j/2 parts. The cases s ≥ 1 and s < 1 give
  the first inequality in (4.4).
- μ_2 and μ_3 are correct; I also checked μ_2 directly from c_k(y²) = k(k−1)/(n(n−1)).
- **Slip:** the second inequality in (4.4), |μ_{n,j}| ≤ 2^{j−1} j! Δ_n^j, is false for j = 0, since μ_{n,0} = 1 > 1/2. The product
  Π_{i<j} n/(n−i) ≤ 2^{j−1} needs j ≥ 1. The bound is used only for j ≥ 2 (proof of Lemma 5.2, Proposition 5.3(C), Section 8), so
  nothing downstream is affected (R3).

**Section 5.**
- **Definition 5.1.** The nodes lie in [0,1] because h ≤ Δ_n/2 ≤ 1/2, and they are distinct because h ≥ 1/(4n). The weights (5.1)
  follow from (4.2).
- **Lemma 5.2.**
  - (Λ): the j = 0 terms give 1, the j = 1 terms give 0, and each j ≥ 2 contributes at most (4q)^j 2^{j−1} A_{q,j}, using
    h ≥ Δ_n/4 and n ≥ 2(j−1).
  - Recomputed: Λ_2 = 513, Λ_3 = 58753 (A_{3,2} = 12, A_{3,3} = 8) and Λ_4 = 26779651/3 ≈ 8926550.33.
  - For q = 1, w = (1, 0), so f_n = B_n f.
- **Proposition 5.3.**
  - (A): for every node z of λ_{n,k}, 1 + |z−x|/Δ ≤ (3/2)(1 + u_k). Then (1+u)^{q+1} ≤ 2^q(1 + u^{q+1}) and (2.1) with β = q + 1 give
    exactly the constant C_A.
  - (B): reproduction in degrees n and m uses P ∈ Π_q ⊂ Π_m, which holds since ν_q ≥ q. The nodes of λ_{n,k} lie within Δ/2 of x.
    With (2.2) and Δ_m ≤ 2Δ_n this gives exactly the constant C_B.
  - (C): the j = q term uses |s| ≤ 2‖f^{(r)}‖_∞/Δ and produces Δ^{q−1} = Δ^r ≤ Δ, which gives exactly the constant C_C.
  - Throughout, Δ ≤ 1/2 because ν_q ≥ 4, so Lemma 3.3 applies.

**Section 6.**
- (6.2) holds for θ ≥ 1.
- **Lemma 6.1.** I checked:
  - the endpoint cases k = 0 and k = 2m;
  - the symmetry of H_{2m,m}(k,·) under j ↦ k − j, and |T| ≤ μ;
  - E T² = x(1−x)/(2m−1);
  - the claim: the formula for Υ″, ξ(1−ξ) ∈ [x(1−x)/8, 3x(1−x)] on [x/2, 3x/2], and c″_α covering both signs of α/2 − 2, using
    x(1−x) ≥ μ/2;
  - E T²/μ² ≤ 2/κ, and 1 − (1+γ)2^{−α/2} = η ≤ 1 − (1+γ)2^{−α};
  - the two cases κ ≥ K_* and κ < K_*, using the choice of θ_0.

  The lemma holds for every α > 0 and m ≥ 1. A text search of HNP's Step 5 (pp. 22–24, from (47) to "This proves (49)") finds no use
  of α ∉ N, as the paper says; in any case the paper's proof is self-contained. θ_0(1) = 15183.6, matching "≈ 1.5·10⁴" in the
  constants remark.
- **Lemma 6.2.** It needs α ≥ 1 (for convexity of t^α), which holds because α = r + 1.

**Section 7.**
- **Parameters.** n_0 exists because the conditions are monotone in n_0, and n_0 ≥ max{16, 4q} ≥ ν_q. The case M = 0 (f a polynomial
  of degree ≤ q) is harmless: then D = 0 and f_n = f exactly.
- **Proposition 7.1.**
  - (a): follows from (C), (6.2) and (7.1).
  - (b): the k-th degree-2n coefficient of g_{2n} − g_n is d_{2n,k} + D[Σ_j H φ_n(j/n) − φ_{2n}(k/2n)], which is at least
    (−C_B M + Dγ)Δ_{2n}^α = 0. The argument for h is symmetric.
  - (c): consistency gives g_n ≤ g_N, and (A), (d) and Δ_N ≤ N^{−1/2} give g_N → f.
  - (d): this is Lemma 6.2.
- **Lemma 7.2.** (i) holds because the coefficients are averages with common weights. (iii) holds. For (iv), the three cases (both
  degrees below n_0; straddling n_0; both ≥ n_0, with n′ = 2^i m′ telescoping in B⁺_{n′} ⊂ B⁺_n) are correct. The rate follows with
  C′ = max{n_0^α, 2^{α+1}DC_φ} via Lemma 2.2(c).
- **Lemma 7.3.**
  - Consecutive consistency survives rounding because 2^{n+1}(Ã(n,k) + Ã(n,k−1)) is an integer ≤ 2^{n+1}A(n+1,k) (with ceilings
    for h).
  - (i) survives because C(n,k) is an integer.
  - The gap grows by at most 2^{1−n} because Σ_k x^k(1−x)^{n−k} ≤ 1.
  - HNP (p. 4) state this rounding with the bound 2^{1−n} but do not check that (iv) survives it; the paper supplies that check.
- **Theorem 1.1.** c′_α = sup 2^{1−n}n^α is finite, 2^{1−n} ≤ c′_α Δ_n^α, and Proposition 2.4(b) applies with S = [0,1]. Every
  listed constant depends only on r, δ and M.
- **Corollary 1.2.** (a)⇒(b) is Theorem 1.1; (b)⇒(c) is Proposition 2.4(b); (c)⇒(b) is Proposition 2.4(a). For (b)⇒(a), the
  hypotheses of HNP Theorem 13 (p. 9: (i), (ii′), (iii), (iv) and h_n − g_n = O(Δ_n^{r+1})) are exactly (b); its proof gives that
  f^{(r)} exists and is continuous (by termwise differentiation); and its conclusion (20), stated uniformly for
  0 ≤ x−δ < x+δ ≤ 1, is ω*(f^{(r)},h) = O(h).

### 2. Statements beyond the verified list of `AUDIT.md`

`AUDIT.md` verifies the main theorem, the corollary and the constructor's lemmas, and asks for four fixes: a lemma that a bounded
Zygmund function is continuous, a statement of what C depends on, the fair-coin converse of Result 3, and rewording a remark about
positivity. The following paper statements go beyond that list. I checked each with particular care.

| Statement | Verdict |
|---|---|
| Lemma 3.1, extended via Baire to g = F′, so the literal "r times differentiable" suffices | correct |
| Proposition 2.4, full proof of both directions of the fair-coin Result 3 | correct |
| Lemma 2.3, hypergeometric moments via Hoeffding | correct |
| Lemma 4.1, explicit formula and constant 2^{j−1} j! | correct for j ≥ 1; false at j = 0 (R3) |
| Lemma 6.1, with all explicit constants (γ, η, C′_α, c″_α, c_α, K_*, θ_0) | correct |
| Lemma 7.3, rounding that preserves consistency | correct |
| Remark 7.4 | correct (blind check, section 2(b) below) |
| Remark 8.1 | correct; the true order is log n (blind check, section 2(a) below) |
| Remark "constants": θ_0(1) ≈ 1.5·10⁴, Λ_3 = 58753, D ≤ 5.43 suffices | correct |
| Section 1, "The literal statement" | correct; wrong sentence reference (R1) |
| Section 1, "Method": description of HNP's Sections 4–6 | inaccurate (R2) |
| Section 1, "Novelty": the claims about [KKLS], [Oc] and [Ta] | correct (section 4 below) |
| Section 8, test functions (ψ, M_G = 6 + 2/(3√3) < 32/5, G_r^{(r)} = g, δ ≥ 0.35) | correct |
| Section 8, computation bullets and Table 1 | correct except Λ_4 (R4) and the defect claim (R5) |

Details for Section 8:
- **ψ and g.** ψ′ = 1/2 − 3t + 3t² is continuous across the integers, and |ψ″| ≤ 3. max|ψ| = 1/(12√3), attained at
  t = 1/2 ± 1/(2√3). The two bounds for the second differences of the j-th term are correct, and summing them gives M_G.
- **G_r.** ψ_1′ = ψ and ψ_2′ = ψ_1, and ψ_2 is continuous across the integers thanks to the ⌊y⌋/120 term. On a grid of 2049 points
  (exact arithmetic), f₍₀₎ ∈ [0.429, 0.571], f₍₁₎ ∈ [0.5, 0.568] and f₍₂₎ ∈ [0.35, 0.528]. Analytically f₍₂₎ ≥ 7/20 because G_2 ≥ 0,
  so δ ≥ 0.35.
- **Remark 7.4 numbers.** My own code reproduces the required D: 1.044, 2.703, 6.425, 14.24, 30.13 and 62.07, i.e. 0.261√(n+1) rising
  to 0.485√(n+1).
- **Remark 8.1 numbers.** My own implementation of B_n and of the q = 2 quasi-interpolant reproduces both columns for G_1 at 1/2
  exactly: the B_n ratios run from 0.0257 to 0.7254, with increments from 0.070 to 0.118 per doubling, and the quasi-interpolant
  ratios lie between 0.0387 (n = 128) and 0.1777 (n = 16). The paper's "between 0.04 and 0.18" rounds 0.0387 up (O8).
- **Dyadic defect (R5).** The sentence "The dyadic defect ... stays below 0.2 for m ≤ 512" is false as stated. For f = 1/2 + |y−1/2|/4
  the ratio max_k |d_{2m,k}|/Δ_{2m}(k/2m) is ≥ 0.2 for every odd m ≤ 235: it is 0.25 at m = 1, 0.214 at m = 9 and 0.2007 at m = 101,
  decreasing to c√(2/π) ≈ 0.1995. It is below 0.2 for even m, in particular for m = 2^i with 2 ≤ m ≤ 512. The script computed only
  m ∈ {8, 32, 128, 512}, where the values are 0.190, 0.197, 0.199 and 0.199.
- **Λ_4 (R4).** Λ_4 = 26779651/3 ≈ 8926550.33 is not an integer, but line 621 prints it as "8926550" (the script prints it rounded).
- **Table 1.** Every entry matches the shipped outputs: D = 1.07, 5.43, 3.25; n_0 = 16; defect ratios 0.4985, 4.4026, 16.96; barrier
  increments 0.448, 1.0058, 1.822; gap ratios 6.1376/3.7935, 64.97/21.70, 82.69/15.39. The all-degree maxima occur at n = 1023 and
  the dyadic maxima at n = 1024, as the caption says. For each r the total number of inequalities is
  6265 + 525825 + 1051648 + 26650 = 1,610,388, i.e. "about 1.6 million".

### 3. Reading of the conjecture (checked against arXiv:0808.1936v3, fetched to /tmp)

- **Numbering and page.** Definition 31, Remark 32, Result 33 and Conjecture 34 are all on p. 28 of v3, in Section 7 ("Further
  questions and remarks"). The paper's "[HNP, Section 7, p. 28]" is correct. Result 3 and conditions (i)–(iv) are on p. 3, (ii′) is on
  p. 4, bound (7) is in Lemma 9, and Theorems 8 and 13 are stated with (i), (ii′), (iii), (iv). All of these citations are correct.
- **Verbatim quotation.** I compared the quotation character by character with the v3 TeX source. Definition 31 and Conjecture 34 are
  verbatim, including "polynomials g_n and f_n" (the paper explains that f_n is HNP's slip for h_n), "(i) – (iv) of Result 3" and
  "bound (7)". The only change is bold-italic → \emph.
- **The literal failure of (ii) at p = 0.** The argument is correct. (i) and (ii) at k = 0 force a(n,0), b(n,0) ∈ {0,1}, and (iii) at
  p = 0 with 0 < f(0) < 1 then forces a(n,0) = 0 and b(n,0) = 1, so h_n(0) − g_n(0) = 1, which is not O(n^{−α}).
- **Why (ii′) is the intended reading.** The explanation is fair. HNP's Introduction and Definition 1 include a fair coin, HNP p. 4
  replaces (ii) by (ii′) for exactly this setting, and HNP's own Theorems 8 and 13 use (ii′). The extra reading "O(h) as h → 0" is
  harmless, because Lemma 3.1 shows that ‖f‖_{C^α*} is then finite.
- **One wording error (R1).** Line 84 says "the second sentence of Conjecture 34". The conjecture has four sentences, and the one that
  fails literally is the last ("Precisely, …"). The sentence "Then f can be simulated at the rate …" does not fail, since HNP's
  Definition 1 counts each input as "a toss of a p coin and a toss of a fair coin". Line 66 itself refers to this sentence as "the
  last sentence".

### 4. References and novelty

- **Crossref.** These DOIs agree with the bibliography in authors, title, journal, volume, issue, pages and year:
  - [HNP] 10.1007/s00365-010-9108-5: Constr. Approx. 33(3) 331–363, 2011.
  - [Ho] 10.1080/01621459.1963.10500830: JASA 58(301) 13–30, 1963.
  - [KO] 10.1145/175007.175019: ACM TOMACS 4(2) 213–219, 1994.
  - [Lo] 10.1007/BF01398235: Math. Ann. 151, 239–251, 1963 (issue 3).
  - [NP] 10.1214/105051604000000549: Ann. Appl. Probab. 15(1A) 93–115, 2005.
  - [DL] 10.1007/978-3-662-02888-9: Grundlehren, Berlin 1993.
  - [Mac] 10.1093/oso/9780198534891.001.0001: 2nd ed., Oxford 1995.
- **arXiv API.**
  - [KKLS] is arXiv:2510.01941v2, by Koskela, Karvonen, Łatuszyński and Spanò, with the correct title. v1 is dated 2025-10-02 and v2
    2026-09-01; there is no journal reference. The quoted phrase "should involve generalised Lipschitz spaces" occurs verbatim in v2,
    in the sentence "As discussed in [HNP11, Section 7], the natural extension of Theorem 1 to integer ρ should involve generalised
    Lipschitz spaces …".
  - [Ta] is arXiv:2610.38964v1, by J. Taylor, 2026-10-28, with the correct title and no journal reference. The paper's description
    matches the preprint:
    - its Theorem 1.1 characterizes sup_p P_p(N>n) = O(n^{−q}) by E_k(f) = O(k^{−2q});
    - its query count "charges only input rolls" (HNP charge one fair coin toss per round);
    - it contrasts its uniform bound explicitly with HNP's bias-dependent envelope.

    The paper's derived statement O(n^{−(r+1)/2}) for f with Zygmund f^{(r)} follows from E_k(f) = O(k^{−(r+1)}).
  - The paper refers to both preprints neutrally ("A 2026 preprint", "An unrefereed 2026 preprint") and does not mention the product
    names in the disclosure section of [Ta]. This complies with the writing rule.
- **[Oc].** The online notes "Open Questions on the Bernoulli Factory Problem" by P. Occil were last changed in a commit timestamped
  2026-12-06 00:54 UTC, which is 5 December in American time zones, so "version of 5 December 2026" is consistent. The notes do not
  mention Zygmund classes or any resolution of Conjecture 34. No URL is given, which is consistent with the writing rule, since the
  notes are on a company-hosted domain.
- **HNP internal citations.** [HNP, Definition 1], Lemma 9, Lemma 12, Lemma 17 (ℓ = 0, due to Lorentz), (47) = φ_n, (49) = the barrier
  inequality proved in Step 5 on pp. 22–24, Lemma 25 and p. 10 are all correct, with one exception (R2). HNP's sufficiency proof
  occupies Sections 4–5 and ends on p. 24. HNP Section 6, "Revisiting the claim of Lorentz", is the counterexample to Lorentz's claim.
  The phrase "In the following three sections" on HNP p. 10 covers Sections 4–6, but the paper's "proved in Sections 4–6 there" is
  inaccurate.
- **Novelty.** "As far as we can tell, Theorem 1.1 and Corollary 1.2 are new" is consistent with `AUDIT.md` ("NEW AS FAR AS WE CAN
  TELL"; HNP has 12 citing works). OpenAlex today also lists exactly 12 works citing HNP (2011–2026). None of their titles suggests a
  proof of Conjecture 34; the two relevant ones are [KKLS] and [Ta], which the paper discusses. arXiv title and abstract searches
  ("Bernoulli factory" together with "Zygmund", "integer smoothness", "simulation rate" or "conjecture", and "new coins from old")
  return nothing relevant.

### 5. Build and rules

- **Build.** Three pdflatex runs of `main.tex` in `/tmp/paper_audit2_bf/build` all exit with code 0. The log has no "Warning", no
  undefined reference or citation, no Overfull or Underfull box, and no rerun request. The result has 14 pages.
- **Committed PDF is current.** The pdftotext output of the fresh build and of the committed `main.pdf` is identical, and all 14 pages
  render identically (pixel-identical PNGs at 50 dpi).
- **Metadata.** Author is "Curated by Paata Ivanisvili", Creator is empty and Producer is empty, both in pdfinfo and in the raw /Info
  dictionary. The source has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  raw file still has the standard key `/PTEX.Fullbanner (This is pdfTeX … TeX Live 2023)`, which names no company (see suggestion O6).
- **Acknowledgment.** Line 646, the last line before `\begin{thebibliography}`, matches character for character the acknowledgment
  sentence prescribed in the audit instructions (not repeated here because of the writing rule). It sits under
  `\subsection*{Acknowledgments}`, the same convention as all other papers in `paper/`.
- **No other mentions.** A case-insensitive search of `main.tex`, `STATUS.md` and `code/` for company, AI-lab, product and agent names
  finds only line 646 (plus a variable named `ai` in `bfexact.py`).

### 6. Code

- **r = 1 (as requested).** `code/check_factory.py 1`, run from a copy in /tmp, takes 50 s and exits with code 0, with empty stderr. Its
  output is identical to `check_factory_r1.txt` except for the two timing lines (1.6 s vs 1.5 s, and total 50.4 s vs 85.1 s).
- **Extra reruns.** `check_lemmas.py`, `check_factory.py 0` and `check_factory.py 2` are also identical to their shipped outputs apart
  from the timing lines. All runs exit with code 0 and empty stderr.
- **Own code.** My independent scripts (`/tmp/paper_audit2_bf/rem81.py`, `indep_checks.py`, `defect_scan.py`, `defect_exact.py`,
  `g1_check.py`) do not use `bfexact.py`. They reproduce the Remark 7.4 and Remark 8.1 numbers, Λ_2 and Λ_3, θ_0(1) and the test-function bounds, and they found
  R4 and R5.

## Independent derivations for 2(a) and 2(b)

Procedure note. These derivations were written before reading Sections 2–7 of the paper. To find out exactly what Remarks 7.4 and
8.1 assert I had to open the two remark environments (lines 576–601), which contain their short proofs, so I had seen those proofs.
The derivations go further than the remarks: they give the true order in 2(a), and in 2(b) they do not depend on the exact barrier.
Definitions are taken from the original HNP paper (arXiv:0808.1936v3): Δ_n(x) = max{√(x(1−x)/n), 1/n},
B_n f(x) = Σ_k f(k/n) p_{nk}(x), and consistency means g_m ⪯_n g_n. Three clarifications made after reading the paper are marked
[added later].

### 2(a) The Bernstein operator when f′ is Zygmund (r = 1, α = 2)

**Claim.** Let f ∈ C¹[0,1], and let g = f′ satisfy |g(y+t) − 2g(y) + g(y−t)| ≤ K t whenever y ± t ∈ [0,1]. Then for all n ≥ 1 and
x ∈ [0,1],

  |B_n f(x) − f(x)| ≤ C_f Δ_n(x)² log(e/Δ_n(x)) ≤ C_f Δ_n(x)² log(e n),  with C_f ≤ C·(K + osc g) for an absolute constant C.

This bound is sharp. For f(y) = 1/2 + c u² log|u| (u = y − 1/2) one has (f(1/2) − B_n f(1/2))/Δ_n(1/2)² = (c/2) log n + O(1). So
the true order of sup_x |B_n f − f|/Δ_n² over this class is **log n**: exactly one logarithm is lost.

*Upper bound.*
1. Modulus of g. Take 0 < h ≤ 1/2 and y, y+h ∈ [0,1]. Reflecting y ↦ 1 − y if necessary, we may assume y ≤ 1/2, so
   y + 2^j h ∈ [0,1] whenever 2^j h ≤ 1/2. Put Q(h) = (g(y+h) − g(y))/h. Then
   g(y+2h) − g(y) = 2(g(y+h) − g(y)) + [g(y+2h) − 2g(y+h) + g(y)], so |Q(2h) − Q(h)| ≤ K/2. Iterating up to the first j with
   2^j h > 1/4 gives |Q(h)| ≤ 4 osc(g) + (K/2) log₂(1/h). Hence ω(g,h) ≤ h(4 osc g + (K/2) log₂(1/h)) ≤ C_f h log(e/h).
2. Since B_n reproduces affine functions, B_n f(x) − f(x) = E R_x(X/n), where X ~ Bin(n,x) and R_x(y) = ∫_x^y (g(t) − g(x)) dt.
   Hence |R_x(y)| ≤ |y−x| ω(g,|y−x|) ≤ C_f U² log(e/|U|), with U = y − x and |U| ≤ 1.
3. ψ(v) = (v/2) log(e²/v) is increasing and concave on (0,1], since ψ′ = (1 + log(1/v))/2 > 0 and ψ″ = −1/(2v). Jensen's
   inequality and E U² = x(1−x)/n ≤ Δ_n² ≤ 1/4 give E ψ(U²) ≤ ψ(Δ_n(x)²) = Δ_n² log(e/Δ_n). Finally Δ_n ≥ 1/n. ∎

*Lower bound (example).* Let f(y) = 1/2 + c u² log|u| with f(1/2) = 1/2 and 0 < c ≤ 1.
- 0 < f < 1. The function u² log(1/|u|) is increasing on (0, 1/2], because its derivative u(2 log(1/u) − 1) is positive for
  u < e^{−1/2}. So it is at most (log 2)/4 < 1/2.
- f′ is Zygmund. f′ = c(2u log|u| + u), and φ(u) = u log|u| satisfies Δ_t² φ(u) = t·[φ(v+1) − 2φ(v) + φ(v−1)] with v = u/t. The log t
  terms cancel because the coefficients (v+1) − 2v + (v−1) sum to 0. The bracket is continuous in v and behaves like 1/v as
  |v| → ∞, so it is bounded.
- At x = 1/2, with X ~ Bin(n, 1/2) and U = X/n − 1/2, we get f(1/2) − B_n f(1/2) = c E[U² log(1/|U|)], and every term is ≥ 0 because
  |U| ≤ 1/2. Writing U ≈ Z/(2√n) gives E[U² log(1/|U|)] = (1/(4n))((1/2) log n + log 2 − E[Z² log|Z|]) + o(1/n). Since
  Δ_n(1/2)² = 1/(4n) for n ≥ 4, the ratio is (c/2) log n + O(1).
- A non-asymptotic version truncates at |U| = n^{−1/4} and uses E U⁴ = (3n−2)/(16n³) ≤ 3/(16n²). It gives
  f(1/2) − B_n f(1/2) ≥ c log n/(32 n) for n ≥ 3, which equals (c/8) log n · Δ_n(1/2)² for n ≥ 4 [the split n ≥ 3 / n ≥ 4 added later].
  This is a quarter of the asymptotic constant.

So for r = 1 the positive operator B_n achieves at best Δ_n² log n, and this rate is attained.

**Numerics** (`/tmp/paper_audit2_bf/rem81.py`; double-precision binomial weights, c = 1).
- For every n from 4 to 199, and for nine further values of n from 256 to 262144, the ratio (f − B_n f)(1/2)/Δ_n(1/2)² is at least
  4.21 times the paper's lower bound (c/8) log n.
- Ratio − (c/2) log n = 0.32849, 0.32837, 0.32834, 0.32833, 0.32833 and 0.32833 for n = 2^{10}, 2^{12}, …, 2^{20}. This matches the
  predicted limit c(log 2 − E[Z² log|Z|]) = log 2 − (2 − γ_E − log 2)/2 = 0.32833.
- For the 14 values of n from 4 to 262144 where I scanned an 801-point grid in x, the supremum over x of |B_n f − f|/Δ_n² is
  attained at x = 1/2.

**Comparison with Remark 8.1 (after reading).** The remark proves exactly the non-asymptotic lower bound above, with the same
truncation, E U⁴ ≤ 3/(16n²), n^{1/2}·3/(16n²) ≤ 1/(8n) for n ≥ 3, and Δ_n(1/2)² = 1/(4n) for n ≥ 4. Every step is correct. The
remark claims only the lower bound and says nothing about other positive operators, so it is correct as stated. The matching upper
bound, i.e. the fact that the loss is exactly log n, could be added (O1).

### 2(b) Consistency between consecutive degrees (r = 0, α = 1)

Consider any scheme g_n = f_n − D B_n φ_n with f_n = B_n f (the r = 0 case) and a barrier φ_n that is symmetric about 1/2, satisfies
φ_n(1/2) = a n^{−1/2}(1 + O(1/n)), and is smooth enough in x near 1/2 and in n. Consistency g_n ⪯_{n+1} g_{n+1} means that every
degree-(n+1) Bernstein coefficient of g_{n+1} − g_n = (f_{n+1} − f_n) + D(B_n φ_n − B_{n+1} φ_{n+1}) is ≥ 0.

Degree elevation gives coefficient_k(B_n F at degree n+1) = (k/(n+1)) F((k−1)/n) + (1 − k/(n+1)) F(k/n). Take n = 2m − 1 odd and
k = m. Then k/(n+1) = 1/2, and (m−1)/n and m/n are symmetric about 1/2 at distance 1/(2n). For f(y) = 1/2 + c|y − 1/2|:
- coefficient_m(f_{n+1} − f_n) = f(1/2) − (1/2)(f((m−1)/n) + f(m/n)) = −c/(2n). This is the convexity defect at the kink.
- coefficient_m(B_n φ_n − B_{n+1} φ_{n+1}) = φ_n(m/n) − φ_{n+1}(1/2), by the symmetry of φ_n. This equals
  [φ_n(1/2) − φ_{n+1}(1/2)] + [φ_n(1/2 + 1/(2n)) − φ_n(1/2)] = (a/2) n^{−3/2}(1 + o(1)) + O(n^{−5/2}).

Consistency at this single coefficient therefore forces D ≥ (c/(2n)) / ((a/2) n^{−3/2}) · (1 + o(1)) = (c/a)√n (1 + o(1)) → ∞. With
a = 1/2 (barrier ≈ Δ_n(1/2) = 1/(2√n)) this is D ≥ (2c + o(1))√n. So for each fixed D, consecutive-degree consistency of this form
fails at the middle coefficient for all large odd n.

Between n and 2n the situation differs. The middle elevation coefficient averages f(j/n) over a hypergeometric j with spread
≍ n^{−1/2}, so the convexity defect is ≍ c n^{−1/2}; at k = n it is ≈ c·E|N(0, 1/(8n))| ≈ 0.28 c n^{−1/2}. The barrier drops by
≈ (1 − 2^{−1/2}) a n^{−1/2} ≈ 0.15 n^{−1/2}, which is of the same order. So a fixed D ≍ c suffices there, and this is why the geometric
sequence of degrees is used. The statement concerns this specific type of scheme. It does not claim that consecutive consistency is
impossible in general; HNP Lemma 9 achieves it by elevation.

Conclusion before reading the paper: Remark 7.4 is correct in substance, provided the paper's φ_n is symmetric about 1/2 with
φ_n(1/2) ≈ n^{−1/2}/2, and f_n = B_n f when r = 0.

**Comparison with Remark 7.4 (after reading).**
- f_n = B_n f for q = 1 is Lemma 5.2's last line, and the paper's φ_n = θ n^{−α} + (x(1−x)/n)^{α/2} is symmetric with a = 1/2.
- [added later] My hypothesis φ_n(1/2) = (1/2)n^{−1/2}(1 + O(1/n)) is not literally met, because of the extra θ/n. Its contribution to
  the increment is θ/(n(n+1)) = O(n^{−2}) = o(n^{−3/2}), so the conclusion is unchanged, with a θ-dependent o(1).
- Exactly: φ_n(m/n) − φ_{n+1}(1/2) = θ/(n(n+1)) + (1/(2√n))[√(1 − n^{−2}) − (1 + 1/n)^{−1/2}] = θ/(n(n+1)) + (1/(4n^{3/2}))(1 + O(1/n)).
  This is the paper's formula, and the paper's conclusion D ≥ (2c + o(1))√n follows.
- The θ term is negligible only once √n ≫ 4θ. For θ = θ_0(1) ≈ 1.5·10⁴ the required D behaves like c(n+1)/(2θ) before that, which
  also tends to infinity. So "fails with any fixed D" is right for every fixed θ.
- Remark 7.4's numerical values (c = 1/4, θ = 1) are reproduced by my own code (section 2 above).
- The abstract's phrase "for consecutive degrees it fails with any fixed constant" refers to this barrier scheme. That is how the
  remark proves it, though the abstract could say so more explicitly (O3).

## Required changes

All five are minor and do not affect any theorem, lemma or proof of the main results. Line numbers refer to the audited `main.tex`.

**R1 (line 84, reading of the conjecture).**
- Replace "With condition (ii), the second sentence of Conjecture~34 fails for every $f$ with $0<f<1$."
- with "With condition (ii), the last sentence of Conjecture~34 (the one beginning ``Precisely'') fails for every $f$ with $0<f<1$."
- Reason: the conjecture has four sentences. The sentence "Then $f$ can be simulated at the rate …" does not fail, since HNP's
  Definition 1 allows the fair coin. Line 66 already refers to this sentence as "the last sentence".

**R2 (line 108, description of HNP).**
- Replace "is proved in Sections~4--6 there, where ``we restrict attention to $\alpha\notin\N$'' \cite[p.~10]{HNP}."
- with "is proved in Sections~4 and~5 there; Section~4 begins: ``In the following three sections, we restrict attention to
  $\alpha\notin\N$'' \cite[p.~10]{HNP}."
- Reason: the sufficiency proof ends with Step 5 of HNP Section 5 on p. 24. HNP Section 6 ("Revisiting the claim of Lorentz",
  pp. 24–27) is the counterexample to Lorentz's claim. The quoted words themselves are accurate.

**R3 (line 333, Lemma 4.1, inequality (4.4); and line 348).**
- Line 333: replace `\qquad\text{if }n\ge2(j-1).` by `\qquad\text{if }j\ge1\text{ and }n\ge2(j-1).`
- Line 348: replace "The second follows from $n/(n-i)\le2$ for $0\le i\le j-1\le n/2$." by "The second follows, for $j\ge1$, from
  $n/(n-i)\le2$ for $1\le i\le j-1\le n/2$, the factor with $i=0$ being $1$."
- Reason: for j = 0 the right-hand side is 2^{−1} < 1 = μ_{n,0}(k). The first inequality is correct for all j, and only j ≥ 2 is ever
  used.

**R4 (line 621, Section 8, Lemma 5.2 bullet).**
- Replace "$\Lambda_q=1$, $513$, $58753$, $8926550$" by "$\Lambda_q=1$, $513$, $58753$, $26779651/3\approx8926550.3$".
- Reason: Λ_4 = 1 + 512·(80/3) + 16384·32 + 524288·16 = 26779651/3. Here A_{4,2} = 80/3, A_{4,3} = 32 and A_{4,4} = 16.

**R5 (line 624, Section 8, Remark 7.4 bullet).**
- Replace "The dyadic defect $\max_k|d_{2m,k}|/\Delta_{2m}(k/2m)$ stays below $0.2$ for $m\le512$."
- with "The dyadic defect $\max_k|d_{2m,k}|/\Delta_{2m}(k/2m)$ equals $0.190$, $0.197$, $0.199$, $0.199$ for $m=8,32,128,512$; it tends
  to $c\sqrt{2/\pi}\approx0.1995$."
- Reason: the ratio is ≥ 0.2 for every odd m ≤ 235 (0.25 at m = 1, 0.214 at m = 9, 0.2007 at m = 101). The script `check_lemmas.py`
  evaluated only m ∈ {8, 32, 128, 512}. I confirmed the borderline values in exact rational arithmetic, with the square roots
  evaluated to 50 digits (`/tmp/paper_audit2_bf/defect_exact.py`). Values above 0.2: m = 1, 3, 9, 101 and 235 (0.200002). Values
  below 0.2: m = 2, 8, 16, 128, 237 (0.199998) and 512. An equivalent fix is "stays below 0.2 for $m=2^i$, $2\le m\le512$", which I
  verified.

## Optional suggestions

- **O1 (Remark 8.1).** Add the matching upper bound |B_n f − f| ≤ C(M + ‖f′‖_∞)Δ_n² log(e/Δ_n), which follows from
  ω(f′,h) = O(h log(1/h)) and Jensen's inequality for the concave function v log(e²/v) (proof in section 2(a) above). Optionally
  mention the asymptotic (c/2) log n. Then the remark states the true order, not only a lower bound.
- **O2 (Remark 7.4).** Note that the o(1) depends on θ: the θ/(n(n+1)) term dominates until n ≈ 16θ². The conclusion is unaffected.
- **O3 (abstract, line 37).** "for consecutive degrees it fails with any fixed constant" could read "for consecutive degrees this
  matching fails for every fixed constant $D$", to make clear that the claim concerns the barrier scheme, not consistency in general.
- **O4 (line 116 and bibliography).** [KKLS] v1 dates from October 2025; "A 2026 preprint" is accurate for the cited v2 only. Consider
  "A preprint \cite{KKLS} (first version 2025, revised 2026)". Calling [KKLS] a "preprint" and [Ta] an "unrefereed preprint" is
  acceptable, and both are neutral. For parallelism, [KKLS] could also be called unrefereed.
- **O5 (bibliography).** [DL] could add the series (Grundlehren Math. Wiss. 303), and [Lo] could add the issue number (no. 3).
- **O6 (PDF).** If the project wants no producer information at all, add `\pdfsuppressptexinfo=-1` to remove `/PTEX.Fullbanner`.
  This is not required by the stated rules: Creator and Producer are already empty.
- **O7 (Section 7).** n_0 ≥ max{16, 4q} is stronger than needed (n_0 ≥ ν_q suffices). A brief remark would prevent a reader from
  looking for where 16 and 4q are used.
- **O8 (line 625, Remark 8.1 bullet).** "stays between 0.04 and 0.18": the smallest value in `check_lemmas.txt` is 0.0387 (n = 128).
  Consider "between 0.038 and 0.178".

## Re-review (round 1)

**Verdict: PASS.** All required changes of both audits are applied correctly, and the optional changes are correct. No new error or
new mathematical claim was introduced, the build is clean, and the committed PDF is current.

**Version checked (2026-12-07).**

| File | md5 |
|---|---|
| `main.tex` (672 lines) | 7bb4bb3da4d710c255bd8bdad71b770b |
| `main.pdf` (14 pp.) | 3e910bc8dec192580d5c42997437454d |
| `code/check_lemmas.py` | 5bb9c2138786dc4240905f2075fbc6b3 |
| `code/check_lemmas.txt` | 70a67e2d38950d6c2e3e7fa64b3e7b43 |

I read `REVISIONS.md` and `AUDIT_paper_1.md` (now permitted). Scratch work is in `/tmp/paper_audit2_bf/rr1/`.

**Method.** I made a word-level diff of the revised `main.tex` against my copy of the audited version (md5 74f1…, which is also the
version in commit 0113a02). Exactly 24 lines changed: 37, 44, 84, 89, 108, 116, 243, 310, 333, 348, 506, 567, 583, 620, 621, 624,
625, 650, 652, 654, 656, 658, 660 and 664. Every change is inside an existing line and is listed in `REVISIONS.md`. Nothing else in
the file changed. I checked each changed line in the source and in the compiled PDF.

### 1. My required changes R1–R5

- **R1 (l. 84): applied correctly**, with my wording "the last sentence of Conjecture~34 (the one beginning ``Precisely'')". Checked
  against the v3 source: the conjecture has four sentences, and only the last ("Precisely, there exist polynomials g_n and f_n …")
  fails with (ii). HNP's Definition 1 counts each input as a toss of the p-coin together with a toss of a fair coin.
- **R2 (l. 108): applied correctly**, with audit 1's wording: "proved in Sections~4 and~5 there; Section~4 opens with the sentence
  ``In the following three sections, we restrict attention to $\alpha\notin\N$'' \cite[p.~10]{HNP}". Checked against the v3 source:
  - Section 4 ("Lorentz operators and simultaneous approximation", p. 10) opens with exactly that sentence.
  - Section 5 ("The iterative construction", p. 18) opens with "The goal of this section is to prove the suffiency part of
    Theorem 8", and the proof ends with "This proves (49)" on p. 24.
  - Section 6 ("Revisiting the claim of Lorentz", pp. 24–27) is the counterexample.
- **R3 (l. 333 and l. 348): applied correctly**, with my wording. (4.4) now reads "if $j\ge1$ and $n\ge2(j-1)$". The proof now says
  "for $j\ge1$, from $n/(n-i)\le2$ for $1\le i\le j-1\le n/2$, the factor with $i=0$ being $1$", which is correct. Only j ≥ 2 is
  used: besides its own proof, (4.4) is cited at l. 381 (Lemma 5.2, "For $2\le j\le q$"), l. 428 (Proposition 5.3(C), sum over
  2 ≤ j ≤ q) and l. 620 (computations, 2 ≤ j ≤ 8). The consequential edit at l. 620 ("in $20804$ cases with $2\le j\le8$") is right:
  my own recount over the script's values of n (1, …, 64, 100, 127, 128, 255, 256) gives 20804 triples (n, k, j) with
  2 ≤ j ≤ min(8, n) and n ≥ 2(j−1).
- **R4 (l. 621): applied correctly.** It now reads "$26779651/3\approx8.93\cdot10^6$" (audit 1's wording), which is exact. The
  script now prints "Lambda_q = 26779651/3 = 8926550.33".
- **R5 (l. 624): applied correctly.** The new text is: the dyadic defect "equals $0.190$, $0.197$, $0.199$, $0.199$ for
  $m=8,32,128,512$, and lies between $1/6$ (at $m=2$) and $1/4$ (at $m=1$) for all $m\le512$". Checks:
  - I reran the revised `code/check_lemmas.py` from a copy in /tmp. It exits with code 0, stderr is empty, and it takes 16.6 s. Its
    output is identical to the regenerated `check_lemmas.txt` except for the timing line.
  - Compared with the audited output, only lines 9 (j-range), 23 (Λ_4), the new lines 58–63 (exact scan) and the timing line
    differ.
  - The new code is correct. The closed form d_{2m,k} = c(|k−m| C(2m,k) − S_k)/(2m C(2m,k)) with
    S_k = Σ_j C(m,j) C(m,k−j) |2j−m| follows from H_{2m,m}(k,j) = C(m,j)C(m,k−j)/C(2m,k). Scanning k ≤ m suffices by the symmetry
    k ↦ 2m − k. The squared ratio is rational, so every comparison is exact. The script asserts agreement with the four direct values
    and the extremes 1/36 and 1/16.
  - My own independent scan, in different code (floating-point hypergeometric weights, all m ≤ 512), gives the same results: the
    minimum is 1/6 at m = 2 and the maximum is 1/4 at m = 1; the ratio is ≥ 0.2 for exactly the 118 odd m ≤ 235; the maximum over k
    is at k = m for every m; and the values at m = 2^i are the ones printed. The nearest values to 0.2 (0.2000024 at m = 235,
    0.1999979 at m = 237) were confirmed in exact arithmetic in round 0.
  - Leaving out the limit c√(2/π) is fine. It was my parenthetical remark, not part of the required change.

### 2. Audit 1's items as applied

- **R1–R3** are the same points as my R1, R2 and R4, all checked above.
- **O1 (l. 89, l. 567): correct.** "Then $f\in C^r[0,1]$ (in particular $f$ is continuous)". This only states what the regularity
  paragraph of Section 7 (l. 498) already proves from Lemma 3.1 (f^{(r)} bounded and continuous). For r = 0, C^0 means continuous.
  The proof's first sentence was adjusted to match.
- **O2 (l. 44): correct.** HNP's Definition 1 (p. 2) writes IP_p(N > n) = O(ψ_n(p)), and the "Precisely" clauses of Theorems 8
  (p. 6) and 13 (p. 9) both say "uniformly in [0, 1]".
- **O3 (l. 116, l. 656): correct.** The arXiv API gives v1 on 2025-10-02 and v2 on 2026-09-01. The quoted phrase is in v2.
- **O4 (DOIs at l. 652, 654, 658, 660, 664): correct.** All five DOIs match Crossref (checked in round 0). In the PDF they are
  hyperlinks on p. 14 with targets `https://doi.org/` followed by the DOI.
- **O5 (abstract, l. 37): correct.** "for consecutive degrees this matching fails with any fixed multiple of the barrier" is what
  Remark 7.4 shows for the family f_n − D B_n φ_n.
- **O6 (l. 310): correct.** The inequality max_{[a,b]}|P′| ≤ 2m²/(b−a) · max_{[a,b]}|P| for deg P ≤ m is Markov's inequality
  rescaled from [−1,1]. Applying it i times on [0,1] with m = r+1 (the derivatives have degree ≤ r+1) gives (2(r+1)²)^i. The local
  use of the letter m causes no clash.
- **O7 (l. 243): correct.** After each step the bound becomes 3B_1 + M_0. The step length min{b−a, h_0/2} never decreases, so
  finitely many steps cover [0,1].
- **O8 (l. 583): correct.** "as $n\to\infty$, for fixed $\theta$" holds, since D ≥ 2c√n/(1 + o(1) + 4θ√n/(n+1)).

### 3. Optional changes taken from my list, and declined items

- My O2 and O3 coincide with audit 1's O8 and O5, checked above.
- My O4 coincides with audit 1's O3 and was applied in part. Keeping "preprint" for [KKLS] is fine; both labels are neutral.
- My O5: "Grundlehren Math. Wiss. 303" for [DL] is the correct series and volume, and "no.~3" for [Lo] matches Crossref.
- My O7 (l. 506): "the condition $n_0\ge\max\{16,4q\}$ is used only in this way" is true. Outside the definition of n_0, the bound is
  used only through n_0 ≥ ν_q, i.e. Proposition 5.3 at the dyadic levels. Lemma 6.1 holds for all m ≥ 1. Lemma 7.2 uses n_0 only as
  the first level and in C′. Lemma 7.3 and the proof of Theorem 1.1 do not use the bound.
- My O8 (l. 625): "between $0.038$ and $0.178$" is correct (0.0387 ≥ 0.038 and 0.1777 ≤ 0.178).
- Declined: my O1 (the upper bound in Remark 8.1), the estimate n ≈ 16θ² from my O2, the label "unrefereed" for [KKLS], and my O6
  (`\pdfsuppressptexinfo`). All were optional, and the stated reasons are sound.
- **No new mathematical claim was added.** The only changed statements are Theorem 1.1, which now states what Section 7 already
  proves, and (4.4), which is restricted. The new sentences at l. 44, 243, 310, 506 and 583 are clarifications that I verified. The
  new numbers at l. 620–625 are computational statements, each verified exactly.

### 4. Build, PDF, metadata and writing rule

- **Build.** Three pdflatex passes in `/tmp/paper_audit2_bf/rr1/build` all exit with code 0. The log contains no warning, undefined
  reference or citation, overfull or underfull box, or rerun request; the only matches are the package names infwarerr and
  rerunfilecheck. The output has 14 pages and 430133 bytes, and the text contains no "??".
- **Committed PDF is current.** The pdftotext output is identical to the committed `main.pdf`, and all 14 pages render identically
  at 50 dpi.
- **Metadata.** Author is "Curated by Paata Ivanisvili". Creator and Producer are empty, both in pdfinfo and in the raw Info
  dictionary. The Title is unchanged.
- **Writing rule.**
  - The acknowledgment line (l. 646) is unchanged and is still the last line before the bibliography.
  - A search of `main.tex`, `code/`, `STATUS.md`, `REVISIONS.md` and the PDF text for company, AI-lab, product and agent names
    finds only that line and its rendering. `REVISIONS.md` uses "agents" only generically.
- **Code.** `bfexact.py`, `check_factory.py` and the three `check_factory_r*.txt` are byte-identical to the audited versions in
  commit 0113a02. Only `check_lemmas.py` and `check_lemmas.txt` changed, with the md5s stated in `REVISIONS.md`.

**Optional, not blocking (pre-existing wording at l. 620).** "for $j\le8$ and $n\le256$" describes a check over the 69 values
n ∈ {1, …, 64, 100, 127, 128, 255, 256}, not over every n ≤ 256. Writing "for $j\le8$ and $69$ values of $n\le256$" would be more
precise. The bound's count ("$20804$ cases") already signals a finite sample.

**Remaining required changes: none.**

## Re-review (round 2)

**Verdict: PASS.** The only change since round 1 is audit 1's RR1 at l. 620. It agrees with the script and its output, the build
is clean, and the committed PDF is current.

**Version checked (2026-12-07).**

| File | md5 |
|---|---|
| `main.tex` (672 lines) | 9a815943d5f890c36c7b65781b80a061 |
| `main.pdf` (14 pp.) | 62d6b9b74ab1bb8db557623ee5beb618 |

The files in `code/` are unchanged since round 1 (`check_lemmas.py` 5bb9c213…, `check_lemmas.txt` 70a67e2d…).

**1. Only change, and agreement with the code.**
- I compared the new `main.tex` with the round-1 version I passed (md5 7bb4bb3d…, which is both my copy in /tmp and the version in
  commit d34015f, the parent of 6018161). A line diff and a word diff show that only l. 620 changed.
- The new text reads: "… and the values of $\mu_{n,0},\dots,\mu_{n,3}$, for $n\in\{1,\dots,64,100,127,128,255,256\}$, all $k$ and
  $j\le\min\{8,n\}$, and the bound \eqref{eq:mubound} in the $20804$ of these cases with $2\le j\le8$ and $n\ge2(j-1)$." This is also
  my round-1 optional note, now applied.
- It matches the code exactly:
  - `check_lemmas.py` l. 63 is `ns = list(range(1, 65)) + [100, 127, 128, 255, 256]` (69 values).
  - The loops run over all k ≤ n and all j ≤ min(8, n). The formula and the values of μ_0, …, μ_3 are asserted for every such
    triple.
  - The bound is asserted exactly when `j >= 2 and n >= 2 * (j - 1)`.
  - `check_lemmas.txt` l. 8–9 print the same ranges and "20804 exact checks".
  - My own recount gives 20804 bound cases (out of 27023 triples).
- The new text renders correctly in the PDF.

**2. Build, PDF and metadata.**
- Three pdflatex passes in `/tmp/paper_audit2_bf/rr2` all exit with code 0. The log contains no warning, undefined reference or
  citation, overfull or underfull box, or rerun request. The output has 14 pages and the text contains no "??".
- The committed `main.pdf` is current: its pdftotext output is identical to the fresh build, and all 14 pages render identically at
  50 dpi.
- The metadata is unchanged: the Title is the same, the Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- The acknowledgment line (l. 646) is unchanged, and no other company or agent names appear in `main.tex`.

**Remaining required changes: none.**
