Curated by Paata Ivanisvili

## Version 2.2 (19:16 PT, 29 December 2026): the question is answered in a later paper; the paper stays FINAL

Question 1.1 has a positive answer, for all 0 < p < 1: `paper/random-spectra-zygmund` (final, passed two independent paper audits; problem N233, `targets/random-spectra-compactness/AUDIT.md`), Theorem 1.1 and Corollary 1.2. A dated note at the beginning of Section 1.4 says so, and a pointer to it is in Section 12; in the abstract the sentence "The question remains open, and we do not settle it." is replaced by a reference to the note. New reference [RS]. The other sentences that call the question open describe the state of 22 December 2026. The explicit constants, sharp exponents and rates of this paper are not contained in the new one.
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`, last section.
`main.tex` md5 `78e54b46bb8fdcf60615c21c42c8b706`, `main.pdf` md5 `95079120767108202c29754ef69b1e56`, 26 pages. Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `f7a2a98ea5573e10be08ab585c856fc3`, `main.pdf` md5 `b5e41775d4a7cc35cd47646da4404cc2`. The record of that text follows.

**22 December 2026, 22:48 PT: outdated status sentences corrected.** Section 1.1, the sentence on the union of two spectra: that question is open only for sets of measure at most 1/2 (`paper/zygmund-union-large-sets`, Theorem 1); one reference. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 f7a2a98ea5573e10be08ab585c856fc3, `main.pdf` md5 b5e41775d4a7cc35cd47646da4404cc2, 26 pages. Old and new text: `REVISIONS.md`.

## Version 2.1 (01:01 PT, 22 December 2026): one remark after Theorem 1.9 (Bourgain's theorem with polynomial failure probability); the paper stays FINAL

W. Burstein, A. Iosevich and B. Krause (arXiv:2609.12566v1, 11 September 2026, unrefereed), Corollary 1.2, prove Bourgain's theorem with failure probability n^(-B) and a constant that depends only on q and B. As A_n can be realised as a subset of the random set considered there, part (a) of Theorem 1.9 holds with that probability. The remark after the theorem says so; one reference added.
No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 2.1".
26 pages. `main.tex` md5 `65f1483906fec255dc90bc58a9fd45d9`, `main.pdf` md5 `d029bdafa41d7e8cb6e550ecf1c9ab17`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 2, the text before: `main.tex` md5 `a8e7b7198083b6a264476e87476889e6`, `main.pdf` md5 `b51e79079ea050b060debd3da695bcd9`; its record follows. The paper stays FINAL.

# Status — paper/random-sparse-zygmund

## FINAL (version 2; 2026-12-09 04:58 PT). Version 2, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1_v2.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2_v2.md`) PASS WITH FIXES → confirmation PASS. `main.tex` md5 a8e7b7198083b6a264476e87476889e6, `main.pdf` md5 b51e79079ea050b060debd3da695bcd9, 26 pp. History: Version 2: draft (awaiting two paper audits)

- Paper: `main.tex` / `main.pdf`, written in place, **26 pp.** md5: `main.tex` cfb301f8ad002a2bb7e4505cfdfcda54,
  `main.pdf` bb475f7087871e300a33a94660cdbe5e. Three pdflatex passes in a scratch directory under `/tmp` (no auxiliary files in
  the repository): no warnings, no undefined references, no over- or underfull boxes (the first build had overfull boxes of
  6.1 pt, 28.5 pt and 3.7 pt, removed by rewording and one display). PDF Title unchanged, Author "Curated by Paata Ivanisvili",
  Creator and Producer empty. Author line, `pdfauthor` and the acknowledgment line are unchanged; a case-insensitive search of
  `main.tex` and `code/` finds no company or product names except in the required acknowledgment, and no e-mail addresses or
  affiliations.
- Version 1 (FINAL, `main.tex` ca123d00…, `main.pdf` 4865efed…, 18 pp.): record below, unchanged, as history.
- Written from `targets/random-sparse-zygmund/` (md5): `AUDIT.md` 9d89689a… (coordinator's verdict, second pass),
  `constructor_B.md` 9d645f43…, `audit_hostile_B.md` 7dcc3539…, `blind_reconstruction_B.md` f6f8f4ec…, `blind_statements_B.md`
  84e4319c…, `code_B/`, `code_hostile_B/`.

### Changes
- §1.3: Theorem 1.11 (fixed sets), Corollary 1.12 (families of polynomial size; (c) Boolean combinations of ≤ k₀ periodized arcs
  with moduli ≤ n^{C₀} and fixed sets, for μ(E) ≥ n^{−θ} only), Theorem 1.13 (Bohr-type sets E_{D,B}, k-grid sets 𝒮_K(k), all
  D ∈ (ℤ∖{0})^K), Corollary 1.14 (Q(α) on 𝒮_K(k) for every α < 1), with paragraphs on what is new, the range of m, K = 1, and the
  test family of version 1's §11 (now settled). Sentence added after Theorem 1.9.
- New §9 with full proofs: Lemma 9.1 (scalar tails), Lemma 9.2 (random principal submatrices: tail decoupling (9.1) and the
  rectangular matrix Bernstein inequality [Tr2, Theorem 1.6]), Lemma 9.3 (coupling with Bernoulli(2N/n) selectors), Lemma 9.4
  (count of S-components), proof of Theorem 1.11, Lemma 9.5 (grid arcs), proof of Corollary 1.12, Remark 9.6 (the range of m),
  Lemma 9.7 (lattice points), Lemma 9.8 (components for S_L(D), uniformly in D), Lemma 9.9 (product Fejér mean), proofs of
  Theorem 1.13 and Corollary 1.14, Corollary 9.10 (shape of a counterexample).
- Abstract; §1.4 (what remains open: sets depending on A_n, with ≫ n^{2(1−p)} arcs, far from bounded-rank Bohr structure);
  §1.5 (credit and novelty); new §1.6 (Verification; version 1 had no such paragraph); §1.7 (Organization); §10.2 (paragraph
  after Corollary 10.5); §10.3 item (5); new Remark 10.8 (pseudorandom sublevel sets, labelled heuristic; only the expectation
  identity is stated as proved); new §11.3 (numerics); §12 (summary and remaining sets); bibliography [BT], [Tr1], [Tr2].

### Numbering
- Constructor B → paper: Lemma 2.1 → Lemma 9.2 (with Lemmas 9.1, 9.3); Lemma 2.2 → Lemma 9.4; B1 → Theorem 1.11; B2 →
  Corollary 1.12(a),(b); B2′ → Corollary 1.12(c); B3 → Lemma 9.8 (with Lemma 9.7); B4.0 → Lemma 9.9; B4 → Theorem 1.13; B4′ →
  Corollary 1.14; B5 → Corollary 9.10; P6.1 → Remark 10.8. Blind Prop. 4.5 → Remark 9.6.
- Version 1 → version 2: results 1.1–1.10 and Sections 2–8 keep their numbers; §1.6 → §1.7; Sections 9, 10, 11 → 10, 11, 12
  (Definition 9.1 → 10.1, Proposition 9.2 → 10.2, Remark 9.3 → 10.3, Proposition 9.4 → 10.4, Corollary 9.5 → 10.5, Remark 9.6 →
  10.6, Remark 9.7 → 10.7, §9.3 → §10.3, §10.1–10.2 → §11.1–11.2).
- The copied scripts keep their docstrings, which use the constructor's numbering (B1, B4, Lemma B3, [P, …] = version 1).

### Items and checks
"Both" = confirmed by the hostile audit and the blind reconstruction (`AUDIT.md`, second pass, VERIFIED list).

| Paper item | Status | Form used in the paper |
|---|---|---|
| Lemma 9.2 (with 9.1, 9.3) | both | blind's proof: tail decoupling (9.1), P[X ≥ max{e²μ̄, bℓ}] ≤ e^{−ℓ}, Bernoulli(2N/n) coupling with e^{−N/4}; references [Tr2, Thm 1.6] (arXiv v7; complex entries, §2.1), [Tr1, Thm 1.1, Prop. 2.1], [BT, Prop. 1.9] |
| Lemma 9.4 | both | count n·s!·(#S)^s of S-connected (s+1)-sets |
| Theorem 1.11 | both | blind's constants (τ = c/(64L^{3/2}), #S ≤ 1024L³/c², L_n = log(8n^{b+1}), n^{(1−p)/2} ≥ 4100L_n²/c², bound 3/(2c_s(m))); fixes S1 (what is new vs Theorem 1.9(b)), M10 (one threshold n₀(p,s,m,b)); M1 moot |
| Corollary 1.12(a),(b) | both | union bound; (b) uniformly for μ(E) ≥ n^{−θ} (proved with γn^{−θ}) |
| Corollary 1.12(c) | both | correct m-range μ(E) ≥ n^{−θ}; inner grid approximation (Lemma 9.5, blind); fix S2 (only moduli ≤ n^{C₀}; all moduli via Corollary 1.14); M3 (count written out) |
| Remark 9.6 | blind-only | blind Prop. 4.5 from Proposition 1.5: for large n every N-set A has C(E,A) > 2/c_s(m) for arcs with m ≤ n^{−(1−p)−ε′} |
| Lemmas 9.7, 9.8 | both | blind's lattice-point count, uniform over D ∈ ℤ^K, W_n = ⌊n^{(1−p−ε)/K}⌋, no log loss; M4 moot (κ = 0 allowed) |
| Lemma 9.9 | both | ‖ψ‖² ≤ 3kK²/(π(L+1)) via Lemma 8.1 (see flag 1) |
| Theorem 1.13(a) | both (modulo Bourgain/Talagrand) | κ_{K,η}(m,n) ≥ n^{(1−p−ε)/K}/(4Γ(m)); M2 moot; M6 (K = 1 recovers Theorem 1.8(b); new content from K = 2) |
| Theorem 1.13(b) | hostile-only | exponent s_{K+1}, fixed k and m, w.h.p. (M5) |
| Corollary 1.14 | both (modulo Bourgain/Talagrand) | settles version 1's §11 family for all D₁, D₂; with Corollary 1.12(c) (k₀ = 2, C₀ = 1) w.p. → 1 without Bourgain for D₁, D₂ ≤ n (hostile's note) |
| Corollary 9.10 | hostile-only | contrapositive of the proof of Theorem 1.13(a) |
| Remark 10.8 | hostile-only (P6.1(a),(b) VALID; (c) numerical) | labelled heuristic; M7 wording; P6.1(a) (Hille–Hardy bound) omitted, only E∫_E\|f\|² = Nφ(m) stated |
| §11.3 numerics | hostile-checked numbers | M8 and M9 wording; numbers from `code/summary_v2.txt` |
| Paragraph after Cor. 1.12: fixed E, all D ∈ ℕ, constant 3/(2c_{s₂}(μ(E))), no Bourgain | new in the paper | Lemma 3.1 for D ≥ n plus Corollary 1.12(a) with A₀ = 1, s = s₂ |
| Paragraph after Thm 1.11: the event cannot be chosen independently of E (small m) | new in the paper | Theorem 1.8(a) and ℓ₂ > s₁ + 1 |
| Effectiveness numbers in §11.3 | new in the paper | paper's constants (p = 0.6, m = ¼, s = 2, b = 1): conditions need n ≥ 10^{94.49}, first term ≤ ½ only for n ≥ 10^{223.55} (the audit's 10^{227}, 10^{56} refer to the constructor's constants) |
| §1.4, §1.5, §1.6, §10.2, §10.3(5), §12, abstract | new in the paper (text) | — |

### Flagged items (for the paper audits)
1. Γ(m) = (3K²/π)max{16s²/c_s(m)², (4C²/c_s(m))^r} uses the paper's Lemma 8.1 (3/(π(L+1)) per arc) instead of the blind's
   Fejér bound; Lemma 9.9 and the choice L = ⌈kΓ(m)⌉ should be re-checked.
2. New derivation (after Corollary 1.12) that recovers the last statement of Theorem 1.9(b) with constant 3/(2c_{s₂}(μ(E)))
   and without Bourgain's theorem.
3. Theorem 1.13(b) and Corollary 9.10 are audit-only; Remark 9.6 is blind-only.
4. §1.6: the first-pass list is taken from the version 1 record below (VERIFIED items (1)–(5)); the sentence "Section 9 has not
   yet been audited in its written form" must be updated after the paper audits.
5. References: [Tr2, Theorem 1.6] and its §2.1 (complex entries) read in the arXiv v7 text; [Tr1, Theorem 1.1, Proposition 2.1]
   read in the published note; the locator [BT, Proposition 1.9] is taken from [Tr1] (Bourgain–Tzafriri not opened);
   bibliographic data of [BT] (DOI 10.1007/bf02772174), [Tr1] and [Tr2] (DOI 10.1007/s10208-011-9099-z) checked on Crossref.
   Third-party PDFs kept in `/tmp` only.
6. Remark 10.8 and the last sentences of §1.4 and §12 are heuristic or descriptive and say so; "≫ n^{2(1−p)} arcs" refers to
   Theorem 1.10 at the confidence level 1 − η.

### Code (`code/`, evidence only; all files < 50 KB)
- Copied byte-identical (`cmp`) from `targets/random-sparse-zygmund/code_B/`: `common.py`, `b1_nonadaptive.py` →
  `b1_nonadaptive.txt`, `bohr2_adaptive.py` → `bohr2_adaptive.txt`, `pseudorandom_sublevel.py` → `pseudorandom_sublevel.txt`.
  Rerun in `/tmp` (2 threads, `nice -n 10`, about 5 min in all): outputs byte-identical, `bohr2_adaptive.txt` up to its timing
  fields.
- New `summary_v2.py` → `summary_v2.txt` (about 1 s): the counts and ranges quoted in §11.3 and Remark 10.8, the tie
  D ∈ {136, 139, 220, 791} in the run (n, seed, m) = (4000, 1, ½), and the effectiveness thresholds of Theorem 1.11.

### Log
- 2026-12-09 12:23 UTC: version 2 written (main.tex cfb301f8…, main.pdf bb475f70…, 26 pp.); awaiting two paper audits.

# Version 1 record (FINAL; kept as history)

- Target: random-sparse-zygmund (W001-Q5; problem N233). F. Nazarov, *Unsolved problems* web page (University of
  Wisconsin–Madison), Problem 5 "Polynomials with random sparce spectrum" (anchor `pr5` of `unsolvedbody.html`), quoted
  verbatim in §1.1 (Question 1.1 is our reading) from the Internet Archive capture of 28 August 2008; the raw captures of
  2 September 2006, 28 August 2008 and 16 June 2010 are byte-identical (kept in `/tmp`, not in the repository). The original
  spelling "sparce" is kept; the bold-face formulas of the original are set as formulas. **The question remains open**; the
  paper says so in the abstract, in §1.4 ("What remains open") and in §11.
- Paper: `main.tex` / `main.pdf`, **18 pp.**, "On Nazarov's question about polynomials with random sparse spectrum", author
  line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Title as above, Author "Curated by Paata Ivanisvili",
  Creator and Producer empty. Three pdflatex passes, with no warnings, no undefined references and no over- or underfull
  boxes; auxiliary files removed with `latexmk -c`. The only mention of companies or software agents is the required last
  line before the bibliography (`\subsection*{Acknowledgments}`). md5: `main.tex` 39af02b7…, `main.pdf` bab0a8db… (revised
  version, `REVISIONS.md`; audited version: `main.tex` dd0aff8a…, `main.pdf` 833c457e…, 17 pp.).
- Written from `targets/random-sparse-zygmund/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`, `code_A/`, `code_audit/`, `code_blind/`) and `paper/zygmund-union/` (cited as [ZU]: "Curated by
  Paata Ivanisvili, *On Nazarov's question about unions of two Zygmund spectra*, preprint, 2026"). Fixes of `audit_hostile.md`:
  - F1: Theorem 7.1 cites Talagrand's (2.7) (expectation form, real functions, selectors of [Ta, Prop. 2.3]); Lemma 7.2 is the
    real-to-complex reduction (constant 2^{2+1/q}).
  - F2: the equivalence of the bad-subspace bound with Q holds only up to the confidence level: Proposition 9.2 (BS(β) ⟹ Q(α)
    for every α < β; Q(α) ⟹ BS(α)) and Remark 9.3.
  - F3: Conjecture B dropped; Proposition 1.5 shows that no admissible F is polynomial.
  - F4: the quantile statement is a one-way implication (Remark 1.2(d)).
  - F5: (a) Lemma 2.1 takes the maximum over nonempty classes; (b) the arc count in the proof of Theorem 1.3 counts distinct
    endpoints of the components of positive length (≤ 2n − 2 distinct zeros), which handles tangential zeros; (c) concerns a
    statement of `NOTE.md` that the paper does not use.
  - Credit: Theorem 1.9(a) (Bourgain + Hölder for sets of measure close to one) is stated as known in substance from
    Iosevich–Mayeli and Iosevich–Jaming–Mayeli (§1.2 and §1.5).
  - From `blind_reconstruction.md`: the Bourgain-based statements are in fixed-confidence form (Lemma 7.3, Theorem 1.9(a),
    Theorem 1.10, Proposition 9.2(a), Corollary 9.5); probability → 1 is claimed only where the final bound does not depend on
    the confidence parameter (Theorem 1.9(b)). The sharp exponents (Theorem 1.8) require j/(1−p) ∉ ℤ for the upper bound with
    the same exponent; the case j/(1−p) ∈ ℤ is left open (remark after Theorem 1.8).
- Novelty phrasing: Theorem 1.3 (first statement) is credited to [ZU, Theorem 1.7]; Theorem 1.4(a),(b) is called standard;
  Theorem 1.9(a) known in substance [IM, IJM]; the remaining results are "new as far as we can tell" (§1.5).

## Contents and status of the results
Numbering as in the compiled paper. "VERIFIED" means verified by the hostile audit and the blind reconstruction
(`AUDIT.md`, verdict of 23:07 PT, items (1)–(5)).

| Item | Statement | Status |
|---|---|---|
| Question 1.1, Remark 1.2 | reading: F ↦ F(2π·), ⌊n^p⌋ elements, spec P ⊂ A, Q(α); (b) exact spectrum immaterial; (c) n₀ immaterial; (d) Q(α) ⟹ α-quantile of Φ_n(m) ≤ 1/F(m), converse not automatic, Lemma 2.6 suffices | as in `NOTE.md` §§1–3, with fix F4 |
| §1.2 (bullets) | p < ½: R(A_n) bounded w.h.p., positive answer by [Na1, Thm 3.6]; R(A) ≥ N(N−1)/(2n−2); p = 1: negative (Dirichlet kernel) | standard, proofs included |
| Lemmas 2.1–2.6 | residue classes; \|χ̂_F(r)\| ≤ k/(π\|r\|) and μ(F△(F+h)) ≤ 2k\|h\| for F ∈ 𝒜_k; Turán-type bound with c_J(m) = (m/2)(m/28)^{2J−2} for all J ([ZU, Lemma 2.4], argument of [Na1, Lemma 3.3] with [Na1, Thm 1.4]); clusters and Schur test; uniform model (π_t ≤ δ^t, negative correlation); uniformization | VERIFIED as parts of items (1)–(3) (A0.1, A0.2, A4.0; blind Lemma C); constant 4·28^{2s−2}m^{−(2s−1)} = 2/c_s(m) reproduced by the blind reconstruction |
| Theorem 1.3 (§3) | for Λ in n consecutive integers, sup_{μ(E)≥m} C(E,Λ) is attained at E ∈ 𝒜_{n−1} with μ(E) = m; the event of Q equals its restriction to 𝒜_{n−1} | VERIFIED, item (1) (A0.5 / R1); first statement = last statement of [ZU, Thm 1.7] |
| Theorem 1.4 (§4) | (a), (b) ℓ-term progressions and runs present/absent w.h.p. (first and second moments); (c) C([−m/2, m/2]^{(d)}, Λ) ≥ γ_ℓ^{−1}m^{−(2ℓ−1)} via e_a(1−e_d)^{ℓ−1}; (d) every admissible F satisfies F(m) ≤ γ_{ℓ₂}m^{2ℓ₂−1}, ℓ₂ = ⌈2/(1−p)⌉ − 1 ≥ 4 | VERIFIED, item (2) (A2 / R2) |
| Proposition 1.5 (§4) | arc of length m: C(E,Λ) ≥ m^{−1}((J−1)!/(πnm)^{J−1})² (divided differences); with n = ⌈y^{1/p}⌉, y = e^{−1}(eπm)^{−p/(1−p)}: log(1/F(m)) ≥ (c_p − o(1))m^{−p/(1−p)}, c_p = (2(1−p)/(ep))(eπ)^{−p/(1−p)}, so no admissible F is polynomial; converse: log C(E,A) ≤ 2n^p log(28/m) for every N-element A ⊂ [n], so ≤ 2K^p m^{−p/(1−p)}log(28/m) if n ≤ Km^{−1/(1−p)}; remark after the proof: no choice of n gives more than a constant times m^{−p/(1−p)}log(28/m) | audited form ((2p − o(1))m^{−p}log(1/m), converse for n ≤ K/m) blind-checked by paper audit 2: VALID WITH FIXES (fix R1 applied); **the rate m^{−p/(1−p)} (audit 2's O1), the general converse and the remark are new in the revision and await re-check by both referees** |
| Lemma 5.1, Theorem 1.6 (§5) | P(Ω_n) ≥ 1 − n^{1+p−sε}; on Ω_n every D-segment of W = ⌊n^{1−p−ε}⌋ terms has ≤ s points, and C(F^{(D)}, A_n) ≤ 4·28^{2s−2}m^{−(2s−1)} for all D, all F ∈ 𝒜_k with μ(F) ≥ m and k ≤ κ(m,n) ≥ πc_s(m)n^{1−p−ε}/(8s(s+2)log n) | VERIFIED, item (3) (A3, A4.1 / R3) |
| Corollary 1.7 (§5) | explicit F_k independent of n; positive answer for periodized k-arc sets, every fixed k, every confidence level below one | VERIFIED, item (3) (A4.2 / R3) |
| Lemma 6.1, Theorem 1.8 (§6) | (a) w.h.p. an arc (j = 1) and a periodized arc (j = 2) with C ≥ γ_{ℓ_j}^{−1}m^{−(2ℓ_j−1)}; (b) fixed j, k, m: w.h.p. C(E, A_n) ≤ 2/c_{s_j}(m) on 𝒮_j(k); exponent 2ℓ_j − 1 exact if j/(1−p) ∉ ℤ | VERIFIED for k = 1, item (4) (A4.3 / R4); (b) for k ≥ 2, beyond the verified list, blind-checked by paper audit 1: VALID (used in Theorem 1.9(b)) |
| Theorem 7.1, Lemmas 7.2–7.3, Theorem 1.9(a) (§7) | 𝔼Λ_q(S) ≤ K(q) for random selectors of density n^{2/q−1}, 2 < q < 2/p; P[Λ_q(A_n) > 2K(q)/η] ≤ η (coupling, Chernoff, Markov); at confidence 1 − η: ∫_E\|f\|² ≥ (1 − C_q(η)²μ(𝕋∖E)^{1/r})‖f‖², so C(E, A_n) ≤ 2 if μ(𝕋∖E) ≤ (2C_q(η)²)^{−r} | VERIFIED in fixed-confidence form, item (5) (A1 with fix F1 / R5(i)); known in substance [IM, IJM] |
| Theorem 1.9(b) (§7) | 𝓔 totally bounded in measure, inf μ = m₀ > 0: w.h.p. C(E^{(D)}, A_n) ≤ 4/c_{s₂}(m₀/2) for all E ∈ 𝓔 and all D ∈ ℕ | VERIFIED for D = 1, item (5) (A5.1–A5.2 / R5(ii)); the uniformity over all dilates D, beyond the verified list, blind-checked by paper audit 1: VALID |
| Lemmas 8.1–8.3, Theorem 1.10 (§8) | Fejér tail ‖χ_F − σ_Lχ_F‖² ≤ 3k/(π(L+1)); ‖g‖₄⁴ ≤ (1+R)‖g‖⁴ [ZU, Lemma 2.2(a)]; event Ω^Z (R ≤ 2t − 1 on D-segments of W = ⌊n^{2(1−p)−ε}⌋ terms, failure ≤ n^{−1}); window identity (8.2) and the count-free bound \|⟨Yc,c⟩\| ≤ (2L/W)‖g‖² for 2L ≤ W (averaging over the W shifted partitions into windows); at confidence 1 − η, C(F^{(D)}, A_n) ≤ 4/c_*(m) for k ≤ κ′_η(m,n) ≥ a_η(m)n^{2(1−p)−ε}, with κ′_η = max{k : 16⌈kΓ⌉ ≤ c_*W} and a_η = c_*/(128Γ) as in (8.1) | audited form (event Ω^b from Hoeffding's Theorem 4, Schur bound for Y, κ′_η ≥ a_η n^{(3(1−p)−ε)/2}) blind-checked by paper audit 1: VALID; **the bound ‖Y‖ ≤ 2L/W (audit 1's O1) and the exponent 2(1−p) − ε are new in the revision and await re-check by both referees** (Ω^b and [Ho] removed; numerical check 9 in `checks.py`) |
| Definition 9.1, Proposition 9.2, Remark 9.3 | BS(β); BS(β) ⟹ Q(α) for α < β ([ZU, Prop. 3.4] + Thm 1.9(a) + Lemma 2.6; μ_* ∈ (0,1) since Λ_q ≥ 1); Q(α) ⟹ BS(α) with N ≡ 0; equivalence only up to the level | beyond the verified list (A0.3/A6: hostile audit, VALID with fix F2); blind-checked by paper audit 2: VALID |
| Proposition 9.4, Corollary 9.5 | (a) sets within θ_C(m) in measure of periodizations of ≤ κ(m/2,n) arcs: C ≤ 4/c_s(m/2) on Ω_n ∩ {Λ_q ≤ C}; (b) sets within θ′_C(m) = min{m/2, (c_*(m/2)/(8C²))^r} of periodizations of ≤ κ′_η(m/2,n) arcs, C = C_q(η/2): C ≤ 8/c_*(m/2) with probability ≥ 1 − η (on the event Ω′_n of the proof of Theorem 1.10); the missing step: BS for unstructured sets at level β ⟹ Q(α) for α < β − η | (a) and Corollary 9.5 beyond the verified list (new formulation; replaces the Fourier-tail criterion A5.1 and the lemma (ML) of `constructor_A.md` §A6), blind-checked by paper audit 2: VALID; **(b) is new in the revision (audit 1's R3, argument sketched in that report) and awaits re-check by both referees** |
| Remark 9.6 | small-ball form, function ϑ(m): Q(α) ⟺ small-ball statement at the same level (compare [ZU, Thm 1.7(d)]) | beyond the verified list (elementary); blind-checked by paper audit 2: VALID |
| §9.3 items (1)–(3), Remark 9.7 | (1) the Hilbert–Schmidt count of [ZU, Rem. 3.5] is unbounded since R(A) ≥ N(N−1)/(2n−2), and 𝔼‖Q_E‖²_HS ≥ (N²/(8n))Σ_{0<\|r\|≤n/2}\|χ̂_E(r)\|² for fixed E with 0 < μ(E) < 1, N ≥ 4 (Lemma 2.5(iii)); (2) w.h.p. consecutive elements of A_n are ≤ ⌈n^{1−p+ε}⌉ apart, so Lemma 2.4(b) gives nothing for k ≥ πc_s(m)⌈n^{1−p+ε}⌉; (3) Λ_q(A) ≥ cos(π/5)5^{−1/q}N^{1/2}n^{−1/q} → ∞ for q > 2/p, so r ≥ 1/(1−p); Remark 9.7: w.h.p. A_n is a union of ≤ n^{p−1/2+ε} + 1 sets with R ≤ 2t − 1 | proved in the paper; beyond the verified list, blind-checked by paper audit 2: VALID; **the expectation bound in (1) (audit 2's O2) is new in the revision and awaits re-check by both referees** |
| §9.3 items (4)–(5) | windows stop at about n^{2(1−p)} arcs, and Theorem 1.10 reaches n^{2(1−p)−ε}; no union bound over E | heuristic, labelled as such |
| §10 | numerical experiments (Table 1, further checks, including check 9: ‖Y‖ ≤ 2L/W) | evidence only, labelled as such |
| §11 | Q open; summary (log(1/F(m)) ≥ (c_p − o(1))m^{−p/(1−p)}; worst sets up to factors depending only on p, and exponent of m, under j/(1−p) ∉ ℤ); on the event Ω′_n (probability ≥ 1 − η) the uncovered sets are unions of k arcs with κ′_η(m,n) < k ≤ n − 1; test family {(D₁x, D₂x) ∈ B} (no results); Corollary 9.5 sufficient, Proposition 9.2(b) necessary | — |

## Statements beyond the verified list
Items 1–8 were beyond the verified list. Paper audit 1 blind-checked items 1, 3, 4 and paper audit 2 items 2, 5–8, all
VALID (item 2 with fixes), in the audited version. The revision (`REVISIONS.md`) strengthens items 1, 2, 6, 8 and adds
item 9; **the parts marked "new in the revision" await re-check by both referees**.
1. Theorem 1.10 with Lemma 8.3 (the optional A4.4; modulo [Na1, Theorem 3.6] and Bourgain/Talagrand). Audited form
   (κ′_η ≥ a_η n^{(3(1−p)−ε)/2}, using [Ho, Theorem 4]): VALID (audit 1). New in the revision: the count-free bound
   |⟨Yc,c⟩| ≤ (2L/W)‖g‖² (audit 1's O1), the new (8.1) and κ′_η ≥ a_η(m)n^{2(1−p)−ε}; Lemma 8.3 now concerns only Ω^Z_n,
   and [Ho] is no longer used.
2. Proposition 1.5 (no admissible F is polynomial). Audited form (log(1/F(m)) ≥ (2p − o(1))m^{−p}log(1/m), converse for
   n ≤ K/m): VALID WITH FIXES (audit 2). New in the revision: log(1/F(m)) ≥ (c_p − o(1))m^{−p/(1−p)} (audit 2's O1), the
   converse log C(E,A) ≤ 2n^p log(28/m) for all n, and the remark that no choice of n gives more than a constant times
   m^{−p/(1−p)}log(28/m).
3. Theorem 1.8(b) for unions of k ≥ 2 arcs and their periodizations: VALID (audit 1).
4. Theorem 1.9(b) uniformly over all dilates E^{(D)}, D ∈ ℕ (constant c_{s₂}(m₀/2)): VALID (audit 1).
5. Proposition 9.2 and Remark 9.3 (explicit form of A0.3 with fix F2): VALID (audit 2).
6. Proposition 9.4 and Corollary 9.5 (formulation of the missing step): VALID (audit 2). New in the revision:
   Proposition 9.4(b), the extension to the sets of Theorem 1.10 (audit 1's R3).
7. Remark 9.6 (small-ball form): VALID (audit 2).
8. Items (1)–(3) of §9.3 and Remark 9.7 (proved): VALID (audit 2); items (4)–(5) are heuristic and say so. New in the
   revision: the bound 𝔼‖Q_E‖²_HS ≥ (N²/(8n))Σ_{0<|r|≤n/2}|χ̂_E(r)|² in item (1) (audit 2's O2, expectation form only).
9. New in the revision: the description in §11 of the sets not covered on the single event Ω′_n of the proof of
   Theorem 1.10 (Theorem 1.10, Proposition 9.4(b), and Theorem 1.9(a) with η/2).

## References
Eight items ([Ho] was removed in the revision, since the new proof of Theorem 1.10 does not use it). Bibliographic data
checked on Crossref unless stated otherwise; third-party sources kept in `/tmp` only.
- [Bo] Bourgain, Acta Math. 162 (1989), 227–245 (DOI 10.1007/BF02392838); used through Talagrand's form (2.7).
- [IJM] Iosevich–Jaming–Mayeli, Acta Math. Hungar. 178 (2026), no. 1, 220–238 (DOI 10.1007/s10474-026-01589-9);
  arXiv:2502.13786, Theorem 3.7 ("Uncertainty principle in the presence of randomness") checked in the arXiv text; theorem
  numbers refer to the arXiv version.
- [IM] Iosevich–Mayeli, Appl. Comput. Harmon. Anal. 76 (2025), Paper No. 101734 (DOI 10.1016/j.acha.2024.101734); content as
  described in `audit_hostile.md`.
- [JLOV] Jung–Langowski–Ortiz–Vu, Expo. Math. 43 (2025), no. 5, Paper No. 125691 (DOI 10.1016/j.exmath.2025.125691);
  arXiv:2504.18533.
- [Na0] Nazarov's web page, Problem 5; three captures compared (see above).
- [Na1] Nazarov, Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), no. 4, 663–717 (data as in the
  audited [ZU]); numbering checked in the archived English file `paper.tex` (archived copy of 22 March 2023): Theorem 1.4
  (Turán lemma, constant 14), Lemma 3.3, Theorem 3.6 (Zygmund theorem) and the question about two spectra after it.
- [Ta] Talagrand, Acta Math. 175 (1995), no. 2, 273–300 (DOI 10.1007/BF02393307); Theorem 1.1, Proposition 2.3 and (2.7) read
  in the original (the L^{p,1} norm is defined there up to equivalence; Theorem 7.1 says so).
- [ZU] the project's paper `paper/zygmund-union/`; title and numbering checked in its compiled PDF: Lemma 2.1(a),(c),
  Lemma 2.2(a), Lemma 2.4, Proposition 3.4, Remark 3.5, Theorem 1.7 ((b), (d) and the last statement).

## Code (`code/`, evidence only; numpy, scipy and mpmath, fixed seeds, ≤ 2 threads; all files < 50 KB)
- `random_min.py` → `random_min.txt` (search for small eigenvalues, p ∈ {0.55, 0.6, 0.75}, n ≤ 16000, three samples, m ∈ {¼, ½};
  about 20 min on 2 cores); `summarize.py` → `summary.txt` (Table 1 and the counts in §10.1).
- `checks.py` → `checks.txt` (the elementary checks of §10.2; all passed). Check 9 (the bound ‖Y‖ ≤ 2L/W of the proof of
  Theorem 1.10; 90 cases, largest ratio 0.0945) was added in the revision after check 8, so the outputs of checks 1–8 are
  byte-identical to the audited version; rerun with 2 threads, about 10 s.
- `code_audit1/ynorm_check.py`, `code_audit2/prop15_check.py`: the referees' checks of ‖Y‖ ≤ 2L/W and of the inequality
  of Proposition 1.5 with its rate m^{−p/(1−p)} (best ratios 0.0197 for p = 0.6 and 3.94·10^{−4} for p = 0.75, equal to
  c_p).
- `small_m.py` → `small_m.txt` (Proposition 1.5: arc of length 1/n, 160 digits).
- `progressions.py` → `progressions.txt` (Theorem 1.4(a),(b), p = 0.7).
- `arcs.py` → `arcs_n1e5.txt`, `arcs_n1e4.txt` (Theorems 1.6 and 1.8: arcs, periodized arcs, clusters).

## Status
**FINAL** (passed two independent paper audits; round-1 re-reviews: the four flagged strengthenings VALID in both, one minor
change RR1 applied; round-2 confirmations PASS on main.tex md5 ca123d00…, main.pdf md5 4865efed…, 18 pp.).

## Audits
- 2026-12-07 00:24 PT: paper audit 1 (bc-8fa68ab2…) and paper audit 2 (bc-f528a4a5…) launched (time box ~3 h, incremental saving). Blind checks of the
  statements beyond the verified list, derived before reading the paper's proofs: audit 1 items 1, 3, 4; audit 2 items 2, 5, 6, 7, 8.
- 2026-12-07 00:52 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS**. Blind checks, derived before reading the proofs:
  item 2 (Prop. 1.5) VALID WITH FIXES (R1); items 5 (Prop. 9.2, Rem. 9.3), 6 (Prop. 9.4, Cor. 9.5), 7 (Rem. 9.6), 8 (§9.3 (1)–(3), Rem. 9.7) VALID.
  Other proofs and constants hold; five `code/` scripts reproduce byte for byte (`random_min.py` not rerun); quotation verbatim; build and metadata
  fine; Talagrand's (2.7) not checked against the original (inaccessible). Required: R1 (l. 403) the obstruction is not confined to n ≈ 1/m — the
  inequality works up to n ≈ m^{−1/(1−p)}, giving log(1/F) ≳ m^{−p/(1−p)}; R2 (l. 649) contradicts Theorem 1.10 (unstructured unions of up to κ′_η
  arcs) — qualify; R3 (abstract l. 49; l. 175) "we determine the exponent of m" needs j/(1−p) ∉ ℤ; R4 (l. 718) "the worst sets" only up to a factor
  independent of m, and the exponent claim needs 2/(1−p) ∉ ℤ. Optional O1–O7. Paper audit 1 pending.
- 2026-12-07 00:55 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS**, no mathematical error. Blind checks, derived before
  reading §§6–8: item 1 (Theorem 1.10 with Lemmas 8.1–8.3, constants (8.1), [Na1, Thm 3.6] with ε = 1, Bourgain/Talagrand, [Ho, Thm 4]), item 3
  (Theorem 1.8(b) for k ≥ 2) and item 4 (Theorem 1.9(b) uniformly in D) VALID; all other proofs, constants, §10 numbers, citations, build and
  metadata pass (Talagrand's paper not opened; Theorem 7.1's expectation form rests on the hostile audit's reading). Required: R1 (abstract l. 49)
  add the integrality condition (= audit 2's R3); R2 (§11 l. 718) "worst sets up to factors depending only on p" (= audit 2's R4); R3 (l. 720)
  sets near periodizations of ≈ n^{3(1−p)/2−ε} arcs are covered only up to κ(m/2,n) by Prop. 9.4 — add the two-line extension (text in the report)
  or narrow. Optional O1–O5; O1: the count-free bound ‖Y‖ ≤ 2L/W would extend Theorem 1.10 to ≈ n^{2(1−p)−ε} arcs. Reviser launched.
- 2026-12-07 01:23 PT: revisions applied (`REVISIONS.md`). Required changes:
  - audit 1 R1 = audit 2 R3: integrality conditions in the abstract and at l.175;
  - audit 1 R2 = audit 2 R4: §11, with "worst sets up to factors depending only on p" conditional on j/(1−p) ∉ ℤ;
  - audit 1 R3: new Proposition 9.4(b), and §11 restated on the event Ω′_n with the threshold of Theorem 1.9(a);
  - audit 2 R1: the remark after Proposition 1.5;
  - audit 2 R2: the paragraph after Corollary 9.5.

  Optional suggestions: all applied, except that audit 1 O2 is subsumed and the deterministic half of audit 2 O2 is
  declined as false. Strengthenings flagged for re-check: Theorem 1.10 to a_η(m)n^{2(1−p)−ε} arcs via ‖Y‖ ≤ 2L/W
  (audit 1 O1; Ω^b and [Ho] removed); Proposition 1.5 rate (c_p − o(1))m^{−p/(1−p)} (audit 2 O1); Proposition 9.4(b);
  the §9.3(1) expectation bound. `code/checks.py` gained check 9; checks 1–8 are unchanged. main.tex md5
  39af02b7940eac6b990fad7bfd08da46, main.pdf md5 bab0a8db58ef93043cc1c196604a436b (18 pp.). Awaiting confirmation by
  both referees.
- 2026-12-07 01:35 PT: paper audit 2 re-review (round 1, main.tex md5 39af02b7…): **REQUIRED CHANGES (one, minor)** — all four strengthenings VALID
  (Theorem 1.10 via ‖Y‖ ≤ 2L/W incl. the shift-averaging identity, adjacency, the 2L count, the new (8.1), constants, probability bound and all
  downstream statements, with an independent numerical check; Prop. 1.5 rate m^{−p/(1−p)} and the new remark; Prop. 9.4(b); the expectation bound in
  §9.3(1)); all required changes of both reports applied correctly; the declined half of its O2 correctly declined (counterexample valid); clean build,
  PDF current, metadata fine, `checks.py` byte-identical. Remaining: RR1 (l. 662) "Beyond these sets…" omits the sets of measure close to one covered
  by Theorem 1.9(a) — add it to that list. To be applied together with any remaining change of paper audit 1's re-review (pending).
- 2026-12-07 01:43 PT: paper audit 1 re-review (round 1): **REQUIRED CHANGES (one, minor)** — all four strengthenings VALID (Theorem 1.10 re-derived in
  full, P(Ω′_n) ≥ 1 − η; Prop. 1.5 with c_p the best constant this inequality gives; Prop. 9.4(b); §9.3(1)); remaining RR1 = referee 2's RR1.
  RR1 applied by the coordinator with referee 1's exact text (`REVISIONS.md`, round 2); clean three-pass build; main.tex md5 ca123d00…, main.pdf md5
  4865efed… (18 pp.). Round-2 confirmations requested from both referees.
- 2026-12-07 01:45 PT: paper audit 2 re-review (round 2, main.tex md5 ca123d00…): **PASS** — RR1 at l. 662 is the only change from round 1 and is the fix
  asked for; clean three-pass build, committed PDF matches a fresh build, metadata unchanged. Paper audit 1 round-2 confirmation pending.
- 2026-12-07 01:46 PT: paper audit 1 re-review (round 2, main.tex md5 ca123d00…): **PASS** — the only change from round 1 is l. 662, matching its
  RR1 text exactly; clean three-pass build (18 pp.), committed PDF current, metadata unchanged. Status: **FINAL** (passed two independent paper audits).

