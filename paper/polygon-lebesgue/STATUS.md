# Status — paper/polygon-lebesgue

- Target: polygon-lebesgue (P006-Q1, P006-Q2; problems N135, N136). Source: F. L. Nazarov, A. N. Podkorytov, *On the behavior
  of Lebesgue constants for two-dimensional Fourier sums over polygons*, Algebra i Analiz 7 (1995), no. 4, 214–238; St. Petersburg
  Math. J. 7 (1996), no. 4, 663–680 ([NP]). Both questions are quoted verbatim from the English draft `kkr.tex` (the archived copy of
  22 March 2023 cited in the paper; kept in `/tmp`, not in the repository), checked word by word: N135 in §0, item 3), lines 478–484
  (the quotation starts in the middle of line 478); N136 in §2, lines 692–702 (starts in the middle of line 692). **Both questions are
  answered (yes)**: N135 by Corollary 1.5 (for example, for the triangle W_α with α the golden ratio, L_λ/log²λ → 8/π³), N136 by
  Corollary 1.4(d) (ω = Ω = 2/π³). The paper says so in the abstract and in §1.
- Paper: `main.tex` (945 lines) / `main.pdf`, **20 pp.**, "On two questions of Nazarov and Podkorytov on Lebesgue constants of
  polygons with irrational slopes", author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Author "Curated by Paata
  Ivanisvili", Creator and Producer empty. Three pdflatex passes in a scratch directory outside the repository, with no warnings, no
  undefined references and no over- or underfull boxes; only `main.pdf` was copied back (no auxiliary files in the repository).
  Current version (revised after the two paper audits, see `REVISIONS.md`): main.tex md5 ae06bf84…, 945 lines; main.pdf md5
  2f104c7e…, 20 pp. Audited version: main.tex md5 53a871c2…, main.pdf md5 5b7a6346…. The only mention of companies or software
  agents is the required last line before the bibliography.
- Written from `targets/polygon-lebesgue/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md` v4, `audit_hostile.md`; the blind
  reconstructions as recorded in `AUDIT.md`). All proofs were rewritten for the paper, with their own explicit constants.
  Hostile-audit fixes: F1 (real λ) is not needed, since Proposition 6.4 is proved directly for every real λ ≥ 3 by a column-wise
  Euler–Maclaurin formula (the route described by blind B); F2 does not apply (the target's Proposition 6 is not included); F3 is
  observed: the "only if" parts of Corollaries 1.4(c) and 1.5 are attributed to item 4) of [NP] in §1 and in the proofs, and the
  target's conditional remark after its Corollary 5 is not used. Remark 7.10 replaces it with an unconditional statement for a
  smaller class.

## Contents and status of the results
Numbering as in the compiled paper; "Target" refers to the numbering of `constructor_A.md`. "Verified" means verified by the hostile
audit and a blind reconstruction (`AUDIT.md`, verdicts parts 1 and 2).

| Item | Statement | Target | Status |
|---|---|---|---|
| Questions 1.1, 1.2 | N135 (polygon form, "irrational slopes" read as "a side of irrational slope"), N136 (ω = Ω?) | `NOTE.md` §2 | quoted verbatim, locations above |
| Lemmas 2.1, 2.2, 2.4 | Dirichlet kernels (including arithmetic progressions and Σ v e(vt)); local mass (4/π²)log⁺(Nr) + O(1); sums over separated sets | basic facts, Lemma 5 | standard |
| Lemma 2.3 | (a) periodic Boole identity \|{\|Σ a_k cot π(t − φ_k)\| > s}\| = (2/π)arctan(A/s); (b) weak type 15B/y for Σ b_k E_{M,M′}(t − y_k), b_k complex | Lemma 3 | (a) classical in substance (Boole 1857), periodic form proved in the paper; (b) part of the verified Theorem 1 |
| Def. 2.5, Lemma 2.6 | separation (S_c); convergents satisfy (S_c) with c = 1/(A_n + 2) | Lemma 4 | verified |
| Lemma 3.1 | exact formula S_λ(p/q) = w_0 D_λ + Σ_k w_k D_λ(· − x_k); bounds for \|w_k\| and Λ_q ≤ (1 + log q)/2 | Lemma 1 (C1) | **verified** |
| Lemma 3.2 | reduction to a convergent, error ≤ 3(1 + log(λ + 1)) | Lemma 2 | known ([NP §3, lines 785–807], credited), re-proved |
| Prop. 4.1, Lemmas 4.3–4.7 | under (S_c): ‖Σ_k b_k E_{M,M′}(· − x_k)‖₁ = T_q(N) + O((log N + L)(log L + log(1/c))) for all phases \|b_k\| = \|w_k\| and windows [M, M′] | Theorem 1, and its form in Theorem 1′ | for b_k = w_k and the window [0, λ] this is the **verified** Theorem 1; arbitrary phases and windows (needed only in §7) are beyond the verified list: hostile-VALID as part of Theorem 1′ and **blind-checked VALID by paper audit 2** (own derivation before reading the proof; paper audit 1 also found no problem). Constants re-derived; Lemma 4.3 proof now states the factor 2 (54.2 ≤ 55) |
| Thm. 4.2 | rational model: I_λ(p/q) = (2/π³)(log²λ − (log⁺(λ/q))²) + O(…) under (S_c) | Theorem 1 | **verified** |
| Thm. 1.3 | irrational α, q_n ≤ λ < q_{n+1}: I_λ(α) = (2/π³)(log²λ − log²(λ/q_n)) + O(log λ (log log λ + log(A_n + 2))) | Theorem 2 (C2) | **verified**; new as far as we can tell |
| Lemma 5.1 | μ(α) = 2 ⟹ log a_{n+1}, log A_n = o(log q_n) | proof of Cor. 3(b) | verified, standard |
| Cor. 1.4 | (a) bounded type (golden ratio): (2/π³)log²λ + O(log λ log log λ); (b) μ(α) = 2 ⟹ limit 2/π³; (c) the limit exists iff μ(α) = 2; (d) ω = Ω = 2/π³ | Cor. 3 (C2, C3) | **verified**; (a), (b), (d) new as far as we can tell; "only if" in (c) is item 4) of [NP] (§2, Proposition (4); proof in [NP §5], lines 1044–1202, checked by the hostile audit and blind A) |
| Remark 5.2 | direct proof via Thm. 1.3 that the limit fails to exist when log a_{n+1} ≥ ε log q_n and log A_n = o(log q_n) along a subsequence | — | written for the paper (elementary consequence of Thm. 1.3); beyond the verified list, **blind-checked VALID by paper audit 1** (D6); revised wording: q_n < q_n^{1+ε} < q_{n+1} stated, value "equals" instead of "at most" |
| Def. 6.1, Lemmas 6.2, 6.3 | polygons in the generality of [NP]; column formula (Euler–Maclaurin for one column); sums versus integrals | Lemmas 8, 10 | elementary; Lemma 6.2 checked numerically |
| Prop. 6.4 | 𝒟_λ = 𝒟̃_λ − Σ ε_Γ B_Γ + R_λ with ∬\|R_λ\| ≤ C_W log λ, every polygon, every real λ ≥ 3 | Lemma 8 (W_α), Lemma 10 with F1 | for W_α **verified** (blind B, Q1); for general polygons beyond the verified list, **blind-checked VALID by paper audit 1** (D2, different route in the x-direction; numerical check N1) |
| Lemma 6.5 | no parallel sides: ∬\|𝒟̃_λ\| = (2s/π³)log²λ + O(log λ) | Lemma 7 (s = 3), Lemma 7′ | for W_α **verified**; for general s beyond the verified list, **blind-checked VALID by paper audit 1** (D3) |
| Lemma 6.6, Thm. 6.7 | separation of 𝒟̃_λ from Φ at \|s\| = 1/log λ; general (*) with error C_W(log λ log log λ + M_λ/log λ) | proof of Prop. 9; Prop. 12(a) | for W_α **verified** (part of Prop. 9); for general polygons beyond the verified list, **blind-checked VALID by paper audit 1** (D4, D5) |
| Prop. 6.8 | formula (*) of [NP]: L_λ(W_α) = ∬\|𝒟̃_λ\| + I_λ(α) + O(log λ log log λ), ∬\|𝒟̃_λ\| = (6/π³)log²λ + O(log λ) | Prop. 9, Lemma 7 (C4) | **verified**; the formula is known ([NP], credited), re-proved |
| Cor. 1.5 | W_α: the limit exists iff α ∈ ℚ or μ(α) = 2; it is 6/π³ resp. 8/π³; bounded type: (8/π³)log²λ + O(log λ log log λ) | Cor. 4 (C4) | **verified**; existence for irrational α new as far as we can tell; "only if" via item 4) of [NP] |
| Lemmas 7.1, 7.2, Thm. 7.3 | shifted exact formula; reduction for f_{α,θ,N} (carries, error 4(1 + log(N + 1))); Thm. 1.3 for f_{α,θ,N}, uniformly in θ | Theorems 1′, 2′ (C6) | beyond the verified list: hostile-VALID, and **blind-checked VALID by paper audit 2**; Thm. 7.3 new as far as we can tell |
| Lemma 7.4 | for all real α, θ: ‖f‖₁ ≤ C log²N; weak type C₂ log N/y; concentration (\|E\| ≤ e^{−√log N}, ∫ off E ≤ 2C₂ log^{3/2} N); rational bound | Lemmas 6(iv), 11 (different proof) | beyond the verified list, **blind-checked VALID by paper audit 2**; the [NP] proofs of items 1), 2) (upper bound), 5) are now cited per item (kkr.tex lines 739–781, 785–807, 811–834) |
| Lemma 7.5 | for λ ≥ max(3, 5/(b_Γ − a_Γ)): boundary sums β_Γ = e(m₀τ)(f_{α_Γ,θ_Γ,J} − D_J/2); bounds (i)–(iii) | proof of Cor. 5 | beyond the verified list, **blind-checked VALID by paper audit 2** after its R1 (the hypothesis λ ≥ 3 was added in the revision; every use is for large λ) |
| Lemmas 7.6, 7.7 | shear inequality; sides of distinct slopes do not interact | [NP §6] observation; Prop. 12(b) | beyond the verified list, **blind-checked VALID by paper audit 2** |
| Cor. 7.8 | general (*) for every polygon with error O_W(log λ log log λ) | Prop. 12(a) (C10) | beyond the verified list, **blind-checked VALID by paper audit 2**. The comment after it now says that it is the first step towards the formula of [NP, §6, lines 1269–1279], which also separates the slopes, and what it adds (a complete proof, every polygon and real λ ≥ 3, remainder O_W(log λ log log λ)) |
| Thm. 7.9, Thm. 1.6 | no parallel sides: L_λ = (2s/π³)log²λ + Σ_irr ‖β_Γ‖₁ + O(log^{3/2}λ); exponent-2 slopes: limit (2/π³)(s + s′) | Cor. 5 (C7) | beyond the verified list: hostile VALID WITH FIXES (F1 built in), blind B Q3 VALID given Thm. 7.3, and **blind-checked VALID by paper audit 2**. Thm. 1.6 new as far as we can tell; the first formula of Thm. 7.9 is credited in §1 and §7 as, in substance, the case without parallel sides of the formula of [NP, §6] (with o(log²λ)) |
| Remark 7.10 | polygon without parallel sides, one irrational slope with isolated large partial quotients (as in Remark 5.2), the other irrational slopes of exponent 2: no limit | — (replaces the conditional remark after Cor. 5) | written for the paper; beyond the verified list, **blind-checked VALID by paper audit 2** |
| §8, Tables 1–3 | numerics (see below) | C5 | evidence only |
| Question 9.1 | error O(log λ) for bounded type? | §11 item 2 | open |
| Question 9.2 | general formula for every irrational α | C9 | stated as a question only, with the comb heuristic; Table 3 is labelled as inconclusive evidence |
| Question 9.3 | no limit for polygons with a slope of exponent > 2? | §11 item 3(iii) | open (Cor. 1.5 and Remark 7.10 are special cases). The paragraph after it adds a conditional remark only: granting item 4) for the quantities I′_λ of [NP, §6, Proposition 2 II], the answer is yes when exactly one side has an irrational slope of exponent > 2 and the other irrational slopes have exponent 2 |
| Question 9.4 | parallel sides of irrational slope; NP's constants 𝓜_α ([NP §6, lines 1454–1465]); is the limit (1/2π²)(Σ_j 𝓜_{α_j} + Σ_irr 𝓜_{α_j}) when each irrational slope lies on ≤ 2 lines? | Prop. 6 (C8) | open in the paper. The text says that the method is expected to work for at most two lines but that the details are not written out. The target's Prop. 6 (hostile: VALID WITH FIXES; not blind-checked) is **not included** |
| last paragraph of §9 | the irrational part of the two-dimensional formula of [KLi21] equals ‖f_{α,θ,N}‖₁ (times 4π²) with α = −n₂/n₁, θ = n₂, N = ⌊n₁⌋ | — | remark; anisotropic case not pursued |

### Statements beyond the verified list (all blind-checked VALID by the paper audits)
Each was derived by a paper auditor from the statement before reading the paper's proof, and then compared with it.
1. Proposition 4.1 for arbitrary phases b_k and windows [M, M′] (the case b_k = w_k, window [0, λ] is verified): **VALID**, paper
   audit 2 (Part 2(a)); paper audit 1 also checked that the proof uses only |b_k| = |w_k| and N.
2. Proposition 6.4, Lemma 6.6 and Theorem 6.7 for polygons other than W_α; Lemma 6.5 for general s: **VALID**, paper audit 1
   (D2–D5; numerical check N1 on three non-convex polygons, λ ≤ 1602); paper audit 2 also checked them line by line (not blind).
3. All of §7: Lemmas 7.1, 7.2, Theorem 7.3, Lemmas 7.4–7.7, Corollary 7.8, Theorem 7.9, and hence Theorem 1.6: **VALID**, paper
   audit 2 (Part 2(b)), Lemma 7.5 after its R1 (hypothesis λ ≥ max(3, 5/(b_Γ − a_Γ)), applied in the revision).
4. Remarks 5.2 and 7.10 (new, written for the paper): **VALID**, Remark 5.2 by paper audit 1 (D6; paper audit 2 also checked it,
   not blind), Remark 7.10 by paper audit 2 (Part 2(c)).

Not included from the target: Proposition 6 with Lemma 5′ (parallel sides; posed as Question 9.4), Lemma 7′ for polygons with parallel
sides (= [NP §6, Proposition 2, I], quoted in §9 as a statement of [NP]), Proposition 12(b) for parallel sides, and the conditional
remark after Corollary 5. C9 appears only as Question 9.2.

### Points for the paper audits
- §4: the explicit constants of Lemmas 4.3–4.6 (Σ₂ ≤ (55/c)J₁³, Σ₃, E_B ≤ 27L, E_U ≤ 6L, sup_F \|P\| ≤ 6.6L³/c) and the passage from X = N/Y to N
  at the end of the proof of Proposition 4.1.
- Lemma 2.3(a): the exact identity (checked numerically to 9·10⁻⁸).
- Proposition 6.4: exceptional columns, the lattice points on lower sides (term Z), the three s-ranges.
- Lemma 6.5: the sector argument for s sides; Lemma 6.6: the cut at \|s\| = 1/log λ.
- Lemma 7.2: the carry sets P_± (checked in exact rational arithmetic, 439685 values); Lemma 7.5: J ∈ [λ(b − a) − 2, λ(b − a)] and
  the choice of λ_n, λ′_n in Remark 7.10 (J jumps by at most 2).

## References
Seven items; bibliographic data checked (journal data and DOIs on Crossref, re-checked on 2026-12-07; [NP] on zbMATH; sources kept in
`/tmp`, not in the repository):
[Bo] Boole, Philos. Trans. R. Soc. Lond. 147 (1857), 745–803, DOI 10.1098/rstl.1857.0037;
[Kh] Khinchin, *Continued fractions*, University of Chicago Press, 1964 (standard facts only);
[KL18] Kolomoitsev–Lomako, Trans. AMS 370 (2018), no. 10, 6909–6932, DOI 10.1090/tran/7225, arXiv:1801.00608 (source read; the
quotation "does not hold in general" and the attribution of the rational-slope asymptotics to Skopina checked in §1);
[KLi21] Kolomoitsev–Liflyand, Proc. AMS 149 (2021), no. 7, 2911–2926, DOI 10.1090/proc/15438, arXiv:2004.12236 (source read; the
quotation from Remark 2.1 of the arXiv version, Theorem C and the two-dimensional formula of §1 checked);
[NP] as above, quoted from `kkr.tex` by section and line number (printed version not compared, so no page numbers);
[Po] Podkorytov, Zap. Nauchn. Sem. LOMI 149 (1986), 142–149; J. Soviet Math. 42 (1988), no. 2, 1640–1646, DOI 10.1007/BF01665052
(not read; cited only as the presumable source of formula (*), whose reference is blank in `kkr.tex`, and the paper says "presumably");
[Sk] Skopina, Zap. Nauchn. Sem. LOMI 125 (1983), 154–165; J. Soviet Math. 26 (1984), no. 6, 2404–2411, DOI 10.1007/BF01680022
(not read; cited through [KL18, §1]).

## Numerics (`code/`)
Small scripts (2 worker processes, BLAS threads limited to 2), outputs `.txt`, all files < 10 kB. `checks.py` → `checks.txt` (14 s):
Lemma 3.1 (error 4.5·10⁻¹⁵; bounds for q ≤ 3000), Lemma 7.1 (1.9·10⁻¹²), Lemma 7.2 (exact carry identity), Lemma 2.6 for five
continued fractions, Lemma 2.3(a) (9·10⁻⁸), Lemma 6.2 (3.2·10⁻⁷). `norms.py` → `norms.txt` (49 s): exact residues vP mod Q with
Q ∈ [2⁴⁰, 2⁴⁹) a convergent denominator, FFT Riemann sums on 32M points with a 16M-point comparison (largest difference 5.7·10⁻³);
experiments (A)–(D) = Tables 1–3 and the inhomogeneous runs quoted in §8. All numerical statements in the paper are labelled as
evidence; none is used in a proof.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 ae06bf84…, main.pdf md5 2f104c7e…; `REVISIONS.md`).
All required changes (audit 1 R1–R3, audit 2 R1–R3) are applied; of the optional suggestions, audit 1 O1–O4 and audit 2 O1, O3, O5
are applied and audit 1 O5 and audit 2 O2, O4, O6 are declined, with reasons, in `REVISIONS.md`.

## Audits
- None yet.
- 2026-12-06 21:59 PT: paper audit 1 (bc-4a063836…) and paper audit 2 (bc-feae83e6…) launched (time box ~3 h, incremental saving). Blind checks of the statements
  beyond the verified list: audit 1 re-derives item 2 (§6 for general polygons: Prop. 6.4, Lemmas 6.5, 6.6, Thm. 6.7) and Remark 5.2; audit 2 re-derives item 1
  (Prop. 4.1 for arbitrary phases and windows), item 3 (all of §7, Theorem 1.6) and Remark 7.10, before reading the paper's proofs.
- 2026-12-06 22:40 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS** — no mathematical error in the main line. Beyond-the-list
  statements, derived before reading the proofs: Proposition 4.1 (arbitrary phases and windows), Lemmas 7.1–7.7, Corollary 7.8, Theorem 7.9 / 1.6 and Remark
  7.10 all VALID (Lemma 7.5 after R1). Required: R1 (l. 737) require λ ≥ max(3, 5/(b_Γ − a_Γ)) in Lemma 7.5 (its bounds fail at λ = 1 for long sides; no use is
  affected); R2 (l. 722) item 1) of [NP] is proved at kkr.tex lines 739–781, not 785–834; R3 (l. 791, 136) credit [NP]'s formula (lines 1269–1279), which already
  separates the slopes. Its numerics (triangle with three irrational slopes, λ ≤ 6400) are consistent with Theorem 7.9. Paper audit 1 pending.
- 2026-12-06 22:48 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS**. Beyond-the-list statements, derived before reading the proofs:
  Proposition 6.4, Lemmas 6.5, 6.6 and Theorem 6.7 for general polygons, and Remark 5.2 all VALID; numerics on three non-convex polygons up to λ ≈ 1600 agree
  with ∬|R_λ| = O(log λ); build clean; `checks.py`, `norms.py` reproduce exactly. Required: R1 (l. 723) NP citation lines 739–834; R2 (l. 791) Corollary 7.8 is
  not NP's formula at lines 1269–1279 (which also separates the slopes) — rephrase; R3 (l. 905) mention that NP's Proposition 2 II asserts items 1)–4) for the
  boundary quantities; granting it, Question 9.3 is settled for a single slope of exponent > 2 (conditional remark).
- 2026-12-06 23:07 PT: revisions applied (`REVISIONS.md`): all required changes of both audits, merged where they coincide (Lemma 7.5 hypothesis λ ≥ max(3, 5/(b_Γ − a_Γ)); [NP] §3 proofs cited per item, lines 739–781, 785–807, 811–834; NP's formula at lines 1269–1279 credited at l. 136 and l. 791, with what Corollary 7.8 adds; a conditional remark on NP's Proposition 2 II after Question 9.3), audit 1 O1–O4 and audit 2 O1, O3, O5 applied, audit 1 O5 and audit 2 O2, O4, O6 declined. main.tex md5 ae06bf84… (945 lines), main.pdf md5 2f104c7e… (20 pp., unchanged); clean three-pass build. Awaiting confirmation by both auditors.
- 2026-12-06 23:17 PT: paper audit 1 re-review (round 1, md5 ae06bf84…): **PASS** — its R1–R3 and audit 2's R1–R3 applied correctly (NP line ranges match the draft; the paper says exactly what Corollary 7.8 adds; the Proposition 2 II remark is clearly conditional; every use of Lemma 7.5 meets its new hypothesis); optional changes correct, no new unconditional claim; clean build, PDF current, metadata and writing rule fine. Paper audit 2 re-review pending.
- 2026-12-06 23:21 PT: paper audit 2 re-review (round 1, md5 ae06bf84…): **PASS** — both audits' required changes applied correctly (the Lemma 7.5 hypothesis, every use checked; the [NP] line ranges; the credit for NP's formula; the wording after Corollary 7.8; the conditional remark after Question 9.3); applied optional changes correct, declined ones soundly reasoned, no new unconditional claim; clean three-pass build, PDF current, metadata and writing rule fine. Status: **FINAL** (passed two independent paper audits).

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 91de96942d7b54d978c0a59e1c8944f1 (before: ae06bf845126a6ab1e3795cef2f94808), `main.pdf` 20 pages, md5 0080b1292e8e79143c5c377653fa7eb0 (before: 2f104c7ef3a65bba199bdbfbb67e5f94); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
