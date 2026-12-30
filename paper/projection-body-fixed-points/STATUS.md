Curated by Paata Ivanisvili

## Version 4.2 (15:10 PT, 29 December 2026): what is still open after a preprint of O. Abas; the paper stays FINAL

Section 8, "What is still open": by an unrefereed preprint of O. Abas (27 December 2026, DOI 10.5281/zenodo.25693580) one question is left for every d ≥ 3, whether every real-analytic solution with positive curvature is an ellipsoid. One new reference. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `8bc70dcdb716eca445fcf4a9a3583670`, `main.pdf` md5 `23d862d58c7f7af68a3407899ae8ecc7`, 41 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes, 3 cosmetic underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `0dec41d61c5003ddd3bd109803881e84`, `main.pdf` md5 `325d76007d7e36848a4f367ece35e511`; the md5 sums and page numbers further below belong to it or to older versions.

## Version 4.1 (04:18 PT, 22 December 2026): what has been settled since version 4; the paper stays FINAL

Section 8 called several questions open that have been answered: Lemma S and Lemma S*, the equation (P2) without assumptions on atoms, infinitely many atoms, the converse for bodies that are not strictly convex, and bodies near the ball without a bound for a density. New: a dated note at the beginning of Section 8 that states the results and what is still open, one sentence at the end of the abstract, one sentence after Conjecture 1.3, the version line, and two entries of the bibliography ([CP26a], [CP26b]). The text after the note is that of version 4. The earlier acknowledgment is replaced.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 4.1".
Acknowledgments: standard acknowledgment sentence.
41 pages. `main.tex` md5 `0dec41d61c5003ddd3bd109803881e84`, `main.pdf` md5 `325d76007d7e36848a4f367ece35e511`. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings and no undefined references, no overfull boxes; three cosmetic underfull vertical boxes, which version 4 has as well; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `9046125e33ae3f4c7325e7234eddb5d8`, `main.pdf` md5 `565928950a27bbd6ea425b662f8d1f7c`; its record follows.

# STATUS — paper/projection-body-fixed-points

# **VERSION 4 FINAL** (2026-12-10 11:47 UTC): both v4 paper audits confirmed revision 2 (PASS, PASS); `main.tex` md5 `9046125e33ae3f4c7325e7234eddb5d8`,
# `main.pdf` md5 `565928950a27bbd6ea425b662f8d1f7c`, 41 pages; main.pdf committed.

## Version 4, revision 2 (coordinator, 2026-12-10 11:44 UTC) — confirmed by both v4 auditors (PASS, PASS)

Revision 1: audit 2 confirmation PASS; audit 1 confirmation FAIL on one credit phrase (the N ≥ 7 finite check Q^(7) ≥ 0, Q^(8) ≥ Q^(7) is the sixth write-up's own
Theorem 5.3 argument, verified by the hostile audit). Revision 2 = one replacement in the proof of Theorem 4.40: 'the hostile audit proved the nonnegativity for
$N\ge7$ by another finite check,' → 'the hostile audit verified the nonnegativity for $N\ge7$ by the sixth write-up's finite check,'. `main.tex` md5
`9046125e33ae3f4c7325e7234eddb5d8`; `main.pdf` md5 `565928950a27bbd6ea425b662f8d1f7c`, 41 pages; four pdflatex passes in `/tmp/pbfp_v4_rev2_114411`: 0 errors,
0 warnings, 0 overfull boxes, 3 cosmetic underfull boxes, no undefined references, no '??'.

## Version 4, revision 1 (coordinator, 2026-12-10 11:36 UTC) — audit 2 PASS; audit 1 FAIL on one phrase (fixed in revision 2)

Both v4 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v4.md`: one minor fix; audit 2 `AUDIT_paper_2_v4.md`: R1–R4, minor); no mathematical error.
Revision 1 = 7 exact replacements in `main.tex` (each Old occurred once) and one code edit:
- audit 1: proof of Lemma 4.36(iii): 'from $S_l$ and $t_{lm}s_m\eta_m$ in $(\mathrm L^0_l)$, from $S_l$ in $(\mathrm L^e_l)$';
- audit 2 R1(a) abstract, R1(b) introduction: 'summing their distinct images under the permutations …' (+ Definition~\ref{def:orbit} in R1(b));
- audit 2 R2 (credits, blind's disclosure): '… a finite check at $N=7,8$ on the monomials with at most six indices)';
- audit 2 R3 (proof of Theorem 4.40): attribution sentence ending \onepass (blind: B_M = 0 route, n_k, degree range, |J_ε| ≤ 2; hostile: Q^(7) ≥ 0,
  Q^(8) ≥ Q^(7), closed diffuse multipliers); the theorem statement stays unmarked (both passes proved nonnegativity). Audit 1 had judged no marker necessary;
  the coordinator adopts audit 2's attribution as the more precise reading of the protocol (a paper audit is not a verification pass);
- audit 2 R4(a),(b) (first-version credits): 'Theorem~\ref{thmA} in the form of that version', 'the form of Theorem~\ref{thmA} in that version';
- code: `run_v4.sh` no longer exports an inert vendor-library thread variable (audit 1's suggestion; outputs unaffected).
`main.tex` md5 `de11343d79bacb8828bb41340689c864`; `main.pdf` md5 `d32331ecd2f8ed50ba3c12eee814950c`, **41 pages**; four pdflatex passes in `/tmp/pbfp_v4_rev1_113610`:
0 errors, 0 warnings, 0 overfull boxes, 3 cosmetic underfull boxes, no undefined references, no '??'; PDF Author 'Curated by Paata Ivanisvili'.

## Version 4

Status: **VERSION 4, written 2026-12-10 (about 10:45–11:15 UTC), not yet audited.** Paper 94, version 4, written in place from
version 3, revision 1 (FINAL; `main.tex` md5 `28b91cb2a5aebe3754bcf66411d88e6a`, `main.pdf` md5 `4c2dce5598d5d70d3ea793fcdf4c75f0`, 36 pp.).

- `main.tex` md5 `8b0cb4fc50dec7c4229cfa01ec3283b7` (1456 lines, 224593 bytes); `main.pdf` md5 `172561e8199bc96abe229abe0558f559`
  (692846 bytes), **40 pages**.
- Title and pdftitle: **"Fixed points of the projection body operator in R3: finitely many atoms, bodies of revolution and a scalar
  equation"** (version 3: "…: prisms, mixed configurations, bodies of revolution and a scalar equation"). The main new result is the
  classification of the solutions of (FP) with finitely many atoms, so "finitely many atoms" replaces "prisms, mixed configurations".
- Build: four pdflatex passes in the fresh directory `/tmp/pbfp_v4_final_111141`, only `main.pdf` copied back: 0 errors, 0 LaTeX or
  package warnings, 0 overfull boxes, 3 cosmetic underfull `\vbox` messages (badness 10000 while `\output` is active, on pages 5, 6
  and 38; version 3 had 2), no undefined references or citations, no "??" in the PDF text. PDF Title as above, Author
  "Curated by Paata Ivanisvili", Creator and Producer empty.
- Not committed: no git write command was run. Not edited: anything under `targets/`, the audit files `AUDIT_paper_*.md` and the audit
  code folders `code_audit*/`. Drafts of `main.tex` were kept outside the repo in `/tmp/pbfp_v4_drafts/`.
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 63) and `pdfauthor={Curated by Paata Ivanisvili}` (line 6)
  unchanged; the acknowledgment is exactly the prescribed acknowledgment sentence and occurs once (line 1384). A
  case-insensitive search of `main.tex` finds no other company, product or tool names (in particular no name of the polynomial
  library used by the second expansion of `hf_verify.py`; §9 says "an independent library for multivariate integer polynomials"), no
  e-mail addresses, affiliations or URLs. No new citation.

### Sources (all under `targets/projection-body-fixed-points/`; md5 at the time of writing)

| file | md5 | used for |
|---|---|---|
| `constructor_F.md` | `e92d159f14aedabece7f7dca7cfbe405` (the md5 audited by the hostile audit) | §1 (θ free, grading, normalization), §2 locality, §3 orbits, §4 affine law, §5 Theorem 5.3 and the exclusion, §6 Lemma M, §7 the (𝒫₅) free and per-n certificates |
| `audit_hostile_F.md` | `de795301c0fafcc09ccb160c7a1c901b` | required changes (orbit convention, bounds 4/3/6, eq. (4.19) and term-by-term homogeneity, Lemma 4.17/Prop. 4.18 cited directly, the N ≤ 9 limit of the constructor's verifier), wording fixes m1–m7, scope, what was verified |
| `blind_reconstruction_F.md` | `eb8e831f5ff366bab8b129d171ee84fe` | disclosure (claims summary of about fifteen lines seen, no proofs), per-family index table, N₁ = max(k,2) finite check, B_M = 0 for all 3054 patterns, n_k, total degrees, the 53 negatives of the other orbit reading, scope |
| `AUDIT.md` | `8435336e584c8298138cdd8ec62217aa` | section on the sixth pass and the coordinator's verdict: attribution and scope |
| `../ROLES.md` | `19bba85be9265b89591eacf5ef1875fc` | writing rules |
| `code_F/` | certificates: see the code table (identical md5s) | `cert_uniform.json`, `cert_P5_free_homog.json`, `cert_P5_orbit.json` … `cert_P9_orbit.json` |
| `code_hostile_F/` | modules: see the code table; stored outputs `hf_uniform_output.txt` `a8e24b54f9eae1c30d6d5aa1a3ef74d7`, `hf_verify_output.txt` `645b74b8e0a9ce8f0913130db32a9366` | `hf_poly.py`, `hf_system.py`, `hf_verify.py`, `hf_uniform.py`; the stored outputs were compared with the reruns |
| `code_blind_F/` | — | logs read for comparison only; nothing copied |

Not included: the constructor's `verify_F.py` (variable names restrict it to N ≤ 9) and `check_uniform.py` (asserts the product bound
7, not 6); `cert_P5_free.json` (the masses-1 form of the free certificate; the homogeneous form is the one stated in Remark 4.43(b));
the constructor's linear programs on further (𝒫₅) slices (its §1.3), which are superseded and not used.

### Changes from version 3 (by section; new numbers)

- Preamble: pdftitle; `\newtheorem*{lemmaM}` removed. Title as above.
- Abstract: rewritten. (FP) with finitely many atoms ⇒ strictly convex or a linear image of a prism; the main step excludes the
  near-pencils with n ≥ 3 atoms, even for (P2); 5n−3 equations in 6n−2 positive unknowns; one certificate for all n (143
  representatives summed over the permutations of the n−1 collinear atoms, coefficients independent of n); locality and symmetry
  reduce all n to finitely many expansions.
- Theorem A: case (iii) dropped; two alternatives (i) strictly convex, (ii) a linear image of a prism. Theorem A′ (`thmH`): one
  statement, "for every n ≥ 3 no zonoid of type (𝒫_n) satisfies Π²K = cK", with a description of the near-pencil. The scope
  paragraphs after Theorem A′ rewritten: Theorem 4.4 reduces to three configurations; Theorem 4.10/Corollary 4.11 exclude one atom
  and (𝒞_n), Theorem A′ excludes (𝒫_n); the classification is for (FP) only, for (P2) alone only exclusions; then a description of the
  certificate (θ as variables, Lemma 4.35, Theorem 4.40, Lemmas 4.36, 4.39, Pólya/Handelman/Stengle, the version-3 certificates kept).
- Credits: version-2 and version-3 paragraphs reworded where they referred to case (iii), Theorem A′(i)/(ii), the removed lemma and
  proposition (now Remark 4.43(e)); new paragraphs **"Results added in version 4"** (what the sixth write-up did; its slice LPs
  superseded and unused; the blind's disclosure; what both passes verified, what only the hostile audit verified, what only the blind
  reconstruction found; no fatal, serious or moderate error; the required changes) and **"Novelty of the results added in version 4"**
  (Theorem A′ for n ≥ 5, Corollary 4.42, Theorem A in its present form and Theorem 4.40 new as far as we can tell; Weil classifies
  polytopes only; the method is classical and its uniformity elementary; Lemma 4.35 contains Lemma 4.30). Markers paragraph kept.
- Organization paragraph: §4.10 described. Remark 4.5 last sentence, the sentence after Proposition 4.13 (superseded by Theorem 4.41,
  kept because it uses the face comparison only) and Remark 4.34(c) updated.
- **§4.10 new** "Type (𝒫_n) for every n: a uniform certificate" (replaces version 3's §4.10 on (𝒫₅), Lemma 4.36 = normal form
  and Proposition 4.37 = slices): introduction; Notation (labels, own index I(r), I(M), patterns, S_N action, πP_r = P_{πr});
  **Lemma 4.35** (normalization: weights in Z²×Z^N, homogeneity of every residual, masses 1 with t_lm = s_l s_m θ_lm; proof term by
  term); **Lemma 4.36** (locality: (i) setting index-N variables to 0 gives the (N−1)-system, (ii) coefficient stability,
  (iii) |I(M) ∪ I(r)| ≤ 4; proofs); **Definition 4.37** (entries, J_ε, O_N(ε) = each distinct S_N image once, (4.38)) with the
  sentence on the other reading (53 negative coefficients, smallest −6144, †); **Lemma 4.39** (dependence on N: A_M + (N−k)B_M);
  **Theorem 4.40** (the uniform certificate: 143 entries, per-type counts, degrees, |c| ≤ 1920, |J_ε| ≤ 3 and ≤ 2 for At₀, D₀;
  Q^(N) ≠ 0 nonnegative, coefficients depend on the pattern only, in [8, 12288], total degree 2–6, ≤ 6 indices, the count
  Σ C(N,k) n_k with n = (3, 73, 332, 822, 1059, 630, 135), closed diffuse multipliers λ_D0 = −12A₀, λ_Dl = −12A_l − 24α_l; proof
  via the product bound 6 and Q^(2), …, Q^(7)); **Theorem 4.41** (no convex body of type (𝒫_n), n ≥ 3, satisfies (P2); proof cites
  Lemma 4.17, Proposition 4.18, (4.15), (4.19) for κ₀, κ_l > 0, Lemma 4.35); **Corollary 4.42 (Lemma M)** (n ≥ 5; case (iii) of Theorem 4.4 does not
  occur; classification for (FP)); a paragraph on scope; **Remark 4.43** (a) one-sided use of (D₀), (D_l), the (L^p_l) multipliers
  negative (†); (b) the free (𝒫₅) certificate; (c) the per-n certificates n = 5, …, 9 (†); (d) new proofs for n = 3, 4; (e) the
  version-3 slice material (normal form Θ(u) and five slice certificates), superseded, kept as cross-checks, with its proof paragraph.
- §4.11 "Proof of Theorems A and A′": Corollary 4.42 excludes case (iii); n = 1 also by Theorem B; the alternatives are exclusive;
  Theorem A′ is Theorem 4.41.
- §8: the Lemma M environment and its discussion replaced by a paragraph "Finitely many atoms" (Lemma M is now Corollary 4.42; open:
  the strictly convex case and the (P2) statement); "The converse" refers to Theorem A.
- §9: first paragraph (which expansions enter proofs); version-3 paragraph "(the fourth to sixth items below)"; new version-4
  paragraph (what was added, why the constructor's verifier is not included, the reruns, the bounds asserted, the one-line change);
  three new items (`cert_uniform.json` + `hf_*` modules; the six certificates; `writer_checks_v4.py` + `run_v4.sh`); references in
  the version-3 items moved from the removed lemma and proposition to Remark 4.43(e).
- Numbering: everything up to Remark 4.34 keeps its number; §4.10 now runs 4.35–4.43; later sections unchanged.

### Code added in version 4 (`code/`; all files < 1 MB)

| file | md5 | bytes | origin |
|---|---|---|---|
| `cert_uniform.json` | `cbe3401f000f05277b04b347486b3adb` | 16807 | `code_F/`, unchanged |
| `cert_P5_free_homog.json` | `85e709d40ef2ef1285f539cf8e352611` | 255939 | `code_F/`, unchanged |
| `cert_P5_orbit.json` | `d1087eafb227d128aae2a4a4666d98e5` | 32592 | `code_F/`, unchanged |
| `cert_P6_orbit.json` | `49eccd536ed0d82a1a2b355fa4987f59` | 40881 | `code_F/`, unchanged |
| `cert_P7_orbit.json` | `a4c4141091b43302bf06e3dd5aa227b7` | 45970 | `code_F/`, unchanged |
| `cert_P8_orbit.json` | `2de43f3330227edc864d539a51bd8157` | 46370 | `code_F/`, unchanged |
| `cert_P9_orbit.json` | `012aeb090a7980375bdc7213f57167fe` | 36731 | `code_F/`, unchanged |
| `hf_poly.py` | `e02d808c363ae6b29933d7daf3ebf499` | 2889 | `code_hostile_F/`, unchanged |
| `hf_system.py` | `df90e66ac0ff31033c68927b062ac9e5` | 7937 | `code_hostile_F/`, unchanged |
| `hf_verify.py` | `bfc8071e4a8bd2f77f12d9090893743f` | 7469 | `code_hostile_F/`, unchanged |
| `hf_uniform.py` | `b68d43c88eac5323b3c2560f9e18e4d6` | 11785 | `code_hostile_F/` (md5 `94abb5e99d487b40fb872481e967c115`) with **one-line change**: line 14 `CERT = '../code_F/cert_uniform.json'` → `CERT = 'cert_uniform.json'` |
| `writer_checks_v4.py` | `90ecd22ca7578ed69fbf7cc29f3a76a4` | 10835 | new (this writer) |
| `run_v4.sh` | `51291cc3f64ed0774d0e2355abf89969` | 865 | new (this writer): driver, one thread, `timeout 900` per run (revision 1: an inert thread variable removed; was `251c77b6…`, 883 bytes) |
| `hf_verify_output.txt` | `4032c3f95a413eb9ef04139dc9a790c9` | 2972 | rerun output |
| `hf_uniform_output.txt` | `0c8e8a01522b6437d41fa6dbbb0be66b` | 4727 | rerun output |
| `writer_checks_v4_output.txt` | `9a9351f7fb98bc4e13e2c193c6648617` | 2873 | rerun output |

`writer_checks_v4.py` checks the statements of §4.10 as printed: (1) the weights of Lemma 4.35, N = 2..6; (2) the list of Theorem
4.40 (143 entries, per-type counts, degrees, |c| ≤ 1920, |J_ε| ≤ 3, ≤ 2 for At₀ and D₀); (3) the bound 4 with the own index at
N = 11, the entry bounds, the product bound 6 at N = 10; (4) the orbit convention against counting every injective map (53
negatives, minimum −6144 at N = 2); (5) for N = 2..9: Q^(N) ≠ 0 and ≥ 0, pattern-only coefficients, B_M = 0 for all 3054 patterns,
range [8, 12288], n_k, the monomial count; (6) for N = 2..8 the closed forms of λ_D0, λ_Dl and the signs of the D and L^p multipliers.

### Reruns (fresh directory `/tmp/pbfp_v4_run_105145`, `run_v4.sh`, one thread, limit 15 min each; all exit code 0)

| run | time | result |
|---|---|---|
| `hf_verify.py cert_P5_free_homog.json` | 0.43 s | VERIFIED (independent); 2701 multiplier terms, Q 2208 monomials, coefficients 20..30720, degrees 8–12 |
| `hf_verify.py cert_P5_orbit.json` | 0.63 s | VERIFIED (independent); 3728 terms, Q 7632 monomials |
| `hf_verify.py cert_P6_orbit.json` | 1.32 s | VERIFIED (independent); 7828 terms, Q 13992 monomials |
| `hf_verify.py cert_P7_orbit.json` | 1.9 s | VERIFIED (independent); 11806 terms, Q 13527 monomials |
| `hf_verify.py cert_P8_orbit.json` | 6.2 s | VERIFIED (independent); 16186 terms, Q 55093 monomials |
| `hf_verify.py cert_P9_orbit.json` | 6.91 s | VERIFIED (independent); 14345 terms, Q 63904 monomials |
| `hf_uniform.py 10` | 58.54 s | ALL HOSTILE-F UNIFORM CHECKS PASS (locality N = 3..11; bound 4 at N = 10, 11; S₇, S₉ equivariance; grading and κ-forms N = 2..8; certificate N = 2..10, Q monomials 481 … 523813, coefficients in [8, 12288]; product bound 6; affine prediction at N = 9, 10) |
| `writer_checks_v4.py` | 17.53 s | ALL WRITER CHECKS (VERSION 4) PASSED |

The reruns agree with the hostile audit's stored outputs apart from timing lines and file paths (`hf_uniform_output.txt`), and line for
line for the six certificates (`hf_verify_output.txt`; the stored file also covers `cert_P5_free.json`, not included here).

### Items for the paper auditors

1. The proofs of §4.10 as written here (new text, following both passes): Lemma 4.35 (term-by-term weights, the sign convention
   ρ_l = 1/s_l), Lemma 4.36 — in particular the per-residual list in the proof of (iii) of where the most indices occur
   (C_l, At₀ from A₀σ₀; At_l from s_lA₀η_l; L⁰_l, Lᵉ_l from S_l and t_lm s_m η_m; L^p_l from h₃ and s_mξ_m; D₀ from
   t_mm′ s_m s_m′ η_m η_m′; D_l from σ_l²a_l, σ_lδ_lv_l, t_lm s_m² ζ_m), Lemma 4.39, and the proof of Theorem 4.40, which uses the
   blind's finite check with N₁ = max(k, 2) (Q^(2), …, Q^(7)) rather than the hostile's two-point check at N = 7, 8.
2. Statements in Theorem 4.40 checked by one pass and the writer's script, not marked (†) because they are read off the data:
   |J_ε| ≤ 2 for At₀ and D₀ (blind table); total degree 2–6 (blind, N = 2..8; writer, N = 2..9); the numbers n_k and the count
   (blind; writer); the closed forms of λ_D0, λ_Dl (hostile, N = 2..10; writer, N = 2..8; the proof derives them by hand from the
   seven D-entries listed there). Check whether (†) should be added.
3. One-pass items marked (†): the 53 negatives / −6144 of the other orbit reading (blind + writer); the L^p_l multipliers negative
   (hostile + writer); the per-n certificates of Remark 4.43(c) (hostile); the version-3 marks kept in Remark 4.43(e).
4. Theorem A′ is now a single statement for all n ≥ 3; Theorem A has two alternatives; check that no remaining sentence refers to a
   case (iii) of Theorem A, to Theorem A′(i)/(ii), or to Lemma M as open (a search found none; "case (iii) of Theorem 4.4" is meant).
5. The rewording of the version-2 and version-3 credits (history: "the form of Theorem A of that version, in which the only
   configurations left were the near-pencils"; "the classification for at most four atoms") and of Remark 4.34(c) (scope now
   includes the slice certificates of Remark 4.43(e)).
6. The §8 paragraph "Finitely many atoms" (new wording: what remains open is the strictly convex case and the (P2) statement), the
   abstract and the introduction wording, and the new title.
7. The credits' account of what each pass verified and of the blind's disclosure (from the headers and verdicts of
   `blind_reconstruction_F.md` and `audit_hostile_F.md`), and the novelty claims (Weil: polytopes only).
8. §9: the description of `hf_verify.py`'s second expansion without naming the library; the statement that the hostile verifier asserts
   the bounds 4 and 6 and prints 3, while the writer's check asserts all three.
9. Cosmetic: three underfull `\vbox` messages (pages 5, 6, 38).

# **VERSION 3 FINAL** (2026-12-10 10:40 UTC): both v3 paper audits confirmed revision 1 (PASS, PASS); `main.tex` md5 `28b91cb2a5aebe3754bcf66411d88e6a`,
# `main.pdf` md5 `4c2dce5598d5d70d3ea793fcdf4c75f0`, 36 pages; main.pdf committed.

## Version 3, revision 1 (coordinator, 2026-12-10 10:35 UTC) — confirmed by both v3 auditors (PASS, PASS)

Both v3 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v3.md`; audit 2 `AUDIT_paper_2_v3.md`); no mathematical error. Revision 1 applies every
required fix as exact string replacements (each Old string occurred once) and three optional accuracy fixes:
- audit 1 F1 = audit 2 F1 (Remark 4.29(d)): 'So, to leading order, there are no positive solutions near the cube, and' (audit 1's wording);
- audit 1 F2 (§9): 'For version~2, every script added in that version was rerun';
- audit 2 F2 (scope paragraph after Theorem A′): Theorem B 'covers the zonoids with $\mu_d\ne0$, one atom and $\mu_\ell$ carried by at most one great circle.';
- audit 2 F3 (credits): the third write-up excluded solutions near the cube 'in which the support values of the planar summands are comparable';
- audit 2 F4 (proof of Lemma 4.35): one-pass marker \onepass added;
- audit 2 F5 (credits ×2, proof of Lemma 4.30): 'blind reconstruction / hostile audit of the fifth write-up' instead of 'second …';
- optional (audit 1 S1 = audit 2 S2, Proposition 4.18): '$5n-3$ equations, polynomial after multiplication by powers of $A_0$ and $A_l$, in the …';
- optional (audit 1 S2, Remark 4.34(b)): 'a certificate with fewer multiplier terms' instead of 'a smaller certificate';
- optional (audit 2 S5, introduction): 'Pólya's theorem on positive forms [Pol28], Handelman's theorem [Han88] and Stengle's Positivstellensatz [Ste74]'.
Not applied (optional): audit 2 S1, S3, S4 and the rest of the optional suggestions. [CFLXX26] DOI kept (…435, the version DOI; both auditors agree).
`main.tex` md5 `28b91cb2a5aebe3754bcf66411d88e6a`; `main.pdf` md5 `4c2dce5598d5d70d3ea793fcdf4c75f0`, **36 pages**; four pdflatex passes in the fresh
directory `/tmp/pbfp_v3_rev1_103459`: 0 errors, 0 warnings, 0 overfull boxes, 2 cosmetic underfull boxes, no undefined references, no '??';
PDF Author 'Curated by Paata Ivanisvili'. The statements of STATUS items on Remark 4.29(d) and on Lemma 4.35 (†) are now true. The sixth pass (constructor F,
(𝒫_n) for every n) is NOT in version 3; if verified it goes into a version 4.

## Version 3

Status: **VERSION 3, written 2026-12-10 (08:59–09:50 UTC), not yet audited.** Paper 94, version 3, written in place from version 2,
revision 2 (FINAL; `main.tex` md5 `bc6f42de47097d7a4aa83b31e541c8c9`, 1108 lines, 28 pp.).

- `main.tex` md5 `f804f3f2cd465364d351f963f1387b32` (1385 lines); `main.pdf` md5 `93b62e6568aa1ff029f02ced93a3c454`, **36 pages**.
- Title: **kept unchanged** ("Fixed points of the projection body operator in R3: prisms, mixed configurations, bodies of revolution
  and a scalar equation"). The new results concern the configurations of type (𝒫_n), which are mixed configurations, so the title
  still describes the paper; the abstract names the new results. Structure, macros and author line are kept.
- Not committed: no git write command was run. Not edited: anything under `targets/` (including all files read below), the audit files
  `AUDIT_paper_*.md` and the audit code folders `code_audit1*/`, `code_audit2*/`.
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 64) and `pdfauthor={Curated by Paata Ivanisvili}` (line 6)
  are unchanged, and the PDF Author field is exactly "Curated by Paata Ivanisvili". The acknowledgment (line 1313) is exactly the
  required sentence and occurs once. A case-insensitive search of `main.tex`, this file and all files added to `code/` finds no other
  company, AI-product or tool names, no e-mail addresses and no affiliations. The new citation [Zha26] gives author, title and arXiv
  number only.

### Sources (all under `targets/projection-body-fixed-points/`; md5 at the time of writing)

| file | md5 | used for |
|---|---|---|
| `AUDIT.md` | `ac849f2c1e0c6c296fef8e70cdd1e103` | sections "Third pass" … "Coordinator's verdict, third and fourth passes" and "Fifth pass" … "Coordinator's verdict, fifth pass": scope, attributions, novelty |
| `constructor_C.md` | `855d1daf4553dc80b6e9960a83374937` | §2 (Lemma 2.1 structure of ΠK for (𝒫₃), Prop. 2.2 the twelve conditions, (R1)–(R4)), §4 general n |
| `constructor_D.md` | `38955da893dcdf8c2c106d4345573aaa` | §1 cancellation-free form, §4 certificate of Lemma F3, §5, §6 the (𝒫_n) system |
| `constructor_E.md` | `3cafa066c8850cffbb364732030b1316` | (𝒫₄) system, Lemmas 1.1, 1.2, Theorem 3.1, Corollary 3.2, §5 the five (𝒫₅) slices |
| `audit_hostile_CD.md` | `0a63b46f12dd1e9854a6086a396ebdaf` | fixes 1–10, scope (§6.2), related work |
| `blind_reconstruction_CD.md` | `0e943c15ca90f6315f8b4c61250be186` | closed multipliers, leading order near the cube, the two further certificates, numerical checks of the structure |
| `audit_hostile_E.md` | `3112d48545908b720a43f40bfc65ea2e` | fixes F1–F8, exact discrete model, related work |
| `blind_reconstruction_E.md` | `646eb205e78a3ff2b4e3e0f78bf72b17` | hypothesis (H), checks on discretized zonoids |
| `code_D/`, `code_E/`, `code_hostile_CD/`, `code_hostile_E/`, `code_blind_CD/` | see the code table | certificates and verifiers |

### How version 3 matches the verdicts

- Classification only for ΠK = TK: Theorem A′(ii) (at most four atoms ⇒ strictly convex or a linear image of a prism C × [−1,1]).
  For Π²K = cK only exclusions: Theorem A′(i) ((𝒫₃), (𝒫₄)), Corollary 4.11 ((𝒞_n)), Theorem B (one atom); stated after Theorem A′.
- Theorem A(iii) now needs n ≥ 5 atoms; Lemma M (§8) is stated for (𝒫_n), n ≥ 5. Proposition 4.13 is kept, with a sentence that for
  n = 3, 4 it is superseded by Theorems 4.28 and 4.33 and for n ≥ 5 remains a necessary condition.
- General n: the matching conditions close into 5n − 3 equations in 6n − 2 unknowns (Proposition 4.18); the non-coordinate
  quantities (support values at the poles e₃ × p_l, areas of oblique projections) are absorbed into unknowns (Remark 4.21). The
  κ-form has 6n − 4 equations in 7n − 3 unknowns besides the n masses.
- The certificates are described with the systems stated explicitly (4.23 and Proposition 4.18), the multipliers for (𝒫₃) in closed
  form (4.24), and for each certificate the multiplier degrees, numbers of terms and Q (677 monomials for (𝒫₃), 2229 for (𝒫₄)); the
  files and exact verifiers are in `code/` (§9). The technique is called classical (Pólya, Stengle, Handelman) and the results "new
  as far as we can tell".
- The five (𝒫₅) slices are evidence on slices only (Proposition 4.36 and the paragraph after it); the general case n ≥ 5 is open.
- (H) (planar summands strictly convex) is stated in Definition 4.14 with its justification.

### Changes from version 2

| place (v3 lines) | change |
|---|---|
| front matter (66–75) | title kept; subjclass adds 14P10; keyword "positivity certificate"; abstract rewritten: Theorem A(iii) with n ≥ 5, Theorem A′, the certificates, 5n − 3 / 6n − 2, slices for five atoms |
| §1.2, Petty paragraph (106) | one neutral sentence on [Zha26] (Petty's question on ΠK = λK*, a different equation); nothing depends on it |
| §1.3, Theorem A (iii) | "n ≥ 3 atoms" → "n ≥ 5 atoms" |
| §1.3, new Theorem A′ (130–138) | (i) no zonoid of type (𝒫₃) or (𝒫₄) satisfies Π²K = cK; (ii) the classification for ΠK = TK with at most four atoms; a paragraph on scope, the finite system, the certificates and the slices |
| §1.5, credits (208–210) | new paragraphs "Results added in version 3" (who did what in the third to fifth write-ups, which audit verified what, fixes) and "Novelty of the results added in version 3"; the version-2 paragraphs are relabelled |
| §1.6, organization | mentions §§4.7–4.10 and the proof of Theorem A′ |
| Remark 4.5 (rem:selfdual) | sentence on the exclusion of (𝒫₃), (𝒫₄) in §§4.8–4.9 |
| after Proposition 4.13 (600) | superseded for n = 3, 4; necessary condition for n ≥ 5 |
| new §4.7 (603–700) | Definition 4.14 (type (𝒫_n), (H)), (4.15) normalized body, (4.16), Lemma 4.17 (structure of ΠK), Proposition 4.18 (the system), (4.19) κ-forms, (4.20), Remarks 4.21 (non-coordinate quantities) and 4.22 (prisms) |
| new §4.8 (701–776) | (𝒫₃): (4.23) the twelve conditions, residuals, (4.24) closed multipliers, Theorem 4.25 (identity (4.26), Q with 677 monomials, Q₂), Corollary 4.27, Theorem 4.28, Remark 4.29 (a)–(e) |
| new §4.9 (777–823) | (𝒫₄): Lemma 4.30 (rescaling, now with a hand proof), normal form θ ≡ 1, bigrading, Theorem 4.31 (identity (4.32), Q with 2229 monomials, Q₃), Theorem 4.33, Remark 4.34 (a)–(c) |
| new §4.10 (824–844) | n ≥ 5: Lemma 4.35 (Klein normal form), Proposition 4.36 (five slices), status paragraph |
| §4.11 (845–849) | "Proof of Theorem A" (v2 §4.7) → "Proof of Theorems A and A′", using Theorems 4.28, 4.33 |
| new §7.6 (1244–1248) | near-pencil configurations: numerical checks of the structure, the superseded penalty searches, the n = 4 slice LP |
| §8 (1268–1274) | Lemma M for n ≥ 5 and a new discussion; "The converse" paragraph: a (P2) classification needs a (P2) structure theorem |
| §9 (1280–1290) | "No numerical computation enters a proof; the exact expansions … do"; rerun paragraph for version 3; three new items |
| bibliography | [Han88], [Pól28], [Ste74], [Zha26] |

Numbering: all numbers of version 2 are unchanged, except that the subsection "Proof of Theorem A" moves from §4.7 to §4.11 (label
`sec:proofA`). The new items are Definition 4.14 to Proposition 4.36 (one counter with the equations 4.15–4.32), §§4.7–4.10 and §7.6.
Theorem A′ has the label `thmH`.

### Fixes applied

| source | fix | where |
|---|---|---|
| hostile CD 1 (moderate) | the combined classification restricted to ΠK = TK; for Π²K = cK only exclusions | Theorem A′ and the paragraph after it; abstract; §8 "The converse" |
| hostile CD 2 | "the finite system no longer closes" replaced by the closure 5n − 3 / 6n − 2 | Proposition 4.18, Remark 4.21 |
| hostile CD 3 | the numerical searches for (𝒫₃) marked superseded | §7.6 |
| hostile CD 4 | the numbers of the normalization artifact: 1.29 × 10⁸ and 2.14 × 10⁸ for 𝒟_i/σ_i | §7.6 |
| hostile CD 5 | the identity uses 15 residuals (all three 𝒞) | Theorem 4.25 and the text before it |
| hostile CD 6 | "to leading order near the cube" | Remark 4.29(d) |
| hostile CD 7 | the reported n = 4 LP run used the interior-point method; the default method did not finish in 15 minutes | §7.6, Remark 4.34(b) |
| hostile CD 8 | citation numbering: the paper's own numbers are used throughout | §§4.7–4.11 |
| hostile CD 9 | Theorem 4.28 stated as proved, with the audits named | Theorem 4.28, §1.5 |
| hostile CD 10 | prisms known in substance | §1.5 (novelty of version 3, citing Corollary 3.3 for Remark 4.22) |
| hostile E F1 | "coordinate directions" → atom directions e₃, p_l and poles Jp_l; the non-coordinate quantities are unknowns | Proposition 4.18 and its proof, Remark 4.21, §1.5 |
| hostile E F2 | "for a suitable angular labelling (a cyclic shift replaces x by 1 − x)" | Lemma 4.35, Proposition 4.36 |
| hostile E F3 | floating-point LP outcomes tagged \numerical (or \failed) | Remark 4.34(b), §4.10, §7.6 |
| hostile E F4 | "the monomials 288 a_l²κ_l² (l = 1, 2, 3) and 480 a₀²κ₀²" | Theorem 4.31, Remark 4.34(a) |
| hostile E F5 (optional) | the D-multipliers are nonpositive, so the diffuse equations can be weakened to inequalities | Remark 4.34(c) (†); for n = 3 Remark 4.29(e) (‡) |
| hostile E F6 | status "not yet audited" is not used in the paper; the paper names the audits that verified each statement | §1.5 |
| hostile E F7 | "its coordinates are floating-point numbers and rounding destroys …" | Remark 4.34(b) |
| hostile E F8 | the count 7n − 3 (κ-form unknowns, besides the n masses) | text after Proposition 4.18 (κ-form paragraph), §1.5 |
| blind E | hypothesis (H) stated and justified | Definition 4.14 and the paragraph after it; Lemma 4.17 |
| blind CD | the closed multipliers (half of the blind formulas) and the leading order near the cube | (4.24), Remark 4.29(c), (d) |

### Code added to `code/` (each file under 1 MB)

| file | origin | md5 | bytes | change |
|---|---|---|---|---|
| `cert_F3.json` | `code_D/` | `291011f55fe7a56b0a444e006b5546a7` | 48866 | none |
| `verify_F3.py` | `code_D/` | `b9be2ea4e836ebb1d48eef843c7e222c` | 6402 | none |
| `cert_P4.json` | `code_E/` | `816ea36ba6e4049adf6d74fab1de23a0` | 166977 | none |
| `cert_P4_slice.json` | `code_E/` | `b334b73f0f2909c7cb625fee0988ad5e` | 144506 | none |
| `cert_P5_slice_u1o10.json` | `code_E/` | `aa4635e2cd9facd5462b4ad9be480f15` | 176173 | none |
| `cert_P5_slice_u1o4.json` | `code_E/` | `24d54d85f8cc43862a257e659286e3e3` | 198437 | none |
| `cert_P5_slice_u1o2.json` | `code_E/` | `eeae6c9176b48b63e22c0be696fd7f1e` | 291122 | none |
| `cert_P5_slice_u1.json` | `code_E/` | `d8e452d7f99f33813976aec988718025` | 295252 | none |
| `cert_P5_slice_u4o3.json` | `code_E/` | `173f49863f20fa35187cf7ee7a791005` | 274849 | none |
| `verify_cert.py` | `code_E/` | `fac6e9776a23b5534dd44e08e7beb752` | 8053 | none |
| `verify_all.py` | `code_E/` (md5 `49a0c2703120eae4dfaa1af0e449d64d`) | `eaee14c4094fcfe05f1c44e93d6618de` | 641 | one line: glob `cert_*.json` → `cert_P*.json` (excludes `cert_F3.json`, another format) |
| `cert_verify_hostile.py` | `code_hostile_CD/` (md5 `14886a41bc1b4224ae538dede0f9f620`) | `ba9e6e01ea9d8c089645f1b62c31ebfb` | 14764 | one line: path of `cert_F3.json` → same directory |
| `hv_cert.py` | `code_hostile_E/` | `7cecb5c876ef03c368386af359ecb8a9` | 14407 | none |
| `verify_independent.py` | `code_blind_CD/` | `283613d1299fd2b6624ae9adf3a37967` | 6258 | none |
| `cert_red_sym.txt` | `code_blind_CD/` | `be3c2eabe7d4ec871b1676258d9ac505` | 15025 | none |
| `cert_kappa_2.txt` | `code_blind_CD/` | `fe05478a1d326de7863fa722f197264d` | 13381 | none |
| `writer_checks_v3.py` | new (this version) | `762559b1f2db7d207f34bbd972040459` | 26886 | — |

Outputs (new): `verify_F3_output.txt` (`6f415ca355c8a18ff6042ec969220c75`), `verify_all_output.txt`
(`5cdc92dc3210fa42092cbb6c04dc5b88`), `verify_cert_P4_output.txt` (`e6f4eb0814afb7f1a2b6d2b823f41f0a`),
`cert_verify_hostile_output.txt` (`271f9dd5b58f8fadeec29e145eb57058`), `hv_cert_output.txt` (`552183dd60ecba516b269dc60e31aa9b`),
`verify_independent_output.txt` (`75f4f6f63f9ecedf7bc0f7a7e02e52f3`), `writer_checks_v3_output.txt`
(`44d00ad71b5be9bcb0fb6ce1f470cffd`). No builder module is needed: the verifiers rebuild the residuals themselves. Not copied: the
blind reconstruction E's own verifier, the LP builders and solvers, and the scripts behind §7.6 (the paper says so).

`writer_checks_v3.py` checks the formulas as printed: the system of Proposition 4.18 against `verify_cert.py --dump` (N = 3 with
θ ≡ 1, N = 4 with Θ(1)); the κ-forms (4.19) for symbolic θ; Lemma 4.30 at random rational θ, ρ for N = 3, 4; the prisms
(Remark 4.22); the reduction of the general system for N = 2 to (4.23) (identical in c-form); the multipliers (4.24) against
`cert_F3.json`; the identity (4.26) with the stored Q; the stated properties of Q, Q₂ and Remark 4.29(d); the stated properties of the
Q of Theorem 4.31 (counts, Q₃, the monomials 288 a_l²κ_l² and 480 a₀²κ₀², bidegree (4, 2), symmetry); the signs of Remark 4.34(c) in
all seven certificates of the fifth write-up; and the numbers of Lemma 4.35.

### Reruns (from copies in `/tmp`, one thread, limit 15 minutes)

| script | time | result |
|---|---|---|
| `verify_F3.py` | 1.8 s | VERIFIED |
| `verify_all.py` (seven certificates) | 1.1 s | all VERIFIED |
| `verify_cert.py cert_P4.json` | 0.1 s | VERIFIED |
| `cert_verify_hostile.py` | 0.4 s | PASSED |
| `hv_cert.py` on each of the seven certificates | 0.4–0.9 s each | all PASSED |
| `verify_independent.py` | 0.2 s | both certificates verified |
| `writer_checks_v3.py` | 3 min 9 s | ALL CHECKS PASSED |

All return code 0. The outputs agree with those stored in the fifth write-up's and the audits' folders apart from file paths and
timing lines.

### Build

Four passes of pdflatex in the fresh directory `/tmp/pbfp_v3_final2_093828`; only `main.pdf` was copied back. 0 errors, 0 warnings,
0 undefined references or citations, 0 multiply defined labels, 0 overfull boxes, no "??" in the PDF text; 3 underfull `\vbox`
messages while `\output` is active (pages 5, 16, 33: vertical stretching at page breaks, nothing visible; version 2 had none).
36 pages. pdfinfo: Title as above, Author "Curated by Paata Ivanisvili".

### Items flagged for the auditors

1. The typeset systems (Proposition 4.18, the κ-forms (4.19), (4.23), the residuals of §4.8) were checked by hand and by
   `writer_checks_v3.py` only; in particular against `verify_cert.py --dump` for N = 3 (θ ≡ 1) and N = 4 (Θ(1)), not for general θ.
2. In κ-form the atom equations of the general system for N = 2 differ from the residuals 𝒦_i of the fourth write-up by multiples of
   𝒞 (c is replaced at a different index); in c-form they are identical. The paper uses the fourth write-up's residuals in §4.8.
3. Lemma 4.30 is stated for N ∈ {3, 4} (the verified range); its proof is now by hand (how each derived quantity scales), and the
   symbolic check is cited from the hostile audit of the fifth write-up (and random rational points in `writer_checks_v3.py`).
4. Markers: Remark 4.29(d) and 4.34(c), Lemma 4.35 and Proposition 4.36 are † (one audit); Remark 4.29(e) (the weakened form
   for n = 3, from λ_𝒟 = 4A_i > 0) is ‡ (new in this paper).
5. The name "Theorem A′" (label `thmH`) for the new main theorem, to keep the letters of version 2.
6. The sentence in §9 changed from version 2: "No numerical computation enters a proof; the exact expansions that verify the
   identities of Theorems 4.25 and 4.31 and of Proposition 4.36 do."
7. The neutral citation [Zha26] in §1.2 (title and arXiv number only); nothing depends on it. The other two 2026 preprints named
   by the hostile audit of the fifth write-up, [MS26] and [CFLXX26], were already cited in version 2. That audit gives the DOI of
   [CFLXX26] as 10.5281/zenodo.21828434, while the bibliography (unchanged from the audited version 2) has …21828435; not changed,
   please check which one is the record of the preprint.
8. Not in `code/`: the scripts behind §7.6 (numerical, not used in proofs), the blind reconstruction E's verifier and the LP builders;
   the numbers of §7.6 are quoted from the audits.
9. Credits (§1.5): which statement passed which audit follows the coordinator's verdicts; please check the wording against them.
10. While version 3 was written, `constructor_F.md` (md5 `1ecea36c1c9000aa4083264aede56609`) and `code_F/` appeared under
    `targets/projection-body-fixed-points/` (not written by this writer). They are not used in version 3.

## Version 2 (FINAL): status record

Status: **VERSION 2: FINAL (2026-12-09 21:37 PT). Paper 94, version 2. Both version-2 paper audits passed with fixes; revision 1 (all 21 required fixes)
and revision 2 (sources for two quoted statements) were both confirmed with PASS by both auditors (sections "Confirmation round (version 2, revision 2)" of
`AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`).** `main.tex` md5 `bc6f42de47097d7a4aa83b31e541c8c9` (1108 lines), `main.pdf` md5
`95bab6a5698412a8788ecbd8e75bf81e`, **28 pages**. Version 1 (15 pp.) is FINAL; its record follows.

## Revision 2 of version 2 (2026-12-09 21:29 PT, coordinator)

Made in place from revision 1 (`main.tex` md5 `1da317262eed20984af1016e97b22659`, commit `deec54b7`). Changes:

| source | place | change |
|---|---|---|
| audit 1 confirmation R1a (= audit 2's alternatives) | Table 1, l. 948 | "; $28.57$ at $n=80$" dropped (no source in `code/`) |
| audit 1 confirmation R2a.1 | l. 978 | "but a 40-digit refinement of S₄ (§9) shows that only the 11 digits shown … are reliable" |
| audit 1 confirmation R2a.2 | §9, l. 1026 | sentence added: `r8_highprec.py` run on the stored S₄ at N = 256, 320, 384; outputs `r8_highprec_S4_N256_N320.txt`, `r8_highprec_S4_N384.txt`; ψ(0) = 28.58014789312917 |
| audit 2 confirmation §8 (needed with R2a) | §9, l. 1019 | runtime sentence: the two 40-digit S₄ runs (about three and four minutes) are excluded from "the longest run took about two minutes" |
| audit 1 confirmation C1 (optional) | l. 198 | "(c) is elementary; its present argument was written for this paper" |

`code/` gains two files, copied unchanged from `code_audit2_v2/` (outputs of the existing `code/r8_highprec.py` on the stored S₄):
`r8_highprec_S4_N256_N320.txt` (md5 `9adc7a326ffd82cb50298554d73f929d`) and `r8_highprec_S4_N384.txt` (md5 `14c4c685198eb9e11951f9c67dd18c5f`).
Audit 2's optional "(harmonic degree 4, k = 2)" was not applied (the string "(degree 4)" does not occur verbatim).
Build: four passes in `/tmp/pb-r2`, clean (0 warnings, 0 overfull/underfull boxes, no "??"), 28 pages; pdfinfo Author "Curated by Paata Ivanisvili".

## Revision 1 of version 2 (writer)

Status: **REVISION 1 OF VERSION 2, written 2026-12-10 (04:51–05:05 UTC), for the confirmation round.** Paper 94. Both
version-2 paper audits were PASS WITH FIXES with no theorem changed. All required fixes (audit 1 F1–F10, audit 2 F1–F11) are
applied, with the overlaps merged into one edit each; no theorem statement changed.

- `main.tex` md5 `1da317262eed20984af1016e97b22659` (version 2: `aec7a784…`), 1108 lines; `main.pdf` md5
  `a0ae18d31ab6c0b9380e22bcb23852f0` (version 2: `271f9130…`), **28 pp.** (unchanged).
- No line was added or removed, so the audits' line numbers remain valid. Changed lines: 70, 106, 187, 198, 689, 722, 740, 772,
  823, 856, 936, 948–949, 955–956, 964, 970–973, 978, 980, 991, 1019–1020, 1041.
- `code/` is unchanged: no file added, removed or edited. Table 1 follows variant B and S₄ follows option B, so no new code.
- Not committed: no git write command was run. Not edited: `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`, `code_audit1_v2/`,
  `code_audit2_v2/`, the version-1 audit files and folders, and everything under `targets/`.
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 64) and `pdfauthor={Curated by Paata Ivanisvili}`
  (line 6) are unchanged; the PDF Author field is exactly "Curated by Paata Ivanisvili". The acknowledgment (line 1044) is exactly
  the prescribed acknowledgment sentence and appears once in the PDF. A case-insensitive search of `main.tex`,
  `code/`, the PDF text and this file finds no other company, AI-product or tool names, no e-mail addresses and no affiliations
  (the only `@` in `main.tex` are the `@{}` column specifications of the two tables).
- Sources read: `AUDIT_paper_1_v2.md` (md5 `590ae1ecd1b999758def0dbca8e4b3ee`) and `AUDIT_paper_2_v2.md` (md5
  `e42b4346e893151fc1a75e496d810205`), in full; `code_audit1_v2/check_spurious_n40.py` (read, and run from a copy in `/tmp`);
  the stored outputs in `code/` behind each changed number.

### Rulings followed

- Remark 6.5(c): the convexity argument (F convex, F(0) = F(α₀) = F(3/4) = 0, so F′(0) = 0 and the equality case of Theorem 6.4),
  marked ‡; (c) no longer uses |K| ≤ |B³| or Petty's inequality.
- Line 936: the condition number is dropped; "modulus at least 1/4" is kept.
- Table 1: variant B of audit 1 F5 (neutral wording, no new code).
- S₄: option B of audit 2 F9 (ψ(0) to 11 significant digits, 28.580147893, consistent with 28.58014789312917; no new code).

### Required fixes and the changes made

| fix | line | change |
|---|---|---|
| A1 F1 = A2 F6 | 722 | Rem 6.5(c) now ends "0 ≤ F(α₀) ≤ (4/3)α₀F(3/4) ≤ 0, so the convex function F vanishes at 0, α₀ and 3/4, hence on [0, 3/4]; thus F′(0) = 0, and K = B³ by Theorem 6.4. ‡" (audit 1's New text; † replaced by ‡) |
| A1 F2(a) | 722 | Rem 6.5(b): "nothing else in this paper uses it" → "this bound is used only as the hypothesis F(3/4) ≤ 0 in (c) and in the conditional remark after Lemma S* in §8" |
| A1 F2(b) + A2 F4 | 198 | merged: "the bounds of Remark 6.5(a),(b), which combine Minkowski's inequality and the affine isoperimetric inequality; the bound ⟨f^{3/4}⟩ ≤ 1 in (b) is conditional on the unrefereed preprints [MS26, CFLXX26], and (c) is elementary and was written for this paper" (audit 1's text; "and was written for this paper" added for the ‡ ruling); "the principal radii πU, πW" → "the eigenvalues πU, πW of M_g, which give the principal radii 2πU, 2πW" (audit 2's text) |
| A1 F3 = A2 F7 | 856 | "In particular, if K = Z(g) is a zonoid of revolution about ℝe₃ with ΠK = 2π²K and g is the restriction to S² of a polynomial, then K = 2πB³." (both ask for the revolution hypothesis; audit 1's "In particular", since Thm 6.17 also covers signed ψ) |
| A1 F4 = A2 F8 | 936 | "is invertible, with eigenvalues (−1)^k(1 − 2P₂ₖ(0)) of modulus at least 1/4 (degree 4): both factors preserve the polynomials of degree at most k, and on the coefficient of degree k the reflection acts by (−1)^k and I − π⁻¹𝓕 by 1 − 2P₂ₖ(0)." (audit 1's statement with audit 2's reason; condition number dropped by ruling) |
| A1 F5 (variant B) | 948, 949 | "2 to one unresolved solution (ψ(0) = 27.46; 28.57 at n = 80)"; deflated row "n = 48 … S₂, S₃, 2 unresolved solutions"; line 961 unchanged |
| A1 F6 | 955, 956 | "≥ 0.47" → "≥ 0.46"; "0.44" → "0.43" |
| A1 F7 | 972 | ψ(0) of S₃ → −10.988483295058898331 (20 significant digits) |
| A1 F8 + A2 F11 | 1019 | merged: "differences of at most 10⁻¹³ in `signed_solution.json` and in the values of ψ(0) and the Chebyshev tails in `r8_refine_N32_seed0.txt`, whose rounding-dominated diagnostics ψ(1) − ψ(0)² and jet residuals differ by up to 8×10⁻¹³ and 1.4×10⁻³ and are not used" ("and the Chebyshev tails" added: the writer's rerun changed one tail by 8×10⁻¹⁵) |
| A1 F9 = A2 F5 | 689 | identical New texts: "The trace identity is [GW92, Proposition 2.1], where Goodey and Weil note that for d = 3 it was observed by Blaschke; the lemma is known in substance; see also [Wei76]." |
| A1 F10 | 106, 991 | "Mielke-Sulz [MS26] gives a proof of … and Chen, Feng, Li, Xi and Xu [CFLXX26] give one for d = 3"; "The main theorem of the preprint [MS26] concerns the minimizers of P among bodies of revolution and does not settle Lemma S" |
| A2 F1 | 70 | abstract: "Numerically, the scalar equation has nonconstant real-analytic solutions that change sign, so positivity is essential." |
| A2 F2 | 70 | abstract: "for zonoids of revolution with generating density in L^p, p > 2, the reverse inequality would imply that only ellipsoids occur." |
| A2 F3 | 187 | "For a body K as in Theorem E with ΠK = 2π²K and ψ continuous and positive (for instance ψ ∈ L^p, p > 2, by Theorem E(ii)), …" |
| A2 F4 | 198 | merged with A1 F2(b) (row above) |
| A2 F5 | 689 | = A1 F9 |
| A2 F6 | 722 | = A1 F1 |
| A2 F7 | 856 | = A1 F3 |
| A2 F8 | 936 | = A1 F4 |
| A2 F9 (option B) | 973, 978, 1026 | Table 2: ψ(0) of S₄ = 28.580147893. Line 978: "in double precision ψ(0) of S₄ is stable to 13 digits between N = 256 and N = 320, but only the 11 digits shown in Table 2 are reliable". F9b and F9d are not applied, as option B prescribes; line 1026 is unchanged, and it is accurate because the stored 40-digit refinement covers S₁–S₃ only |
| A2 F10 | 978 | "the positivity of ψ is essential in Theorems E and F(b),(c)" → "… is used in …" |
| A2 F11 | 1019 | merged with A1 F8 (row above) |

### Optional suggestions

Applied:
- A1 S1 = A2 S4 (line 823): "in the paragraph after the proof of Theorem 1.3 of [SZ17]" (Remark 1.4 there is about zonoids and centroid bodies).
- A1 S3 = A2 S5 (line 980): "the only negative residuals, −5.9×10⁻¹⁰ in (i) and −3.1×10⁻¹⁵ relative in (ii), both near t = 1, are
  interpolation and rounding errors". The values are from `jensen_pair_bump.json`: −5.86×10⁻¹⁰ at t = 0.99979 and −3.14×10⁻¹⁵ at
  t = 0.9999999.
- A1 S5 = A2 S7 (§9): `sloppypar` replaced by a `\raggedright` group around the file list; underfull boxes 7 → 0.
- A1 S6 (this file): the code-table rows and the H3 row are corrected (see below).
- A2 S1 (line 70): "Without rotational symmetry, an origin-symmetric solution …" (one sense of "symmetry").
- A2 S2 (line 70): "Its nonnegative solutions with ψ ∈ L^p, p > 2, are smooth and positive" (S₁–S₄ are L^p and not positive).
- A2 S3 (line 772): "the quantities α_g and α_g + tα_g′ of [MS26]". For the same reason, line 740 now says "These eigenvalues are
  computed …", because Prop 6.6 concerns the eigenvalues πU, πW of M_g and not the radii.
- A2 S6 (Table 2), in a modified form. The caption now gives N: "σ_min the smallest singular value of the discrete Jacobian at the
  largest N of the double-precision refinement (N = 256; N = 320 for S₄)". The printed S₁–S₃ values had come from different N
  (they vary by up to 14% between N = 48 and N = 256), so they were replaced by the N = 256 values of `r8_refine_N32_seed0.txt`:
  0.013 → 0.014 (1.37×10⁻²), 0.098 → 0.097 (9.73×10⁻²), 0.0023 → 0.0024 (2.36×10⁻³). S₄ keeps 0.00037 (3.70×10⁻⁴ at N = 320,
  `r8_refine_osc_N96_seed22.txt`).

Skipped:
- A1 S2 (theorem number for [SKM93, §3.1]): the book was not accessible to either auditor or to the writer, and the section
  locator is correct.
- A1 S4 (add the interrupted N = 64 oscillatory run to Table 1): its stored output records only start 45 and no start count, so
  the row would rest on the record alone; the run is already listed in §9.

### Writer's checks for this revision

- Every Old text was asserted to occur exactly once before it was replaced: 32 replacements by one script, then one more for
  "and the Chebyshev tails". The script was kept in `/tmp`, not in the repository.
- Table 1 numbers.
  - I reran `code_audit1_v2/check_spurious_n40.py` from a copy in `/tmp`; it imports the paper's `newton_search.py`. For both
    starts (10 and 138) it gives ψ(0) = 27.461416 at n = 40 and 28.574715 at n = 80.
  - The n = 40 value is in `newton_search_n40.json`. The n = 80 value is in no stored file of `code/` (variant B adds no code).
  - `signed_solution.json` records the deflated search at n = 48 with 400 starts. Its four solutions are S₂, an under-resolved
    S₃, and two with `stable_in_n` false (ψ(0) = 28.324 and −82.20).
  - `r8_positive_lm_*.txt` print the minima 0.469 (undeflated) and 0.439 (deflated), so 0.46 and 0.43 are valid bounds.
- S₄. `r8_highprec.py` on the stored `r8_search_osc_N96_seed22_sol1_N320.npy` at N = 320 (one thread, copy in `/tmp`, about
  4 min) gives:
  - ψ(0) = 28.58014789312916846410053, the value audit 2 found;
  - final residual 1.4×10⁻³⁶;
  - |F_double − F_40| = 3.7×10⁻⁹ at the double-precision solution.

  This output is not stored in `code/` (option B).
- §9. `r8_refine.py` on `r8_search_N32_seed0.npz` (one thread), compared with the stored file:
  - ψ(0) differs by at most 1.0×10⁻¹³ (one unit of the last printed digit);
  - ψ(1) − ψ(0)² by up to 8×10⁻¹³;
  - the Chebyshev tail by up to 8×10⁻¹⁵;
  - jet1 by up to 6×10⁻⁸ and jet2 by up to 1.4×10⁻³;
  - every other field is identical.
- Jacobian at ψ ≡ 1, by hand.
  - R[s^k] = (−1)^k s^k + lower terms.
  - π⁻¹𝓕[t^k] = 2(k+1)b_k(1 − t)^k, with (k+1)b_k = |P₂ₖ(0)|.
  - So the diagonal of J = R(I − π⁻¹𝓕) is (−1)^k(1 − 2P₂ₖ(0)) = −1, −2, 1/4, −13/8, 29/64, …
- S₃ digits. `r8_highprec.txt` at N = 128 and N = 160 agree to 21 significant digits; both round to −10.988483295058898331 at 20.
- Markers.
  - ‡ is now on six items: Lemma 4.7 (465), the Case B bookkeeping (496), Prop 4.13 β > 0 (573), Rem 6.5(c) (722), Rem 6.14 (823)
    and the S₄ values (978).
  - † is now on twelve items: Rem 6.5(c) left the thirteen.

### Corrections made in the Version 2 section below (noted by audit 1)

- H3 row: "2 to a spurious solution (changes by 86)" corrected (A1 F5; 86 was the sup-norm change, and ψ(0) changed by 1.1).
- H10 row and item 4 of "Items for the paper auditors": the SZ17 locator (A1 S1).
- Code table: the `r8_refine` row (A1 F8), and the `signed_solution` row made precise.
- The paragraph on the blind reconstruction: "condition number 15.7" is marked as dropped in this revision.

### Build report

- Fresh directory `/tmp/pbfp-v2r1-final`; four passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`, each rc = 0;
  only `main.pdf` copied back.
- 0 errors; 0 warnings (no undefined references or citations, no multiply defined labels); no "??" in the PDF text;
  **0 overfull and 0 underfull boxes** (version 2: 7 underfull).
- 28 pages; all fonts embedded; PDF Title unchanged, Author "Curated by Paata Ivanisvili", Creator and Producer empty.

### Items for the confirmation round

1. Rem 6.5(c), the new ‡ argument, and the line-198 wording "(c) is elementary and was written for this paper". The latter
   merges audit 1's F2(b) text with the ‡ ruling.
2. Line 936: the merged wording (audit 1's statement, audit 2's reason, no condition number).
3. Table 2, the σ_min column. Suggestion A2 S6 was applied in a modified form: the values changed to N = 256 (S₁–S₃) and N = 320
   (S₄). Please check them against `r8_refine_N32_seed0.txt` and `r8_refine_osc_N96_seed22.txt`.
4. Table 1, "28.57 at n = 80". This value comes from audit 1's script (rerun by the writer), not from a stored file of `code/`.
5. Line 978, "only the 11 digits shown … are reliable". This rests on the 40-digit runs of audit 2 and of the writer, neither of
   them stored in `code/` (option B).
6. §9: "and the Chebyshev tails", which goes beyond both New texts.
7. Line 740: changed as a consequence of A2 S3.
8. The abstract: four changes (A2 F1, F2, S1, S2); please read it as a whole.

## Version 2

Status: **VERSION 2, written 2026-12-10 (02:57–03:40 UTC), not yet audited.** Paper 94.

- `main.tex` md5 `aec7a7849665ad031c7edced2b862d2d`, `main.pdf` md5 `271f9130d81bdc95104e984ca43233fc`, **28 pp.** (version 1: 15 pp.). `main.tex` has 1108 lines.
- Title: *Fixed points of the projection body operator in ℝ³: prisms, mixed configurations, bodies of revolution and a scalar equation*.
  Choice: the version-1 title is kept and minimally extended. "Mixed configurations" now covers a theorem (the exclusion of type
  𝒞ₙ) instead of an open lemma, and "and a scalar equation" names the main new object of §6. The running head
  ("Fixed points of the projection body operator") and `pdftitle` are updated to match.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are unchanged.
  The acknowledgment is exactly the prescribed acknowledgment sentence. No other company names, AI products or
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
| H3: digits, decay rate, sign of W | corrected ∫ψ (0.84104628, 0.62822424), S₃ values, ρ ≈ 2.3 (2.26–2.39), Newton table "17 to S₁, 2 to one unresolved solution (ψ(0) = 27.46; 28.57 at n = 80)" (corrected in Revision 1; version 2 said "2 to a spurious solution", with a sup-norm change of 86 given as the change of ψ(0)); "only U changes sign; 2πW < 0 throughout for S₂, S₃" | §7.4, Tables 1, 2 |
| H4: Lemma M numerics reporting | both test bodies reported; the independent n = 3 non-round check with sensitivity tests (10⁻² to 0.7, 2.7 to 5.3) | §7.5 |
| H5: converse of Cor 2.2 needs C²; attribution | converse stated with h_K ∈ C²; "the determinant form is due to Weil [Wei76], as recalled in [SZ17, §2]" | Cor 6.3 and the sentence after it |
| H6: "mean width equals surface area" | "∫h_K dH² = ∫f dH² = S(K)"; Chen et al. mentioned neutrally for all bodies in ℝ³, conditional | Rem 6.5(a), (b) |
| H7: test functions do not see the equator | "determine an even zonal measure charging no equator, which is the case here by strict convexity" | proof of Prop 6.8(d) |
| H8: (E′) for non-continuous densities | the hostile's lemma stated once as Lemma 6.9 (with the automatic integrability remark) and used in Thm E(ii), Thm 6.15 via Thm F, Cor 6.13 and §6.8 | Lemma 6.9 |
| H9: "triangular bijection" | "for each J ≥ 1 … with a₀ fixed … at order 0, ψ(1) = ψ(0)²" | Prop 6.18 |
| H10: labels of Cor 4.2 and Rem 4.3 | Hausdorff form is the theorem (Cor 6.13); the Banach–Mazur form is Rem 6.14, completed with the two missing steps, marked ‡, and the paper says it is a remark because the completion is unchecked; SZ17 point located (in the paragraph after the proof of their Thm 1.3; version 2 said "the remark after", corrected in Revision 1) | Cor 6.13, Rem 6.14 |
| H11: citations | Ivaki = [Iva18] (Mathematika 2018) only, and only for the local uniqueness theorem (stated exactly); Petty [Pet71] for the conjecture; P(ΠK) ≤ P(K) is Schneider's | §1.2, §6.9 dynamics, Cor 6.13 |
| H12: split novelty labels | known / known in substance / new as in the hostile's §6.2 table | §1.5 "Novelty of the added results"; sentences after Lemma 6.2, Cor 6.3, Prop 6.6, Prop 6.8 |
| H13: preprints | [CFLXX26] cited directly (MathSciDoc 2608.23001, doi 10.5281/zenodo.21828435); the n ≥ 4 preprint by title and date, "not refereed", organization not named; no result depends on them | §1.2, Rem 6.5(b), bibliography |
| H14: finite ω-limit lemma | "a finite ω-limit set of a continuous map on a compact metric space is a single periodic orbit, here consisting of fixed points, hence one point" | §6.9 dynamics |
| H15: range of α₀ | α₀ ∈ (0, 3/4) | Rem 6.5(c), §8 after Lemma S* |
| H16: factors and class qualifiers | shadow = 2π × flux for K̂ = K/2π with ΠK̂ = πK̂ (factor 2π² for K, Lemma 6.9); class "zonoids of revolution with a density"; Thm F with "absolutely continuous generating measure", ∫ψt^{−1/2} < ∞ | Prop 6.8(d), Lemma 6.9, Thm F |

From the second blind reconstruction: the proof of Thm 4.10 (coordinate-free comparison at a planar face) and the identity of
Prop 4.13 are taken from it (†); its fourth sign-changing solution S₄ is included (†); its 40-digit values of S₁–S₃, its search
counts, condition number 15.7 (dropped in Revision 1) and spectrum check to degree 20 are reported in §7.4; its proof of Thm 6.7 through a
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
| `signed_solution.py` → `.json` | second write-up | Table 1 (deflated Newton) | diagnostics differ ≤ 10⁻¹³ (at most 1.6·10⁻¹⁵ in the reruns of both version-2 audits) | seconds |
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
| `r8_search_osc.py`, `r8_refine.py` → `r8_search_osc_*.txt`, `r8_refine_*.txt`, `.npz`, `.npy` | blind reconstruction | S₄, Table 2 | identical except timing lines; `r8_refine_N32_seed0.txt`: ψ(0) differs ≤ 10⁻¹³, but ψ(1) − ψ(0)² up to 8·10⁻¹³ and the unused jet residuals up to 1.4·10⁻³ (version 2 said "differs ≤ 10⁻¹³"; corrected in Revision 1) | seconds |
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
   (16) and radii α_g, α_g + tα_g′; [SZ17, §2] and the paragraph after the proof of their Thm 1.3 (corrected in Revision 1); [MSY25, Appendix A]; [FBF15].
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
  The acknowledgment is exactly the prescribed acknowledgment sentence. There are no affiliations, addresses or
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
