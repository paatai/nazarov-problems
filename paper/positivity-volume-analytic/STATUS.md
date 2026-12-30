Curated by Paata Ivanisvili

# STATUS — paper/positivity-volume-analytic

**Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)** — 21 December 2026, 17:26 PT. Version 1.1 of 22 December 2026, 02:57 PT: only the statements on priority changed (`REVISIONS.md`); not read by the paper auditors.

**Version 1.3 (20:50 PT, 29 December 2026): smooth metrics, wording; the paper stays FINAL.** In Section 1.5, paragraph "Smooth metrics", "we have no result" now says that this was so when the paper was written, and the note of version 1.2 names Theorem A.1 of the companion paper in place of an announcement. The companion paper is `paper/positivity-volume-smooth` (version 3, final; problem N084). No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `bb2da65dfdafe6b3b531ae2e3542be79`, `main.pdf` md5 `32cde3a20d32b50aed1c8d36e9e6afd8`, 17 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.

**Version 1.2 (19:40 PT, 29 December 2026): smooth metrics.** The abstract said in its last sentence that for metrics that are smooth but not real-analytic the problem remains open; it now says that no bound by a power of log λ holds in general, by a later companion paper: `paper/positivity-volume-smooth`, Theorem 1.1 (draft, paper audit pending; problem N084, `targets/positivity-volume-smooth/AUDIT.md`). A dated note in Section 1.5, paragraph "Smooth metrics", gives the statement and says that the optimal exponent is open. New reference [Iv2] (later numbers of the bibliography moved by one). No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `b2b7146f054dd8dd4091e5a60014a11d`, `main.pdf` md5 `980de2c3d5d0da68797427a14c4cb469`, 17 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `8707491b9981c0f8728263f316f63218`, `main.pdf` md5 `75b865f27196f6a55309f22d810ad5cd`.

- Title: "The sharp local asymmetry bound for Laplace eigenfunctions on real-analytic manifolds of dimension at least three". 17 pages, `amsart`.
- Target: `targets/positivity-volume-analytic` (problems N084 and N227). The checks of the results were not finished when the writing began. The results have since
  passed the hostile audit and the blind reconstruction (`AUDIT.md` of the target, coordinator's verdict 16:12 PT: VERIFIED) and are recorded on the sheets N084 (partial) and N227 (solved). Since 22 December 2026 N227 and part (a) of N084 are recorded as solved in the literature (Z. Wang).

| File | md5 |
|---|---|
| `main.tex` | bb2da65dfdafe6b3b531ae2e3542be79 (version 1.2: b2b7146f054dd8dd4091e5a60014a11d; version 1.1: 8707491b9981c0f8728263f316f63218) |
| `main.pdf` (17 pages) | 32cde3a20d32b50aed1c8d36e9e6afd8 (version 1.2: 980de2c3d5d0da68797427a14c4cb469; version 1.1: 75b865f27196f6a55309f22d810ad5cd) |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull
  boxes. No auxiliary files here. No code folder of the paper: it contains no computation.

## Paper audits

Both audits read the first version (`main.tex` md5 702c0ccbf4d0fd6356742217fc712f26, 16 pages).

| File | md5 | Verdict |
|---|---|---|
| `AUDIT_paper_1.md` | 17869d4a9f87f1e420e6360b131d15c2 | ACCEPT WITH FIXES (fatal 0, major 0, minor 14) |
| `AUDIT_paper_2.md` | aa094e29b4fa8eee6e0c00e1e9d1bc0d | ACCEPT WITH FIXES (fatal 0, major 0, minor 10) |

**Applied:** radii in the proof of Theorem 3(a); definition of β; ε_0 in Theorem 5; uniform analyticity in Lemma 7.1; additive constant in (D); Harnack's inequality in (E1); range of λ in [NPS, Theorem 1.4];
exact statement of [DF, p. 182]; announced work of Logunov and Nazarov with [MW]; credits to [NPS, §2, §7.2] and [DF, Proposition 5.1, Corollary 7.10]; comparison with [Wa]; [Ch]; abstract; references; unused environment.
The content of all theorems, lemmas and propositions is unchanged (Theorem 5 now refers to the number ε_0 fixed in Section 2.2). Two proofs were changed: the radii in Theorem 3(a), and one sentence of explanation in Lemma 7.1.

**Proof of Theorem 3(a), checked with the new radii.** Lemma 3.1 and (3.3) are applied to u(x/6) in B(0,6), so the radii 1/4, 1/2, 0.6, 0.65 of u are 1.5, 3, 3.6, 3.9 there, all in the range (0,4]. N_u(1/4) ≤ N_u(0.6) by monotonicity;
N_u(0.6) ≤ (2 log(0.65/0.6))^(−1) log(H_u(0.65)/H_u(0.6)) by integration (constant 6.25); (3.3) with r = 3, r' = 3.6 bounds H_u(0.6) from below. The rest of the proof does not use radii of u above 1/4.

**Where the final text differs from an audit:**

1. Decision of the coordinator on the preprint of Wang: the clause "with detailed proofs, which we have not checked" (audit 1, #7b) is not in the paper. The paper says what the preprint claims, that it is unrefereed, that the priority for both parts of
   Theorem 3 is Wang's, and that the proofs here are independent of it (they use none of its statements). For the same reason "contains a new proof" (audit 1, #9) became "presents an alternative proof", which is the preprint's own expression.
2. Two proposals for the same point: radii as in audit 2 (0.6 and 0.65; one number changes); definition of β as in audit 1 (it covers open and closed balls, so the extra sentence of audit 2 is not needed); [NPS, §7.2] as in audit 1
   (the source asks the question for the 2-sphere); (D) as in audit 1 (it gives the form of the exponent); Proposition 5.1 of [DF] is credited at both places.
3. Audit 1, #7a: the condition that u is continuous on the closed ball was added, because β is defined for such functions. #8a: shorter sentence, compared with [NPS, §2].
4. Audit 1, #12: the preprint of Charron is an entry of the list of references (title and version from arXiv) instead of a number in the text.
5. Audit 1, #14a: [Iv] is "companion paper, 2026." without a path, as in most other final papers (no mention of working files in a paper).

## Sheets N084 and N227

Neither audit asks for a correction of the sheets. The following replacements (applied to the sheets on 21 December 2026, 17:32 PT) carry the decisions for the paper over to them. Every old text occurs exactly once.

- **N084, status line.** Old: `(claimed first in the unrefereed preprint \cite{Wang}; the proof here is complete and does not use` New: `(claimed first in the unrefereed preprint \cite{Wang}, which has priority; the proof here does not use`
- **N227, status line.** Old: `proof here is complete and does not use it` New: `proof here does not use it`
- **N084, Previous results, item "Eigenfunctions, n ≥ 3"**, after `on all balls see Section~\ref{sec:our}.` add: `Logunov and Nazarov have announced joint work on the distribution of the sign of Laplace eigenfunctions and on the question of \cite[\S7.2]{NPS} at which scale quasi-symmetry breaks down (abstracts of lectures of Logunov at the University of Zurich, 2~December 2022, and at MIT, 16~April 2024). According to \cite[\S1.1]{MW} it extends quasi-symmetry to all smooth closed surfaces. We have not seen this work, and we do not know whether it contains results for $n\ge3$.`
  New reference: `\bibitem{MW} S.~Muirhead, I.~Wigman, \emph{Sign-balance of random Laplace eigenfunctions}, preprint, 2026, arXiv:2604.22567v2.`
- **N084, Credit.** Old: `frequency layers as in \cite{LPS}, a compactness lemma` New: `frequency layers as in \cite{LPS} (for $n=2$ already in \cite[\S2]{NPS}), a compactness lemma`
- **N227, Credit.** Old: `Frequency layers were used before by Logunov, Priya and Sartori \cite{LPS}, and` New: `Frequency layers were used before by Logunov, Priya and Sartori \cite{LPS}, for $n=2$ already in \cite[\S2]{NPS}, and`

## Remark for the coordinator

`paper/local-asymmetry-sharp`, Section 1 ("What remains open", item "Higher dimensions") still says that it is not known how small the ratio can be for n ≥ 3. If both papers go out, this
item should cite the present paper (also noted in audit 2).

The rest of this file was written for the first version. The numbers of all theorems, lemmas, equations and sections are the same in the final version (compared by script).

- Source reports used:

| Report | md5 |
|---|---|
| C = `constructor_A.md` (main source) | ae44d50b8dc8032cd8b16cd833dbe4e1 |
| H = `audit_hostile_A.md` (final 16:06 PT; VALID WITH FIXES, all fixes minor) | b9db4a65d192065be7cd8ef11e573f93 |
| B = `blind_reconstruction_A.md` (P1–P5 VALID) | f81f34b45130090f051ffb74dde6a3b4 |

## Map: statements of the paper → sources

| Paper | Source |
|---|---|
| Theorem 1 (eigenfunctions) | C Theorem 1, §7 |
| Theorem 2 (spheres) | C Theorem 4, §8; the lift to the sphere is the one of B §8.2 |
| Theorem 3 (a), (b) (harmonic functions) | (a) C Theorem 2; (b) C §8 with H §7 (statement for every β ≥ 3) |
| Theorem 4 (polynomials, exact order) | C Theorem 3 and §8 |
| Theorem 5 (local theorem) | C Theorem 0 |
| Section 1.3 (credits) | C §9, H F2–F4 and §5, B §10; every cited statement opened again except those listed below |
| (E1)–(E3), Section 2.3 | C §2 |
| Lemma 3.1, (3.2)–(3.4) | C Lemma 1, (3.1)–(3.3) |
| Lemmas 4.1, 4.2, 4.3 | C Lemmas 2, 3, 4 |
| Lemma 5.1, Proposition 5.2 | C Lemma 5, Proposition 6 |
| Lemma 7.1, Proposition 7.2, Section 7.3 | C §7, Steps 1, 2, 3 |
| Lemma 8.1, Proposition 8.2 | C §8, "Claim" and "Polynomials" |
| Lemmas A.1, A.2 | C Appendix A |

## Corrections from the checks that are included

- H F1: the doubling estimate (D) is stated with radii at most r_g, with the reference [DF, Theorem 4.2(ii)], and η_g ≤ r_g is required.
- H F2: the stronger result of Donnelly and Fefferman for a fixed ball is quoted, and the text after Theorem 1 says that its content is the uniformity over all balls.
- H F3: the claims of Wang are attributed to version 2 of his preprint; version 1 and his credit to Greilhuber, Logunov and Sodin are mentioned.
- H F4: Mangoubi 2010 and Charron–Mangoubi 2024 are cited; from B §10 also Chanillo–Logunov–Malinnikova–Mangoubi 2024. The unrefereed preprint
  arXiv:2608.01345 on the inner radius is named in one clause of Section 1.3 since the final version (audit 1, #12).
- H F5 concerns the problem sheets only.
- B asks for no correction. N ≥ 2 in Theorem 4 is stated.

## Deviations from the main source

1. Notation: θ_1 → η, η_0 → η_g, β(r) → N*(r), the exponent K' → ℓ, the function 𝖧 → q, N_0 and N_1 → T, w̃ and W → v and V.
2. (E3) is Lemma A.2. It is stated for metrics with a holomorphic extension to a complex neighbourhood of relative size 1/4 and for a small constant potential,
   so that one pair of constants c_1, C_1 covers both uses (C has c_2 and c_2').
3. Fact (F3) in Section 7.3 is stated for all λ > 0 and all radii up to diam M. The threshold λ_1 of C is not needed, and the two cases in the proof of Theorem 1 are
   separated at R = 4 b_g λ^(-1/2).
4. The proof of Theorem 2 uses the elementary recursion of B §8.2 for the lift of a homogeneous harmonic polynomial to the sphere (no Gegenbauer polynomials). The recursion was
   checked symbolically for five triples (n, j, N).
5. Theorem 3(a) uses the dilation u(x/8) in place of u(2x/15).
6. Theorem 3(b) is stated for every β ≥ 3, so that Theorem 3 gives the exact order in the question of Nazarov, Polterovich and Sodin.
7. New references: Logunov–Malinnikova (survey, §3.7: the question is repeated), Georgiev–Mukherjee (§4.3.3: expected order), Logunov 2018 (used in Wang's proof), Almgren.

## What a referee should check first

(Written for the paper audits. Both audits derived points 1–6 again and found them correct; for point 7 see their tables of citations.)

1. Lemma 4.2: weak-* limit of the boundary values, exclusion of zeros of α, and v(t) = lim v(t − iε).
2. Lemmas 4.3 and 5.1: doubling on lines, then in all directions (Fubini and the Remez inequality); the order in which the constants are chosen.
3. Lemma A.1 and Lemma A.2, and their use in Lemma 7.1 (c_1, then Λ = 40/c_1, then η_g).
4. Lemma 3.1: the identity for P − R with a varying metric b_r.
5. Theorem 5: growth in a layer from the frequency; thin layers.
6. Lemma 8.1 for n = 3 (singular weight).
7. Citations not opened by the writer: [DF] (Theorem 4.2(ii), Proposition 5.11, p. 182: taken from H, who read the scan, and from later papers that quote them), [GT] (theorem
   numbers 6.2, 6.15, 8.17, 8.20, 9.11 from memory), [BG] (form of the inequality), [Al], [GL], [MN], [Ca] (bibliographic data only). Opened: [NPS], [Wa] (both versions),
   [LPS], [Lo], [Ma], [Ma2], [CLMM], [CM], [GM], [LM] (arXiv versions) and the archived page [Na].

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 6a5730778c382bf18976cebe18285104). Verdict: **CONFIRMED WITH CORRECTIONS**. Corrections applied: P1 (the companion paper has two proofs) and P2 ("as far as we know" in the last sentence of the abstract). No theorem or proof was changed.
