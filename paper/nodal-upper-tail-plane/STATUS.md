Curated by Paata Ivanisvili

**22 December 2026, 19:35 PT: outdated status sentences corrected.** The abstract, Section 1.3 and Section 10, question (2), now say that the upper tail at the natural speed R^m is proved in every dimension m ≥ 2 (`paper/nodal-upper-tail-every-dimension`, Theorem 1.1). New reference [Iva26c]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `6ac789e66158a05552e653c1ac0b9389`, `main.pdf` md5 `4598cdcc4c26ab1fa439a5023104c760`, 22 pages. The text before (commit 807d3bcb): `main.tex` md5 `3bb00f62af94a71bb508a1cd7267e5a4`, `main.pdf` md5 `b27f15a0342eb37506457ef47e16a4b8`. Other md5 sums and page numbers in this file are older.

# Status — paper/nodal-upper-tail-plane

- **Title:** "Exponential concentration of the number of nodal components of planar Gaussian fields".
- **Target:** N095 (catalogue P100-Q3), part (a): Nazarov–Sodin, exponential concentration of the number of nodal components for stationary fields that do not consist of
  Laplace eigenfunctions. Source of the question: arXiv:1507.02017 v1, §1.6.3 (quoted in §1.1, compared with the PDF).
- **Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied).** The results are items (25) and (26) of the N095 sheet. They have passed the hostile audit and the
  level-1 blind reconstruction (`targets/natural-upper-tail-tube/`, `targets/natural-upper-tail-bf/`) and are recorded on the problem sheet. The paper gives ONE proof for both classes. It is
  assembled from verified steps; the steps that are new in the text (N1–N13 below) were re-derived in both paper audits, and all of them hold.
- **Paper audits** (audited version: `main.tex` md5 c3f12f6ce2e4f12e5afb8dd24059ea0e, 21 pages):
  - `AUDIT_paper_1.md` (md5 247a78ede87d1593a729c435af7eb811): ACCEPT WITH FIXES, 0 fatal, 0 major, 7 minor (M1–M7).
  - `AUDIT_paper_2.md` (md5 6a3431b8a349fc47eb0d23b50020b08e): ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor (M1–M5).
- **Applied fixes:** credits [Sod16] (§1.1) and [BMM24] (§1.4); volume and pages of [TOS17]; wording of the abstract; order of the sentences in §2.1; one flow for all components in the proof of
  Lemma 8.1; c_k defined and vol_k removed in the proof of Lemma 8.3; unused macro deleted; Acknowledgments as an unnumbered subsection. No theorem and no proof was changed otherwise.
- **Changed because of sheet item (29)** (fields of finite smoothness, upper tail at speed R^m, `targets/upper-tail-finite-smoothness/`, verified after the audited version was written): open problem (1) is rewritten and
  announces the statement; the abstract and §1.3 say that for m ≥ 3 the natural speed is open *for the fields of this paper*.
- **Paper:** `main.tex`, `main.pdf`, 22 pages including the references, amsart 11pt, author line "Curated by Paata Ivanisvili", pdfauthor set, Creator and Producer empty.
  The acknowledgment sentence occurs once, in the unnumbered subsection Acknowledgments; no other mention of tools, models, companies or e-mail addresses. No code, no numerics.
- **Build:** three pdflatex passes in this folder, `TZ=America/Los_Angeles`; final log without errors, warnings, overfull or underfull boxes, undefined references. Auxiliary files removed.
- **md5:** `main.tex` 3bb00f62af94a71bb508a1cd7267e5a4, `main.pdf` b27f15a0342eb37506457ef47e16a4b8 (2026-12-21 17:23 PT).

## Sources

| Key | File | md5 |
|---|---|---|
| [BF] | `targets/natural-upper-tail-bf/constructor_A.md` | 6ee07822840c33c0065d0b92de78137b |
| [BF-aud] | `targets/natural-upper-tail-bf/audit_hostile_A.md` | ea0d09f399b333df13f1a94ad02231ff |
| [BF-bl] | `targets/natural-upper-tail-bf/blind_reconstruction_A.md` | 783f91933f2cae655625bceb36338e6b |
| [T] | `targets/natural-upper-tail-tube/constructor_A.md` | c71ebba5300e75de06215c4a565ad891 |
| [T-aud] | `targets/natural-upper-tail-tube/audit_hostile_A.md` | fee8e041be851ed762dd63811d923918 |
| [T-bl] | `targets/natural-upper-tail-tube/blind_reconstruction_A.md` | f22517c806ea8a649df296014caa4100 |

"Sheet (n)" is item (n) of `problems/N095-*/problem.tex`. "N1", … refer to the list of new material below.

## Paper statement → source in targets → verified?

| Paper | Source | Verified? |
|---|---|---|
| Theorem 1.1 (plane, two-sided, speed R², every level) | sheet (25), (26) | statement VERIFIED |
| Theorem 1.2 (upper tail, speed R², m ≥ 2, every level) | [BF] Theorems 3, 5; [T] Theorem 3 | statement VERIFIED; proof partly new (N1–N6, N9) |
| Proposition 1.3 (lower tail, speed R^m) | (A): sheet (16), `targets/ns09-lower-tail`; (B): sheet (11), `targets/rm-lower-tail` | statement VERIFIED; **proof new (N10)** |
| Proposition 1.4 (lower bound ¼e^{−CR^m}, every Λ) | (A): [BF] Theorem 6, [BF-aud] R2, [BF-bl] Theorem 10.1; (B): [T] Proposition 6, [T-aud] S1, [T-bl] Remark 8.1 | statement VERIFIED; **cut-off new (N11)** |
| Theorem 1.5 (joint tails, every finite set of unit cells) | (A): [BF] Theorems 2(ii), 5; (B): [T] Theorem 2 | (A) VERIFIED; (B) VERIFIED for separated cubes, **without separation new (N7)** |
| Theorem 1.6 (joint exponential moments, m = 2; Lemma U) | (A): [BF-aud] R1, [BF-bl] Lemma 8.4, §12.1; (B): [T-aud] S3, [T-bl] addendum A.2 | (B) VERIFIED; (A) VERIFIED for the Bargmann–Fock field at level 0, **other densities and levels new (N8)** |
| Lemma 2.1 (examples for (B)) | [T] §1; [T-aud] §3.1 | VERIFIED |
| Lemmas 2.2, 2.3, series (2.2) | [BF-bl] Lemmas 1.1, 8.2; [T] (9.5) | **new in this form (N1, N2)** |
| Lemma 2.4 (regularity on all coordinate planes) | [T] Lemma 2.1; [T-aud] F1 | VERIFIED, rewritten |
| Lemmas 3.1–3.3 (inner domain, tall peaks, pairs) | [BF] Lemmas 2.1, 3.1–3.3 | VERIFIED |
| Lemma 4.1, Corollary 4.2 (averaging, selection) | [BF] Lemma 6.1, Corollary 6.2; [T] Lemmas 5.1, 5.2 | merged, **new threshold (N3)** |
| Lemma 4.3 (peaks have property (H)) | (A): [BF] Lemma 5.1 with (M3); (B): [T] Lemma 4.5 | (A) VERIFIED up to constants; **(B) for peaks new (N4)** |
| Proposition 5.1, Lemma 5.2 (density bound) | (B): [T] Lemma 3.1; (A): [BF] Lemmas 7.1–7.4 with (M4) | merged (N5) |
| Lemma 6.1 (Kac–Rice inequality) | [BF] Lemma 8.1; [T] Lemma 6.1 | VERIFIED |
| Proposition 6.2 (separated balls) | [BF] Proposition 8.2; [T] proof of Theorem 1 | merged (N6) |
| Lemmas 7.1, 7.2, Theorem 7.3 | [BF] §9.1, Lemma 9.1, Theorem 2 | (A) VERIFIED; (B) new (N7) |
| Lemma 8.1 (stability) | [T] Lemmas 4.1, 4.2 | VERIFIED |
| Lemma 8.2 (decomposition into tiles) | [BF] Lemma 11.3 | VERIFIED for the Bargmann–Fock field; same proof |
| Lemma 8.3 (ν(ℓ), means on faces) | [BF] §§11.4, 11.5, (M7) | adapted (N9) |
| §8.4 (proof of Theorem 1.2) | [BF] §11.5 | adapted (N9) |
| Remark 8.4 | [BF] §18, last paragraph | remark |

## New in the text compared with the verified reports

Both paper audits checked every item of this list; all hold. The remarks "To check" were written for the auditors.

- **N1 (growth without decay of the covariance; §2.2, Lemmas 2.2, 2.3).** One weight ϖ(Im z) for each class. Σ_u‖h‖²_(u) ≤ C‖h‖²_H and E exp(λ₁Σ_U‖F‖²_(u)) ≤ C^{|U|} follow from
  Plancherel's theorem in x and from the bound of p(ξ)∫e^{−2ξ·y}ϖ^♯(y)²dy. No Borell–TIS inequality. In case (B) this replaces the arguments of [T] with the decay of q.
  *To check:* (2.4); the operator norm of the covariance of the restriction of F to {Re z ∈ V}; D and 3r₀ < τ/2 in case (B).
- **N2 (the field as a series; (2.2)).** F = Σ g_n e_n on D in both cases, with an orthonormal basis of H; this gives the holomorphic extension and its law at once.
- **N3 (one property (H); §4.1).** Threshold n_t ≥ max(2, e^{−t/2}K), constant 1/16, no additional gain factor as in [BF]. *To check:* Steps 2–4 of Lemma 4.1 with this threshold.
- **N4 (case (B) with peaks; Lemma 4.3(B)).** [T] works with cells, critical points in different nodal domains and Milnor's Theorem 3. Here: peaks in balls of the fixed radius r_B = r₀/48, Lemma 3.2 and
  Milnor's Lemma 1, as in [BF].
- **N5 (one density bound; Proposition 5.1).** The bound is ∏_i exp(C_D k_i² + 2(m+1)Σ l). In case (B) centres at distance ≥ 1 suffice, and the interaction of different balls is absorbed in C_D Σk_i². In case (A) general
  a is treated directly (no scaling to a = ½); Steps 3 and 4 are [BF] Lemmas 7.3, 7.4 with these constants. The constant C_D is compensated in Proposition 6.2 by a small θ.
- **N6 (one core estimate; Proposition 6.2).** b₀ = 4(m+1). Step 2 (large suprema) uses Lemma 2.3(b); several balls may have their large supremum in the same cell u. *To check:* the counting of the sets I_u.
- **N7 (Theorem 1.5 for (B) without separation; Lemma 7.1, case (B)).** Small cubes and parity classes; the sums over the classes are combined through Lemma 7.2 with ϑ = 2/m.
- **N8 (Theorem 1.6 for all of (A) and every level).** The zeros on the edges are bounded by Jensen's formula and the density bound of Proposition 5.1 for one point in each ball, in both cases.
- **N9 (bulk; §§8.3, 8.4).** P(𝒜) ≥ 2q₁ from Markov's inequality only (no law of large numbers, no mixing), for both classes. The means on faces come from the one-point Kac–Rice bound and the independence of ∇F(x) and
  D²F(x). Case (B) follows the scheme of [BF] §11 (peaks, tiles, truncation at M of the cell and the face counts), not that of [T] §9.
- **N10 (lower tail; §8.5).** A short proof for both classes, all levels and all m ≥ 2, from an event of probability ≥ δ and Gaussian isoperimetry.
- **N11 (lower bound; §9).** The shift is a quasi-periodic function times ψ(εx/R) with a band-limited ψ, so that its frequencies stay where p is bounded below; one proof for both classes and every Λ. In case (B) p may have zeros.
- **N12 (0 < ν(ℓ) < ∞).** Finiteness from Theorem 7.3(ii), positivity from Proposition 1.4 with Λ = 1.
- **N13 (introduction).** §1.4 (known results, credits) and §1.5 (idea of the proof) are new texts; §10 contains the open problems. "Conditional tails" is understood as the hypothesis of sheet (7), joint tails for *all* local extrema with
  tiny values; it is part of open problem (3).

**Left out on purpose:** components of diameter ≥ δ at speed R^{2m/(m−1)}; the one-box tail with the factor log κ; the factor |Q(ξ)|² in the hypothesis and derivative fields; ensembles (one sentence, [Iva26b]).

## Fixes demanded by the audits → where they are

| Fix | In the paper |
|---|---|
| [BF-aud] F1: Theorem 2 does not give the hypothesis of sheet (7), only its conclusion | open problem (3), last sentence |
| [BF-aud] F2: optimality only at level 0 unless R2 is used | R2 is used: Proposition 1.4 for all fields and levels |
| [BF-aud] F3: Balkema–Tijdeman | §5.2, Step 2, before Lemma 5.2 |
| [BF-aud] F4: measurability | Theorem 1.5 is stated for N_u; outer probability otherwise; §8.1 |
| [BF-aud] F5–F8 | concern the report only |
| [T-aud] F1: regularity on the finer grid | Lemma 2.4 for all coordinate planes; the tiles have corners in ℤ^m |
| [T-aud] F2: McAuley's hypothesis for m ≥ 3 | §1.4, second paragraph |
| [T-aud] F3(a)–(d): Basu–Dembo–Feldheim–Zeitouni; Blaschke products; Cauchy's determinant; Tonelli-Cueto–Tsigaridas | §1.4, first and last paragraphs; end of the second paragraph |
| [T-aud] F4: "natural speed" for m = 3 | the statement is left out |

## Citations

All papers were opened (arXiv or publisher PDF, kept outside the repository) and the cited statements, the quotations and the hypotheses were compared, with these exceptions:

- [BT73]: the paper was not accessible. The inequality is taken from [Wal03], seen as text in a web search; this is said in the paper, and a proof is given.
- [Bor75], Theorem 3.1: seen as text in a web search, not in the PDF.
- [Lim88]: bibliographic data only.
- [TCT24], Theorem 1.1: seen as the text of the repository page, in which the m-th root is lost; the exponent 1/m agrees with their bound for the moments and with the check recorded in [T-aud] §7.
- [TOS17]: volume, number and pages come from the publisher's page (paper audit 1).
- Added with the audit fixes and compared with the sources: [Sod16], Question 7 (author's web version); [BMM24], Assumption 1.1 and Theorem 1.2 (arXiv source), journal data from Crossref.
- [Iva26] = `paper/nodal-concentration-bf`: Theorem 1.1, Propositions 1.2, 1.3, Problem 1.4, Lemma 3.1 compared with its `main.tex`. [Iva26b] = `paper/nodal-upper-tail-ensembles`.

## Internal readings before the audits

Two internal readings (§§2–6; §§1, 7–10) and one complete reading of the text by its writer (after that only cuts in the introduction and in §10, and the credits of [T-aud] F3). No gap was found; missing justifications,
constants and notation were corrected. The two paper audits came after these readings.

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 1c06bc1f138f7e1df9a28ce5d2a687c8). Verdict: **CONFIRMED WITH CORRECTIONS**. Corrections applied: C1 (Section 10, problem (3): in case (A) a slightly stronger local tail is known). In addition problem (1) of Section 10 now gives the range s > m/2 + 2 for the fields of finite smoothness, which was verified after the merge (item (29) of the N095 sheet). No theorem or proof was changed.
