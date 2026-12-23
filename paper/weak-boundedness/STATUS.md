# Status — paper/weak-boundedness

- Target: weak-boundedness (P030-Q2; problem N036). The question is whether any of the four weak boundedness conditions listed by
  Nazarov, Treil and Volberg, *The Tb-theorem on non-homogeneous spaces*, Acta Math. 190 (2003), no. 2, 151–239, §0.3.3
  ("A priori boundedness", last paragraphs, pp. 166–167), implies another. Their sentence "None of the four definitions above follows
  from any other (at least formally, we have not constructed any counterexamples)" and the definitions before it are quoted verbatim
  in §1.1 from `data/pdf/P030.txt`, lines 687–709. The OCR artefacts (T_ε, Λ ≥ 1, C < ∞, χ_Q, μ) were corrected by reading the
  formulas; the quotation keeps NTV's Λ (revision round 1; the paper's own notation for the enlargement is A). §1.1 also cites:
  - their T1 theorem as [NTV03, Theorem 0.3] (lines 215–217, p. 155);
  - the phrase "alternative definitions (not equivalent) that would also work" (lines 219–220, p. 155).
- Answer, with the scope of `targets/weak-boundedness/AUDIT.md` (coordinator's conclusion, 2026-12-07 05:24 PT):
  - In ℝ² with d = 1, for every a > 1 and with axis-parallel cubes, none of the twelve implications between (W1), (W2)_a, (W3)
    and (W4)_a holds. This is Theorem 1.1, proved by Examples E1, S, S′, R and R′.
  - For N−1 < d ≤ N, (W1) ⇔ (W2)_a and (W3) ⇔ (W4)_a. For N = 1 all four conditions are equivalent (Theorem 1.2).
  - **Open:**
    - cubes versus balls for N ≥ 2 and N−1 < d ≤ N (Question 11.2);
    - other pairs (N, d) with d ≤ N−1, including the three implications (W4)_a ⇒ (W1), (W2)_a, (W3) for N ≥ 3, d = 1, which
      Proposition 11.1 does not cover (Question 11.3);
    - a violation of order n^{1/2} for (W2)_a ∧ ¬(W1) (Question 11.4).
  - The abstract, §1.3 and §11 all say this.
- Paper: `main.tex` / `main.pdf`, **21 pp.**, titled "The four weak boundedness conditions of Nazarov, Treil and Volberg are
  mutually independent".
  - Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart). PDF Title is the title and PDF Author is "Curated
    by Paata Ivanisvili", with Creator and Producer empty (checked with `pdfinfo`).
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
    md5 of the final `main.tex`: 15089015a82c6b89efa5f02d0744bd23.
  - The only mention of companies or software agents is the required last line before the bibliography, in the unnumbered
    subsection Acknowledgments.
- Written from `targets/weak-boundedness/`:
  - `NOTE.md`;
  - `constructor_A.md` v4, with the post-audit fixes of both hostile audits applied;
  - `audit_hostile_1.md` and `audit_hostile_2.md`;
  - `blind_reconstruction_1a.md`, `blind_reconstruction_1b.md`, `blind_reconstruction_2.md` (all level 1);
  - `blind_reconstruction_L2_R.md` (level 2, from `level2_statements_R.md`);
  - `AUDIT.md`.
- How the fixes and sources were used:
  - Hostile 1 (a): the consequence of P2 and P3 is restricted. §1.3 says that every counterexample to (W1) ⇔ (W2)_a or
    (W3) ⇔ (W4)_a needs N ≥ 2 and d ≤ N−1, and every counterexample to any of the twelve implications needs N ≥ 2.
  - Hostile 1 (b): N−1 < d ≤ N throughout.
  - Axis-parallel cubes are declared in §1.2 and in Remark 2.2, as both hostile audits recommend.
  - Hostile 2 (R-1): (W2)_a holds with A = a in Example R (Proposition 9.3).
  - Hostile 2 (R-2): case (B2) of Proposition 9.3 handles the finitely many n < n₀(a), with bound 4n₀(a)μ_{β_n}(Q).
  - Hostile 2 (R-3): Lemma 5.4(b) and (c) are stated for arbitrary amplitudes, with [0,1]-weights in (c). Lemma 5.4(a) is
    stated only for Λ_i ≡ 1 and is replaced by Lemma 9.2(i) for Examples R and R′.
  - Hostile 2, optional items:
    - the line spacing 3/(√2η₅) in Example S′;
    - the statement about "any example of this type" is a heuristic remark (Remark 8.3).
  - Constants of the calculus, from the level-2 blind reconstruction:
    - 28.1 in Lemma 5.4(a), 12.2 in Lemma 5.4(c);
    - 18.7 and 31.8 in Lemma 9.2;
    - per-scale errors ≤ 2^{10−M}|J| in Lemma 9.1;
    - the main term (√2/π)√k for both pairings in Lemma 6.2.
  - Lemma 8.1 follows the constructor's construction (constant 7.7·10⁻⁴; hostile 2 recomputed 7.73·10⁻⁴). The blind's own
    construction (0.0055) is not used.
  - Literature tags as required: NTV are credited with the question and the definitions. Novelty is stated only as "The examples
    below are new as far as we can tell" (§1.1). Theorem 1.2 is presented as elementary.
- Not claimed:
  - equivalence or non-equivalence of cubes and balls for N−1 < d ≤ N;
  - (W4)_a with A = a in Examples S and R′ (we prove A = 3a);
  - anything about rotated cubes beyond Remark 2.2;
  - any general O(n^{1/4}) statement for "examples of this type" (Remark 8.3 is labelled heuristic, not formulated or proved);
  - whether the proofs of Propositions 6.5 and 10.1 adapt to the concentric pairs of discs with radius ratio larger than a arising in ℝ^N, N ≥ 3 (said
    explicitly after Proposition 11.1).

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`. "BEYOND" means beyond the verified list: these items
need a blind check by the paper audits. Examples R and R′, Lemma 8.1 and the calculus of §5 were blind-reconstructed at
**level 2** (`blind_reconstruction_L2_R.md`, from the statements in `level2_statements_R.md`). All other verified items were
blind-reconstructed at level 1.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote (§0.3.3, pp. 166–167); the T1 theorem [NTV03, Thm 0.3] and the remark on p. 155 | from the source (`data/pdf/P030.txt`, ll. 687–709, 215–220) |
| §1.2 | Growth (1.1), CZ kernels (1.2) as in [NTV03, §0], truncated pairings (1.3), (W1), (W2)_a, (W3), (W4)_a with closed axis-parallel cubes and closed balls; A free, a fixed, constants independent of ε | NOTE §2 |
| Thm 1.1, Tables 1–2 | In ℝ², d = 1, every a > 1: each of the twelve implications fails; E1, S, S′, R, R′ cover all pairs | VERIFIED (coordinator's conclusion in `AUDIT.md`) |
| §1.3, after Table 2 | In every example the failing conditions fail for all (A, C), and T_ε is not uniformly bounded on L²(μ) | follows from the propositions (one line) |
| Thm 1.2 | For N−1 < d ≤ N: (W1) ⇔ (W2)_a with (max(A,a), C + 4NC_KC₀), (W3) ⇔ (W4)_a with 2C_KC₀; for N = 1 all four are equivalent | VERIFIED (P2, P3: hostile 1 and blind 1a) |
| Lemma 2.1 | (a) two-sided truncations T_{r,ε}, factor 2; (b) symmetric reformulation of (W2)_a, (W4)_a; (c) antisymmetric kernels: Φ_ε ≡ 0; (d) scaling μ₀ = cμ | (a), (c) VERIFIED (F1, F2); (b), (d) elementary |
| Remark 2.2 | Conventions: open or half-open cubes and open balls give the same results; axis-parallelism is needed in S′ (45° squares break (W1)); E1 and S are insensitive to orientation | axis-parallelism: both hostile audits; the rest BEYOND |
| Lemma 3.1 | Separated interaction near a hyperplane or a sphere, with C₀ = 2^{N−1}C₂(N)/(1−2^{−(d−N+1)}) | VERIFIED (P1, hostile 1); the explicit area bound 2N√N(2r)^{N−1} and C₂(N) = 6N√N·2^{3N−2}/v_N are BEYOND |
| Lemmas 4.1–4.4, Prop. 4.5 | Example E1: smooth antisymmetric kernel; exact cross interaction γ(ρ) of two segments; lacunary moments (exact fourth moment); growth; (W2)_a and (W4)_a fail with P_ε ≥ ½γ(0)(k/6)^{1/2} − E* | VERIFIED (constructor §3, hostile 1, blind 1b); E* as in the constructor; the kernel constant of Lemma 4.1 is BEYOND (trivial) |
| Lemmas 5.1–5.3 | Periodisation; digit lemma E_N[c_iΨ] = (2/π)E_N[s_iΨ] + O(2π2^{−M}); local form of the convolutions | VERIFIED (constructor Lemma 4.1; blind L2 §1.2–1.5, level 2) |
| Lemma 5.4 | Calculus: (a) 28.1\|J\| (Λ ≡ 1); (b) 4·min‖·‖₁ per scale, scales with 2^{−Mi} ≥ (8/5)ℓ vanish; (c) 12.2ℓ, with [0,1]-weights | VERIFIED (constructor Lemma 4.3 with fix R-3; blind L2 §1.6, level 2) |
| Def. 5.5, Lemma 5.6 | Blocks; the kernel is C^∞, symmetric, satisfies (2.1) with C = 8(‖ζ′‖ + c_Λ + 2π + 2‖g′‖), lives near one block, and equals K₁ on a layer | VERIFIED in substance (blind L2 §1.8); lines at mutual distance ≥ 2 and the constant are BEYOND |
| Lemma 5.7 (Offset) | Planar pairings reduce to Γ^ε with error δ_β·min(μ_β(E), μ_β(F)), δ_β = (16‖g′‖ + 1)2^{−Mn}; with ‖ω‖_∞ ≤ 8 and Mn ≥ 36, δ_β ≤ 2^{−28} (5.5) | VERIFIED with δ ≤ ‖g′‖ + 1 (constructor Lemma 4.4, blind L2 §1.10); the smallness (5.5) is BEYOND |
| Lemma 5.8 | Growth and localisation: pairings split over blocks with errors err_β; μ₀(B(x,r)) ≤ 4r without extra mass | VERIFIED in substance (blind L2 §1.9); the constants of this write-up are BEYOND |
| Lemmas 6.1–6.4, Prop. 6.5 | Example S: data, growth μ₀(B(x,r)) ≤ 6r with the spines (Lemma 6.1); main terms (√2/π)√k (Lemma 6.2: Σ E[θ_{i−1}D_i] = E\|S_k\|/4, E\|S_k\| ≥ (k/2)^{1/2}); chord bound; normaliser via the spine; (W3) with 40.2μ₀(3B), (W4)_a with max(48.4, 4.01 + (1+a)/750)μ₀(3aB); (W1), (W2)_a fail (Φ ≥ (√2/π)√k − 0.08, P ≥ (√2/π)√k − 0.06) | VERIFIED (constructor §4, hostile 1, blind 1b); this write-up's constants and Lemma 6.4 are BEYOND |
| Lemma 7.1, Prop. 7.2 | Example S′: crossing bound \|C⁺ △ C⁻\| ≤ 4η for axis-parallel squares and diagonal layers; (W1) with 28.2μ₀(3Q), (W2)_a with 40.4μ₀(3aQ); (W3), (W4)_a fail at huge discs | VERIFIED (constructor §5, hostile 2, blind 2); constants BEYOND |
| Lemma 8.1 | Martingale lemma: predictable λ_i, d_i with (a) \|E[Σ_{i>l}λ_id_i \| F_l]\| ≤ 1 and (b) E[Σλ_iθ_{i−1}d_i] ≥ 7.7·10⁻⁴n^{1/4}, n ≥ 2^{10} | VERIFIED (constructor Lemma Q, hostile 2: 7.73·10⁻⁴; blind L2 §2, level 2) |
| Prop. 8.2 | Upper bound: under (a) and θ_n ∈ [0,1], \|E[Σλ_iθ_{i−1}d_i]\| ≤ 1 + ½n^{1/4} | VERIFIED as 1 + ½(1+2√n)^{1/2} (hostile 2); the form 1 + ½n^{1/4} is BEYOND |
| Remark 8.3 | Optimality within the mechanism; the extension to "every example of this type" is labelled heuristic | heuristic (as hostile 2 required) |
| §9.1, Lemmas 9.1–9.2 | Example R: data, amplitudes Λ_i = λ_i * ρ_{w_i} with TV bound (9.1); main terms with errors ≤ n2^{10−M}\|J\| ≤ \|J\|/16; \|Γ^ε(1_J, θ1_J)\| ≤ 6.7\|J\| on nodes; (i) 31.8ℓ, (ii) 18.7ℓ, (iii) 50.5ℓ for all intervals | VERIFIED (constructor Lemmas R1, R2; hostile 2; blind L2 §3–4, level 2); the node bound 6.7 and (iii) = (i) + (ii) are BEYOND (bookkeeping) |
| Prop. 9.3 | Example R: (W1) fails (Φ_ε(Q_n) ≥ 1.9·10⁻³n^{1/4} − 1/16); (W2)_a holds with A = a and C_a = max(62.7, 4n₀(a)) + 1 | VERIFIED (hostile 2 with fixes R-1, R-2; blind L2 §5, level 2); the constant C_a and the case totals 44, 30.9, 62.7 are BEYOND |
| Prop. 10.1 | Example R′ (diagonal blocks): (W3) fails; (W4)_a holds with A = 3a and C′_a = max(123.8, 15n₀′(a)) | VERIFIED (hostile 2; blind L2 §6, level 2); the case analysis as written and the totals 105, 123.7 are BEYOND |
| Prop. 11.1 and the remark after it | Embedding ℝ² → ℝ^N, N ≥ 3, d = 1: nine of the twelve non-implications; why (W4)_a is not transferred | BEYOND |
| Questions 11.2–11.4 | Cubes versus balls for N−1 < d ≤ N; other (N, d); order n^{1/2} for (W2)_a ∧ ¬(W1) | open |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Proposition 11.1: for N ≥ 3 and d = 1, the nine non-implications (W1)⇏(W2)_a, (W1)⇏(W3), (W1)⇏(W4)_a, (W2)_a⇏(W1),
   (W2)_a⇏(W3), (W2)_a⇏(W4)_a, (W3)⇏(W1), (W3)⇏(W2)_a, (W3)⇏(W4)_a. The paper also states, after the proposition, that the trace of
   a dilated ball is not the dilate of the trace.
2. Example S and Example S′, the verification constants:
   - Lemma 6.4 (normaliser via the spine, 6k^{3/2}2^{−12k} < 1);
   - Proposition 6.5: 40.2μ₀(3B), max(48.4, 4.01 + (1+a)/750)μ₀(3aB), and the failure bounds (√2/π)√k − 0.08 and −0.06;
   - Lemma 7.1 and Proposition 7.2: 28.2μ₀(3Q), 40.4μ₀(3aQ), 0.44η^{1/2} and 0.43η^{1/2}.
3. Proposition 8.2 in the form 1 + ½n^{1/4}. The proof bounds E Σ(ΔR_m)² by √n, using R_n = 0.
4. Lemma 5.7 and (5.5): δ_β = (16‖g′‖_∞ + 1)2^{−Mn}, the choice ‖ω‖_∞ ≤ 8, and δ_β ≤ 129·2^{−Mn} ≤ 2^{−28}. The error terms of all
   examples rely on this.
5. Lemmas 5.6, 5.8 and 6.1: lines at mutual distance ≥ 2, the kernel constant C = 8(‖ζ′‖ + c_Λ + 2π + 2‖g′‖), and the growth
   constants (μ₀(B(x,r)) ≤ 4r in Lemma 5.8, ≤ 6r with the spines in Lemma 6.1).
6. Remark 2.2: open or half-open cubes and open balls give the same results; rotated squares break (W1) in S′; E1 and S do not
   depend on orientation. Also Lemma 2.1(b), (d).
7. Explicit constants:
   - Lemma 3.1: the area bound 2N√N(2r)^{N−1} for spheres and hyperplanes, and C₂(N) = 6N√N·2^{3N−2}/v_N;
   - Lemma 4.1: C = 16(β‖Ψ‖_∞ + 2‖∇Ψ‖_∞) + 8‖Ψ‖_∞.
8. Examples R and R′, the bookkeeping with 12.2:
   - Lemma 9.1: the bound 6.7|J| for all ε on nodes;
   - Lemma 9.2(iii): 50.5ℓ;
   - Proposition 9.3: C_a = max(62.7, 4n₀(a)) + 1, n₀(a) defined by 2^{M_nn} ≥ 6.4a/(a−1), and the case totals 44, 30.9, 62.7;
   - Proposition 10.1: the case analysis (z_s ≤ 0 and z_s > 0; the sets F, F_a, D_L, D_R, D_a), C′_a = max(123.8, 15n₀′(a)) with
     r_*(a) = max(1, 2/(a−1)), and the totals 105, 123.7;
   - the failure bound 1.9·10⁻³n^{1/4} − 1/16.
9. Literature statements in §1.1:
   - no comparison of the four definitions was found;
   - later works use one fixed variant: cubes in [To01] (Def. 1.2, with ρQ), balls in [HM];
   - "The examples below are new as far as we can tell".
   These come from the scan in `audit_hostile_1.md`; Tolsa's book [To14] was not readable in full there.
10. Questions 11.2–11.4 as formulated, including the claim in Question 11.4 that an n^{1/2} example needs a mechanism different from
    that of §8 (by Proposition 8.2).

## References
Seven items, all cited in the text.
- [NTV03] = `data/pdf/P030.txt`: the quote (ll. 687–709), Theorem 0.3 and the remark on p. 155 (ll. 210–220), the truncations and
  T_{r,ε} (§0.3.3).
- Bibliographic data checked on Crossref (title, volume, issue, pages, DOI):
  - [NTV03] Acta Math. 190 (2003), no. 2, 151–239, doi:10.1007/BF02392690.
  - [NTV97] Int. Math. Res. Not. 1997, no. 15, 703–726, doi:10.1155/S1073792897000469.
  - [To01] Adv. Math. 164 (2001), no. 1, 57–116, doi:10.1006/aima.2001.2011.
  - [HM] J. Geom. Anal. 22 (2012), no. 4, 1071–1107, doi:10.1007/s12220-011-9230-z.
  - [To14] Progress in Mathematics 307, Birkhäuser/Springer, Cham, 2014, doi:10.1007/978-3-319-00596-6.
- Standard texts, cited for Doob's inequality and lacunary series: [Du] Durrett, *Probability: Theory and Examples*, 5th ed.,
  Cambridge Univ. Press, 2019; [Zy] Zygmund, *Trigonometric Series*, 3rd ed., Cambridge Univ. Press, 2002.

## Reproducibility (`code/`)
`code/check_constants.py` runs single-threaded (BLAS threads pinned to 1) in about 4 s. Its output is `code/check_constants.txt`,
and all checks pass. It checks:
- every numerical constant and elementary inequality used in §§4–10, including:
  - 28.1, 12.2, 31.72 ≤ 31.8, 18.66 ≤ 18.7, 6.7;
  - 40.2, 48.4, 28.2, 40.4, 44, 30.9, 62.7, 105, 123.8;
  - √(2e⁻⁸) ≤ 0.026 and 7.7·10⁻⁴;
  - x·clip(x) ≥ x² − x⁴/4;
  - the existence of ω ∈ C_c^∞((−1/8, 1/8)) with ‖ω‖_∞ ≤ 8;
- Lemma 4.3, exactly: ∫F⁴ = (12k² − 6k − 24(k−2)₊)/16, by counting zero-sum quadruples and by quadrature, for k ≤ 6;
- Lemma 5.2: the quarter-period averages ±2/π and the error 2π2^{−M};
- Lemma 6.2, exactly: E|S_k| = k·binom(2m, m)4^{−m} and Σ_i E[θ_{i−1}D_i] = E|S_k|/4, for small k;
- Lemma 8.1: the construction on an exactly enumerated toy instance (n = 16, r = 3). It checks the centring (8.1) exactly, bound
  (a), positivity, and the bound of Proposition 8.2.
The checks are evidence for the arithmetic, not part of the proofs.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 d464b230…, main.pdf md5 63a98649…,
21 pp.).
- Every required change of both audits is applied (audit 1 R1; audit 2 R1–R3), and the optional ones except audit 2 O1, O2; the
  re-reviews' remaining optional notes (υ → ξ₂ in Lemma 7.1; Zygmund's Theorem (8.20); two wording nits) were not applied.
- Current files: `main.tex` md5 d464b230f47a65187f6424ba10cedcc8, `main.pdf` md5 63a98649e7447f90a0d3a5a531172aae (21 pp.).

## Audits
- 2026-12-07 06:25 PT: paper audit 1 (bc-7d86a31d…) and paper audit 2 (bc-3163bd7d…) launched (time box ~3 h). Blind checks of the statements beyond
  the verified list, derived before reading the paper's proofs: audit 1 items 1, 3, 4, 5, 6; audit 2 items 2, 7, 8, 9, 10.
- 2026-12-07 06:54 PT: paper audit 1 (bc-7d86a31d…, `AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS.** Items 1, 3, 4, 5, 6 all VALID by independent
  derivation (Prop. 11.1: the nine non-implications transfer; the (W4)_a ones cannot, since ball traces give concentric discs with radius ratio
  above a; Prop. 8.2: same 1 + ½n^{1/4}, an exact LP check over λ (n ≤ 12) peaks at 0.29 of the bound; (5.5): 129·2^{−Mn} ≤ 2^{−28} needs
  Mn ≥ 36, true in every example); §§2–10 match the verified arguments; constants script reruns identically; quote, citations and build pass.
  Required R1 (l. 176: C_K = 4C → 8C; no result depends on it); optional O1–O9 (O9: STATUS.md wrongly says "non-concentric").
- 2026-12-07 07:06 PT: paper audit 2 (bc-3163bd7d…, `AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS.** Items 7, 8, 10 VALID; items 2 and 9 VALID WITH
  FIXES (wording; quotation notation); own searches found no comparison of the four definitions (Tolsa 2014 and Volberg's CBMS book not
  readable); proofs of §§2–11 correct; check script reruns identically; own checks in `code_audit2/`; clean build. Required R1 (l. 616: \mp → \pm),
  R2 (l. 176: integral argument for 4C, or 8C), R3 (NTV write Λ in the quotation); optional O1–O5.
- 2026-12-07 07:06 PT: revision round 1 applied by the coordinator (all required changes; optional changes except audit 2 O1, O2); see `REVISIONS.md`.
  Re-reviews by both auditors launched.
- 2026-12-07 07:12 PT: re-review by paper audit 1 (round 1): **PASS** (integral argument correct, C_K = 4C; O1–O9 applied; audit 2's sign fix in
  Prop. 7.2 correct and consistent through the proof and in R′; the restored Λ matches the journal scan, pp. 166–167; clean build; PDF matches
  source). Optional O-rr1 (υ in the proof of Lemma 7.1 prints like v; ξ₁, ξ₂ would be clearer) held back unless another round is needed.
  Waiting for audit 2's re-review.
- 2026-12-07 07:17 PT: re-review by paper audit 2 (round 1): **PASS** (its R1–R3 and O3–O5 applied correctly; audit 1's changes correct; clean
  build; PDF matches source; STATUS.md says Λ). Paper marked FINAL.

**Text changes after the final version (15:59 and 16:31 PT, 22 December 2026).** Section 1.3: one sentence says what "mutually independent" in the title means (no condition implies another one; whether one follows from the other three together is not considered). The disclosure sentence has the current wording ("The proofs in this paper were generated using Grok Bot using Grok Build."). No theorem, proof or number changed; the new sentences were not read by the paper auditors. `main.tex` md5 b58112bd4810d622d5c7eefae2712206, `main.pdf` md5 303c8fa97c0cb2a0df5cf790138ba508; the md5 values elsewhere in this file belong to the version before.
