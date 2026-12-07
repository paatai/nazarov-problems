STATUS (2026-12-07 23:15 UTC): paper audit 2 COMPLETE. Verdict: PASS WITH MINOR REVISIONS (required changes R1–R3,
optional O1–O12).

# Paper audit 2 (independent) — paper/disc-capacity

Author: Curated by Paata Ivanisvili. Role: paper auditor 2 of 2 (`targets/ROLES.md`).

Version audited: `paper/disc-capacity/main.tex` (md5 be9c19e6c1839627949bbcb626470a06), `main.pdf`, `STATUS.md`, `code/`.
Sources: `targets/disc-capacity/` (`NOTE.md` with its closing fixes, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`,
`AUDIT.md`). I did not read `AUDIT_paper_1.md`. No git write command was run. My scratch files are only in `/tmp/audit2_build`,
`/tmp/audit2_num` and five files in `/tmp/audit2_src` (about 0.4 MB in total after removing PDFs and archives; all runs
single-threaded).

## Summary
- Mathematics: correct. I checked every proof line by line, §§6–8 in full detail. Besides the 16 items declared in `STATUS.md`
  (all correct), only one phrase goes beyond the verified list: an overclaim of sharpness in §1.3 (R1).
- Proposition C: fix 1 (the direction Λ ≤ L + ℓ), fix 2 (the corrected bound (b)) and fix 3 (the qualifier in (iii)) are applied
  correctly. The false form of C3(ii) appears nowhere. The constants 0.85 and 4^{1−c}/(1 − e^{−2c}) in (c) are correct.
- Credit is as required: Theorem A known in substance, Theorem B routine, Proposition C and Lemma S new as far as we can tell.
- Build, PDF, metadata, author line and acknowledgment are correct. The scripts reproduce their committed outputs exactly, and
  my own independent checks agree with the paper.
- Three small changes are required: §1.3 calls the whole factor of Corollary B1 sharp, but only its order is sharp (R1); the
  abstract states the equality case of Theorem A without E = {u ≤ −δ} (R2); the [BGZ] entry lacks its publication data (R3).

## Duty 1 — results, proofs, credit

### Scope against the verified list
- Theorem A with Lemmas 4.1–4.2: NOTE Theorem A; equality case and u ≡ −∞ as required by hostile fix 14 (text after Theorem A).
- Lemma 5.1, Theorem B, Corollary B1: NOTE; constant (c/2)3^{−c}η^{1−c}; NOTE line 97 says "the order η^{1−c} is sharp".
- Lemma C0, Proposition C(a), (b), (i), (ii), first part of (iii): NOTE C3 with hostile fixes 1–3.
- Statement of Lemma 6.1: hostile fix 7 (argument of its §3.4). Lemma S and Lemma 7.1: NOTE, with fix 13 (boundary points by
  continuity). Remark 7.2(b), (c): NOTE C4 and fixes 8, 10.
- Definition 3.1, the statements (Q…), statements of Lemma 3.3 (NOTE R1 with fix 6) and of Proposition 3.4: NOTE and fix 11.
  Problems 1–2: NOTE.
- Everything else is among the 16 items of `STATUS.md` (Duty 2).
- One place claims more than the verified list: the last paragraph of §1.3 calls the whole factor (c/2)3^{−c}η^{1−c} sharp
  (R1).

### Section 6 (focus)
- **Lemma C0.** P(a,ζ) ≤ (1+|a|)/(1−|a|) = q gives f ≥ 0. The mass is m + m(q − 1) = mq. For z ∈ 𝔻: ∫log|z−ζ| dσ = 0 (Jensen);
  on 𝕋, |z−ζ| = |1 − z̄ζ|, and log|1 − z̄ζ| is harmonic in ζ near 𝔻̄, so the Poisson integral at a is log|1 − āz|. Continuity of U_ν
  (bounded density) extends the identity to 𝔻̄. Correct.
- **Lemma 6.1 (new proof, STATUS item 6).** Comparing Riesz measures on 𝔻 gives μ|_𝔻 = mδ_a. Then U_{μ₁} = M − m log|1 − āz| on 𝔻
  (both harmonic; equality at a by continuity). Expanding log|z−ζ| for |ζ| ≥ 1 (dominated by Σ|z|^k/k) and comparing holomorphic
  functions with equal real parts gives m_k = −m ā^k. Next, Φ_b = (|ζ|² − |b|²)/|ζ−b|² ≥ (1−|b|)/(1+|b|) for |ζ| ≥ 1, and
  (ζ+b)/(ζ−b) = 1 + 2Σ b^kζ^{−k} uniformly there, so ∫Φ_b dμ₁ = μ₁(ℂ) − 2m Re(bā/(1 − bā)). With b = ta/|a| this gives
  (2t/(1+t))μ₁(ℂ) ≥ 2mt|a|/(1 − t|a|). As t → 1, μ₁(ℂ) ≥ 2m|a|/(1−|a|), so μ(ℂ) ≥ m(1+|a|)/(1−|a|). The consequence
  1 − |a| ≥ 2m/(1+m) is equivalent to the inequality. Correct.
- **(6.2).** Lemma 2.3(i) with ρ = e^{−t/m}. Correct; I also confirmed the centre and radius of Δ(a,ρ) by sampling boundary points
  at 300 digits.
- **Setting of Proposition C.** |a| = (1−m)/(1+m) ⟺ q = 1/m ⟺ mq = 1. β = 4m/(1+m)² ∈ [m, 4m]. (u, E, δ) ∈ 𝒜 because u < 0 on
  𝔻 and E = A_δ is a closed disc of positive radius. Correct.
- **(a).** The displayed identity follows from (6.2), and the three elementary bounds give both inequalities. Correct.
- **(b) (fix 2) and the direction of the inequality (fix 1).** The proof uses Λ = L + ℓ + log(1 − e^{−2L}(1−β)) ≤ L + ℓ, the
  correct direction, so 4m = 4δ/L ≤ (4δ/Λ)(L+ℓ)/L. Correct. The false C3(ii) bound (4δ/Λ)^{1−c}/(1 − e^{−2cδ/m}) occurs nowhere
  in the paper.
- **(c) (STATUS item 7).** log(1 − e^{−2}) = −0.14541 > −0.1455, so Λ ≥ L + ℓ − 0.1455 ≥ 0.85L + ℓ for L ≥ 1. Combined with (a),
  β ≥ m and 0.85(1 + ℓ/L) ≤ Λ/L ≤ 1 + ℓ/L, the quotient lies between (1 − e^{−2})^c 0.85^{1−c} ≥ 0.85 (since
  1 − e^{−2} = 0.8647) and 4^{1−c}/(1 − e^{−2c}). Correct.
- **(i).** With L = 1 and m → 0, the ratio is ≤ e^{γ−c}(4m)^{1−γ}/(1 − e^{−2c}) → 0 while cap E → 0; γ < c reduces to γ = c.
  Correct.
- **(ii).** Stated only in the asymptotic form (1 + o(1))(4δ/Λ)^{1−c}(cap E)^c, which follows from (b) because (m/δ)ℓ → 0 and
  e^{−2cδ/m} → 0 for fixed δ. Correct. The o(1) has size about (m/δ)log(1/m); (iii) says correctly when this is small.
- **(iii) (fix 3).** For L ≥ 1 the loss is ≍_c m^{1−c} (bounds in the proof of (c)) and ≥ 0.85(δ/Λ)^{1−c}. It is of order
  (δ/Λ)^{1−c} iff ℓ/L is bounded, i.e. iff δ/m ≳ log(1/m) (using log(1/(4m)) ≤ ℓ ≤ log(1/m)). For 1 ≤ L ≪ log(1/m) the extra
  factor is ≍ (ℓ/L)^{1−c}. Correct, and the qualifier required by fix 3 is present. The last "≍" depends on c (O3).
- **Remark 6.3 (STATUS item 10).** The identity cap A_t = β cap_𝔻 A_t/(1 − e^{−2t/m}(1−β)) and the factor bounds (1 − e^{−2L})^c
  and (1 − e^{−2cL})^{−1} are correct. Lemma 6.1 justifies "any closer to 𝕋". The comparison "where the loss is (2m)^{1−c}"
  understates [Iv, Theorem 2.2], which proves the upper bound e(2m)^{1−c} (O2).
- **Remark 6.4 (STATUS item 11).** m = η/(2−η) ≤ η, so ρ ≤ e^{−δ/η}, and ρ ≤ 1/5 once η ≤ δ/log 5. Then
  E ⊂ D̄(a, 2ηρ/(1−ρ)) ⊂ D̄(a, η/2), and the ratio identity and the bound (2η)^{1−c}/(1 − ρ^{2c}) hold. Correct.

### Section 7
- **Lemma 7.1.** Poisson integrals for |ζ| > 1 and |ζ| < 1, continuity on 𝕋, the maximum modulus principle for (ζ−a)/(1−tζ)
  and (1−aw)/(1−tw), and the derivative 2(t−a)(1−at)/(1 − 2tx + t²)² ≤ 0 are all correct.
- **Lemma S(i).** w = m log|1 − az| + v is subharmonic on {|z| < 1/a} and equals u on 𝕋; (F1) then gives w ≤ 0 on 𝔻. No mass
  condition is used. Correct.
- **Lemma S(ii).** Tonelli applies because the kernel is bounded above on 𝕋 × supp μ'. The step through sup·μ'(ℂ) needs
  log((1+a)/(1+t)) ≥ 0 (μ'(ℂ) may be < 1), which holds since t ≤ a. The choice t = (1−m)/a gives 1 − ta = m and a − t ≤ m.
  Correct. The remark that for a triple in 𝒜 one may take μ' = μ − mδ_a (mass ≤ 1 − m) is correct (Remark 3.2(b)).
- **Remark 7.2.** (a) (STATUS item 12): m log((1+m)²/(4m)) ≥ m log(e/m) − (1 + log 4)m. Correct. (b) is labelled heuristic. In (c)
  the numbers are reproduced (Duty 4); "stays bounded" should read "converges", since boundedness is Lemma S(ii) (the program
  restricts μ' to mass ≤ 1) (O4).

### Section 8
- **After Problem 1.** The reduction to E = A_δ and δ = δ₀ is Lemma 3.3(ii), (iii). The threshold η ≥ C_c(cap E)^{ε/(1−c)} with
  C_c = (2·3^c/c)^{1/(1−c)} is exactly the condition (c/2)3^{−c}η^{1−c} ≥ (cap E)^ε of Remark 5.2(b). Correct.
- **After Problem 2 (STATUS item 14).** The Möbius family satisfies (Q_log) when δ ≥ m, with κ = 0.85 (Proposition C(iii)). For
  fixed δ the exponent 1−c cannot be decreased, because by (b) the ratio is ≤ (1 + o(1))(4δ/Λ)^{1−c} as Λ → ∞. Correct.
- **Example 8.1 (STATUS item 13).** On E, |z−1| ≤ 3η/2, so u ≤ log(3η/4) = −δ. A_{cδ} = 𝔻 ∩ D̄(1, 2e^{−cδ}) contains
  D̄(1 − r/2, r/2)∖{1} with r = 2(3η/4)^c < 2, so the ratio is ≥ (3/2)^c. log(1/cap E) = log(2/η) = δ + log(3/2). The comparison
  with the family of Remark 6.4 via Proposition C(c) holds, since there m ≤ η. Correct. (The hypothesis η < 1/2 is stronger
  than needed; harmless.)
- **Problems 3 and 4 (STATUS item 15).** Both are well posed. The remark after Problem 3 is correct: m_r = m for r < 1 − |a|;
  A_δ ⊂ D̄(a, 4mρ/(1−ρ)) ⊂ D̄(a, m/C) for large L; r = m/C < 1 − |a| = 2m/(1+m) when C ≥ 1. So Proposition C(a) limits any
  improvement of m_r^{1−c} to a constant factor.
- **Problems 3 + 4 ⟹ (Q_δ₀) (STATUS item 16).** With (z₀, r) from Problem 4,
  cap A_{cδ} ≥ C^{−1} m_r^{1−c} (cap(A_δ ∩ D̄(z₀, r)))^c ≥ κ(c)(δ/Λ)^{1−c}(cap E)^{c+o(1)}. For fixed δ the factor (δ/Λ)^{1−c} is
  (cap E)^{o(1)}, and Lemma 3.3(ii), (iii) give (Q_δ₀). The uniformity of o(1) required in Problem 4 is what is needed. Correct.

### Sections 2–5
- (F1)–(F4) are standard and correctly cited. The proof of the uniform decay in (F2) (STATUS item 5) is correct:
  1 − |φ_w(z)|² ≤ (1−|z|²)/(1−ρ)².
- Lemmas 2.1–2.3 (item 5) are correct. In Lemma 2.1, area means plus lower semicontinuity give equality everywhere from equality
  almost everywhere. For Lemma 2.3(i) I rechecked |C|² − (|a|²−ρ²)/(1−ρ²|a|²) = ρ²(1−|a|²)²/(1−ρ²|a|²)².
- §3: Definition 3.1, Remark 3.2 (item 3), Lemma 3.3 (item 4) and Proposition 3.4 (item 1) are correct. The claim of
  Lemma 3.3(ii) that (Q_unif) needs "no change of constants" uses that κ(cap E)^γ is nondecreasing in cap E, i.e. γ ≥ 0. Since
  γ < 0 can be replaced by 0, this is harmless (O6).
- §4: Lemma 4.1, Lemma 4.2 and Theorem A are correct, and fix 14 is applied. Remark 4.3 (item 8) is correct. Its sentence "Both
  inequalities rest on two classical facts" makes a claim about the proof of Kołodziej's inequality that the paper does not
  support (O5).
- §5: Lemma 5.1, Theorem B and Corollary B1 (|1 − w̄z| ≤ 3η, 1 − r^{2c} ≥ cη/2) are correct. Theorem B takes the supremum over
  compact K ⊂ E directly, so hostile fix 4 is not needed. Remark 5.2 (item 9) is correct; "the constant in Theorem B tends to 1"
  refers to (1 − r^{2c})σ_E^{−c} ≥ (1 − r^{2c})(1 + r²)^{−c}, which is clear from the context.

### Credit
- The credit paragraph of §1 says Theorem A "is known in substance", with Kołodziej's inequality "weaker by the factor 1−c"
  ([Ko], via [BGZ, Corollary 2.5]). Theorem B and Corollary B1 are "routine consequences", and "as far as we can tell,
  Proposition C and Lemma S are new". This is exactly the required credit.
- Lemma C0 (a classical Poisson-kernel identity) and Lemma 6.1 are not claimed as new.
- "We did not find it in print in this form" (Remark 4.3) reports a search and is consistent with the literature section of the
  hostile audit.

## Duty 2 — the 16 items beyond the verified list (`STATUS.md`)
1. Proposition 3.4 parameters (ε = R/2, H = 2δR, η' = cδ/4). VALID.
   - Re(1/w) ≥ s/H ⟺ |w − H/(2s)| ≤ H/(2s), so {g ≥ s} = 𝔻̄ ∩ D̄(1 + ε − δR/s, δR/s).
   - The Taylor polynomial q exists by uniform convergence on 𝔻̄, and −g − 2η' ≤ h ≤ −g < 0.
   - At t = δ the set contains D̄(1 − R/2, R/2)∖{1} (inner capacity R/2) and lies in a disc of radius
     δR/(δ − 2η') ≤ 2R. At t = cδ the radius is δR/(cδ/2) = 2R/c.
2. §3(a) parenthetical. VALID. For |z| ≤ 1 and |ζ₀| = ρ > 1,
   log((ρ−1)/ρ) ≤ log|z−ζ₀| − log ρ ≤ log((ρ+1)/ρ), and log(ρ/(ρ−1)) ≥ log((ρ+1)/ρ).
3. Remark 3.2(b). VALID. (F1) with upper semicontinuity of u gives one direction; the other is non-thinness of the connected set
   𝔻 at points of 𝕋 ([Ra, Theorem 3.8.3]).
4. Proofs of Lemma 3.3. VALID.
   - (i) is a chain of trivial implications; for Q_log ⟹ Q_δ₀ use κ(δ₀/log(1/cap E))^{1−c} ≥ (cap E)^ε for small cap E.
   - (ii) splits into the cases cap A_δ ≤ κ and cap A_δ > κ (then cap A_{cδ} ≥ cap A_δ > κ ≥ (cap E)^{c+ε}).
   - (iii) is the scaling of Remark 3.2(c) with λ = δ₀/δ.
5. Lemmas 2.1–2.3 and the decay in (F2). VALID (see Duty 1).
6. Proof of Lemma 6.1. VALID (see Duty 1).
7. Proposition C(c) and the last sentence of (iii). VALID; the last "≍" should carry the subscript c (O3).
8. Remark 4.3. VALID for the declared items.
   - Monotonicity of t/V_𝔻(A_t): apply Theorem A with δ = t₂, E = A_{t₂}, c = t₁/t₂.
   - In dimension one Cap_𝔻 is the condenser capacity, up to the normalization of dd^c.
   - The factors (1−c)/c versus 1/c are compared correctly (s = cδ, t = (1−c)δ).
   - "Not found in print" is stated as a search result.
9. Remark 5.2(a), (b). VALID. For u = m log|z|, cap A_{cδ} = (cap A_δ)^c, so the constant 1 cannot be improved.
10. Remark 6.3. VALID; the comparison with [Iv] is imprecise (O2).
11. Remark 6.4. VALID.
12. Remark 7.2(a). VALID.
13. Example 8.1. VALID.
14. §8 after Problem 2. VALID.
15. Problems 3–4 and the remark after Problem 3. VALID.
16. The implication Problems 3 + 4 ⟹ (Q_δ₀). VALID.

## Duty 3 — citations and bibliographic data
- **[BNS].**
  - The quote in §1.1 agrees word for word with lines 732–757 of the arXiv source (`data/src/P026/main.tex`). It is on p. 15 of
    arXiv:math/0301217v2 (PDF downloaded to /tmp), in §6 item 6.2, "Potential theory approach".
  - The comparison lemma in §1.1 matches [BNS, §3]: δ ≥ δ₀ > 0, 0 < t₀ ≤ t < 1, 0 < γ < 1 − t, threshold depending on
    (δ₀, γ, t₀). The N-adic stopping-time rule is in its §3.
  - Bibliographic data confirmed: Crossref (Math. Scand. 95 (2004), no. 1, first page 44, DOI 10.7146/math.scand.a-14448) and
    the journal's article page (pp. 44–58).
- **[Iv].**
  - Title and author form match `paper/mini-observations/main.tex`.
  - §2, Theorem 2.2 (|{u_m ≤ −cδ}| ≤ e(2m)^{1−c}|E|^c) and Corollary 2.3 ("fails by a factor at least of order
    (log(1/|E|))^{1−c}") support the paper's statements; the wording in §1.1 and Remark 6.3 is looser than the source (O7, O2).
- **[Ra].**
  - Theorem 2.3.1 (the maximum principle in the form (F1)) and Theorem 3.8.3 (connected sets are non-thin at points of their
    closure) agree with secondary sources that quote Ransford's numbering. I did not have access to the book itself.
  - §3.7 (the generalized Laplacian; U_μ has Riesz measure μ) and Ch. 5 (capacity; a disc of radius R has capacity R) are cited
    by section and fit the book's structure.
  - The convention that the constant −∞ is subharmonic matches Ransford's definition (upper semicontinuous into [−∞, ∞) with
    the local submean inequality).
- **[BGZ].**
  - Corollary 2.5, inequality (2.1) (t^n Cap_Ω({φ < −s−t}) ≤ ∫_{φ<−s}(dd^cφ)^n ≤ s^n Cap_Ω({φ < −s}) for φ ∈ 𝓕(Ω)) and the
    sentence "The inequalities (2.1) was proved for psh test functions in [K3]" were verified in the arXiv TeX source. The
    version dedicated to C. O. Kiselman, which is the published one, has the same numbering.
  - The paper cites only arXiv:0802.3265, 2008. The paper appeared in "Complex analysis and digital geometry", Acta Univ.
    Upsaliensis Skr. Uppsala Univ. C Organ. Hist. 86, Uppsala, 2009, pp. 57–74 (second author's publication list and two citing
    papers) (R3).
- **[Ko].** Mem. Amer. Math. Soc. 178 (2005), no. 840, confirmed on Crossref (DOI 10.1090/memo/0840). It is [K3] of [BGZ]. I could
  not access the memoir; the attribution rests on [BGZ], and the paper's wording ("for test functions it is due to Kołodziej")
  matches [BGZ].
- **[ST].** Ch. II, §5 is "Green Potentials" (p. 123 of the first edition), the right place for (F3). `STATUS.md` gives the title
  of Ch. II as "Weighted Potentials", which is the title of Ch. I (O12; this does not affect the paper).
- **[La], [AG].** Landkof Ch. II is "Capacity and equilibrium measure"; Armitage–Gardiner Ch. 5 is "Polar sets and capacity". Both
  are cited only as "see also" for (F3), following hostile fix 12. Acceptable; I did not check how they treat the Green kernel.
- **[Ra], [ST], [La], [AG] data.** Series, numbers, publishers and years are correct.

## Duty 4 — numerics (evidence only)
- `code/check_numbers.py` (0.9 s) and `code/lemma_S_lp.py` (6.9 s), run with OMP/OPENBLAS/MKL threads set to 1. Both outputs
  are byte-identical to the committed `check_numbers_output.txt` and `lemma_S_lp_output.txt`; nothing is written to the repository.
- All 19 checks pass. The numbers quoted in the paper agree with the outputs:
  - Remark 7.2(c): θ_m = 0.210, 0.345, 0.398 at 1 − |a| = 10⁻⁴ (paper: 0.21, 0.35, 0.40).
  - The values at 10⁻³ and 10⁻⁴ differ by 0.14 %, 0.34 % and 1.03 % (paper: "about 1 % or less").
  - Runtimes match "about one second" and "about seven seconds".
- The script labels the sharpness check "Remark 6.3"; in the paper it is Remark 6.4 (O11).

### Independent checks (`/tmp/audit2_num/spot.py`, mpmath, 2.4 s)
These do not use the paper's code. Capacities come from the radius of Δ(a,ρ), confirmed by sampling.
- **Counterexample to the false C3(ii), m = 0.01, δ = 0.1, c = ½.**
  - cap E = 1.780215·10⁻⁶ and Λ = 13.238776 (L + ℓ = 13.238776).
  - The ratio cap A_{cδ}/(cap E)^c is 0.198028.
  - The false bound (4δ/Λ)^{1−c}/(1 − e^{−2cδ/m}) is 0.173830, so it is violated.
  - The bound of Proposition C(b) is 0.200009, so it holds.
  - The paper states only (b) and the asymptotic form in (ii), both consistent with these numbers.
- **Lemma C0.** |U_μ − m log|φ_a|| ≤ 10⁻³³ by quadrature at 18 points (three choices of (m, a), including points of 𝕋). The
  mass is mq.
- **Proposition C(c).** Grid m ∈ {10⁻¹², 10⁻⁶, 0.01, 0.3, 0.9, 0.999}, L ∈ {1, 1.5, 3, 10, 100}, c ∈ {0.01, 0.3, 0.5, 0.9, 0.99},
  at 120 digits.
  - 0.85(L+ℓ) ≤ Λ ≤ L+ℓ holds everywhere.
  - The minimum of the quotient is 1.00001 (≥ 0.85). The minimum of (upper bound)/(quotient) is 1.0068 (≥ 1), so the upper
    constant is nearly attained.
  - At 30 digits the comparison Λ ≤ L+ℓ fails by about 5·10⁻²¹ at m = 10⁻¹², L = 100. This is rounding, since there
    Λ − (L+ℓ) = log(1 − e^{−200}(1−β)).
- **Lemma S.** 300 random discrete configurations: atoms in 𝔻, on 𝕋 and outside; μ'(ℂ) ≤ 1; m ∈ [10⁻³, 1];
  1 − |a| ∈ [10⁻⁵, 1].
  - M is taken as the maximum over a 4000-point grid on 𝕋. This can only overestimate v(a), so the test is conservative.
  - Both bounds hold, with a margin of at least 5·10⁻³.

## Duty 5 — build, PDF, metadata, names
- Scratch copy in `/tmp/audit2_build`, three `pdflatex -interaction=nonstopmode` passes, all exit 0. `main.log` contains no
  `Warning`, no undefined reference or citation, no `Overfull`/`Underfull` box (the only grep hit is the package banner of
  `infwarerr`).
- Committed `main.pdf`: md5 27f37439fd31ff0a261ffbcd2a53a0a3 (as in `STATUS.md`), 11 pages. The fresh build has the same size
  (416194 bytes) and identical `pdftotext -layout` output. A byte comparison shows 62 differing bytes, all in `/CreationDate`,
  `/ModDate` and the document `/ID`. So the committed PDF is built from this `main.tex`.
- `pdfinfo`: Title as in the paper, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- Author line on page 1 (and running heads): "Curated by Paata Ivanisvili", not capitalized (`\NoCaseChange`). No affiliation,
  address or e-mail.
- The last text before the bibliography is the unnumbered heading "Acknowledgments" followed by one sentence, which matches the
  required acknowledgment word for word (`main.tex` lines 525–526, PDF p. 11). Following the writing rule of `targets/ROLES.md`,
  I do not reproduce it here.
- Name scan of `main.tex`, `STATUS.md` and `code/` (case-insensitive, company, lab and product names): the only hits are the
  required acknowledgment sentence and a false positive ("Mathematical Society" in [Ra]). The [Iv] entry uses "Curated by Paata
  Ivanisvili", as required for the project's own papers.
- A scan of the PDF text found no repeated words.
- Verdict: PASS.

## Duty 6 — writing quality
- The paper is precise and plain. Conventions are fixed in §2 and statements carry their hypotheses. Heuristics are labelled
  ("Heuristically", "This is not a theorem"), and numerics are labelled "evidence only". Novelty is hedged ("as far as we can
  tell").
- Overclaiming: one case, R1 (sharpness of a constant that is not shown sharp). The abstract's equality statement is imprecise
  (R2).
- Smaller points of precision (optional): O1–O10.

## Required changes
- **R1** (`main.tex` line 93, §1.3, last paragraph).
  - Replace: `and up to the sharp factor $\frac c23^{-c}\eta^{1-c}$ for $E\subset\overline D(a,\eta/2)$, $\eta=1-|a|$.`
  - With: `and up to the factor $\frac c23^{-c}\eta^{1-c}$ for $E\subset\overline D(a,\eta/2)$, $\eta=1-|a|$, whose order $\eta^{1-c}$ is sharp.`
  - Reason: Remark 6.4 shows only that the order η^{1−c} is sharp. Its upper bound (2η)^{1−c}(1 + o(1)) exceeds the lower bound
    (c/2)3^{−c}η^{1−c} by the factor 2^{2−c}3^c/c > 4. NOTE line 97 says "the order η^{1−c} is sharp".
- **R2** (`main.tex` line 55, abstract).
  - Replace: `holds for every subharmonic $u\le0$ on the disc, with equality for multiples of Green functions;`
  - With: `holds for every subharmonic $u\le0$ on the disc, with equality when $u$ is a multiple of a Green function and $E=\{u\le-\delta\}$;`
  - Reason: hostile fix 14. For E ⊂ A_δ with cap_𝔻 E < cap_𝔻 A_δ the inequality is strict, as the paper itself says after
    Theorem A.
- **R3** (`main.tex` line 534, entry [BGZ]).
  - Replace: `S.~Benelkourchi, V.~Guedj and A.~Zeriahi, \emph{Plurisubharmonic functions with weak singularities}, arXiv:0802.3265, 2008.`
  - With: `S.~Benelkourchi, V.~Guedj and A.~Zeriahi, \emph{Plurisubharmonic functions with weak singularities}, in: Complex analysis and digital geometry, Acta Univ. Upsaliensis Skr. Uppsala Univ. C Organ. Hist. 86, Uppsala Universitet, Uppsala, 2009, pp.~57--74; arXiv:0802.3265.`
  - The citation "[BGZ, Corollary 2.5, inequality (2.1)]" needs no change; the numbering is the same in both versions.
- Each text to be replaced in R1–R3 and O1–O10 occurs exactly once in `main.tex`. A scratch copy with all of R1–R3 and O1–O10
  applied (`/tmp/audit2_build/patched`) builds in three passes with no warnings and no overfull boxes, still 11 pages.

## Optional changes
- **O1** (abstract). `this factor is sharp.` → `this order is sharp.`
- **O2** (Remark 6.3). `where the loss is $(2m)^{1-c}$.` → `where the loss is at most $e(2m)^{1-c}$.`
- **O3** (Proposition C(iii)). `by the unbounded factor $\asymp(\ell/L)^{1-c}$.` → `by the unbounded factor $\asymp_c(\ell/L)^{1-c}$.`
- **O4** (Remark 7.2(c)).
  - Replace: `This suggests that for fixed $m$ the supremum stays bounded as $|a|\to1$, at about $m\log\frac1m-\theta_mm$.`
  - With: `This suggests that for fixed $m$ the supremum tends, as $|a|\to1$, to about $m\log\frac1m-\theta_mm$ (it is bounded by Lemma~\ref{lem:S}(ii)).`
- **O5** (Remark 4.3). `Both inequalities rest on two classical facts:` → `Theorem~\ref{thm:A} rests on two classical facts:`
- **O6** (statement (Q_unif)). `There are $\gamma<1$ and $\kappa$` → `There are $\gamma\in[0,1)$ and $\kappa$`
- **O7** (§1.1). `by a factor of order $(\log(1/|E|))^{-(1-c)}$` → `by a factor at least of order $(\log(1/|E|))^{1-c}$` (the
  wording of [Iv, Corollary 2.3]).
- **O8** (§8, before Example 8.1).
  - Replace: `The mass near $E$ must enter any proof.`
  - With: `The position of $E$ alone does not determine the loss; the mass near $E$ matters.`
- **O9** (§1.3, bullet "One atom").
  - Replace: `If $m\log|z-a|+U_{\mu'}-M\le0$ on $\T$ and $\mu'(\C)\le1$,`
  - With: `If $0<m\le1$, $a\in\D$, $m\log|z-a|+U_{\mu'}-M\le0$ on $\T$ and $\mu'(\C)\le1$,`
- **O10** (abstract, first sentence).
  - Replace: `of a logarithmic potential $u\le0$ of a measure of mass at most one,`
  - With: `of a logarithmic potential $u$ of a measure of mass at most one with $u\le0$ on $[0,1]$,`
- **O11** (code). In `code/check_numbers.py` (comment line 148, label line 161) replace "Remark 6.3" by "Remark 6.4" and
  regenerate `check_numbers_output.txt`.
- **O12** (`STATUS.md`, not the paper).
  - In the parenthesis of lines 152–153 replace `(Ch. II "Weighted Potentials"; §5 contains the Green-potential results used
    in (F3))` by `(Ch. II "Recovery of Measures, Green Functions and Balayage", §5 "Green Potentials"; Ch. I is "Weighted
    Potentials")`.
  - Line 147 may add that the journal's article page gives pp. 44–58.

VERDICT: PASS WITH MINOR REVISIONS — required changes R1, R2, R3 (exact replacement text above); optional O1–O12.

## Re-review (round 1)
Date: 2026-12-07 23:17 UTC. Scope as requested: the inserted text, the build, PDF against source, metadata, author line and
acknowledgment. Checked `main.tex` md5 96191c6350debf3cba7814361d8c1290 and `main.pdf` md5 ac44d2f3dc635eb4cbe85c6f58227730
against the pre-round source `/tmp/dc_before_rev.tex` (md5 be9c19e6c1839627949bbcb626470a06). I still did not read
`AUDIT_paper_1.md`.

### Inserted text
The diff has ten changed lines, exactly the ten changes listed in `REVISIONS.md`, Round 1; nothing else changed. Each insertion
is correct and renders as intended in the PDF.
- **Abstract, equality case** (my R2, auditor 1's wording): "with equality when $u$ is a negative multiple of a Green function
  and $E=\{u\le-\delta\}$". Correct: u = m log|φ_a| = −mG(·, a) with m > 0, and E = A_δ.
- **§1.3, last paragraph** (my R1, auditor 1's wording): "and, for $E\subset\overline D(a,\eta/2)$ with $\eta=1-|a|$, up to the
  factor $\frac c23^{-c}\eta^{1-c}$, whose order $\eta^{1-c}$ is sharp." Correct; the overclaim is gone and the sentence is
  grammatical.
- **§1.3, one-atom bullet** (auditor 1's R3): "If $0<m\le1$, …". Correct; this is the hypothesis of Lemma S. (a ∈ 𝔻 remains
  implicit through log(1/(1−|a|²)); acceptable.)
- **[BGZ]** (my R3): the replacement entry verbatim.
- **O1–O7**, all correct.
  - Abstract: "this order is sharp".
  - §1.1: "a factor at least of order $(\log(1/|E|))^{1-c}$", as in [Iv, Corollary 2.3].
  - (Q_unif): "$\gamma\in[0,1)$". This is consistent with Lemma 3.3(ii) and with Proposition C(i), which still disproves every
    γ < 1.
  - Remark 4.3: "Theorem A rests on two classical facts".
  - Proposition C(iii): "$\asymp_c$".
  - Remark 6.3: "at most $e(2m)^{1-c}$", as in [Iv, Theorem 2.2].
  - Remark 7.2(c): the supremum "tends … to about …", bounded by Lemma S(ii). This is valid since the program restricts μ' to
    mass ≤ 1.

### Build, PDF, metadata
- **Build.** Scratch copy in `/tmp/audit2_rr`, three `pdflatex -interaction=nonstopmode` passes, all exit 0. The log has no
  warning, no undefined reference or citation, no overfull or underfull box (the only case-insensitive hits are package banners
  and rerunfilecheck info lines). The PDF text contains no "??".
- **PDF against source.** The fresh PDF has 11 pages and the same size as the committed one (416758 bytes), and its
  `pdftotext -layout` output is identical. The 68 differing bytes all lie in `/CreationDate`, `/ModDate` and the document
  `/ID`. So the committed `main.pdf` is built from this `main.tex`.
- **Metadata and front matter.** `pdfinfo` gives the same Title, Author "Curated by Paata Ivanisvili", and empty Creator and
  Producer. The page-1 author line "Curated by Paata Ivanisvili" is unchanged.
- **Acknowledgment.** The required sentence is unchanged and still directly precedes "References" (p. 11). The diff shows no
  change to the title, the author, the hyperref metadata or the acknowledgment, and the inserted text contains no company or
  product names.

VERDICT (round 1): PASS.
