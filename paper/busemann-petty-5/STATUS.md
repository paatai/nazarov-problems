# STATUS — paper/busemann-petty-5

Status: **Version 1 (draft, 2026-12-10, 01:25 UTC); awaiting the paper audits.** `main.tex` md5 `acb3b45dc8d9e1ca294b4bb3d2bbfc88`,
`main.pdf` md5 `f3bec709d01d1fe8ac8ea54cc48ab7b6`, **14 pp.** Not committed: the writer ran no git commands that write, and edited
nothing under `targets/` or `problems/`.

- Title: *The fifth Busemann–Petty problem: faces of solutions and bodies of revolution*
- Problem: N112, the fifth Busemann–Petty problem: if h_K(θ)·vol_{n−1}(K ∩ θ^⊥) is constant, must K be an ellipsoid?
  ([ANRY21, §1, Problem 5]; equivalently IK = CK°). **The problem is not solved** (verdict PARTIAL (modest) in `AUDIT.md`).
  **N113 (the eighth problem): no progress is claimed.** The relations in Remark 4.1 are labelled known in substance. The paper proves:
  - Theorem A (restated as Theorem 2.4): the kink-balance identity. Every face is a point or a translate of an explicit
    (n−1)-dimensional strictly convex zonoid, and a facet with normal u occurs iff σ_u{ω_u > 0} > 0.
  - Theorem B: for n ≥ 4, solutions that are bodies of revolution are strictly convex (Theorem A + [AK15, Theorem 1]).
  - Theorem C: bodies of revolution in R⁴.
    - (a), (b): the support-function expansions at the equatorial and polar normals, with curvature radii Z²/R and R²/Z at
      points where the meridian is twice differentiable.
    - (c): a meridian that is C^∞ near the pole and the equator has infinite-order contact with E_{R,Z} there.
    - (d): a real-analytic meridian gives E_{R,Z}. (e): a Radon meridian gives E_{R,Z}.
  - Proposition D, **[formal]**: the second-order expansion of Ψ(IK) − Ψ(K) at the ball has positive coefficients.
  - Conjecture S (Ψ(IK) ≥ Ψ(K)) is supported by **[numerical]** evidence: 271 computed cases, 266 of them distinct.
- Credited:
  - known: polytopes [Cam99, Zha99] and double cones [MM12, Theorem 8];
  - known in substance: cylinders (Brunn, Remark 2.8), "the equator is not a ridge" ([AK15, Theorem 1] + (1.1)), and Remark 4.1(a)–(c);
  - the Banach–Mazur question of §5.5 is from [KYZ11].
- Open (§6): Lemma F; n = 3 (a polar disc with an equatorial ridge); curvature for n ≥ 5; odd n and n ≥ 6; regularity
  (strict convexity and C¹) of general solutions; Conjecture S and its quantitative form; the problem itself.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." It is the only place in `main.tex` and
  the PDF text where a company or product name appears; there are no affiliations, addresses or e-mail addresses.

## Sources (md5)

| source | md5 | use |
|---|---|---|
| `targets/busemann-petty-5-8/AUDIT.md` | `3e9b5399fa3fae5673dab6499fef48cb` | coordinator's verdict (N112 PARTIAL (modest); N113 no progress); list of fixes |
| `targets/busemann-petty-5-8/NOTE.md` | `fdcdd2f4bca637c4288fe391d94a4723` | problem, literature, results table, Lemma F |
| `targets/busemann-petty-5-8/constructor_A.md` | `a8cf70e6205359e1eedd20ff713304a2` | original write-up ("C" below) |
| `targets/busemann-petty-5-8/audit_hostile_A.md` | `912cb03fb34aeff130ba779da899d9d1` | hostile audit; every fix applied (table below) |
| `targets/busemann-petty-5-8/blind_reconstruction_A.md` | `a926475c32e722f482e89311296b7964` | blind reconstruction ("R" below); adopted arguments (below) |
| `targets/busemann-petty-5-8/blind_statements_A.md` | `18a098b5af7dfb4b7e59b2c7ff96b470` | statements R1–R6 given to the blind pass |
| `problems/N112-the-fifth-busemann-petty-problem/problem.tex` | `586b8bb5f26369656c822f512520e169` | problem source; MSY quotation (§1.1); bibliographic data |
| `data/src/P130/BP58-arxiv.tex` | `b238a3e28ad1a0e0e7bdf381b474c22d` | ANRY21 arXiv source: Problem 5 quotation, (1.1), [ANRY21, Theorem 1]; Bir35, FNRZ11 data |
| `paper/projection-body-fixed-points/STATUS.md` | `a1eb5d548eb0baf9c03470e2a3e6dd02` | house style (this file) |
| `paper/projection-body-fixed-points/main.tex` | `5551037452e18bcca0cd0db5039bd6e1` | house style |
| `paper/central-section-perimeters/main.tex` | `3df6f5019e1f845581e63ec0bb321f58` | house style |
| `code_A/`, `code_hostile_A/`, `code_blind_A/` | per file, see Code | scripts copied into `code/` |

Bibliographic data (20 entries, all cited):
- from `problem.tex`: ANRY21, ANRY23, BP56, Day47, Lut93 and MSY25;
- from the hostile audit: AK15, Cam99, MM12 and KYZ11 (KYZ11 without its arXiv number; see Flagged items);
- from the blind reconstruction: MdP14, Caf90a and Caf90b; from `constructor_A.md`: Zha99 and Pet85;
- from `BP58-arxiv.tex` (commented bibitems): Bir35 and FNRZ11 (FNRZ11 is also identical to the entry in other papers in `paper/`);
- as in other papers in `paper/`: Sch14, Gar26 and Bus49.
- Written from memory: the editors of ANRY23 (Koldobsky and Volberg), "Vol. A" in Lut93 and the proceedings title in Pet85.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `acb3b45dc8d9e1ca294b4bb3d2bbfc88` | amsart, house style, 546 lines |
| `main.pdf` | `f3bec709d01d1fe8ac8ea54cc48ab7b6` | **14 pages**, 434618 bytes |
| `STATUS.md` | | this file |
| `code/` | see "Code" | 15 Python scripts, 14 text outputs, 6 JSON outputs; no `.out`, no `__pycache__` |

- **Build.** pdfTeX (TeX Live, Debian), **four passes** in the scratch directory `/tmp/bp5-build`, each with exit code 0. Only
  `main.pdf` was copied back.
  - No LaTeX warnings, no undefined references or citations, no multiply defined labels.
  - **No overfull boxes** and no underfull boxes. All fonts are embedded.
  - pdfTeX writes a creation date into the PDF, so a rebuild changes the md5 of `main.pdf`.
- **PDF metadata.** Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution", Author "Curated by
  Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty.
- **Numbering.** Theorem-like environments share the equation counter within each section.
  - Theorems A, B, C and Proposition D carry letters. Conjecture S and Lemma F ("open") are unnumbered.
  - (BP5) is a tagged display.

## Contents and numbering map

Paper ↔ original write-up (`constructor_A.md`, "C") ↔ blind reconstruction ("R") ↔ hostile verdict.

| paper | content | C | R | hostile verdict | status in paper |
|---|---|---|---|---|---|
| (BP5), (1.1) | problem; IK = CK° | NOTE §1 | — | — | quoted from [ANRY21, §1, §2] |
| Thm A = Thm 2.4, (1.2), (1.3) | kink-balance identity; faces are points or translates of strictly convex zonoids | Thm 1.2 | R1 | VALID WITH FIXES (M1) | new as far as we can tell |
| Lemma 2.2, (2.1), (2.3) | one-sided derivatives of the section function | Lemma 1.1 | R1 (map φ_t adopted) | VALID | elementary; new as far as we can tell |
| Rem. 2.5 | cube | Rem. 1.3 | — | VALID | closed form checked by the writer |
| Cor. 2.6 | no faces of dimension 1, …, n−2; non-exposed faces | Thm 1.2(ii) | R1 | M1 applied | new as far as we can tell |
| Cor. 2.7 | exclusions (a)–(e) | Cor. 1.4, Rem. 2.5 | R1 (polytopes) | VALID; credit S1, S2; (d) from M7 | (a) [Cam99, Zha99]; (b) [MM12, Thm 8]; (c) known in substance; ‡ proofs of (b), (c) via Thm A |
| Rem. 2.8 | Brunn argument for cylinders | — | — | S2 | known in substance |
| Cor. 2.9 | C¹ ⇒ strictly convex; strictly convex ⇒ ω_u = 0 a.e. | Cor. 1.5 | R1 | VALID; Mo2 | elementary proof added |
| Cor. 2.10 | revolution: only polar facets; polar facet ⟺ equatorial ridge; r_F = (4/π) Z tan ν₀ (n = 3) | Cor. 1.6 (n = 3) | — | VALID WITH FIXES (M3); general n from S3 | new as far as we can tell |
| Rem. 2.11 | what Thm A leaves for n = 3 | Cor. 1.6 text | — | M7 | "one scalar condition" |
| Lemma 3.1, (3.2), (3.3) | section function; Volterra form; formal n ↓ 2 limit | Lemma 3.1, (3.1) | R3 (n = 4) | VALID | standard computation; n ↓ 2 remark formal |
| Lemma 3.4 | Birkhoff-conjugate pairing | Lemma 3.2 | — | VALID | new as far as we can tell |
| Lemma 3.5, (3.6) | even dimensions: local form | Lemma 3.3 | — | VALID | new as far as we can tell |
| Prop. 3.7 | endpoint identities | Prop. 3.4 | R3 (n = 4) | VALID | new as far as we can tell |
| Thm B, §3.2 | strict convexity, n ≥ 4 | Thm 3.5(b) (n = 4 only) | R3 (n = 4) | VALID; S3 | Thm A + [AK15]; key step known in substance |
| Lemma 3.8, (3.9) | R⁴ reduction HG = ZR³s; no ridge | Thm 3.5, (3.2) | R3 | VALID | |
| Lemma 3.10 | curvature from the support function (flat point allowed) | — | R3 (the κ > 0 / κ = 0 argument) | M2 | R's argument, stated as a lemma |
| Thm C(a), (b) | curvature radii Z²/R and R²/Z | Thm 3.5(a), (c) | R3 | VALID; (c) VALID WITH FIXES (M2) | new; R's proofs adopted |
| Lemmas 3.11, 3.12 | jet structure; relations (i)_k, (ii)_k | Thm 3.6 proof | R4 | VALID WITH FIXES | form from R; support coefficients affine only for k ≥ 2 |
| Thm C(c), (d) | infinite-order contact; analytic case | Thm 3.6 | R4 | VALID WITH FIXES (M2) | positive-curvature hypothesis dropped (R) |
| Thm C(e) | Radon meridians | Prop. 3.8 | R5 | VALID | R's proof adopted |
| Rem. 3.13 | why the method stops | Rem. 3.7; "Why only n = 4" | — | no claim | item (2) is a formal count, stated as such |
| Prop. D, §4 | second-order expansion of Ψ | Prop. 2.7 | R6 | VALID WITH FIXES (M4) | **[formal]**; new as far as we can tell |
| Conj. S, §4 | Santaló monotonicity of I; consequences | Conj. S | — | correctly labelled; M5 | conjecture |
| Rem. 4.1 | (a) BP8 regularity, (b) BP5 + BP8, (c) K and K° both BP5 | Prop. 2.1, 2.2, Cor. 2.3, 2.4 | R2 | VALID; Mo3 | known in substance; no progress on BP8 |
| §5.1–5.4 | model, iteration, least squares, volume product | §4 | — | VALID WITH FIXES (M6) | **[numerical]** |
| §5.5 | Banach–Mazur distance | Prop. 2.6 | — | VALID as labelled; Mo1 | **[numerical]**; question from [KYZ11] |
| §5.6 | checks of the proofs | — | R1, R3, R4, R6 scripts | hostile scripts | **[numerical]** / exact computer algebra |
| Lemma F, §6 | flat perturbations in R⁴ | Lemma F (§6) | — | — | **open**; linearized version from C §3, checked by the hostile |
| §7 | computations | — | — | — | file list |

## Hostile fixes (`audit_hostile_A.md`)

Line numbers refer to `main.tex` (546 lines).

| fix | item | where applied |
|---|---|---|
| S1 | polytopes known for all n ≥ 3: Campi (n = 3), Zhang (n ≥ 4) | abstract (l. 50); §1.2 (l. 84); §1.4 (l. 152); Cor. 2.7(a) (l. 217); bib Cam99 |
| S2 | double cones known [MM12, Thm 8]; cylinders known in substance (Brunn) | abstract; §1.2 (l. 84); §1.4 (l. 152); Cor. 2.7(b), (c) (ll. 218–219); Rem. 2.8 (l. 230), with [MM12, Theorem 3] and [MM12, inequality (3)] |
| S3 | strict convexity for all n ≥ 4 via Thm A + [AK15, Thm 1]; "equator not a ridge" known in substance | abstract; §1.2 (l. 86); Thm B (l. 114); §1.4 (ll. 152, 154); §3.2 (l. 324); §6 "Dimension three" (l. 472) |
| Mo1 | Banach–Mazur question from [KYZ11], with their Thm 5 | §1.4 (l. 152); §5.5 (l. 459) |
| Mo2 | elementary proof of C¹ ⇒ strictly convex | Cor. 2.9 proof (l. 238) |
| Mo3 | Cor. 2.4 of C known in substance (the MSY Cor. 1.2 step) | Rem. 4.1(c) (l. 438), with "see also [Gar26, Problem 8.7]" (the hostile read Gar26 in full) |
| M1 | non-exposed faces | Cor. 2.6 proof (l. 211) |
| M2 | possible flat point at the pole | Lemma 3.10 (l. 343); proof of Thm C(b) (l. 364); proof of Thm C(c) uses (a), (b) for positive curvature (l. 367) |
| M3 | face classification for bodies of revolution | Cor. 2.10 proof (l. 248): countably many facets, then rotation invariance |
| M4 | Prop. D is a formal second-order expansion, not local monotonicity | Prop. D tagged [formal], with the explanation after it (ll. 135–144); §4 title |
| M5 | Conjecture S ⇒ MSY only for origin-symmetric convex bodies | §1.3 (l. 148); §4 (l. 435) |
| M6 | c₃ ≈ 0.67 (deficit ratio), not 0.62 (which is the exponent q) | §5.4 (l. 456): 0.670 (octahedron), 0.601, 0.392, 0.282, 0.216 for revolution, q ≤ 0.613 |
| M7 | "one scalar relation"; facets are translates of zonoids; ℓ_{3/2} facet excluded for n = 4 | Rem. 2.11 (l. 256); Thm A (l. 95) and l. 112; Cor. 2.7(d) (l. 220) |

Blind items adopted (all named in §1.4):
- the map φ_t(y) = y − t⟨y,w⟩u in the proof of Lemma 2.2;
- the proofs of Theorem C(a), (b): no smoothness is needed for the expansion in (a), a flat point is allowed in (b), and "twice
  differentiable at a point" replaces C²;
- the positive-curvature hypothesis of C's Theorem 3.6 is redundant;
- the form of the jet recursion (Lemmas 3.11, 3.12) and its exact computer-algebra check (`r4_jets.py`);
- the proof of Theorem C(e);
- the regularity-free Petty theorem [MdP14, Theorem 1.1], and Caffarelli's results in the form stated in [MdP14] (Remark 4.1(a), (b)).

## Writer's checks and corrections

- Re-derived by the writer:
  - Lemma 2.2, Theorem 2.4, Corollaries 2.6, 2.7 (including both ‡ proofs) and 2.10 (including r_F);
  - Lemmas 3.1, 3.5 and 3.8, Theorem C(a)–(e), and Proposition D.
- `writer_checks.py` checks, in closed form:
  - c_n;
  - (3.9) and Theorem C(a) for the ellipse (H·G − ZR³s = 0);
  - the multipliers λ_k;
  - Remark 2.5 and the radius in Corollary 2.10.

  It also extracts every summary number of §§5.2–5.5 from the JSON files.
- The closed form A(θ_t) = (4 − |ε|)√(2 + ε²) of Remark 2.5 also matches exact convex-hull section areas of the cube at
  t = 0, ±0.05, 0.2, −0.3 and 0.5, to about 10⁻¹⁵. This was a one-off check outside the repository, so the paper says "small |t|".
- Lemma 3.11: the support-function Taylor coefficients are affine in a_k only for k ≥ 2, because the k = 1 dependence goes
  through r_e = −1/(2a₁). The lemma is stated that way, and the k = 1 values come from Theorem C(a), (b).
- Numbers in the sources corrected in the paper (§5.4, §5.2):
  - C §4.3 reports "Ψ(IK) > Ψ(K) in all 256 bodies-of-revolution cases; the smallest margin is 7.1·10⁻⁶". The value 7.1·10⁻⁶ is
    the minimum within `santalo_random` only. Over all 256 cases the minimum is **3.8·10⁻⁷**, for the band ε = 2·10⁻⁴, w = 0.08
    in R³ from `lyapunov_test`, whose own deficit is 4.5·10⁻⁷.
  - "271/271" counts the cylinder and the double cone in R³ and R⁴ twice: they appear in both `lyapunov_test` and
    `santalo_random`, with identical values. It also counts the R³ cylinder in both codes. So there are 252 distinct
    bodies-of-revolution cases and **266 distinct pairs of a body and a dimension**; the paper gives both counts.
  - `code_A/README.md` says "every iterate is convex to 10⁻⁸". The stored data show that the discrete test passes after 5 and
    after 40 steps in all 30 runs. At step 0 it fails for seven starting bodies in each dimension, among them the non-convex
    bump. The paper says this.

## Code (`code/`; rerun for this paper)

Every script was rerun single-threaded in `/tmp/bp5-run`. The longest were `r4_jets.py` (about 11 min) and `rev_iterate.py`
(about 10 min). Every output that existed before is byte-identical to the stored one in `code_A/`, `code_hostile_A/` or
`code_blind_A/`, with one exception: `lyapunov_test.json`, where two numbers differ by at most 3.7·10⁻¹⁶ relative. The rerun
copy is the one included. `test_rev.txt` (the printed output of `test_rev.py`) and `writer_checks.txt` are new.

| script (source) | md5 | output (md5) |
|---|---|---|
| `rev_tools.py` (C; module, no output) | `71e8cb8f57bbe1e21e7ca9cb51f3d5b6` | — |
| `test_rev.py` (C) | `1a7092b7f151c38803b78275ae90755c` | `test_rev.json` (`c217b93dc4d491edba123f1546fc4374`), `test_rev.txt` (`cc25351fdffd430ae7ae8b3b7957613f`) |
| `rev_iterate.py` (C) | `ff7b1c77e9c88ada3506d2575ed7d1b0` | `rev_iterate_3_4.txt` (`32b1d06b594cbafad241e240756eaad1`), `rev_iterate_3.0_4.0.json` (`67e254b32fa2bcb5fe71eb3291e69bb4`) |
| `newton_rev.py` (C) | `fe9ed43460cefa7f59072d60d2b4286f` | `newton_rev.txt` (`f3c561fc16fe8426ae8219f8ec27b120`), `newton_rev.json` (`20c095d87b018e3f71d028bb9e056d77`) |
| `lyapunov_test.py` (C) | `a7c1c217bc5644b9dc1c1596a51dc143` | `lyapunov_test.txt` (`b198f2a5a2c3fa40ce0e241ce5fe6275`), `lyapunov_test.json` (`da58934748d9d6d7ae1cf391abb3dd3a`; rerun) |
| `santalo_random.py` (C) | `f219a7ff44f62e4f20a339d47ca2676c` | `santalo_random.txt` (`cf1034cf681c552d1d7ec865dff46c36`), `santalo_random.json` (`6efb6deebacb25e7729143e44d6fc77e`) |
| `santalo_3d.py` (C) | `508bcf6264bda2b298b0c51c94a12b25` | `santalo_3d.txt` (`05d2259d3405f91ba5feece62d797f0c`), `santalo_3d.json` (`4ee9401c2119cf08a5328180924dc194`) |
| `kink_formula_check.py` (hostile) | `acca839e8c92740c7a7e583311262bdf` | `kink_formula_check.txt` (`4acbc1fa768f00bfa3fd4d8d597db6cf`) |
| `jet_recursion_check.py` (hostile) | `60166e2aeaa40e16c826e472916f6b90` | `jet_recursion_check.txt` (`3409d05480657f667a708bd1c5a3ef38`) |
| `deficit_ratio_check.py` (hostile; one line changed: reads the JSON files from its own directory instead of `../code_A/`) | `370301e649e22933248d8a49d871a980` | `deficit_ratio_check.txt` (`75aa22b7a8efc3b9e0ac674f333f9cf6`) |
| `r1_check.py` (blind) | `45bcbcdf91a9f5aeb46f3f80acfad3ab` | `r1_check.txt` (`c7ded3b66948096eea0eb8e4950abee1`) |
| `r3_reduction_check.py` (blind) | `b2ec073332b702fcc1da2e6bbd92bab5` | `r3_reduction_check.txt` (`7c9b0730cf213cf1ac61c9bfe1c24446`) |
| `r4_jets.py` (blind) | `221bd8cee08b602d420b23802d8dbff1` | `r4_jets.txt` (`f44dbd22d8cd7f4d79c8f746f2140b4e`) |
| `r6_check.py` (blind) | `91e45cafded002c9032cb51026f8c79b` | `r6_check.txt` (`e03c7b5098b2b56c34dafdbee5cf71ba`) |
| `writer_checks.py` (this paper) | `4987fd34c26ba3019d02161b18dc4fa0` | `writer_checks.txt` (`8f220b91a5a68038aeff45fe6ad3f3c8`) |

Not copied:
- `code_A/README.md`, superseded by the corrections above;
- `code_A/newton_rev_restart.txt`, which has no script;
- the hostile's rerun directory `code_hostile_A/rerun_A/`.

## Flagged items

1. **Not seen by the writer.** These are cited as quoted or described by the audits or the sources:
   - AK15 (Theorem 1), MM12 (Theorems 3 and 8, inequality (3)), Cam99 (abstract), Zha99, KYZ11 (Theorem 5) and Gar26
     (Problem 8.7);
   - MdP14 (Theorem 1.1 and its use of Caffarelli), Pet85, Caf90a and Caf90b;
   - MSY25: Theorem 1.1 and Corollary 1.2, and the §9.2 quotation, which is taken from `problem.tex`;
   - FNRZ11, Bus49, Lut93, Day47, Bir35, BP56 and ANRY23.

   ANRY21 was read in its arXiv source. The Sch14 locators (Theorem 1.7.2, Corollary 1.7.3) are standard and are used the same way
   in other papers in `paper/`.
2. **KYZ11 arXiv number.** The hostile audit gives arXiv:1006.1546, but `targets/intersection-twisted/audit_hostile.md` (l. 418)
   attributes the same number to Koldobsky–Yaskin–Zymonopoulou. The bibitem therefore has no arXiv number.
3. **Least-squares restart not reproduced.** The follow-up computation for the two stalled runs (`code_A/newton_rev_restart.txt`:
   one run reaches the ball after a restart, the other stalls at residual 8.1·10⁻³ and its convex body is iterated to the ball
   by T) has no stored script. It was not rerun and is not included; §5.3 says so.
4. **Source numbers corrected:** the smallest margin (3.8·10⁻⁷, not 7.1·10⁻⁶), the 266 distinct cases among the 271, and the
   convexity test at step 0 (details above).
5. **Hostile S3, wrong parenthetical (not used).** The hostile writes that in R³, I(cylinder) "has a cylindrical equatorial band",
   citing the closed form 1/cos α.
   - That closed form holds for normals within π/4 of the axis, so it describes a **polar facet** of I(cylinder).
   - Near the equator, A(α) sin α < 4 = A(π/2) for α < π/2, so there is no band.
   - The paper does not repeat the claim. The n = 3 case is open either way.
6. **‡ items** (written for the paper; checked by the writer only): the proofs of Corollary 2.7(b) (double cones: the face
   [p, b]) and 2.7(c) (oblique cylinders: the face b + [−v, v]) via Theorem A. Both statements are also known (S2).
7. **Numerical only:**
   - Conjecture S in 271 cases (266 distinct);
   - the iteration and least-squares searches find only the ball;
   - the Banach–Mazur counterexample near the ball (§5.5);
   - c₃ ≈ 0.67 and the other deficit ratios.
8. **Formal only:**
   - Proposition D;
   - the n ↓ 2 limit after (3.3);
   - Remark 3.13(2), a count that is not written out.
9. **Open:**
   - Lemma F;
   - n = 3 (a polar disc with an equatorial ridge);
   - curvature for n ≥ 5;
   - odd n and n ≥ 6;
   - strict convexity and C¹ regularity of general solutions;
   - Conjecture S and its quantitative form;
   - the fifth problem itself.

## Page count

14 pages (`main.pdf`, md5 `f3bec709d01d1fe8ac8ea54cc48ab7b6`; `main.tex` md5 `acb3b45dc8d9e1ca294b4bb3d2bbfc88`).
