Curated by Paata Ivanisvili

# Paper audit 2 — `paper/mps-critical-length` (N138), with version 4 of `paper/mps-inequality`

Tuesday 22 December 2026, 05:33–05:52 PT. The report of audit 1 was not opened.

| File | md5 at the start and at the end |
|---|---|
| `paper/mps-critical-length/main.tex` | 6d047395bc81ce169a2a550347a67da7 |
| `paper/mps-inequality/main.tex` (version 4) | 35b80a6d127817e308b3d769ad4b47c8 |

## Verdict: ACCEPT WITH FIXES (both papers)

FATAL 0, MAJOR 1, MINOR 5. All proofs are complete and correct as printed. The one major issue is a sentence in the abstract and in the introduction (of both papers) that claims more than Theorem 1.7 proves.

Fixes: `code_audit2/fixes.diff` (for this paper; `patch -p1` in this folder; it changes `main.tex` and the first lines of the two scripts) and `code_audit2/fixes_mps_inequality.diff` (`patch -p1` in `paper/mps-inequality`). Both were applied to copies in /tmp and compiled three times: no warnings, no undefined references, no overfull or underfull boxes. The first paper then has 15 pages (two bibliography entries move to a new page), the second has 25.

## Issues

**M1 (MAJOR). "The inequality … if the coefficients lie in a half-plane" is not proved.** Theorem 1.7 bounds the integral from below by c₂LΣRe(ω̄a_j)/j, not by cΣ|a_j|/j. Real coefficients of both signs lie in a closed half-plane (take ω = i), and for them the theorem gives 0. By Remark 9.1 and the sentence after it, exactly this case is open and is equivalent to Nazarov's question. So the sentence in the abstract, read literally, claims an answer to the question that the paper calls open. The correct statement is the one after Theorem 1.7 and in Corollary 1.8 (b): the arguments of the nonzero coefficients lie in an arc of length 2α < π, and the constant is c₂L cos α. The record of the target says the same (`AUDIT.md`, table "what is settled").
Places: this paper, abstract, Section 1.1 (last paragraph) and Section 9 (after Question 9.2); the other paper, abstract, introduction (last paragraph before Section 1.1) and the discussion of Question 9.2. New text in all six places: "if the arguments of the nonzero coefficients lie in a fixed arc of length less than π". The headings "Coefficients in a half-plane" can stay, because the hypothesis of the theorem is Re(ω̄a_j) ≥ 0.

**m1 (MINOR), after Theorem 1.7.** One sentence that prevents the misreading of M1: real coefficients of both signs satisfy the hypothesis with ω = i, but then the right-hand side is 0.

**m2 (MINOR), Section 1.4.** Theorem 5 of Bonami–Révész is a statement on the circle, with a set E and prescribed gaps. The reader is not told how it gives the assertion about the intervals |t| ≤ ½ and |t| ≤ 1. Added: take gaps at least 2 and E = {¼ < |t| ≤ ½}, and replace t by t/2. (I checked this.)

**m3 (MINOR), bibliography.** [BR] and [We] are cited by theorem number, and only the arXiv versions were compared. Added: "numbering as in the arXiv version", as in [JKSW] and [JS].

**m4 (MINOR), `code/free_points.py`, `code/cleared_zones.py`.** The first line of the description says "Section 8"; the remark is in Section 9.

**m5 (MINOR), the other paper, sentence after Proposition 1.1.** "Such as C(1+δ) ≥ cδ^{15/2}" is outdated by the sentence that version 4 adds in Section 1.2; replaced by cδ³.

## Proofs of `mps-critical-length`: line-by-line check

I derived every step again. "Correct" means: complete and correct as printed.

| Statement | Result | Points that I checked in particular |
|---|---|---|
| Lemma 2.1 | correct | Σ_{l>q}2^{−l/2} = (1+√2)2^{−q/2}; telescoping sum; 1/(1−e^{−ε}) ≤ 2/ε |
| Lemma 2.2 | correct | the case m = 0; y > λ for all λ ∈ S_q, q ≤ m−2; use of the third condition in (2.2) only for s ≥ 0 |
| Lemma 2.3 | correct | density of polynomials; x^{X_l−1} ≤ x^{D−1}; subharmonicity of Σ\|W_l\| |
| Lemma 2.4 | correct | π²/4 < 3 |
| Lemma 2.5 (i)–(iii) | correct | (i) for all n ∈ ℤ, as it is used in Section 8; (iii): the three ranges of n, the empty set R |
| Lemma 2.6 | correct | sign of (−1)ⁿP(n) in all cases ν_k = k or ν_k ≠ k; residues |
| Theorem 1.1 | correct | scaling to L = 1; separation (A/2)^{1/2} ≤ 1; B/M and B+H/γ; ε ≤ 1. The closed form (ρA)^{3/2}/L² is right |
| Corollaries 1.2–1.4 | correct | A = (Δ−1)/π; exponent 3; union of translates in 1.3 (b); factor 1/8 in 1.4 |
| Proposition 4.1 | correct | Schur test; both sums of logarithms in (c); D_λ ≥ 1 |
| Remark 4.2 | correct | |
| Lemma 5.1 | correct | size of the clusters; J_B disjoint and disjoint from R; main term −Im ξ/\|ξ−φ_B\|²; cancellation of δ(1−δ) in the lower bound for Q'; \|ξ−z_B\| ≥ ½ on the small circle |
| Proposition 6.1 (new proof) | correct | ‖v−1‖² = δ/(2+δ); 2^q ≤ M; frequencies below the run; i > M through (2.3) and \|v(−x)\| ≤ (1−x)/δ; i ≤ M through Lemma 2.5 (iii) |
| Theorem 1.5 | correct | runs in θ+ℤ may be added to Λ₀; Γ_i satisfies the assumptions on Y in Proposition 4.1 (c) |
| Remark 7.1 | correct | agrees with Theorem H of the other paper |
| Corollary 1.6 | correct | overlapping runs; κR₀ < 1; span ≥ R₀ ≥ K+η |
| Theorem 1.7 | correct | i ≤ j; Σ_{k>i/2}k^{−2} ≤ 2/i for all i ≥ 1; ν(n)+1 ≥ i/2; final constant |
| Corollary 1.8 | correct | |
| Remark 9.1 | correct | mean value 2/π |
| Discussion of Question 9.2 | correct | g ∈ {3/2, 5/2}; the matrix (1/(x+y+g)) has norm π for these g |
| Remark 9.3 | nothing is claimed; the numbers agree with the output of the scripts | |

*Numerical tests (evidence only), own code in `code_audit2/`.*
`check_lemma51.py`: the functions P_λ of Lemma 5.1 for random sets with up to 640 points that satisfy (1.5), also with points at distance 10^{−6} from the integers: sup(1+(y−λ)²)|P_λ(y)| is at most 10.5 and does not grow with the number of points.
`check_prop61.py`: the function F of Proposition 6.1 on a fast Fourier transform grid, with four choices of the phases and runs at the bottom, in the middle and at the top. The relative error on Γ is at most 0.11 (the proof gives 0.32). For alternating phases and a run at the bottom, the sum over the frequencies above Γ grows slowly with M when ε = 1/64 (2.1, 2.7, 3.3, 3.8 for M = 32, 128, 512, 2048). This does not contradict the proof, whose bound is C/ε: for ε = 1 the values are 0.365, 0.390, 0.397, 0.399.

## Version 4 of `mps-inequality`

Version 3 (md5 2295cd4fda7e8f4e21ef5a9d6232027d) was taken from the history of the repository and compared with version 4. Only the lines listed in its `STATUS.md` differ. No theorem, proof, table or constant is changed. Every new sentence was compared with the statement that it quotes:
– exponent 3 (Corollary 1.2), order of L_N(1) (Theorem 1.7), numerics with almost constant argument (Theorem 1.7), Question 9.1 (Corollary 1.6 (a)), last paragraph on L_N(1): correct;
– Question 9.4 (a): after the removal of boundedly many maximal runs in one coset, the other runs in this coset are still separated by elements of the other coset, so Theorem 1.5 applies: correct;
– Question 9.4 (b): one gap ≥ 1+η among K gaps gives span ≥ K+η: correct;
– abstract, introduction, Question 9.2: M1.
The numbers of the theorems and sections that the two papers quote from each other agree with the compiled files.

## Known results, credit, bibliography

Opened: survey of Jaming–Saba (Proposition 2.4, Theorem 4.2, last sentence of Section 4, Section 5 with Question 2); Jaming–Kellay–Saba (Theorem 1.1 (iii); "the question of the validity of this result when T = 1 is open"); Jaming–Kellay–Saba–Wang (Theorem 1.5, the sentences on compactness and on an estimate of the constant; "Also its validity for T = 1/γ is an open question"); Kahane (definition of the "densité supérieure de répartition" by the limit used in the paper, Théorème 4); Bonami–Révész (Theorem 5); Weber (Theorem 1). All are quoted correctly. The sentence of Nazarov was compared with the quotation of the Russian text on the problem sheet, not with the original.
The bibliographic data of BR, HL, In1, In2, JKS, JKSW, JS, Ka, Ko (translation), MPS and We agree with Crossref. Av was not found there; Na and the Russian original of Ko were not looked up there. Not opened: Av, HL, In1, In2, Ko, MPS, Na. (The statement of In2 that is used is proved in the paper, and HL is quoted as in Jaming–Kellay–Saba.)
Two searches (about 05:40 PT) found no earlier result on the weighted L¹ inequality at the critical length for the classes in Theorems 1.5 and 1.7, and no earlier form of Theorem 1.1. The credit is fair. "As far as we know … are new" is justified.

## House style

Author line, `pdfauthor`, the unnumbered Acknowledgments subsection with the required sentence (once), no other product name, no e-mail address: in order in both papers. The two folders contain no diff files except mine, and mine do not touch the acknowledgment.
For the merge: `REVISIONS.md` and `STATUS_v1_to_v3.md` in `paper/mps-inequality` do not have the required first line. Three old audit reports there quote the earlier form of the acknowledgment; they are records and not diffs.

## Request for the problem sheet N138

Line "Our progress", item (A): replace "for all coefficients in a common half-plane, also on every shorter interval" by "for all coefficients whose arguments lie in an arc of length 2α < π, with the constant c cos α, also on every shorter interval". The theorem on the sheet itself and its consequence (a) are stated correctly.
