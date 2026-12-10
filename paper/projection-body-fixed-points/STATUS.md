# STATUS — paper/projection-body-fixed-points

## Version 2

Status: **VERSION 2, written 2026-12-10 (02:57–03:40 UTC), not yet audited.** Paper 94.

- `main.tex` md5 `aec7a7849665ad031c7edced2b862d2d`, `main.pdf` md5 `271f9130d81bdc95104e984ca43233fc`, **28 pp.** (version 1: 15 pp.). `main.tex` has 1108 lines.
- Title: *Fixed points of the projection body operator in ℝ³: prisms, mixed configurations, bodies of revolution and a scalar equation*.
  Choice: the version-1 title is kept and minimally extended. "Mixed configurations" now covers a theorem (the exclusion of type
  𝒞ₙ) instead of an open lemma, and "and a scalar equation" names the main new object of §6. The running head
  ("Fixed points of the projection body operator") and `pdftitle` are updated to match.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are unchanged.
  The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." No other company names, AI products or
  tools, e-mail addresses or affiliations appear in `main.tex`, `code/` or this file. A case-insensitive search of `main.tex`,
  `code/` and `STATUS.md` found the two names only in the acknowledgment and in its quotation here. The n ≥ 4 preprint is cited
  only by its title and date.
- Not committed: the writer ran no git commands that write. Nothing under `targets/`, and neither version-1 audit file
  (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`), was edited. The version-1 files in `code/` are unchanged (no git diff).
- Verdict followed: `targets/projection-body-fixed-points/AUDIT.md` (second pass). **The problem is still not solved.** Version 2
  adds Theorems E, F, G and the exclusion of 𝒞ₙ, and Lemma S and Lemma M (now 𝒫ₙ only) stay open.

### Sources read (md5)

| source | md5 | use |
|---|---|---|
| `targets/ROLES.md` | `29591905c29f7e8ce274ec770f358e29` | writing rules (neutral wording for unrefereed preprints, no third-party sources saved) |
| `targets/projection-body-fixed-points/AUDIT.md` | `9c4b1ed5f7b4d8471f09339d60bbdb9a` | coordinator's second-pass verdict: what v2 must contain, labels |
| `targets/projection-body-fixed-points/NOTE.md` | `3d418da22fd583a31179e8cb45596e45` | problem statement and literature |
| `targets/projection-body-fixed-points/constructor_B.md` | `d1357f5d60a9ce5dc3b9218be7fd2abf` | second write-up: all new results |
| `targets/projection-body-fixed-points/audit_hostile_B.md` | `62ffee1ef515b9beec819419505482c1` | second hostile audit, findings H1–H16 and novelty labels (§6.2) |
| `targets/projection-body-fixed-points/blind_reconstruction_B.md` | `112df3c6ea4afb90642bd8e19d86e77b` | second blind reconstruction: proofs adopted (Thm 4.10, Prop 4.13 identity), S₄ |
| `targets/projection-body-fixed-points/blind_statements_B.md` | `5922403d3d0ee54b4603c5027455ef9d` | statements given to the blind pass |
| `targets/projection-body-fixed-points/constructor_A.md` | `646f15fc0b459a4514bd182646370220` | original write-up (unchanged since v1) |
| `targets/projection-body-fixed-points/code_B/README.md` | `4111268c10712b54ce4a4c4c842c1ddc` | index of the second write-up's scripts |
| `paper/projection-body-fixed-points/AUDIT_paper_1.md` | `3b710cfb026f3e63d3c65ca71316fdd7` | v1 paper audit 1; all its fixes kept |
| `paper/projection-body-fixed-points/AUDIT_paper_2.md` | `3979d92e06cdab9fdcd66eb728982a38` | v1 paper audit 2; all its fixes kept |
| `paper/projection-body-fixed-points/STATUS.md` (v1) | `a1eb5d548eb0baf9c03470e2a3e6dd02` | v1 record, kept below |
| `paper/projection-body-fixed-points/main.tex` (v1) | `5551037452e18bcca0cd0db5039bd6e1` | edited in place |
| `paper/projection-body-fixed-points/main.pdf` (v1) | `f791835ed3fde7cadfbf6013cde389e3` | replaced |
| `targets/projection-body-fixed-points/code_B/`, `code_hostile_B/`, `code_blind_B/` | per file (copies in `code/`) | scripts and outputs copied into `code/` |

All version-1 audit fixes (audit 1 F1–F6, audit 2 F1–F8, and the optional suggestions applied in v1) were checked to be present
after the edits (e.g. "nonzero zonoid", "pass through one common atom", [Sch14, pp. 570–571] twice, "≈ 2.128 [numerical]",
[OMS21] wording, "Only local results are known [SZ17, Iva18]", Basterfield–Kelly, the directional-derivative proof of Lemma 2.3,
the timing-line exception). No third-party paper source was saved in the repository.

### Changes from version 1

| part | version 1 | version 2 |
|---|---|---|
| title, `pdftitle` | "…: prisms, mixed configurations and bodies of revolution" | "…: prisms, mixed configurations, bodies of revolution and a scalar equation" |
| abstract | Theorems A–D | rewritten: 𝒞ₙ excluded (only the near-pencil 𝒫ₙ remains, with area conditions); scalar equation ψ(1−s) = U(s)W(s); L^p regularity; polynomial, monotone and near-ball cases; ∫log f ≤ 0; sign-changing solutions |
| §1.2 | Ivaki cited in general terms; Chen–Feng–Li–Xi–Xu only through [Gar26] | Ivaki's local uniqueness theorem stated exactly [Iva18, Theorem in §1, proved as Theorem 4.3]; [CFLXX26] cited directly; the n ≥ 4 preprint by title and date; "2026 preprints which, as far as we know, have not been refereed; no result of this paper depends on them" |
| Theorem A(iii) | types 𝒞ₙ (n ≥ 2) or 𝒫ₙ (n ≥ 3) | type 𝒫ₙ (n ≥ 3) only; 𝒞ₙ and n = 1 excluded by Thm 4.10 / Cor 4.11 |
| §1.4 | — | new paragraph "Zonoids of revolution with a density": (1.4), Theorems E, F, G, pointer to Lemma S* |
| §1.5 | v1 credits and verification | + label sentence ([failed], [conditional], [open]); "Results added in this version" (what each pass verified, the fixes); "Novelty of the added results" (hostile labels); markers † (one pass) and ‡ (this paper only) |
| §4.2, Rem 4.5 | — | Thm 4.4(iii) defines 𝒞ₙ, 𝒫ₙ in the statement; Rem 4.5 points to Thm 4.10 and Prop 4.13 |
| §4.5 (new) | — | Thm 4.10 (face criterion; blind reconstruction's proof †), Cor 4.11 (n = 1 and 𝒞ₙ excluded), Rem 4.12 (relation to Thm B; the coordinate proof checked by the hostile audit) |
| §4.6 (new) | — | Prop 4.13 (𝒫ₙ necessary conditions σ_m > t_m, σ_m|C_m| < t_m|I_p+I_q|, |C_m| < |I_p+I_q|; strictness ‡) |
| §4.7 | proof of Thm A with Lemma M | proof of Thm A via Cor 4.11 |
| §5.2 | kernel k(ψ, θ) | renamed k(η, θ) (ψ is now the density); pointer to §6 |
| §6 (new) | — | Zonoids of revolution with a density: reduction (6.1), curvature tensor (6.2, 6.3), Jensen (6.4 = Thm G), Rem 6.5, radii (6.6), scalar equation (6.7), forms (6.8), L¹ lemma (6.9), regularity (6.10, Rem 6.12), near ball (6.13, Rem 6.14 Banach–Mazur ‡), monotone (6.15), polynomials and jets (6.17–6.19), proofs of E/F/G, failed and conditional routes (§6.9) |
| §7.4, §7.5 (new) | — | numerics of the scalar equation (spectrum, Table 1 searches, Table 2 solutions S₁–S₄, the replacement example) and of the mixed configurations |
| §8 | Lemma S; Lemma M for 𝒞ₙ and 𝒫ₙ | Lemma S with "What is proved, and what is missing" and the reduction to Lemma S* or to a monotone running mean; new Lemma S* (open); Lemma M for 𝒫ₙ only |
| §9 | v1 scripts | + 77 new files with origins, rerun report, path edits |
| bibliography | 24 items | 29 items: + CFLXX26, FBF15, GW92, SKM93, Wei76 |
| preamble | — | `lemmaSs`, `\onepass` (†), `\failed`, `\conditional`, `\open`, `\cE`, `\cF`, `\cT`, `\cI`, `\Hs`; keywords + "curvature function, Funk transform" |

Numbering in the paper (for the auditors): §4.5 Thm 4.10, Cor 4.11, Rem 4.12; §4.6 Prop 4.13; §6.1 Prop 6.1; §6.2 Lemma 6.2,
Cor 6.3, Thm 6.4, Rem 6.5; §6.3 Prop 6.6, Thm 6.7, Prop 6.8, Lemma 6.9; §6.4 Thm 6.10, (6.11), Rem 6.12; §6.5 Cor 6.13, Rem 6.14;
§6.6 Thm 6.15, (6.16); §6.7 Thm 6.17, Prop 6.18, Cor 6.19; §6.8 proofs of E, F, G; §6.9 failed routes; §7.4 Tables 1 and 2; §7.5.
Correspondence with `constructor_B.md`: its Prop 1.1 → 6.1, Lemma 2.1 → 6.2, Cor 2.2 → 6.3, Thm 2.3 → 6.4, Rem 2.4 → 6.5,
Prop 3.1 → 6.6, Thm 3.2 → 6.7, Prop 3.3 → 6.8, Thm 4.1 → 6.10, Cor 4.2 → 6.13, Rem 4.3 → 6.14, Thm 5.1 → 6.15,
Cor 5.2 → Thm F(b), Thm 6.1 → 6.17, Prop 6.2 → 6.18, Cor 6.3 → 6.19, Thm 9.1 → 4.10, Cor 9.2 → 4.11, Prop 9.3 → 4.13.

### Fixes applied from the second hostile audit (H1–H16)

| finding | fix | where |
|---|---|---|
| H1 (moderate): the optimized Jensen-pair certificate fails off its grid | replaced by the hostile's example (step of height 15, w = 10⁻³, ε = 0.1; margins ≥ 4.1 and ≥ 4.7·10³ at 46000 points); the pole conditions ℓ(1) = 2ℓ(0), ℓ′(1) = −ℓ′(0) and the band for ℓ″(1) stated; old profile kept only as a record | §7.4 last paragraph; §6.9 "two pointwise inequalities"; §9 |
| H2: saddle numbers | exact coefficients −3/20, 1/576, −3/1024 with λ₂ = π/2, λ₄ = −π/12, λ₆ = π/32; "with multipliers computed by quadrature the agreement is 10⁻⁴ relative" | §6.9 |
| H3: digits, decay rate, sign of W | corrected ∫ψ (0.84104628, 0.62822424), S₃ values, ρ ≈ 2.3 (2.26–2.39), Newton table "17 to S₁, 2 to a spurious solution (changes by 86)"; "only U changes sign; 2πW < 0 throughout for S₂, S₃" | §7.4, Tables 1, 2 |
| H4: Lemma M numerics reporting | both test bodies reported; the independent n = 3 non-round check with sensitivity tests (10⁻² to 0.7, 2.7 to 5.3) | §7.5 |
| H5: converse of Cor 2.2 needs C²; attribution | converse stated with h_K ∈ C²; "the determinant form is due to Weil [Wei76], as recalled in [SZ17, §2]" | Cor 6.3 and the sentence after it |
| H6: "mean width equals surface area" | "∫h_K dH² = ∫f dH² = S(K)"; Chen et al. mentioned neutrally for all bodies in ℝ³, conditional | Rem 6.5(a), (b) |
| H7: test functions do not see the equator | "determine an even zonal measure charging no equator, which is the case here by strict convexity" | proof of Prop 6.8(d) |
| H8: (E′) for non-continuous densities | the hostile's lemma stated once as Lemma 6.9 (with the automatic integrability remark) and used in Thm E(ii), Thm 6.15 via Thm F, Cor 6.13 and §6.8 | Lemma 6.9 |
| H9: "triangular bijection" | "for each J ≥ 1 … with a₀ fixed … at order 0, ψ(1) = ψ(0)²" | Prop 6.18 |
| H10: labels of Cor 4.2 and Rem 4.3 | Hausdorff form is the theorem (Cor 6.13); the Banach–Mazur form is Rem 6.14, completed with the two missing steps, marked ‡, and the paper says it is a remark because the completion is unchecked; SZ17 remark located (after their Thm 1.3) | Cor 6.13, Rem 6.14 |
| H11: citations | Ivaki = [Iva18] (Mathematika 2018) only, and only for the local uniqueness theorem (stated exactly); Petty [Pet71] for the conjecture; P(ΠK) ≤ P(K) is Schneider's | §1.2, §6.9 dynamics, Cor 6.13 |
| H12: split novelty labels | known / known in substance / new as in the hostile's §6.2 table | §1.5 "Novelty of the added results"; sentences after Lemma 6.2, Cor 6.3, Prop 6.6, Prop 6.8 |
| H13: preprints | [CFLXX26] cited directly (MathSciDoc 2608.23001, doi 10.5281/zenodo.21828435); the n ≥ 4 preprint by title and date, "not refereed", organization not named; no result depends on them | §1.2, Rem 6.5(b), bibliography |
| H14: finite ω-limit lemma | "a finite ω-limit set of a continuous map on a compact metric space is a single periodic orbit, here consisting of fixed points, hence one point" | §6.9 dynamics |
| H15: range of α₀ | α₀ ∈ (0, 3/4) | Rem 6.5(c), §8 after Lemma S* |
| H16: factors and class qualifiers | shadow = 2π × flux for K̂ = K/2π with ΠK̂ = πK̂ (factor 2π² for K, Lemma 6.9); class "zonoids of revolution with a density"; Thm F with "absolutely continuous generating measure", ∫ψt^{−1/2} < ∞ | Prop 6.8(d), Lemma 6.9, Thm F |

From the second blind reconstruction: the proof of Thm 4.10 (coordinate-free comparison at a planar face) and the identity of
Prop 4.13 are taken from it (†); its fourth sign-changing solution S₄ is included (†); its 40-digit values of S₁–S₃, its search
counts, condition number 15.7 and spectrum check to degree 20 are reported in §7.4; its proof of Thm 6.7 through a
Blaschke–Petkantschin formula is mentioned after Thm 6.7.

Coordinator's items (`AUDIT.md`) not covered by a single H-finding: Theorem A(iii) now only 𝒫ₙ, Lemma M only 𝒫ₙ (§§1.4, 8);
Lemma S* with the alternative α₀ ∈ (0, 3/4) (§8); Lemma S in §8 states the reduction to Lemma S* or to the monotone running mean;
conditional statements labelled [conditional] (Rem 6.5(b), §6.9 dynamics, §8); P(ΠK) ≤ P(K) credited to Schneider (§1.1, §6.9).

### Writer's own checks (not a separate pass)

- Re-derived by hand: the identity in the proof of Prop 4.13 (all terms), Step 4 of Thm 4.10, Prop 6.1, Thm 6.4 (including the
  bound 8π log(c/π)), the constants in Rem 6.5, Prop 6.6, Prop 6.8(a), (b), (d), Lemma 6.9, the jet identities and the numbers
  b_k = C_k/4^k, the three saddle coefficients from the closed formula, the pole conditions of §6.9, the ellipsoid check ψ_E, and the
  Banach–Mazur argument of Rem 6.14.
- `code/writer_checks_v2.py` recomputes, from the stored solutions, ∫ψ, the zeros, the minima, the signs of U and W and the
  residual of (E) for S₁–S₄, the exact saddle coefficients (fractions) and b_k.

### Code

All files are in `code/`; 77 files were added (110 in total, 624 KB; the largest file is 58 KB, so every file is under 1 MB; no large
.npy/.npz files). Path edits: one line each in `scalar_eq.py`, `bernstein_rho.py`, `jensen_pair_check.py`, `saddle_exact.py`
(input/output paths only). Rerun: from a copy in `/tmp/pbfp-v2-run/code`, two queues in parallel, each job single-threaded
(`OMP/OPENBLAS/MKL_NUM_THREADS=1`) under `nice -n 10` and `timeout 900`. Wall time about 2 min (queue A) and 7 min (queue B).
Nothing was skipped. Times below are from the scripts' own timing lines or the output file times (the shell timer printed 0.0 s
because `bc` is not installed).

| file(s) | origin | used in | rerun | time |
|---|---|---|---|---|
| `scalar_eq.py` → `.json` | second write-up | §6.3 checks, §9 | identical | seconds |
| `newton_search.py 40 200` → `newton_search_n40.json` | second write-up | §7.4 spectrum, Table 1 | identical except timing field | ~1 s |
| `positive_search.py 40 400` → `.json` | second write-up | Table 1 | identical | seconds |
| `signed_solution.py` → `.json` | second write-up | Table 1 (deflated Newton) | diagnostics differ ≤ 10⁻¹³ | seconds |
| `second_signed.py`, `jets_check.py` → `.json` | second write-up | §7.4 | identical | seconds |
| `saddle_check.py` → `.json` | second write-up | §6.9 | identical | seconds |
| `jensen_pair.py` → `.json` | second write-up | record only (§9) | **not reproduced** (SLSQP path); its profile fails off grid; no number used | ~54 s |
| `lemma_m_algebra.py`, `lemma_m_check.py` (NTH = 4·10⁴, 1.6·10⁵, 6.4·10⁵) → `.json` | second write-up | §7.5 | identical (stored file is the 6.4·10⁵ run) | ~40 s total |
| `scalar_eq_independent.py`, `signed_solutions_independent.py`, `positive_search_independent.py`, `bernstein_rho.py`, `lemma_m_independent.py` → `.json` | hostile audit | §6.3, §7.4, §7.5 | identical | seconds each |
| `saddle_exact.py` → `.json` | hostile audit | §6.9 | identical | seconds |
| `jensen_pair_check.py` → `.json` | hostile audit | §7.4 (old profile fails) | identical | ~29 s |
| `jensen_pair_bump.py` → `.json` | hostile audit | §7.4 example | identical | ~24 s |
| `r1_checks.py`, `r2_r6_checks.py`, module `revzon.py` → `.txt` | blind reconstruction | §6 checks | identical | seconds |
| `r4_spectrum.py` → `.txt` | blind reconstruction | §7.4 | identical | seconds |
| module `r8_solver.py`; `r8_search.py` (N = 32/60 starts; 48/3000; 64/2000) → `.txt`, `.npz`, `.npy` | blind reconstruction | Table 1, Table 2 | identical except timing lines; `.npz`/`.npy` identical | 108 s and 80 s for the large runs |
| `r8_search_osc.py`, `r8_refine.py` → `r8_search_osc_*.txt`, `r8_refine_*.txt`, `.npz`, `.npy` | blind reconstruction | S₄, Table 2 | identical except timing lines; `r8_refine_N32_seed0.txt` differs ≤ 10⁻¹³ | seconds |
| `r8_positive_lm.py` (4 runs) → `.txt` | blind reconstruction | Table 1 | identical except timing and a warning path | 15–52 s |
| `r8_highprec.py`, `r8_hp_features.py`, `r8_hp_jets.py`, `r8_check_trap.py` → `.txt` | blind reconstruction | §7.4 (40-digit values, jets, residuals) | identical | ~25 s each for `r8_highprec` |
| `writer_checks_v2.py` → `writer_checks_v2.json` | this paper | §7.4 (S₄ integral, signs, residuals), §6.9 | run once for this paper | seconds |
| v1 files (33) | v1 | §§7.1–7.3 | unchanged; not rerun for v2 (rerun for v1) | — |

### Build report

- Fresh directory `/tmp/pbfp-v2-final2`; four passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`, each rc = 0;
  only `main.pdf` copied back.
- 0 errors; 0 undefined references or citations; 0 multiply defined labels; no "??" in the PDF text; **0 overfull boxes**;
  7 underfull boxes, all in the itemized file list of §9 (long typewriter file names; cosmetic).
- 28 pages. PDF metadata: Title as above, Author "Curated by Paata Ivanisvili", Creator and Producer empty.

### Items for the paper auditors to check specially

1. **‡ (written for this paper, checked by neither pass):** the strictness β > 0 in Prop 4.13 (atom of ΠK₁ at the pole of L₀
   projecting onto ℝRq); the Banach–Mazur completion in Rem 6.14 (John-ellipsoid normalization within the class, continuity of
   Π); the S₄ values of ∫ψ and the signs of U, W (`writer_checks_v2.json`).
2. **† (one pass only):** Thm 4.10's proof (blind reconstruction's; the hostile audit checked the coordinate version, Rem 4.12);
   the Prop 4.13 identity (blind) — the second write-up's coordinate form was checked by the hostile audit; Prop 6.1; Rem 6.5;
   Prop 6.8(c); Lemma 6.9 (supplied by the hostile audit); Rem 6.12; the remark after Thm 6.15; §6.9 saddle, dynamics and
   pointwise-inequality paragraphs; S₄ (blind only); the §7.4 replacement example (hostile only).
3. **Proof details worth a second look:** Thm 6.10 Steps 2–4 (Hardy–Littlewood in Hölder classes after the cutoff, and the
   ladder C^{k,1/4} → C^{k,3/4} → C^{k+1,1/4}); Cor 6.13's use of Ivaki's theorem (C²-smallness from ‖ψ − 1‖_∞ via Lemma 6.2);
   the §8 explanation of why Prop 4.13 gives only necessary conditions; the rewritten "Contraction" paragraph of §6.9 (neutral
   eigenvalue −1 of the normalized map).
4. **Locators and bibliographic data:** [GW92] (written from memory); [CFLXX26] (title, date, MathSciDoc number and DOI from
   the audits, not seen by the writer); [Iva18, Theorem in §1, proved as Theorem 4.3]; [Sch14] Ch. 7 (W₂² ≥ W₁W₃), Ch. 10 (affine
   isoperimetric inequality), §§2.5, 4.2 (density of S_K), Thm 8.1.1 (Minkowski uniqueness); [SKM93, §3.1]; [MS26] representation
   (16) and radii α_g, α_g + tα_g′; [SZ17, §2] and the remark after their Thm 1.3; [MSY25, Appendix A]; [FBF15].
5. **Numbers:** the S₄ minimum −14.3228 at t ≈ 0.9872 (20001-point evaluation; the blind's N = 96 search line printed −14.3135
   before refinement); the zeros in Table 2 are rounded (S₃ to 8, S₄ to 6 decimals) to fit the page.
6. **Not reproduced:** `jensen_pair.py` (optimizer); the paper quotes nothing from it and says so (§9).
7. **Title change** (above) and the abstract's length.

## Version 1 record (kept unchanged below)

Status: **FINAL (version 1, revision 1; 2026-12-09 16:14 PT). Passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES → confirmation PASS (sections "Confirmation round (revision 1)").** Paper 94.

Earlier status: Version 1, revision 1 (2026-12-10, 00:10 UTC): every required fix of both paper audits applied; awaiting confirmation. `main.tex` md5 5551037452e18bcca0cd0db5039bd6e1, `main.pdf` md5 f791835ed3fde7cadfbf6013cde389e3, **15 pp.**
Audit 1 (`AUDIT_paper_1.md`, F1–F6) and audit 2 (`AUDIT_paper_2.md`, F1–F8) both returned PASS WITH FIXES on version 1.
History: Version 1: draft (2026-12-09, 23:25 UTC; `main.tex` md5 66084da6eb492b5094b649f8f61f7381, `main.pdf` md5
f38137b70fe1b876e9b4779a9a6a8924, 15 pp.). Not committed: the writer ran no git commands that write, and did not edit the audit
files or `code_audit1/`, `code_audit2/`.

- Title: *Fixed points of the projection body operator in R³: prisms, mixed configurations and bodies of revolution*
- Problem: N108, fixed points of the projection body operator ([FNRZ11, §1]; [FNRZ10, §1]), read as (FP) ΠK = TK and
  (P2) Π²K = cK. **The problem is not solved** (verdict PARTIAL (modest) in `AUDIT.md`). The paper proves the following.
  - Theorem A: the structure in R³ when the generating measure has finitely many atoms. K is strictly convex, a prism, or of
    mixed type 𝒞ₙ (n ≥ 2; the other circles pass through a common atom) or 𝒫ₙ (n ≥ 3).
  - Theorem B: no Z+C, Z+I or Z+C+I solves (P2).
  - Theorem C: a body of revolution is a cylinder or strictly convex, with normal form T = diag(aU, b).
  - Proposition D: the cylinder linearization L has √2 ≤ r(L) ≤ π/2.

  Credited: Weil's theorem is known. Known in substance: (FP) ⇒ (P2), the product formula and family, and the matroid proof of
  Weil's theorem. Open (§7): Lemma S, Lemma M, infinitely many atoms, the converse (P2) ⇒ (FP), and the classification
  (Conjecture 1.3).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`, both unchanged.
  The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." There are no affiliations, addresses or
  e-mail addresses.

## Revision 1: fixes from the paper audits

Line numbers refer to the revised `main.tex`. "As written" means the auditor's replacement text was used verbatim.

| audit | item | location | done |
|---|---|---|---|
| 1 | F1: abstract, "zonoid" → "nonzero zonoid" (Z = {0} gives a prism, which solves (P2)) | l. 60, abstract | yes, as written |
| 1 | F2(a): Theorem A (𝒞ₙ), "pass through one common atom" | l. 115, Theorem A | yes, as written |
| 1 | F2(b): proof of Thm 4.4, z_*^⊥ = TL ∈ T𝓛_c(μ) = 𝓛_c(ν) = {z^⊥ : z ∈ 𝒜(μ)}, so z_* is an atom | l. 370, proof of Thm 4.4 | yes, as written; checked (see below) |
| 1 | F3: Prop. D, "Numerically r(L) = √2" moved out of the statement and labelled [numerical]; upper bound not proved | l. 136, after Prop. D | yes, as written |
| 1 + 2 | audit 1 F4 = audit 2 F7: max L*²1 ≈ 2.128 > 2 labelled [numerical] | l. 515, §5.3 | yes, merged: audit 2's text (≈ and the label). Audit 1's extra word "numerically" is dropped as redundant with the label |
| 1 (+ 2) | audit 1 F5 = audit 2 S1: "in our numerical experiments only ellipsoids were found … [numerical]" | l. 131, §1.4 | yes, as written |
| 1 | F6(a): "known or known in substance" | l. 139, §1.5 | yes, as written |
| 1 | F6(b): "Theorem 3.7 is known: it is Weil's theorem … Its matroid proof is known in substance: …" | l. 139, §1.5 | yes, as written |
| 2 | F1: [OMS21] near the ball: balls in place of ellipsoids, valuations intertwining rigid motions, Π not covered [OMS21, §1] | l. 92, §1.2 | yes, as written |
| 2 | F2: §7, "Only local results are known [SZ17, Iva18]; for other Minkowski valuations see [OMS21]" | l. 558, §7 | yes, as written |
| 2 | F3: Weil bodies are only the products whose factors are segments and centrally symmetric planar convex bodies | l. 139, §1.5 | yes, as written |
| 2 | F4: Basterfield–Kelly for incidence spaces | l. 289, §3.3 fact (i) | yes, as written (supersedes audit 1 S3) |
| 2 | F5: Gar06 dropped from the list of searched sources | l. 141, §1.5 | yes, as written. Gar06 is still cited for Chapter 4 and Problem 4.4 |
| 2 | F6: proof of Lemma 2.3, directional-derivative argument replaces "by approximation" | l. 175, proof of Lemma 2.3 | yes, as written; checked (see below) |
| 2 | F8: §8, exactness claim now excepts the timing line of `test_rev.txt` | l. 561, §8 | yes, as written. The file was not regenerated, because `test_rev.py` prints a wall-clock time that changes on every run |

Checks of the two fixes that touch proofs:
- **Audit 1 F2(b).** In the case μ_d ≠ 0 the proof has already shown R(μ) = 𝓛_c(μ) and 𝓛_c(ν) = {z^⊥ : z ∈ 𝒜(μ)}, the latter
  by Lemma 4.2(2). The atoms T𝒜(μ) of ν lie on the great circle TL. So TL = z_*^⊥ ∈ T𝓛_c(μ) = 𝓛_c(T⋆μ) (Lemma 4.3), and z_*
  is an atom. Remark 4.5 still holds for the sharpened type: the common atom of ν is the pole of L. Lemma M now refers to the
  sharpened (𝒞ₙ), which suffices together with Theorem A.
- **Audit 2 F6.** The difference quotients (|⟨u+tx,v⟩| − |⟨u,v⟩|)/t are bounded by |⟨x,v⟩| ≤ |x|, which is integrable for finite
  μ. Their limits are sgn⟨u,v⟩⟨x,v⟩ off u^⊥ and |⟨x,v⟩| on u^⊥. Dominated convergence then gives
  h′(u;x) = ⟨x,x_u⟩ + h_{Z(μ|u^⊥)}(x), and [Sch14, Thm 1.7.2] (h_{F(K,u)} = h′_K(u;·)) gives the face.

Optional suggestions applied:
- Audit 1 S5 = audit 2 S2: [Sch14, pp. 570–571] at both places (ll. 87, 225).
- Audit 1 S11 = audit 2 S5: [numerical] added in Remark 3.8 (l. 307).
- Audit 1 S8: the title of §3 is now "Known results and results known in substance", with the matching sentence in §1.6
  (ll. 216, 146). This keeps the title consistent with F6.

Optional suggestions not applied:
- Audit 1: S1, S2 (the CFLXX26 bibitem was not verified by the writer), S3 (superseded by audit 2 F4), S4, S6, S7, S9, S10, S12
  and S13.
- Audit 2: S3, S4, S6, S7, S8 and S9.

## Sources (md5)

| source | md5 | use |
|---|---|---|
| `paper/projection-body-fixed-points/AUDIT_paper_1.md` | `92842710cbc23d3c9d171f0d0e0b4eba` | paper audit 1 (commit 9d00c21e); fixes F1–F6 |
| `paper/projection-body-fixed-points/AUDIT_paper_2.md` | `fa421e61d67e6cf4330b7ae463122626` | paper audit 2 (commit 9d00c21e); fixes F1–F8 |
| `targets/projection-body-fixed-points/AUDIT.md` | `c98f0dd2b321b68b6fa7abe9d7497879` | coordinator's verdict: scope, tags, list of fixes |
| `targets/projection-body-fixed-points/NOTE.md` | `7030ddaad33aea4c48afe6b67c45facb` | problem statement, readings (FP)/(P2), literature |
| `targets/projection-body-fixed-points/constructor_A.md` | `646f15fc0b459a4514bd182646370220` | original write-up (all results) |
| `targets/projection-body-fixed-points/audit_hostile_A.md` | `edd70fc09cb0d021eec75d13eb2d9d10` | hostile audit; every fix applied (table below) |
| `targets/projection-body-fixed-points/blind_reconstruction_A.md` | `543f787d657c31432d02d78be1c8c726` | blind reconstruction; adopted arguments (below) |
| `targets/projection-body-fixed-points/blind_statements_A.md` | `b7011965b545aed4b8ac9d624a33000a` | statements R1–R7 given to the blind pass |
| `problems/N108-fixed-points-of-the-projection-body-operator/problem.tex` | `9f52c35f73a9b9d544a2bfa8632d8c1b` | problem source |
| `data/src/P068/main.tex` | `2d20cfe074ad76f579cb3e3bc04b370d` | FNRZ10 preprint source (quotation, §1) |
| `data/pdf/P076.txt` | `8dbf2544417ba52286e1eea5fca6b66c` | FNRZ11 published text (quotation, §1; its refs [2],[6],[12] = Gar95, Kol05, Wei71) |
| `paper/central-section-perimeters/main.tex` | `3df6f5019e1f845581e63ec0bb321f58` | house style |
| `paper/bonnesen-sections/main.tex` | `bbd9a1f00c70bd89150ef835094033e5` | house style |
| `code_A/`, `code_hostile_A/`, `code_blind_A/` | per file, see Code | scripts copied into `code/` |

Bibliographic data: Crossref queries for Sar15, Iva18, Gre70, Her73, BK68, Mot51, KM58, Wei71, BL88 and BM90 (`/tmp/crq.py`,
outside the repository).
- FNRZ10, FNRZ11, MSY25, Sch87, SZ17 and Gar95 are as in `paper/intersection-twisted`.
- Gar06, Gar26 and Sch14 are as in `paper/bonnesen-sections`.
- The arXiv numbers of MS26 (NOTE) and OMS21 (hostile m10) come from the sources.
- dBE48, Pet71 and Kol05 were written from memory; both paper audits confirmed them.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `5551037452e18bcca0cd0db5039bd6e1` | amsart, house style, 632 lines |
| `main.pdf` | `f791835ed3fde7cadfbf6013cde389e3` | **15 pages**, 444890 bytes |
| `STATUS.md` | | this file |
| `code/` | see "Code" | 15 Python scripts, 14 text outputs, 4 JSON outputs; no `.out`, no `__pycache__`; unchanged in revision 1 |

- **Build (revision 1).** pdfTeX (TeX Live, Debian), **four passes** in `/tmp/pbfp-build-r1`, each with exit code 0. Only
  `main.pdf` was copied back.
  - No LaTeX warnings, no undefined references or citations, no multiply defined labels.
  - **No overfull boxes** and no underfull boxes.
- **Numbering.** Unchanged from version 1: all 53 labels have the same numbers. Two items moved one page later: Lemma 4.6
  (now p. 9) and Prop. 5.2 (now p. 11).
- **PDF metadata.** Title as above and Author "Curated by Paata Ivanisvili"; Creator, Producer, Subject and Keywords are empty.

## Contents and numbering map

Paper ↔ original write-up (`constructor_A.md`, "C") ↔ blind reconstruction (`blind_reconstruction_A.md`, "R").

| paper | content | C | R | status in paper |
|---|---|---|---|---|
| Conj. 1.3 | C3 / Cd | Conj. C3, Cd (NOTE) | — | conjecture, formulated here |
| Thm A | structure, n = 1 excluded; (𝒞ₙ) with a common atom | Thm 3.3 + Cor. 3.6 | R6 (dual condition (L)), sharpened by R4 | new as far as we can tell |
| Thm B | no Z+C, Z+I, Z+C+I | Thm 3.5 | R4, Lemmas 4.1–4.4 | new; proof = R's face-normal comparison |
| Thm C | revolution: cylinder or strictly convex; normal form | Thm 4.1, §4 normal form | R5 | new |
| Prop. D = Prop. 5.5 | cylinder linearization, √2 ≤ r(L) ≤ π/2 | Prop. 4.2 | R7 (explicit L) | new; r(L) = √2 numerical |
| Lemma 2.3 | faces of zonoids | §0 (Z5) | — | standard; directional-derivative proof (audit 2 F6) |
| Prop. 2.5 | generating measure of ΠZ(μ) in R³ | §0, Lemma 3.1 setup | — | standard computation |
| Lemma 2.6 | rules (a)–(c) for μ∧μ′ | inside Lemma 3.1, Thm 3.5 | inside Lemmas 4.2–4.4 | written for the paper |
| Prop. 3.1 | (FP) ⇒ (P2), c = \|ΠK\|/\|K\| | Prop. 1.5 | R1 | known in substance (m9) |
| Prop. 3.2, Cor. 3.3 | product formula, prisms | Prop. 1.1, Cor. 1.2 | R2 | known in substance |
| Prop. 3.4, Cor. 3.5 | products of solutions, known family | Prop. 1.3, Cor. 1.4 | R2 | known in substance; m1 applied |
| Lemma 3.6, Thm 3.7, Rem. 3.8 | zonotope generators; Weil; R³ case | Lemma 2.1, Thm 2.2 | R3, Lemmas 3.1–3.2 | Weil's theorem known; matroid proof known in substance (S1; audit 1 F6) |
| Def. 4.1, Lemma 4.2 | decomposition; structure of ν | Lemma 3.1 | R6 | m2 applied |
| Lemma 4.3 | T⋆ preserves decomposition, \|A\| = \|R\| | Lemma 3.2 | R6 | |
| Thm 4.4 | structure with n = 1 types | Thm 3.3 | R6 | m5 applied; common atom (audit 1 F2) |
| Rem. 4.5 | self-duality of the mixed types | §3, remark after Thm 3.3 | — | |
| Lemma 4.6 | projection lemma | — | Lemma 4.4 | from R |
| Lemma 4.7 | face lemma (generating-measure form) | Thm 3.5 proof | Lemmas 4.1–4.3 | ‡; verified by both paper audits |
| (4.8), §4.4 | proof of Thm B, Cases A, B, Z+I | Thm 3.5 | R4 (B1)–(B5) | Case B bookkeeping ‡; verified by both paper audits |
| Rem. 4.9 | ball + disc check | — | `revolution_R4_check.py` | numerical |
| Lemma 5.1 | invariant generating measures | Thm 4.1 proof | R5 | |
| Prop. 5.2 | normal form T = diag(aU, b) | §4 normal form | R5 | m6 applied (both steps) |
| (5.3) | reduced equation, kernel k(ψ, θ) | (⋆) of §4 | R5 | |
| (5.4), Prop. 5.5 | L, L*1 bounds, two-cycle | Prop. 4.2 | R7 | m8 applied |
| §6.1–6.3 | numerics | §6 | R3, R7 numerics | numerical; m7 applied |
| Rem. 6.1 | cube first variation | §5 | — | [formal]; M1 applied |
| Lemma S, Lemma M | open | §8 | — | open |

## Hostile fixes (`audit_hostile_A.md`, applied in version 1)

| fix | item | where applied |
|---|---|---|
| S1 | Thm 2.2 proof known in substance: Weil counts facets (Bourgain–Lindenstrauss §1(v)); matroid phrasing is a repackaging | §1.2, §1.5 (reworded in revision 1 per audit 1 F6), Thm 3.7 and its proof |
| M1 | §5 tag "[formal]" only; first-variation sub-claim false for general μ₁ | Rem. 6.1: tag [formal]; E₃ statement given only for μ₁ᶜ carried by E₁∪E₂∪E₃, with the false general claim named |
| m1 | Cor. 1.4: centred factors; (FP)/(P2) classes separately; balls | Cor. 3.5, Prop. 3.4 |
| m2 | Lemma 3.1(2): condition μ(S²∖(U_z∪{±z})) > 0; Fubini for non-rich circles | Lemma 4.2(2) statement and proof |
| m3 | citations: Greene (modular equality), Heron (equality structure), Basterfield–Kelly, Motzkin T_d, Dilworth | §3.3 facts (i), (ii), refs Gre70, Her73, BK68, Mot51 (Dilworth not cited separately; BK68 wording corrected in revision 1 per audit 2 F4) |
| m4 | polytope ⇒ zonotope step | proof of Thm 3.7 |
| m5 | de Bruijn–Erdős: near-pencil **or projective plane**; latter excluded over R | Rem. 3.8, proof of Thm 4.4 |
| m6 | normal form: identity component; O(2)×{±1} ⊂ Sym(K) | proof of Prop. 5.2 |
| m7 | two misreported numbers: ball error ≤ 7·10⁻⁴ (not 3·10⁻⁴); 10 of 13 runs at the floor, three still decreasing | §6.2, with the original numbers named; first polar cell (7.60 vs 2π) mentioned |
| m8 | "no genuine eigenvector" → "nature of the top of the spectrum not settled"; max L*²1 = 2.128 > 2 | after Prop. 5.5 (labelled [numerical] in revision 1), §6.3 |
| m9 | (FP) ⇒ (P2) known in substance | §1.5 |
| m10 | OMS21 is arXiv:2104.11552 | bibliography |
| m11 | (P2) solution = equality case of class reduction = 2-periodic point modulo homotheties | §1.2 |

Blind items adopted:
- the face-normal comparison (Theorem B, hence Theorem C);
- the normal form T = diag(aU, b);
- Theorem B excludes the one-atom configurations (sharpened Theorem A); in revision 1, also the common atom of (𝒞ₙ);
- the explicit operator L, with r(L) = √2 numerically;
- the Greene-modularity route, mentioned in Remark 3.8.

## Code (`code/`; rerun for this paper; unchanged in revision 1)

Reruns in `/tmp/pbfp-run` (`nice -n 10`, 2 threads):
- the JSON outputs are identical to `code_A/` (0 differences);
- the blind `.txt` outputs are identical to `code_blind_A/`;
- the hostile outputs are identical to `code_hostile_A/*.out` except for the `time` lines appended there.

Total run time was about 4.5 minutes; the longest scripts were `R7_two_step_long.py` (88 s) and `R7_operator.py` (79 s).

Both paper audits reran every script (files in `code_audit1/` and `code_audit2/`). Every output reproduced byte for byte except
the first line of `test_rev.txt`, `prep <seconds>`, which is a wall-clock time. §8 now says so (audit 2 F8).

| script (source) | md5 | output (md5) |
|---|---|---|
| `writer_checks.py` (this paper) | `e5e56861c1d51abceff808900dc01a5a` | `writer_checks.txt` (`579839fe03e43bad145333585d9f1e07`) |
| `rev_zonoid.py` (C; module, no output) | `bb0c126df5199007f117c96ba050bea9` | — |
| `test_rev.py` (C) | `0f3608698d4dee66acc8a5304d6094aa` | `test_rev.txt` (`09ddb1a85e0f7ff50f14550832551acf`; line 1 is a timing) |
| `rev_iterate.py` (C) | `156f770813cb19f1f9d82184af35e87f` | `rev_iterate.txt` (`efcff27738fd13a66197c6a5527b8264`), `rev_iterate.json` (`538238cf94ba7ca6cda6688661f12d27`) |
| `rev_newton.py` (C) | `1067278ede69a14a60a7e277f89a61b1` | `rev_newton.txt` (`bf9f972a62362df20a1f0b890ff52f99`), `rev_newton.json` (`76e777df5903c18c31ecef4f9f6ebf23`) |
| `cyl_linear.py` (C) | `4b2b934d73df781dfb17b99e956f51f8` | `cyl_linear.txt` (`9f744a794109b7119a2569df699b6531`), `cyl_linear.json` (`6ae193bcab9c557d8a7ab47388a8460c`) |
| `zonotope_checks.py` (C) | `200b9595bc159273cdc1debc7ebe72e2` | `zonotope_checks.txt` (`d9db863439619050f0af0c9404fed284`), `zonotope_checks.json` (`95cb32b0f51c8f79e2a205db2426b1df`) |
| `zonotope_audit.py` (hostile) | `fd2e7774e854deee53e07d3c40029c15` | `zonotope_audit.txt` (`307623577ca18a2385e3860c027f921e`) |
| `adjoint_L.py` (hostile) | `79d2417091f07f0a741f435cdc07e502` | `adjoint_L.txt` (`258feb40e82f8cf63b4f235c7308a296`) |
| `cyl_linear_rerun.py` (hostile; import path changed from an absolute path to the script's directory) | `ef19850d72c7ecbab5b0035eece6c566` | `cyl_linear_rerun.txt` (`27870b87bc310b51cde4373459a93737`) |
| `blind_zonotope_checks.py` (blind `zonotope_checks.py`, renamed) | `80eacc956ec56e98ce37646d3cd641c8` | `blind_zonotope_checks.txt` (`3e9b9bfcc2e4433367be5f7253ff2c90`) |
| `R7_operator.py` (blind) | `bc642f91b1f2a29af5321cff656b075d` | `R7_operator.txt` (`0998789184fb432e8a1b53d3e656d0a3`) |
| `R7_two_step.py` (blind) | `4cfbd3438135b19f8688cd5a1559fe24` | `R7_two_step.txt` (`f88b0f4a7ce344e5b7a7230b556b0eb0`) |
| `R7_two_step_long.py` (blind) | `bebfac6b834df78831b5594aa27be4d6` | `R7_two_step_long.txt` (`7ad2a704cfb60e4b54f91c486bd5a3d9`) |
| `revolution_R4_check.py` (blind) | `38f6d0bd50306b45d1d5e4dee630c4e6` | `revolution_R4_check.txt` (`ec44950540583e1278a08e53f64db799`) |

`code_A/README.md` (which contains the two misreported numbers) was not copied.

## Flagged items

1. **Not seen by the writer.**
   - Weil's paper [Wei71]. Audit 1 confirmed its bibliographic data and that its reference list contains Mot51 and KM58.
   - The Chen–Feng–Li–Xi–Xu preprint, which audit 1 found to exist. The paper cites it only as reported in [Gar26], without
     a bibitem.
2. **Locators checked by no one against the books.**
   - [Sch14, §1.7], which now carries h_{F(K,u)} = h′_K(u;·) in the proof of Lemma 2.3.
   - [Sch14, §3.5], for the uniqueness of generating measures.
   - [Sch14, pp. 570–571]. MSY25 and Gar26 give this range and SZ17 gives p. 570, as read by the audits.
   - [Gar06, Chapter 4], whose chapter title audit 2 confirmed from the publisher's table of contents.
3. **Resolved by the paper audits.**
   - The dBE48, Pet71 and Kol05 data.
   - Heron's theorem (audit 2).
   - The MSY phrase "very interesting" (audit 2 read MSY25).
   - Problem 4.4 in [Gar26].
   - The two ‡ items, reproved by both audits and checked numerically on zonotopes by both.
   - The numbers produced only by `writer_checks.py` (audit 2).
4. **Numerical only.**
   - r(L) = √2.
   - Only ellipsoids were found among strictly convex bodies of revolution (N = 60, 120).
   - Remark 4.9.
   - max L*²1 ≈ 2.128.
5. **Formal only:** Remark 6.1 (cube).
6. **Open:**
   - Lemma S;
   - Lemma M, for the sharpened (𝒞ₙ) and (𝒫ₙ);
   - fixed points with infinitely many atoms;
   - the converse (P2) ⇒ (FP);
   - the classification.

## Page count

15 pages (`main.pdf`, md5 `f791835ed3fde7cadfbf6013cde389e3`; `main.tex` md5 `5551037452e18bcca0cd0db5039bd6e1`).
