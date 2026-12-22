Curated by Paata Ivanisvili

## Version 1.2 (00:22 PT, 22 December 2026): two false sentences and further status sentences; the paper stays FINAL

Version 1.1 (00:20 PT) corrected the abstract, the end of §1.3 and §3 and added a note to §8, since (Q_δ₀) and (Q_log) are proved on the problem sheet N147 (`targets/disc-capacity-2/AUDIT.md`). Version 1.2 corrects what was left. **Two sentences of version 1 in Section 8 were false** ("The mass near E must enter any proof"; a proof near the circle "has to interpolate" between small and large mass near E): the proof on the sheet uses only the total mass. They are changed, and the note says so. Brought up to date: §1.1, last sentence (the interval version is solved in the companion paper `sublevel-logarithmic-potentials`); §1.2 and §3, last sentences; the last sentence of the remark after Theorem A; five sentences in §8. Reference [Iv2] added; the version line is printed on the first page.

No theorem, proof or number changed.  **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
12 pages. `main.tex` md5 `454531e23b04aaa07b1c672614cb32b5`, `main.pdf` md5 `9ff57913cdb5343409593fbf0cde3625`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Before: version 1.1, `main.tex` md5 `53a14741988065fdde452ed1f3354500`, `main.pdf` md5 `85d838069d264e7ddd688680935dd40f`; the audited text is version 1, `main.tex` md5 `96191c6350debf3cba7814361d8c1290`, `main.pdf` md5 `ac44d2f3dc635eb4cbe85c6f58227730`. Their records follow.

# Status — paper/disc-capacity

- Target: disc-capacity (P026-Q2; problem N147).
  - The question is the disc version, "with capacity instead of linear measure", of the sublevel-set question of Borichev, Nazarov
    and Sodin, *Lower bounds for quasianalytic functions, II. The Bernstein quasianalytic functions* (arXiv:math/0301217; Math.
    Scand. 95 (2004)).
  - The paper quotes §6 "Remarks and questions", item 6.2 "Potential theory approach", verbatim from `data/src/P026/main.tex`, lines
    732–757 (p. 15 of the arXiv v2 PDF).
  - The comparison lemma is restated from lines 358–371 (§3), and the N-adic stopping-time rule cited in §8 is in its proof (lines
    390–420).
- Answer, with the scope of `targets/disc-capacity/AUDIT.md` (coordinator's conclusion, 2026-12-07 14:13 PT): **N147 is PARTIAL
  (modest).**
  - The precise form Q-δ₀ (and the stronger Q-log) is open. The open case is that of sets E near 𝕋.
  - Proved:
    - Theorem A: the ideal bound holds exactly for Green capacity. This is known in substance.
    - Theorem B and Corollary B1: the ideal bound holds in logarithmic capacity in the interior, and in the separated case with the
      sharp factor η^{1−c}. These are routine.
    - Lemma C0 and Proposition C: the Möbius family refutes the uniform version for every exponent γ < 1, and every constant-factor
      version for fixed δ. New as far as we can tell.
    - Lemma S: a one-atom background bound. New as far as we can tell.
  - The abstract, the end of §1.3, §3 and §8 all say this.
- Paper: `main.tex` / `main.pdf`, **11 pp.**, titled "Capacity of sublevel sets of logarithmic potentials in the disc: an exact
  Green-capacity bound and Möbius obstructions" (`main.tex` md5 be9c19e6c1839627949bbcb626470a06, `main.pdf` md5
  27f37439fd31ff0a261ffbcd2a53a0a3).
  - The author line is "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). The PDF Author is "Curated by Paata Ivanisvili",
    and Creator and Producer are empty. hyperref is loaded with `hypertexnames=false`.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection).
  - Structure:
    - §1: the question, the precise question Q-δ₀, the results, credit, numerical checks;
    - §2: notation and standard facts;
    - §3: the formulation and why its restrictions are forced;
    - §4: Theorem A;
    - §5: Theorem B and Corollary B1;
    - §6: the Möbius family (Lemma C0, Lemma 6.1, Proposition C);
    - §7: Lemma S;
    - §8: open problems, with Q-δ₀ near the circle first.
- Written from `targets/disc-capacity/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`
  and `blind_statements.md`.
  - The proofs of Theorems A and B are those of the blind reconstruction (P1, P2). They use the compact set
    F_t = K ∪ {p ≥ t} and its equilibrium-type measure, not a limit over compacts. So hostile fix 4 (increasing compacts in a
    monotone-convergence step) does not arise.
  - The proofs of Lemma C0 and Proposition C follow the constructor (§4), with hostile fixes 1–3:
    - (ii) is justified through Λ ≤ L + ℓ;
    - (b) is the explicit bound of fix 2, not the false ledger form `NOTE.md` C3(ii);
    - (iii) carries the qualifier of fix 3, which is also the blind's P3 fix.
  - The proof of Lemma S is the blind's P4, using the test measures τ_t = P(t,·)σ (Lemma 7.1).
  - The other hostile fixes:
    - fix 5 is applied as Remark 6.4, through the blind's sharpness argument for Corollary B1 within 𝒜;
    - fix 6 as Lemma 3.3(ii);
    - fix 7 as Lemma 6.1, with a new proof;
    - fix 8 in Remark 7.2(b), where the local scale is defined and the sentence is tagged as not a theorem;
    - fix 10 in Remark 7.2(c), with the numbers rerun;
    - fix 11 in §3(a) and Lemma 3.3(iii);
    - fix 12: Saff–Totik Ch. II §5 and Landkof Ch. II are cited for (F3), and Ransford is cited by chapter for the capacity of a
      disc;
    - fix 13: the continuity remarks in Lemma C0 and Lemma 7.1;
    - fix 14: u ≡ −∞ is excluded, equality is stated for E = A_δ, and "Möbius-invariant" is used instead of "natural".
  - Fix 9 (numerical slips in Remark S1 and the "hole" configuration) does not apply: the paper does not include that remark.
  - Literature tags are as required. Theorem A is KNOWN in substance (Kołodziej's weaker inequality of the same type, via [BGZ,
    Corollary 2.5]). Theorem B and Corollary B1 are routine. Lemma C0, Proposition C and Lemma S are "new as far as we can tell".
    No published work addresses [BNS, §6.2].
- Not claimed:
  - the constructor's §6 ("untruncated" sublevel sets; its exact formula is a sketch);
  - the constructor's evidence (b) for the missing lemma (a sketch, not checked line by line).
  - The missing lemma and the stopping-time step are stated as Problems 3 and 4, as open problems.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`, that is, the hostile audit together with the blind
reconstruction P1–P4. "BEYOND" means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote of [BNS, §6.2]; the comparison lemma [BNS, §3] restated; the interval results cited as [Iv, §2, Theorem 2.2 and Corollary 2.3] | from the sources (`data/src/P026/main.tex`; `paper/mini-observations`) |
| §1.2, Def. 3.1, Q-statements of §3 | The class 𝒜 (u = U_μ − M, μ(ℂ) ≤ 1, u ≤ 0 on 𝔻, E Borel with cap E > 0); Q_ideal, Q_κ, Q_unif, Q_δ₀, Q_log, Q_𝔻 | Q-δ₀ is a faithful reading: verified (hostile §5; blind, formulation). Q_log is a strengthening proposed here (as in `NOTE.md`) |
| (F1)–(F4), Lemmas 2.1–2.3 | Standard facts with references. Lemma 2.1: a superharmonic s ≥ 0 with compactly supported Riesz measure ν and s → 0 at 𝕋 equals Gν. Lemma 2.2: circle means of G. Lemma 2.3: Δ(a, ρ) is the disc with centre (1−ρ²)a/(1−ρ²\|a\|²) and radius ρ(1−\|a\|²)/(1−ρ²\|a\|²); \|z−a\| ≤ ρ(1−\|a\|²)/(1−ρ\|a\|); cap_𝔻 Δ(a, ρ) = ρ | standard; used by the blind (P1, P2) and the hostile audit. The written proofs and the uniform-decay argument in (F2) are BEYOND |
| Remark 3.2 | (a) trivial exponent 1; (b) u ≤ 0 on 𝔻 ⟺ on 𝕋 ⟺ on 𝔻̄ (maximum principle; non-thinness, [Ra, Thm 3.8.3]); (c) scaling (λu, λδ), λ ≤ 1 | (a), (c) elementary (scaling as in hostile fix 11); (b) BEYOND |
| Lemma 3.3 | (i) Q_ideal ⟹ Q_κ ⟹ Q_log ⟹ Q_δ₀; (ii) reduction to E = A_δ, with threshold κ^{1/(c+ε)} for Q-δ₀; (iii) one level δ = δ₀ suffices | (ii) = hostile fix 6; (iii) = hostile fix 11; the written proofs and (i) BEYOND |
| §3(a), Prop. 3.4 | Literal reading (entire harmonic part allowed): for every R ∈ (0, 1] a harmonic polynomial h < 0 on 𝔻̄ with R/2 ≤ cap{h ≤ −δ} ≤ 2R and cap{h ≤ −cδ} ≤ 2R/c (ε = R/2, H = 2δR, η′ = cδ/4) | the conclusion is verified (hostile §5.2 and its `literal_reading_check.py`; a sketch in the blind reconstruction). Prop. 3.4 with these parameters and its proof are BEYOND |
| §3(a), parenthetical | Requiring μ(ℂ) = 1 changes little: an extra mass 1 − μ(ℂ) at \|ζ₀\| = ρ, minus (1 − μ(ℂ)) log ρ, changes u on 𝔻̄ by at most (1 − μ(ℂ)) log(ρ/(ρ−1)) | BEYOND |
| §3(b), (c) | Why the mass bound and δ ≥ δ₀ are needed; which capacity; conclusion that Q-δ₀ is faithful | faithfulness verified (hostile §5; blind). The wording is interpretive |
| Thm A, Lemmas 4.1–4.2 | For every subharmonic u ≤ 0 on 𝔻 and every E with u ≤ −δ on E: cap_𝔻 A_{cδ} ≥ (cap_𝔻 E)^c. Equality for u = m log\|φ_a\| and E = A_δ | KNOWN in substance; verified (hostile; blind P1 with the fix E = A_δ). The proof is the blind's: the two-constants comparison u ≤ −(δ/V)p (Lemma 4.1) and V_𝔻(F_t) ≤ t, F_t ⊂ D̄(0, r^{t/V}) (Lemma 4.2) |
| Remark 4.3 | [BGZ, Corollary 2.5, (2.1)]: tⁿ Cap_Ω({φ < −s−t}) ≤ sⁿ Cap_Ω({φ < −s}) for φ ∈ F(Ω), due to Kołodziej for test functions. With s = cδ, t = (1−c)δ it gives the factor (1−c)/c, against 1/c in Theorem A. In dimension one Cap_Ω is the condenser capacity (up to the normalization of dd^c). "Not found in print in this form" | literature verified (hostile §6). The dimension-one identification, the comparison of the factors, and the monotonicity reformulation (t ↦ t/V_𝔻(A_t) nonincreasing) are BEYOND |
| Lemma 5.1, Thm B | cap C/σ_C ≤ cap_𝔻 C ≤ cap C/(1−ρ_C²); E ⊂ D̄(0, r) ⟹ cap A_{cδ} ≥ (1−r^{2c}) σ_E^{−c} (cap E)^c ≥ 2^{−c}(1−r^{2c})(cap E)^c; no mass bound | routine; verified (hostile with fix 4, which does not arise here; blind P2) |
| Cor. B1 | E ⊂ D̄(a, s), η = 1−\|a\|, s ≤ η/2 ⟹ cap A_{cδ} ≥ (c/2) 3^{−c} η^{1−c} (cap E)^c | routine; verified (blind P2; hostile). The explicit constants (c/2)3^{−c} come from the blind's proof |
| Remark 5.2 | (a) no mass bound used; as r → 0 the constant tends to 1, and u = m log\|z\| shows it cannot be improved; (b) Q_κ (hence Q-δ₀) for E in a fixed compact subdisc, and Q-δ₀ for E ⊂ D̄(a, η/2) once (c/2)3^{−c}η^{1−c} ≥ (cap E)^ε | (a) second sentence BEYOND; (b) elementary consequences, BEYOND as written |
| Lemma C0 | f = m(q − P(a,·)) ≥ 0, q = (1+\|a\|)/(1−\|a\|); μ = mδ_a + fσ has mass mq and U_μ = m log\|φ_a\| on 𝔻̄ | NEW as far as we can tell (with Prop. C); verified (hostile; blind P3) |
| Lemma 6.1 | If U_μ − M = m log\|φ_a\| on 𝔻, then μ(ℂ) ≥ m(1+\|a\|)/(1−\|a\|); so μ(ℂ) ≤ 1 forces 1−\|a\| ≥ 2m/(1+m) | the statement is hostile fix 7 (argument in its §3.4). The written proof (moments m_k = −mā^k and the kernel Φ_b) is BEYOND |
| (6.2), Prop. C(a), (b), (i), (ii) | Möbius family with mq = 1, \|a\| = (1−m)/(1+m), β = 4m/(1+m)², L = δ/m. (a) ratio ≤ e^{(γ−c)L}(4m)^{1−γ}/(1−e^{−2cL}) for γ ∈ [c, 1], and ≥ β^{1−c}(1−e^{−2L})^c for γ = c. (b) the explicit bound of hostile fix 2. (i) Q_unif false. (ii) Q_κ false for each fixed δ, with ratio ≤ (1+o(1))(4δ/Λ)^{1−c} | NEW as far as we can tell; verified (hostile with fixes 1–2; blind P3) |
| Prop. C(c), (iii) | For L ≥ 1: 0.85(L+ℓ) ≤ Λ ≤ L+ℓ and 0.85 ≤ ratio/[(δ/Λ)(1+ℓ/L)]^{1−c} ≤ 4^{1−c}/(1−e^{−2c}). (iii) the loss is ≍_c m^{1−c}, is ≥ 0.85(δ/Λ)^{1−c}, and is of order (δ/Λ)^{1−c} iff ℓ/L is bounded (δ/m ≳ log(1/m)); for 1 ≤ L ≪ log(1/m) it exceeds (δ/Λ)^{1−c} by the factor ≍ (ℓ/L)^{1−c} | the qualitative content of (iii) is verified (hostile fix 3 = blind P3 fix). The unified two-sided form (c), its constants 0.85 and 4^{1−c}/(1−e^{−2c}), and the last sentence of (iii) are BEYOND |
| Remark 6.3 | Mechanism: cap A_t = β cap_𝔻 A_t (1 − e^{−2t/m}(1−β))^{−1}; the loss comes from the Green-to-logarithmic conversion at distance 2m/(1+m); the analogy with [Iv, Theorem 2.2] (loss (2m)^{1−c}) | interpretive; BEYOND |
| Remark 6.4 | Sharpness of Cor. B1 within 𝒜 for each fixed δ: a = 1−η, m = η/(2−η), ρ = e^{−δ/m} ≤ 1/5, E = Δ(a, ρ) ⊂ D̄(a, 2ηρ/(1−ρ)) ⊂ D̄(a, η/2), ratio ≤ (2η)^{1−c}/(1−ρ^{2c}) | verified in substance (blind P2; hostile fix 5). The explicit details are BEYOND |
| Lemma S, Lemma 7.1 | (i) U_{μ′}(a) − M ≤ m log(1/(1−\|a\|²)), with no mass condition; (ii) if μ′(ℂ) ≤ 1, then ≤ m log(e/m). Lemma 7.1: U_{τ_t} and sup(log\|ζ−a\| − U_{τ_t}) = log((1+a)/(1+t)) | NEW as far as we can tell; verified (hostile; blind P4, whose proof is used) |
| Remark 7.2 | (a) For the Möbius family (i) is an equality, and (ii) cannot be improved by more than an additive (1 + log 4)m. (b) Local-scale heuristic, tagged "not a theorem". (c) LP numerics: θ_m ≈ 0.21, 0.35, 0.40 at 1−\|a\| = 10⁻⁴; values at 10⁻³ and 10⁻⁴ differ by about 1% or less | (a) BEYOND (O(m) sharpness is the constructor's §7, numerical); (b) heuristic, as in hostile fix 8; (c) evidence only, numbers as in hostile fix 10, rerun with `code/lemma_S_lp.py` |
| §8, Problems 1–2 and discussion | Q-δ₀ (main) and Q_log. By Thm B and Cor. B1 the open case is E near 𝕋: discs D̄(a, η/2) with η ≪ (cap E)^{ε/(1−c)}, and sets of large diameter relative to their distance to 𝕋. The Möbius family satisfies Q_log with κ = 0.85 when δ ≥ m; for fixed δ the exponent 1−c of δ/log(1/cap E) cannot be decreased | open (both audits). The explicit threshold, the two remarks on Q_log, and the half-disc heuristic (tagged "Heuristically") are BEYOND |
| Example 8.1 | u = log\|z−1\| − log 2, E = D̄(1−η, η/2), δ = log(4/(3η)): ratio ≥ (3/2)^c, while log(1/cap E) = δ + log(3/2) | from the blind reconstruction (ratio ≍_c 1). The explicit bound and the comparison with the Möbius family (log(1/cap E) ≥ 0.85 δ/η) are BEYOND |
| Problems 3–4 | Missing lemma: localized bound with factor m_r^{1−c} for m_r ≥ Cr, with C = C(c), weaker than the constructor's absolute C. Stopping-time step: find z₀, r with m_r ≥ Cr, cap(A_δ ∩ D̄(z₀, r)) ≥ (cap A_δ)^{1+o(1)} uniformly, and m_r ≳ δ/log(1/cap A_δ). Together they would give Q-δ₀ | open (constructor §8; hostile §8). The formulations, the remark that m_r^{1−c} can be improved at most by a constant (via Prop. C(a) for large δ/m), and the implication "Problems 3 and 4 ⟹ Q-δ₀" are BEYOND |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Proposition 3.4: the literal-reading counterexample with the parameters ε = R/2, H = 2δR, η′ = cδ/4 and the bounds
   R/2 ≤ cap E ≤ 2R, cap A_{cδ} ≤ 2R/c. The conclusion is verified; this proof is not.
2. §3(a), the parenthetical estimate: requiring μ(ℂ) = 1 changes u on 𝔻̄ by at most (1 − μ(ℂ)) log(ρ/(ρ−1)).
3. Remark 3.2(b): u ≤ 0 on 𝔻 ⟺ on 𝕋 ⟺ on 𝔻̄ for u = U_μ − M, via the maximum principle and non-thinness of 𝔻 at points of 𝕋.
4. Lemma 3.3: the written proofs of (i)–(iii), in particular the threshold κ^{1/(c+ε)} in (ii) and the implication Q_log ⟹ Q-δ₀
   in (i).
5. Lemmas 2.1–2.3 and (F2), the written proofs:
   - Lemma 2.1 (via Weyl's lemma and area means);
   - Lemma 2.2 (circle means of G);
   - Lemma 2.3 (centre and radius of Δ(a, ρ), the bound for \|z − a\|, and cap_𝔻 Δ(a, ρ) = ρ);
   - the uniform decay Gν → 0 at 𝕋 in (F2).
6. Lemma 6.1, the written proof. The statement μ(ℂ) ≥ m(1+\|a\|)/(1−\|a\|) is hostile fix 7; the proof uses the moments
   m_k = ∫ζ^{−k} dμ₁ = −mā^k and the lower bound Φ_b ≥ (1−\|b\|)/(1+\|b\|).
7. Proposition C(c): the unified two-sided form, with 0.85(L+ℓ) ≤ Λ ≤ L+ℓ, the constants 0.85 and 4^{1−c}/(1−e^{−2c}), and the
   factor (1+ℓ/L)^{1−c}. Also the last sentence of (iii): the extra factor ≍ (ℓ/L)^{1−c} for 1 ≤ L ≪ log(1/m).
8. Remark 4.3:
   - the reformulation that t ↦ t/V_𝔻(A_t) is nonincreasing;
   - the claim that in dimension one Cap_Ω is the condenser capacity up to the normalization of dd^c;
   - the comparison of the factor (1−c)/c from [BGZ] with the factor 1/c from Theorem A;
   - "we did not find it in print in this form".
9. Remark 5.2:
   - (a): as r → 0 the constant of Theorem B tends to 1, and u = m log\|z\| shows that it cannot be improved near the centre;
   - (b): the consequences for Q_κ and Q-δ₀, which give the threshold η ≥ C_c (cap E)^{ε/(1−c)} used in §8.
10. Remark 6.3 (mechanism): the identity cap A_t = β cap_𝔻 A_t (1 − e^{−2t/m}(1−β))^{−1}, the factor bounds (1−e^{−2L})^c and
    (1−e^{−2cL})^{−1}, and the comparison with [Iv, Theorem 2.2].
11. Remark 6.4: the explicit sharpness computation for Corollary B1 (ρ ≤ 1/5; E ⊂ D̄(a, 2ηρ/(1−ρ)) ⊂ D̄(a, η/2); the ratio is at most
    (2η)^{1−c}/(1−ρ^{2c})). The sharpness itself is verified in substance.
12. Remark 7.2(a): Lemma S(i) is an equality for the Möbius family, and m log((1+m)²/(4m)) ≥ m log(e/m) − (1 + log 4)m.
13. Example 8.1: ratio ≥ (3/2)^c, and the comparison log(1/cap E) ≥ 0.85 δ/η in the Möbius family (via Prop. C(c)) against
    log(1/cap E) = δ + log(3/2) here.
14. §8, after Problem 2: the Möbius family satisfies Q_log with κ = 0.85 when δ ≥ m, and for fixed δ the exponent 1−c of
    δ/log(1/cap E) in Q_log cannot be decreased (Prop. C(b)).
15. Problems 3 and 4: the formulations (C = C(c); the uniformity of o(1) in Problem 4), and the remark after Problem 3. That remark
    says that for the Möbius family with z₀ = a and large δ/m, the factor m_r^{1−c} can be improved at most by a constant.
16. The implication "Problems 3 and 4 together give cap A_{cδ} ≥ κ(c)(δ/log(1/cap E))^{1−c}(cap E)^{c+o(1)} for E = A_δ, hence
    Q-δ₀".

## References
Eight items.
- [BNS] was checked against `data/src/P026/main.tex`:
  - the quote (lines 732–757);
  - the comparison lemma (lines 358–371);
  - the N-adic stopping-time rule in its proof (lines 390–420);
  - the section titles (§2 the polynomial spreading lemma, §3 the comparison lemma, §6 remarks and questions).
  - The page (p. 15) was checked against the arXiv v2 PDF, kept in /tmp only.
  - Bibliographic data was checked on Crossref (doi:10.7146/math.scand.a-14448: Math. Scand. 95 (2004), no. 1, first page 44).
    Crossref gives no last page; 44–58 is as in `targets/disc-capacity/NOTE.md` and `paper/mini-observations`.
- [BGZ] (arXiv:0802.3265) was checked against its arXiv TeX source, kept in /tmp only:
  - Corollary 2.5 (label `est`) and the inequality (2.1), for φ ∈ F(Ω) and s, t > 0;
  - the sentence "The inequalities (2.1) was proved for psh test functions in [K3]";
  - the bibliographic data of [K3], which is [Ko] here.
- [ST] (Grundlehren 316, 1997): the chapter titles were checked against the publisher's table of contents (Ch. II "Weighted
  Potentials"; §5 contains the Green-potential results used in (F3)). The exact theorem number was not checked, and the paper
  cites the section only.
- [Ra]: Theorem 2.3.1 (maximum principle) and Theorem 3.8.3 (connected sets are non-thin) are cited by number. They were taken
  from the verified documents and were **not checked against the book**. §3.7 and Ch. 5 are cited by section only.
- [Iv] (companion preprint, `paper/mini-observations`): §2, Theorem 2.2, Corollary 2.3 and the "Scope and novelty" paragraph
  ("the bound |E|^{c+ε} has not been proved") were checked against its `main.tex` and PDF.
- Bibliographic data of the books was checked on Crossref:
  - [Ko]: doi:10.1090/memo/0840, Mem. AMS 178 (2005), no. 840. It matches the entry [K3] of [BGZ].
  - [La]: doi:10.1007/978-3-642-65183-0, 1972.
  - [AG]: doi:10.1007/978-1-4471-0233-5, Springer Monographs in Mathematics, 2001.
  - [Ra]: doi:10.1017/CBO9780511623776, 1995.
  - [ST]: doi:10.1007/978-3-662-03329-6, Grundlehren, 1997.
- The contents of [Ko], [La] and [AG] were not checked. [La, Ch. II] and [AG, Ch. 5] are cited only as general references for
  Green potentials.

## Reproducibility (`code/`)
Both scripts run single-threaded. Their outputs are `code/check_numbers_output.txt` and `code/lemma_S_lp_output.txt`.
- `code/check_numbers.py` runs in about 1 s, and all 19 checks pass. On grids and random samples it checks:
  - the constants of Prop. C(c): log(1−e^{−2}) = −0.14541 > −0.1455, and 1−e^{−2} ≥ 0.85;
  - Prop. C(a), (b) and (c), in logarithms, for 60 values of m ∈ [10⁻⁷, 0.99], 50 values of δ, 10 values of c, and
    γ ∈ {c, (c+1)/2, 1}. The worst log-margin is −1.2·10⁻¹⁰, which is rounding at L up to 10⁶, where the bounds are asymptotically
    attained;
  - the example of hostile fix 2 (m = 0.01, δ = 0.1, c = ½: ratio 0.1980 ≤ bound 0.2000);
  - Lemma 2.3(i), (ii), Lemma C0 (by quadrature; error 4·10⁻¹⁶), the bound for Φ_b in Lemma 6.1, and Lemma 7.1;
  - Lemma S(ii) and Remark 7.2(a) on the Möbius family, the inequalities of Cor. B1, Remark 6.4, and Example 8.1;
  - the construction of Prop. 3.4, on an 801 × 801 grid of 𝔻̄, for (R, δ, c) = (0.5, 1, 0.5) and (0.2, 0.3, 0.3).
- `code/lemma_S_lp.py` (about 7 s) is the discretized linear program of Remark 7.2(c), adapted from
  `targets/disc-capacity/code_A/lemma_S_lp.py`. It gives θ_m = 0.210, 0.345, 0.398 at 1−|a| = 10⁻⁴ for m = 0.2, 0.05, 0.01.
  Evidence only.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 96191c63…, main.pdf md5 ac44d2f3…, 11 pp.).
All required changes of both audits are applied (see `REVISIONS.md`). Credit as recorded: Theorem A known in substance (Kołodziej 2005), Theorem B
routine, Proposition C and Lemma S new as far as we can tell; N147 remains open in the precise form Q-δ₀. Marked final 2026-12-07 15:19 PT.

## Version 1.1 (2026-12-22 00:20 PT; the disc question has been answered)

**Version 1.1 (status sentences only).** (Q_δ) and (Q_log) have been proved (sheet N147; `targets/disc-capacity-2/`). The abstract, §1.3, §3 and §8 now say so. The remarks above that (Q_δ) is open describe version 1. No theorem, proof or number changed. Exact old and new text: `REVISIONS.md`, section "Version 1.1".
`main.tex` md5 `53a14741988065fdde452ed1f3354500`, `main.pdf` md5 `85d838069d264e7ddd688680935dd40f`, 12 pages; clean log. The paper stays FINAL.
