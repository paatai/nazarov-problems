# Paper audit 1, version 4 — Paper 94 (`paper/projection-body-fixed-points/`)

Auditor: paper auditor 1 (version 4). Date: 2026-12-10, 11:13–11:40 UTC. Status: COMPLETE.

**Audited files.**
- `main.tex`: md5 `8b0cb4fc50dec7c4229cfa01ec3283b7`, commit `40c3b3ce`, 1456 lines.
- Working-tree `main.pdf`: md5 `172561e8199bc96abe229abe0558f559`, 40 pages.
- Previous version: version 3 FINAL, commit `1f79649b`, `main.tex` md5 `28b91cb2a5aebe3754bcf66411d88e6a`.
- I confirmed both md5s at the start and read the whole v3→v4 diff of `main.tex`.

**Context read.**
- `targets/ROLES.md`.
- `STATUS.md`, top section "Version 4".
- `targets/projection-body-fixed-points/AUDIT.md`, from "Sixth pass" to "Coordinator's verdict, sixth pass".
- `audit_hostile_F.md`: §0, §1, §9, §10, §11.
- `blind_reconstruction_F.md`: header, disclosure, summary.

**Independence and rules.**
- I did not open `AUDIT_paper_2_v4.md` or `code_audit2_v4/`.
- No git write command was run.
- I wrote only this report and `code_audit1_v4/`. My scripts import nothing from `code/` or the target code folders; `cert_uniform.json` and `cert_P5_free_homog.json` are read as data only.
- All runs used at most 2 cores, one thread each.

---

## Verdict: **PASS WITH FIXES**

There is one required fix, graded minor. It is a wording error in the proof of Lemma 4.36(iii) and does not affect the bound.

**Mathematics.** Section 4.10 is correct and complete:
- the normalization, locality and affine-law lemmas;
- the orbit convention;
- Theorem 4.40, Theorem 4.41 and Corollary 4.42.

The index bounds are correct and used consistently: 4 per residual monomial (own index included), 3 per entry (2 for At₀, D₀), 6 per monomial of Q^(N).

**Independent verification.** My own residuals, typed from Proposition 4.18 and the κ-form paragraph, and my own orbit expansion confirm every number in Theorem 4.40 and Remark 4.43(a),(b),(d), for N = 2..11. That is one N beyond the hostile audit.
- The finite reduction holds: B_M = 0 and A_M ∈ [8, 12288] for all 3054 patterns of Q^(2..7). The prediction from Q^(2..7) equals the direct expansions at N = 8..11.
- The other orbit reading fails exactly as stated: 53 negative coefficients, minimum −6144, at N = 2.

**Scope, credits, build and code.**
- Scope and credits are accurate.
- The build is clean.
- All new scripts reproduce their stored outputs.

---

## Required fixes

Each Old string was counted in `main.tex` with a Python `str.count`: it occurs exactly once.

### F1 (minor; wording in a proof) — Lemma 4.36(iii), list of sources (line 857)

(L^e_l) has no summand t_lm s_m η_m: its right side is S_l − Σ t_lm A_m − 4s₀(x_l+y_l). The list attributes that summand to (L^e_l) as well as to (L⁰_l).

My per-summand count at N = 6 (`a1v4_lemmas.py`) confirms every other item of the list exactly. For example:
- (C_l), (At₀): the maximal summand is A₀σ₀;
- (At_l): s_lA₀η_l;
- (L^p_l): h₃ and s_mξ_m;
- (D₀): t s s η η;
- (D_l): σ_l²a_l, σ_lδ_lv_l and t_lm s_m²ζ_m.

The only exception is (L^e_l), where the maximal summand is S_l alone.

- **Old** (1 occurrence): `from $S_l$ and $t_{lm}s_m\eta_m$ in $(\mathrm L^0_l)$ and $(\mathrm L^e_l)$`
- **New**: `from $S_l$ and $t_{lm}s_m\eta_m$ in $(\mathrm L^0_l)$, from $S_l$ in $(\mathrm L^e_l)$`

No other required fix.

---

## Optional suggestions

Each Old string occurs exactly once.

**O1. §9, version-4 paragraph (precision).** "One of its checks" refers to the constructor's separate uniform-certificate check: finding m1 of the hostile audit is about `check_uniform.py`, not the verifier `verify_F.py`.
- Old: `The verifier of the sixth write-up itself is not included: its variable names restrict it to $N\le9$, and one of its checks asserts the index bound $7$ instead of $6$.`
- New: `The scripts of the sixth write-up are not included: the variable names of its verifier restrict it to $N\le9$, and its check of the uniform certificate asserts the index bound $7$ instead of $6$.`

**O2. §9, version-4 paragraph (precision).**
- The hostile audit's stored `hf_verify_output.txt` has a seventh block, for `cert_P5_free.json` (the masses-1 form of (b)), which is not in `code/`. So the paper's output agrees with the hostile's block by block, not file for file.
- `writer_checks_v4.py` has no stored output from the hostile audit.

My reruns agree with the outputs stored in `code/` apart from timing lines.
- Old: `and the outputs agree with those stored by the hostile audit, apart from file paths and timing lines. One file was copied`
- New: `and the outputs agree with those stored here and, for the first two scripts, with the corresponding parts of those stored by the hostile audit, apart from file paths and timing lines. One file was copied`

**O3. Credits, version-4 paragraph (precision).** The constructor and the hostile audit also reported the monomial counts (N = 2..10). What the blind reconstruction found is the formula.
- Old: `and the number of monomials of $Q^{(N)}$, and it showed`
- New: `and the formula $\sum_k\binom Nkn_k$ for the number of monomials of $Q^{(N)}$, and it showed`

**O4. Scope paragraph after Corollary 4.42 (wording).** "Classifies" is slightly strong, because the strictly convex solutions are not classified. In §8 the same word is immediately qualified by "What remains open in this class is the strictly convex case", so no change is needed there.
- Old: `The scope of Corollary~\ref{cor:lemmaM} is that of Theorem~\ref{thm:structure}: it classifies the solutions of (FP) with finitely many atoms,`
- New: `The scope of Corollary~\ref{cor:lemmaM} is that of Theorem~\ref{thm:structure}: it determines the solutions of (FP) with finitely many atoms that are not strictly convex,`

**O5. Lemma 4.36(iii) (optional addition to F1).** In (L⁰_l) the monomials with three indices coming from S_l and from t_lm s_m η_m cancel: they are 4t_lm v_{m′} with m′ ∉ {l, m}, with opposite signs. The expanded residual therefore has at most 2 indices, as the κ-form (4.19) shows.
- My code finds the maxima per residual type, own index included, for N ≥ 4: C 4, At₀ 3, At_l 4, L⁰ 2, L^p 3, L^e 3, D₀ 4, D_l 3.
- If wanted, F1's New string can be extended to: `from $S_l$ and $t_{lm}s_m\eta_m$ in $(\mathrm L^0_l)$, where their monomials with three indices cancel, from $S_l$ in $(\mathrm L^e_l)$`.

---

## For the coordinator

1. **Verdict.** PASS WITH FIXES, with F1 (minor) as the only required fix. O1–O5 are optional.

2. **Writer's flagged item 2.** The four statements of Theorem 4.40 that rest on one pass plus the writer's script are:
   - |J| ≤ 2 for At₀, D₀;
   - total degrees 2–6;
   - the n_k;
   - the closed diffuse multipliers.

   **Decision: no one-pass marker is needed.** They are exact, finite facts about the data file and about expansions that both passes carried out.
   - The closed forms are derived in the printed proof from the seven printed D-entries, so any reader can check them.
   - The hostile audit's stored outputs confirm what |J| ≤ 2 is used for (the product bound 6, checked at N = 10). They also confirm the monomial counts for N = 2..10, which determine the n_k by binomial inversion.
   - The total degrees are descriptive and are not used in any proof.
   - My independent code confirms all four for N = 2..11.

   The same holds for the related claim "B_M = 0 for all 3054 patterns, range [8, 12288]". It was checked by the blind reconstruction, the writer's script and now by me. Theorem 4.41 needs only nonnegativity and nonvanishing, and the hostile audit established those for every N by its own two-point argument.

3. **One-pass markers elsewhere.** v4 has 21 `\onepass` (v3 had 18). The three new ones are correct under the paper's convention:
   - the other orbit reading, line 867 (blind only);
   - the negative (L^p_l) multipliers, line 906 (hostile only);
   - the per-n certificates, line 908 (hostile only).

   The two markers of v3's normal-form lemma and slice proposition are kept in Remark 4.43(e). I verified the first two items independently. Since the convention counts the passes, not the paper audits, I would keep the markers. There are no new `\newinpaper` markers (9 in both versions), and none are needed: the §4.10 proofs follow the passes' arguments.

4. **Credits.**
   - The version-4 credits and novelty paragraphs match `AUDIT.md` and both sixth-pass reports. This covers the verified items, the hostile audit's extra checks, the blind reconstruction's findings, and its disclosure (about 15 lines of summary seen; index bound and finite range of N derived by itself).
   - The required changes match the hostile audit's m1, m2, m4, m6 and m7, the blind reconstruction's documentation gap, and the coordinator's list.
   - The reworded version-2 and version-3 credits are accurate. Version 2 left only (𝒫_n), n ≥ 3; version 3 left n ≥ 5.

5. **A naming item in a code file (not in `main.tex`).** `code/run_v4.sh`, line 3, exports three thread-count variables. The third, after `OPENBLAS_NUM_THREADS`, has a prefix that abbreviates a technology company's math library. `ROLES.md` forbids product names "in any file".
   - The assignment has no effect, because no script uses that library.
   - Suggest deleting it and updating the md5 and size of `run_v4.sh` in `STATUS.md`, or explicitly accepting it as a technical identifier.
   - The new `main.tex` text, the other new code files and my files contain no such names.

6. **Sign convention, no action.** The blind report's summary gives the weight of Q in Remark 4.43(b) as (8,2;−1,−1,−1,−1). The paper's (8,2;1,1,1,1) is correct for the weights of Lemma 4.35, as my expansion confirms; the blind reconstruction evidently uses the opposite sign on the ℤ^N part.

7. **Build.** The 3 underfull `\vbox` messages are cosmetic; there are 0 overfull boxes. The working-tree `main.pdf` has the same text as my build; the md5s differ only by timestamps.

8. **Still open** (stated correctly in §8 and the novelty paragraph):
   - infinitely many atoms;
   - Lemma S / S*;
   - strictly convex fixed points;
   - (P2) without (FP);
   - d ≥ 4.

---

## Details

### 1. Section 4.10, line by line

**Notation.**
- 6N+2 labels.
- Own indices.
- 7N+4 unknowns, C(N,2) variables t_lm, N+1 masses.
- Residual conventions identical to Theorem 4.32: c is replaced by 4A₀σ₀ or 4A_lσ_l, and P_C = A₀σ₀ − A_lσ_l.
- The S_N-action and patterns are correct.

**Lemma 4.35 (normalization).** Correct.
- I checked every abbreviation weight in the proof by hand: ζ₀, A₀, h₃, δ_l: (2,0;0); ζ_l, S_l, γ_l: (1,1;−e_l); η_l, H₀, σ₀, α_l: (0,1;0); ξ_l, H_l, σ_l, β_l: (1,0;−e_l); A_l: (1,1;e_l).
- The seven residual weights hold exactly with masses as variables, N = 2..6 (code).
- The scaling α = 1, τ = 1/s₀, ρ_l = 1/s_l gives masses 1 and t_lm = s_ls_mθ_lm.
- Lemma 4.30 is the case α = τ = 1 with 1/ρ_l in place of ρ_l.

**Lemma 4.36 (locality).**
- (i): the list of summation summands is complete. Each summand carries its summation index, and mass constants occur only multiplied by such a variable. Code: exact for N = 3..11.
- (ii): follows from (i).
- (iii): the bound 4 is correct, and all the abbreviation index claims are correct. Code: maximum 4 for N = 4..11, attained by C_l, At_l and D₀, e.g. t₁₂v₃v₄ in (D₀). The list of sources has the one slip fixed by F1.

**Definition 4.37 and the remark after it.**
- O_N(ε) is the set of distinct S_N-images, since every injective J_ε → [N] extends to a permutation.
- The other reading gives 537 monomials at N = 2, 53 of them negative, minimum −6144 (code). At N = 3: 384 negative, minimum −12288.

**Lemma 4.39 (affine law).** Correct and complete.
- The pairs with own index in [k] are images of injective maps into [k], independent of N. Lemma 4.36(ii) applies with N′ = max(k, 2).
- The pairs with own index l > k are moved to l = k+1 by a transposition that fixes M.
- B_M is independent of N by Lemma 4.36(ii) with N′ = max(k+1, 2).

**Theorem 4.40.** The proof is correct and complete.
- Product bound: 3+4−1 = 6 if I(r) = {l}, and 2+4 = 6 if I(r) = ∅. This uses exactly the bounds in the statement and Lemma 4.36(iii).
- Since N₁ = max(k, 2) ≤ 6, Q^(2..7) suffice.
- The D-entries and the closed forms λ_D₀ = −12A₀ and λ_D_l = −12A_l − 24α_l are correct by hand.
- The statement's list properties all hold (code): 143 entries; 23, 8, 17, 36, 25, 27, 3, 4 per type; indices {1, 2, 3}; degree ≤ 3, ≤ 1 for D; |c| ≤ 1920; |J| ≤ 3, ≤ 2 for At₀ and D₀.
- The index bounds 4/3/6 are stated identically in the credits, in §9 and in the theorem.

**Theorem 4.41.** Correct.
- (H) is automatic for (𝒫_n).
- κ₀ and κ_l are positive by (4.19).
- The normalization comes from Lemma 4.35.
- Q > 0 at a positive point.

**Corollary 4.42.** Correct.
- Case (iii) of Theorem 4.4 is one atom, (𝒞_n) or (𝒫_n).
- The first two are covered by Corollary 4.11, whose hypotheses I re-read (lines 553–560); (𝒫_n) is covered by Theorem 4.41.
- (FP) implies (P2) by Proposition 3.1.

**Remark 4.43.**
- (a): the weakening argument is correct; the signs of P_D ≥ 0 match h_{W′} ≤ c h_Z.
- (b): verified independently (below).
- (c): the counts agree with the rerun of `hf_verify.py`.
- (d): 481 and 2040 confirmed.
- (e): v3 material, unchanged in substance.

**§4.11.** Correct.

### 2. Independent verification of the uniform certificate

The code is in `code_audit1_v4/`.
- `a1v4_poly.py`: my own sparse integer polynomials, and the κ-form residuals typed from Proposition 4.18 and the Notation of §4.10.
- `a1v4_check.py`:
  - reads `cert_uniform.json` as data;
  - expands it by Definition 4.37 (each distinct image once);
  - checks every claim of Lemma 4.36(i),(iii), Theorem 4.40 and Remark 4.43(a),(d);
  - performs the finite reduction.
- `a1v4_lemmas.py`:
  - weights, N = 2..6;
  - κ-forms (4.19), masses variables, N = 2..6;
  - equivariance πP_r = P_{πr}, N = 5, 6;
  - the per-summand index table;
  - the certificate of Remark 4.43(b).

Results (`a1v4_check_output.txt`, `ALL CHECKS PASSED`, 24 s on one core):

| N | monomials of Q^(N) | coefficients | total degree | max indices |
|---|---|---|---|---|
| 2 | 481 | 8..10240 | 2..6 | 2 |
| 3 | 2040 | 8..11264 | 2..6 | 3 |
| 4 | 6634 | 8..12288 | 2..6 | 4 |
| 5 | 17833 | 8..12288 | 2..6 | 5 |
| 6 | 41661 | 8..12288 | 2..6 | 6 |
| 7 | 87496 | 8..12288 | 2..6 | 6 |
| 8 | 169105 | 8..12288 | 2..6 | 6 |
| 9 | 305814 | 8..12288 | 2..6 | 6 |
| 10 | 523813 | 8..12288 | 2..6 | 6 |
| 11 | 857596 | 8..12288 | 2..6 | 6 |

For every N:
- no negative coefficient;
- the coefficient depends only on the pattern;
- the number of monomials is Σ_k C(N,k)·n_k with (n₀..n₆) = (3, 73, 332, 822, 1059, 630, 135), 3054 patterns;
- λ_D₀ = −12A₀ and λ_D_l = −12A_l − 24α_l exactly;
- all multipliers of (L^p_l) are negative;
- the product bound is 6, attained from N = 6 on.

The counts for N = 2..10 agree with the hostile audit's stored output; N = 11 is new.

Finite reduction: for each of the 3054 patterns the coefficients at N₁ = max(k, 2) and N₁+1 are equal and lie in [8, 12288]. The prediction from Q^(2..7) equals Q^(N) monomial by monomial for N = 8, 9, 10, 11.

`a1v4_lemmas_output.txt`, `ALL LEMMA CHECKS PASSED`:
- Weights and κ-forms are exact.
- Equivariance holds.
- Remark 4.43(b) with my residuals (masses variables): 2701 multiplier terms; Q has 2208 monomials with coefficients in [20, 30720], none negative, degrees 8..12, the single weight (8,2;1,1,1,1); the multiplier of D₀ is 0.

### 3. Writer's flagged items (STATUS.md, items 1–9)

1. **§4.10 proofs:** complete; F1 only.
2. **The four unmarked statements:** no marker needed (see the coordinator list, item 2).
3. **One-pass markers:** correct (coordinator list, item 3).
4. **Leftover references:** none to Theorem A case (iii), Theorem A′(i)/(ii), Lemma M as open, `lem:klein` or `P5slices`. All remaining mentions are historical and correct; the build has no undefined references.
5. **Reworded version-2 and version-3 credits:** accurate.
6. **The §8 paragraph, abstract and title:** accurate and not overclaiming (section 4 below). The new title lists topics, which is acceptable.
7. **Credits and the blind reconstruction's disclosure:** accurate.
8. **The §9 library wording:** "an independent library for multivariate integer polynomials" is neutral and correct.
9. **Underfull boxes:** cosmetic; acceptable.

### 4. Scope and honesty

- **Abstract.** The classification is stated only for ΠK = TK with finitely many atoms. The near-pencil exclusion is said to hold "even for Π²K = cK". There is no claim about strictly convex bodies, infinitely many atoms or d ≥ 4, and "a description of all of them is open" is kept.
- **Theorem A.** For (FP) with finitely many atoms; the two alternatives are exclusive.
- **Theorem A′.** An exclusion for (P2), for all n ≥ 3.
- **Introduction.** States that the classification concerns (FP) and that (P2) has only exclusions.
- **§8.** Lists the strictly convex case, (P2) alone, infinitely many atoms, the converse, Lemma S* and Conjecture 1.1 in every d ≥ 3 as open.
- **Novelty.** "New as far as we can tell", as in `AUDIT.md`. Weil's polytope theorem is correctly distinguished, and the certificate method is credited as classical.

### 5. Code (`code/`)

- **md5s and sizes.** All 16 new files listed in `STATUS.md` match in md5 and size, and no file in `code/` exceeds 1 MB.
- **Copies.** `hf_poly.py`, `hf_system.py` and `hf_verify.py` are byte-identical to the hostile audit's files. `hf_uniform.py` differs only in the declared one-line CERT path. The certificate files are identical to the constructor's.
- **Rerun.** From a fresh copy in `/tmp/a1v4_run/code`, `sh run_v4.sh` on one core, every run had rc 0:
  - `hf_verify.py`: 0.9 to 14.0 s each;
  - `hf_uniform.py 10`: 121 s;
  - `writer_checks_v4.py`: 29 s.

  My machine is about twice as slow as the writer's.
- **Outputs.** All three outputs agree with the stored ones except for timing lines. The stored `hf_uniform_output.txt` also agrees with the hostile audit's original apart from timings; for `hf_verify_output.txt`, see O2.

### 6. Build (four pdflatex passes in `/tmp/a1v4_build`)

- All four passes returned rc 0.
- 0 errors and 0 warnings. The only `grep` hit for "warning" is a package-name line.
- 0 overfull boxes and 3 underfull `\vbox` messages.
- No undefined references or citations, and no "??" in the text.
- 40 pages.
- PDF metadata: Title "Fixed points of the projection body operator in R3: finitely many atoms, bodies of revolution and a scalar equation"; Author exactly "Curated by Paata Ivanisvili"; Creator and Producer empty.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- The prescribed acknowledgment sentence occurs exactly once, in `main.tex` and in the PDF text.
- There are no other company or product names, e-mail addresses, URLs or affiliations in `main.tex`. The search hits were the substrings "mathematical", "passage" and "messages".

### 7. Bibliography

The `thebibliography` block is byte-identical to version 3 (same md5), so there are no new or changed entries. All 33 entries are cited, and every cited key exists.

### Files written

`code_audit1_v4/` (42 543 bytes in total; rerun everything with `sh a1v4_run.sh`):

| file | md5 |
|---|---|
| `a1v4_poly.py` | `125acc31d4567bbb1d851cb69d711a71` |
| `a1v4_check.py` | `d224cf9fb2b3c37410bd418f49b84820` |
| `a1v4_lemmas.py` | `87a9fcda7ddcb12b9f17e58e430d8435` |
| `a1v4_run.sh` | `0d0ac84e4099093fde1fee8d701b49d9` |
| `a1v4_check_output.txt` | `8e51b2f77141262859f757fe04e4da7a` |
| `a1v4_lemmas_output.txt` | `be00b57efa2f0542f5a02b52a97d63d6` |

---

## Confirmation of revision 1

Date: 2026-12-10, about 11:38–11:50 UTC.

**Files checked.**
- `main.tex`: md5 `de11343d79bacb8828bb41340689c864`, commit `89441338`.
- Working-tree `main.pdf`: md5 `d32331ecd2f8ed50ba3c12eee814950c`.
- `code/run_v4.sh`: md5 `51291cc3f64ed0774d0e2355abf89969`, 865 bytes.

All three md5s and the size match the request and `STATUS.md`. I compared commits `40c3b3ce` and `89441338` for `main.tex`, `STATUS.md` and `code/`. As before, I did not open `AUDIT_paper_2_v4.md` or `code_audit2_v4/`, and I ran no git write command.

**Result: FAIL.** There is one credit error in the new sentence of replacement 5; the fix is a single phrase, given below. Everything else passes.

**(a) My fix is in place, verbatim.**
- The proof of Lemma 4.36(iii) (line 856) now reads `from $S_l$ and $t_{lm}s_m\eta_m$ in $(\mathrm L^0_l)$, from $S_l$ in $(\mathrm L^e_l)$`.
- The old wording no longer occurs.

**(b) The other replacements.**
- **Replacements 2–3 (abstract, introduction):** correct. "Summing their distinct images under the permutations" is exactly Definition 4.37, and the introduction's `Definition~\ref{def:orbit} and Theorem~\ref{thm:uniform}` resolves.
- **Replacement 4 (blind reconstruction's disclosure):** correct. "a finite check at $N=7,8$ on the monomials with at most six indices" matches `blind_reconstruction_F.md`, line 17: "Q^(7) ≥ 0, Q^(8) − Q^(7) ≥ 0 on monomials with ≤ 6 indices".
- **Replacements 6–7 (first-version credits):** correct. Theorem A of the first version still had the configurations (𝒞_n) and (𝒫_n), as the same paragraph says.
- **Replacement 5 (new sentence in the proof of Theorem 4.40):** checked against the three records.
  - **Blind-reconstruction part: accurate.**
    - The B_M = 0 route through Q^(2..7) with N₁ = max(k, 2) is §3.4(d) and lines 396–397 of `blind_reconstruction_F.md`.
    - The n_k are at line 383.
    - The total degrees 2..6 for N = 2..8 are in the output at lines 314–320.
    - Multiplier-monomial index counts of 2 for At₀ and D₀ are in the table at lines 335–338.
  - **"Checked the closed forms of the diffuse multipliers": accurate.** This is the hostile audit's verdict on F8 (`AUDIT.md` line 236). The blind reconstruction checked only the signs.
  - **"The hostile audit proved the nonnegativity for $N\ge7$ by another finite check, $Q^{(7)}\ge0$ and $Q^{(8)}\ge Q^{(7)}$ …": inaccurate credit.** This two-point check is the sixth write-up's own argument for N ≥ 7, its Theorem 5.3 via `check_uniform.py` (`AUDIT.md`, line 217). The hostile audit redid and verified it: `audit_hostile_F.md` §5(d) is headed "Theorem 5.3: the two-point check" and says "The check, re-done with my code". As written, the sentence credits the sixth write-up's proof to the hostile audit.
  - The one-pass marker remains correct after the fix: the blind reconstruction did not perform the two-point check.

**Required fix (R1-c1).** The Old string occurs exactly once in `main.tex`.
- Old: `the hostile audit proved the nonnegativity for $N\ge7$ by another finite check,`
- New: `the hostile audit verified the nonnegativity for $N\ge7$ by the sixth write-up's finite check,`

**(c) Nothing else changed.**
- The `main.tex` diff has exactly six changed lines (69, 131, 195 with two replacements, 205, 856, 884), which are the seven listed replacements.
- In `code/`, only `run_v4.sh` changed: the inert vendor-library variable was removed from the `export` line, and nothing else. Its syntax checks out (`sh -n`).
- The `STATUS.md` top section records all of this, including the new md5 and size.
- In the working tree only `main.pdf` differs from the commit, as stated (held back).

**(d) Build.** Four pdflatex passes on a fresh copy in `/tmp/a1v4r1_build`:
- all four passes returned rc 0;
- 0 errors, 0 warnings, 0 overfull boxes, and the same 3 cosmetic underfull `\vbox` messages;
- no undefined references and no "??";
- **41 pages**, Author "Curated by Paata Ivanisvili", and the acknowledgment sentence once;
- the `pdftotext` output is identical to that of the working-tree `main.pdf`.

**Code rerun.** I ran the edited `run_v4.sh` from a fresh copy (`/tmp/a1v4r1_run/code`, one core).
- Every run returned rc 0: `hf_verify.py` took 0.9–14.2 s per certificate, `hf_uniform.py 10` 102 s, and `writer_checks_v4.py` 17 s.
- All three outputs are identical to the stored ones apart from timing lines.

**After R1-c1 is applied,** I expect to confirm PASS; nothing else is required.

---

## Confirmation of revision 2

Date: 2026-12-10, about 11:46 UTC.

**Files checked.**
- `main.tex`: md5 `9046125e33ae3f4c7325e7234eddb5d8`, equal to commit `8d186ecc`.
- Working-tree `main.pdf`: md5 `565928950a27bbd6ea425b662f8d1f7c`.

No git write was run, and I did not open the other auditor's files.

**Result: PASS.**

**(a) The fix is in place.**
- `the hostile audit verified the nonnegativity for $N\ge7$ by the sixth write-up's finite check,` occurs once.
- The old phrase no longer occurs.

**(b) The diff against revision 1 is exactly this one replacement.**
- `git diff 89441338 8d186ecc` changes one line of `main.tex` (line 884).
- Applying exactly R1-c1's Old → New to revision 1 reproduces revision 2 byte for byte (Python check).
- `code/` is unchanged between the two commits.

**(c) Build.** Fresh four pdflatex passes in `/tmp/a1v4r2_build`:
- all four passes returned rc 0;
- 0 errors, 0 warnings, 0 overfull boxes, and the same 3 cosmetic underfull `\vbox` messages;
- no undefined references and no "??";
- **41 pages**, Author "Curated by Paata Ivanisvili";
- the `pdftotext` output is identical to that of the working-tree `main.pdf`.

All findings of this audit are now resolved.
