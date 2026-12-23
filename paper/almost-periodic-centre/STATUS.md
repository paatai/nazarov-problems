# STATUS — paper/almost-periodic-centre

**Title.** Almost periodicity at the centre from almost periodicity on the circle

**Problem.** N231 = catalogue W001-Q3: F. Nazarov, "Unsolved problems", problem 3 ("Almost periodic sequence of
analytic functions": almost periodicity of (f_k(0)) from almost periodicity of (f_k(z)) at every z on the circle).

**Status.** **FINAL** (2026-12-08 16:28 PT; passed two independent paper audits: both PASS WITH FIXES on revision 0, and both confirmed revision 1 with PASS — `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, sections "Confirmation round (revision 1)"; revision 1: `main.tex` md5 12a446493582d2457513a7a0253985e3, `main.pdf` md5 7a1818b8d10be502af444d99ed64ae73, 16 pp., commit 374e65bd). (History) Revision 1 was awaiting confirmation by both paper auditors.
- Both independent paper audits passed revision 0 with fixes: `AUDIT_paper_1.md` (PASS WITH FIXES, required fix R1)
  and `AUDIT_paper_2.md` (PASS WITH FIXES, required fix F1).
- Revision 1 applies both required fixes with the auditors' exact texts, together with the cheap optional corrections
  and clarifications. Every change, with old and new text, and the suggestions not adopted are listed in
  `REVISIONS.md`.
- The paper was written from the VERIFIED second pass on N231 (`targets/mini-observations/AUDIT.md`, "Second pass
  on N231 = W001-Q3" and "Coordinator's verdict on N231, second pass (14:52 PT)") and the first pass (O5).
- The writer and the reviser did no git operations.

**Pages.** 16 (amsart); revision 0 had 15. Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, no
affiliation. PDF metadata: Title = paper title, Author = "Curated by Paata Ivanisvili", Creator and Producer empty,
pdfTeX banner suppressed. The only mention of software tools is the prescribed one-line acknowledgment just before
the bibliography.

## Files and md5 sums

| File | md5 (revision 1) | md5 (revision 0, commit 62ed83a7) |
|---|---|---|
| `main.tex` | 12a446493582d2457513a7a0253985e3 | a2ca6507eda1851670be5a33d8423638 |
| `main.pdf` | 7a1818b8d10be502af444d99ed64ae73 | 27c3f094345ad5ffbb91c2a98c5102f4 |
| `code/checks.py` | 95031fb3903df9d9b9a7c96789b0f49b | c6c035e67d8198446db3f4aae59130fa |
| `code/checks_out.txt` | c478c279d1d00b5604668179c4ee9c00 | 36d2ec40500d8e462f95bd37d8dceafb |

The `main.pdf` md5 is that of the shipped file; any rebuild changes it (embedded dates and ID).

**Build.** Copy `main.tex` to a scratch directory (auxiliary files stay out of the repository) and run
`timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex` four times. Final log: no warnings,
no errors, no overfull or underfull boxes, no undefined or multiply defined labels or citations. This was checked by
grep; the only matches are package-info lines of `infwarerr`, `rerunfilecheck` and `uniquecounter`. The bibliography
is inline (no .bib).

## Revision 1 (details in `REVISIONS.md`)

No line of `main.tex` was inserted or deleted (old line n = new line n). No statement of a theorem, proposition, lemma,
corollary, definition or question changed. All label numbers are as in revision 0.
- Audit 1 R1 (required), l. 572: the positive answer for μ ≪ m after Question 3 is now argued from the proof of
  Theorem A(a) (G_z with P_z dm replaced by μ, then Lemma 2.5(ii)). Before, it was argued from Theorem A(b), which
  gives only Bochner almost periodicity.
- Audit 2 F1 (required, = audit 1 O6): `code/checks.py` now cites Remark 4.3, (6.2) and Proposition 6.1. The script
  was rerun, and only labels in the output changed.
- Optional suggestions adopted:
  - audit 1 O1, the first sentence of §8 (l. 550);
  - audit 1 O2 and audit 2 S1, radial limits and f* for N stated before the definition of N⁺ (l. 410);
  - audit 1 O3, precise citations [Dur, Section 2.5 and Theorem 2.11] (l. 410), [Rud62, Theorems 1.7.2 and 2.1.2]
    (l. 227) and [Kat, Section I.7] (l. 276), each checked against the books (`REVISIONS.md` §C);
  - audit 2 S2, "nondecreasing" in the Theorem B row of the table (l. 128), with the cell set on two lines to fit the
    text width;
  - audit 2 S3, bump functions χ_l instead of ψ_l in the proof of Theorem B (l. 438, and in the script's section 4b);
  - audit 2 S4, Proposition 3.3 credited as a short consequence of Lemma 3.2, i.e. of [dLG, Theorem 3.1] (l. 148);
  - audit 2 S6, almost periodic functions on LCA groups in [Kat, Section VII.5] and [Rud62, Section 1.8] (l. 148);
  - audit 2 S8, Clark measures named in Remark 3.5 (l. 318).
- Not adopted: audit 1 O4 (no stable identifier for [Pre] yet), O5 (no location given), audit 2 S5 (same sentence as
  O1), S7 (outside this folder; see "Consequences elsewhere"), and the φ_l half of S3 (no change proposed).
- The added text moves the last four bibliography entries to page 16.

## Sources (md5)

- `targets/mini-observations/constructor_B_N231.md` — 14301ecfeafd2060e3cb99452caf3fb3 (constructor B, second pass).
- `targets/mini-observations/audit_hostile_N231.md` — 2fc03fedc9846716b0e573def804da5c (hostile audit: VALID WITH FIXES, no gap).
- `targets/mini-observations/blind_reconstruction_N231.md` — 332eecd8a0ce945cab5ccf9ef69e0acd (blind, level 1: H1, H2, H3 VALID).
- First pass, cited as [Pre]: `paper/mini-observations/main.tex` 9f389c49e9f1e7456866e81d88faeb97,
  `paper/mini-observations/main.pdf` e1d04a116ac4aa89b543f8a9be8e4362 (Section 4: Lemma 4.1, Proposition 4.2,
  Lemma 4.3, Theorem 4.4, Proposition 4.5; numbering re-checked against the source).
- Source numerics: `code_B_N231/identity_check.py` 848be4209c8b3f0943549d223811c2e6 (output 4596d5968acb12e0023df5c9de79d33a);
  `code_hostile_N231/hostile_checks.py` 698e164f9cd154ac78501556b2a6ba5c (output 7259706b698ed0c990a1bc4703249d41), and its rerun
  of the constructor's check (byte-identical); `code_blind_N231/check_bilinear_parseval.py` eb03b74c27a7668ea698032f63c680ca.
- Nazarov's page: the quote in §1.1 was re-checked word for word against the raw web-archive capture of 16 June 2010
  (`web.archive.org/web/20100616231409id_/http://www.math.wisc.edu/~nazarov/unsolvedbody.html`). The archive index lists
  captures of the problem list on 2006-09-02, 2008-08-28 and 2010-06-16 with identical content digests. The downloaded
  copy was kept in /tmp only.

## Results and their verification sources

"Constructor" means `constructor_B_N231.md`, "hostile §n" means `audit_hostile_N231.md` §n, and "blind §n" means
`blind_reconstruction_N231.md` §n. Novelty verdicts are from hostile §10 and the coordinator's verdict.

| Paper | Content | Constructor | Hostile | Blind | Novelty |
|---|---|---|---|---|---|
| §1.2 | Literal question is false: k ≥ 0 by z^k; k ∈ ℤ unbounded by the 2-adic outer-function family; Besicovitch variant | — (first pass) | AUDIT.md O5, hostile VALID | AUDIT.md O5, blind VALID | cited from [Pre, Prop. 4.2, Thm. 4.4, Prop. 4.5], not reproved |
| (T), Lemma 2.1 | Means, Parseval, M(x ȳ) | (T), Lemma 2.1 | §3 VALID (fix N1) | §0 (standard facts) | KNOWN |
| Corollary 2.2 | M_k(a_k b_{h−k}) = Σ c_λ(a)c_λ(b)e^{ihλ} | Corollary 2.2 | §3 VALID | §1 Steps 3–4 use it | KNOWN (Bohr's convolution theorem) |
| Lemma 2.4 | Uniqueness, δ_{k0} not AP | Lemma 2.3 | §3 VALID | §0 | KNOWN |
| Lemma 2.5 | Countable spectrum ⇒ continuous function on compact metrizable X_Γ | Lemma 2.4 | §3 VALID | §0, §1 Step 5 | KNOWN |
| Lemma 3.1 | Bounded pointwise limits in H^∞ | Lemma 3.1 | §3 VALID | §0 (function theory) | KNOWN |
| Lemma 3.2 | Fibrewise F. and M. Riesz on 𝕋 × 𝕊 | Lemma 3.2 | §3 VALID WITH FIXES (N2, N3) | — | KNOWN (de Leeuw–Glicksberg 1963, Thm. 3.1; Forelli 1967) |
| Proposition 3.3 | Analytic family of discrete measures has no moving atoms | Proposition 3.3 | §3 VALID | — | NEW AS FAR AS WE CAN TELL |
| Theorem R, §4.1 (first proof) | Spectral rigidity | Theorem 1 | §4 VALID | — | NEW AS FAR AS WE CAN TELL |
| Theorem R, §4.2 (second proof) | Two independent boundary points, then the diagonal | — | — | §1 Steps 1–4 (H1 VALID) | — |
| Remark 4.3 | Where k ∈ ℤ and analyticity are used; z^k and the harmonic family | §8.1, §8.2 | §8 VALID (fix N7) | §1.1 | — |
| Theorem A (a), (b) | Natural version: YES; centre AP with spectrum in Λ₀; AP in L^p and C(r𝔻̄) | Theorem A (c), (a), (b) | §5 VALID WITH FIXES (N4) | §1 Step 5 (centre, every z) | NEW AS FAR AS WE CAN TELL |
| Remark 5.1 | No upgrade to AP in the norm of A(𝔻) | Remark 8.4 | §8 VALID | — | NEW AS FAR AS WE CAN TELL |
| Theorem A′ (§6.1) | ∫ log⁺ sup_k \|f_k*\| dm < ∞ suffices, f_k ∈ N⁺ | Theorem A′, Remark 6.1 | §6 VALID (N5) | §2.1 Theorem 2 (VALID; the proof used in the paper) | NEW AS FAR AS WE CAN TELL |
| Proposition 6.1 | Fails in the Nevanlinna class N even with sup_k \|f_k*\| ≤ e^{−1} | — | — | §2.1 Remark (VALID) | — |
| Theorem B (§6.3) | Sharp on the Orlicz scale: no nondecreasing Φ = o(t) works; Besicovitch variant | Theorem B | §6 VALID | §2.2 Theorem 3 (VALID) | NEW AS FAR AS WE CAN TELL (re-tuning of O5) |
| Remark 6.3 | Consistency with A′; non-monotone Φ via Φ♯ | §6 consistency paragraph | §6 | §2.2 (Φ*, consistency) | — |
| Lemma 7.1 | Bounded W/B-AP: bounded approximants, means, algebra, Parseval | Lemma 7.1 | §7 VALID (used in N6) | §0 (mean notions) | KNOWN |
| Theorem C | Averages of bounded measurable W-AP (B-AP) families are W-AP (B-AP), I ∈ {ℤ, ℕ₀} | Theorem C | §7 VALID | §3 Theorem 4 (VALID) | NEW AS FAR AS WE CAN TELL (probably folklore) |
| Remark 7.2 | Theorem C fails for Bohr AP (ζ^k) | §7, remark after Theorem C | §7 | — | — |
| Lemma 7.3 | One-sided definitions agree for bounded sequences | Lemma 7.2 | §7 VALID (optional N6, applied) | §3 Lemma X (VALID) | NEW AS FAR AS WE CAN TELL (probably folklore) |
| Corollary C | Bounded harmonic f_k, k ∈ ℤ or ℕ₀: Weyl/Besicovitch versions YES | Corollary C | §7 VALID | §3 (H3 VALID) | NEW AS FAR AS WE CAN TELL |
| Remark 8.1 | Jensen reduction under sup_k ∫ log⁺\|f_k*\| < ∞ | Theorem A′ proof, Steps 2–3; §8.6 R1 | §6 VALID (N5), §8 (R1 correctly tagged) | — | — |
| Questions 1–3 | Open problems | §8.6 R1, R2, R3 | §8 (correctly tagged open); Question 3 suggested in hostile §11 | — | — |

The paper settles the natural version (Theorem A) and the uniformly bounded Weyl and Besicovitch versions for k ≥ 0
(Corollary C), both of which [Pre] lists as open.

## Fixes of the hostile audit (§9) and where they are applied

| Fix | Content | Where in the paper |
|---|---|---|
| N1 | \overline{c_λ(y)} instead of ambiguous bars; "every limit point" for complex sequences | Lemma 2.1 and its proof; Corollary 2.2 proof |
| N2 | Conditional measures are τ-measurable (AFP Thm. 2.28), not Borel; optional Borel choice cited to Bogachev Ch. 10 | Lemma 3.2 proof |
| N3 | Correct statement and citation of de Leeuw–Glicksberg Thm. 3.1 (ψ(j,n) = j, subgroup t ↦ (e^{it},0)); "even equivalent to m"; Forelli 1967 | Remark after Lemma 3.2; §1.4; bibliography |
| N4 | Theorem A on ℤ without citing Bochner's criterion for ℤ: G_z(x) = ∫A^ζ(x)P_z dm is continuous, G_z∘ι = (f_k(z))_k, Lemma 2.5(ii) | Proof of Theorem A(a); Definition 2.6 only used for (b), with the remark that only one direction for X = ℂ is needed |
| N5 | The Cauchy sentence in the Jensen argument | Remark 8.1 (the paper's proof of Theorem A′ uses division by an outer function, so the Jensen argument appears only there) |
| N6 | Bounded extension in the one-sided Besicovitch case (bound C + 1) | Lemma 7.3(ii), Besicovitch case |
| N7 | "vanish unless ζ = ±1" for the one-sided products of z^k | Remark 4.3 |

## Editorial changes relative to the sources (for the paper auditors)

- Theorem 1 of the constructor is Theorem R; Theorem A is restated with the centre/every-z statement as (a) and the
  vector-valued statements as (b) (constructor (c), (a), (b)).
- Theorem A′ is stated for N⁺ (the constructor's Remark 6.1 merged in) and proved by dividing by the outer function with
  boundary modulus max(1, sup_k|f_k*|) (blind §2.1), which handles every z ∈ 𝔻 at once (no automorphism step).
- Theorem B is proved with the constructor's two-parameter construction (s ∈ {0, log 2}, β = 1 + s); Remark 6.3 adds the
  blind's reduction of a locally bounded Borel Φ to Φ♯(t) = sup_{u≤t} Φ(u).
- Remark 3.5 (Proposition 3.3 needs the hypothesis for every n ∈ ℤ: the moving atom δ_{arg ζ}, and the measures
  N^{−1}Σ_{ξ^N=ζ} δ_{arg ξ}, i.e. the Clark measures of z^N, whose coefficients are analytic in ζ for all n < N but not for
  n = N) is taken from the hostile auditor's adversarial test (hostile §3, Proposition 3.3). The conclusion "no finite
  set of positive indices suffices" and the overview in §1.4 are the writer's wording.

## Numbering map (constructor → paper)

Lemma 2.1 → Lemma 2.1; Corollary 2.2 → Corollary 2.2; Lemma 2.3 → Lemma 2.4; Lemma 2.4 → Lemma 2.5; (Bochner's
definition) → Definition 2.6; Lemma 3.1 → Lemma 3.1; Lemma 3.2 → Lemma 3.2; Proposition 3.3 → Proposition 3.3;
Theorem 1 → Theorem R; Theorem A → Theorem A; Remark 5.1 → proof of Theorem A(a); Theorem A′ and Remark 6.1 →
Theorem A′ (§6.1); Theorem B → Theorem B (§6.3); Lemma 7.1 → Lemma 7.1; Theorem C → Theorem C; Lemma 7.2 → Lemma 7.3;
Corollary C → Corollary C; §8.1–8.2 → Remark 4.3; §8.4 → Remark 5.1; §8.6 R1–R3 → Remark 8.1 and Questions 1–3.
Blind: H1 → §4.2 (second proof of Theorem R); H2 positive half and Nevanlinna remark → §6.1 and Proposition 6.1;
H2 sharpness (Theorem 3) → Theorem B and Remark 6.3; H3 (Theorem 4, Lemma X) → Theorem C, Lemma 7.3, Corollary C.

## Numerical checks (`code/`)

`code/checks.py` (numpy and mpmath), run as
`OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 checks.py > checks_out.txt` (about 3 s, one core). Evidence
only; no proof uses it. Since revision 1 the script's references follow the paper's numbering (Remark 4.3, (6.2),
Proposition 6.1), and its section 4b calls the bump functions χ_l, as the paper does. Sections:
1. Corollary 2.2 for six-frequency trigonometric polynomials (K = 2·10^5): differences 2.5e-5 to 8.8e-5; squares versus moduli.
2. Corollary 2.2 for the limit-periodic sequence a_k = e^{ikt₀}q^{ν(k)+1} (q = 0.3, K = 2^20): differences 7.6e-9 to 2.3e-8.
3. Harmonic family of Remark 4.3: c_{−1}(ζ) = ζ̄ has Fourier coefficient 1 at −1; G_{K,h}(z) → 0 (7.0e-4 at K = 1000) while the diagonal value is z^h.
4. Theorem B: (a) the choice (6.2) of μ_l for Φ(t) = t/log(e + t), s = 0 and s = log 2 (terms equal 2^{−l}); (b) the construction for Φ = √t on a 2^20-point grid, l ≤ 3: |φ_l| = e^{−l} off J_l up to 4.5e-14, φ_l(0) = 1 or 2^l, ∫Φ(log⁺ sup) ≈ 0.545, 0.562 ≤ 0.875.
5. Counting bound Σ_{k≤K} 2^{ν(k)+1} ≥ (log₂K − 3)K, exact for K ≤ 2^18: no violations (minimum ratio 1.2).
6. Proposition 6.1: |φ_l| = e^{−l} on 𝕋∖{1}; ∫ log⁺|φ_l(rζ)| dm ≤ l and ∫ log|φ_l(rζ)| dm = 0.
7. Remark 5.1: values of ψ_l and cos(1/(2l))^{l⁴} ≤ e^{−l²/8}.

## Flagged items for the paper auditors

1. **Second proof of Theorem R (§4.2)** is adapted from the blind reconstruction (§1 Steps 1–4). The blind reconstruction
   is itself the independent check, but this proof had no hostile audit; please check it in full, especially the
   measurability of the two-point coefficients and the step from G_{K,h} to Σ_{λ∉Λ₀} a(ζ,λ)²e^{ihλ} = 0.
2. **Proof of Theorem A′** (division by an outer function, from blind §2.1) differs from the constructor's
   hostile-audited proof (Jensen and compactness). That argument now appears only in Remark 8.1.
3. **Proposition 6.1** (failure in the Nevanlinna class, φ_l = exp(2lz/(1−z))) comes from the blind reconstruction only
   (§2.1 remark); it had no hostile audit.
4. **Remark 8.1** (Jensen reduction under a uniform bound on ∫log⁺|f_k*|) generalizes the constructor's Steps 2–3
   (hostile §6 VALID with N5); it was not blind-reconstructed.
5. **Citations at chapter level or by "compare"** (revision 0; revision 1 made Rudin, Katznelson and the N⁺/Smirnov
   citations precise, see `REVISIONS.md` B2–B4): Bohr's convolution theorem [Boh1, Bes] (compare); Pontryagin duality
   [Rud62, Chapters 1 and 2]; Smirnov's theorem and N⁺ facts [Dur, Chapter 2], [Gar, Chapters I–II]; uniqueness of
   Fourier–Stieltjes coefficients [Kat, Chapter I]; Borel disintegration [Bog, Chapter 10]. Theorem numbers to confirm against the books: AFP Thm. 2.28
   (disintegration) and dLG Thm. 3.1 (as given by the hostile auditor, N2 and N3); Rudin, Real and Complex Analysis,
   Thm. 17.13 (F. and M. Riesz). All twelve DOIs were re-resolved on Crossref (titles, volumes, pages and years match).
6. **Open questions** (§8): Question 1 (Bohr version under sup_k ∫log⁺|f_k*| < ∞, constructor R1), Question 2 (one-sided
   bounded A(𝔻) version: asymptotically almost periodic? constructor R2), the sentence on Theorem R without any bound
   (constructor R3), and Question 3 (singular measures; suggested by the hostile auditor). None was literature-searched
   beyond hostile §10; the writer did not find answers.
7. **Novelty claims** in §1.4 follow hostile §10 and the coordinator's verdict ("as far as we can tell"); Theorem C and
   Lemma 7.3 are called elementary and possibly folklore.
8. **Lemma 7.3(ii)**, Besicovitch case, uses the optional bounded-extension variant (fix N6) with the block choice
   T_{i−1} ≥ 2^{i+2}(C+1)L_i; the bookkeeping was rewritten by the writer and should be re-checked.
9. **Theorem B** is stated for nondecreasing Φ (constructor); Remark 6.3 extends it to locally bounded Borel Φ (blind).
10. **Remark 5.1** (no AP in the norm of A(𝔻)) rests on constructor §8.4 only (hostile §8 VALID; no blind check).
11. **Remark 3.5** is based on the hostile auditor's adversarial test (hostile §3), with the conclusion "no finite set
    of positive indices suffices" added by the writer. The descriptive parts of the abstract and §1.4 are new wording.
12. The summary table in §1.3 uses the abbreviations "B, W, Bes" for Bohr, Weyl and Besicovitch (explained above it).

## Consequences elsewhere (not done here; the writer did no git writes)

- As noted in AUDIT.md, [Pre] (`paper/mini-observations/`) calls the natural version and the bounded Weyl/Besicovitch
  versions open (abstract item (4), "Scope and novelty"). It needs a correction pointing to this paper.
- `problems.yaml` / openness records for N231: coordinator's decision (AUDIT.md: N231 SOLVED in the repository,
  literature status STILL OPEN). Hostile §11 item 3 also asks for a note in `catalog/openness/W001_unsolved_page.md`
  (W001-Q3) that the "key difficulty" recorded there (boundary spectra varying with ζ) is resolved by Theorem R.
- Paper audit 2, suggestion S7. The coordinator's N231 verdict in `targets/mini-observations/AUDIT.md` states
  Theorem A in the A(𝔻) / every-ζ / centre form. The paper proves the H^∞ / almost-every-ζ / every-z form, and both
  paper audits confirm it. The record could say so. This was not done here, because it is outside this folder.

## Compliance

Only `paper/almost-periodic-centre/` was created: `main.tex`, `main.pdf`, `STATUS.md`, `code/checks.py` and
`code/checks_out.txt` (all well under 1 MB). Revision 1 edited only these five files and created `REVISIONS.md`.
The auditors' files (`AUDIT_paper_*.md`, `code_audit1/`, `code_audit2/`) are untouched. No third-party source is
stored in the repository; the book pages consulted for the revision 1 citations were read online only. There are no
company names other than the prescribed acknowledgment line in `main.tex` and publisher names in bibliography entries
(as in the project's other papers), and no e-mail addresses. Computations ran with at most 2 cores at `nice -n 10`
under `timeout 600`.

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 5178cd33309c871fcadc8e74eb570860 (before: 12a446493582d2457513a7a0253985e3), `main.pdf` 16 pages, md5 b785781b80ca75dbaa39bb9c872cc7c3 (before: 7a1818b8d10be502af444d99ed64ae73); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
