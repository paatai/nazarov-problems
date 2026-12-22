Curated by Paata Ivanisvili

# STATUS: paper/busemann-k-intersection-local

Status: draft 1, before the paper audits.

- Title: *Volume inequalities for k-intersection bodies near the middle dimension and near ellipsoids*. Problem N118. Draft of 22 December 2026, 05:49–06:01 PT.
- Source target: `targets/busemann-k-intersection-2/` (parts 1–3). Companion paper: `paper/busemann-k-intersection` (final, 20 pages).

| file | md5 | size |
|---|---|---|
| `main.tex` | a7473b997ab2f9a40f497d79e80703d6 | 589 lines |
| `main.pdf` | a8647676911de466d648461d96e8e5b1 | 12 pages (md5 changes with every build) |

Build: `TZ=America/Los_Angeles pdflatex`, three runs; no errors, warnings, overfull or underfull boxes; auxiliary files removed. No git command that writes was run.

## Decision: a separate paper, not a new version of paper/busemann-k-intersection
1. The companion paper is final and passed both paper audits; adding 10–12 pages would reopen all of its 20 pages.
2. The methods are different (rearrangement on the Fourier side; stability analysis), and the two papers need only two lemmas of each other. This paper uses from the companion Lemmas 2.1, 2.3, 2.4 and
   Theorems 1, 2, 3.1.
3. Part 3 can be taken out without touching a finished text.

## Removing part 3 (if one of its checks fails)
Replace `\partthreetrue` by `\partthreefalse` in line 9 of `main.tex`. This removes Section 7 (Theorems 5, 6, 7.3), Section 1.3, one sentence of the abstract, half a sentence of Section 1.4 and five
references. No other text refers to them. Tested: 9 pages, no warnings, no undefined references. To take out only Theorem 6 (or only Theorem 5), delete its statement in Section 1.3 and its subsection in
Section 7, and adjust the abstract and the last paragraph of Section 1.4.

## Statements: sources and checks
| paper | source | checks of the statement | proof in the paper |
|---|---|---|---|
| Theorem 1, Corollary 1 | part 1, Theorem A, A1 | audit and blind: valid; uniqueness for all star bodies from the audit (4.1) and the blind text | blind reconstruction A, Sections 4–6 (shift energy instead of the averaged form; no slicing) |
| Lemma 2.1 | known (Lieb, Beckner); audit A 4.2, blind A Section 3 | both | blind A Section 3 |
| Theorem 2, Corollary 2 | audit A 4.2 ("moment bound"); part 1, A2 | audit; blind for A2 | from Lemma 2.1; credited to Lieb and Beckner |
| Theorem 3 | part 1, Theorem B for n = 2k+1; for all k: audit A 4.3, blind A Section 8 | both | blind A Section 8; existence as in audit A 4.3 |
| Theorem 4(a), Theorem 6.1 | part 2, Theorems C, C′ | both | blind A2, Sections 3–6, with the stronger remainder −log R ≥ c∫min(φ²,|φ|^p) |
| Theorem 4(b) | part 2, Corollary D; direct proof: audit A2 4.1, blind A2 Section 7 | both | blind A2 (7.1) (explicit constant 4n²/(n+2)) |
| exponent 2 optimal | audit A2 item 10, blind A2 Section 8 | both | written out |
| **Theorem 5**, Lemmas 7.1, 7.2 | part 3, Theorem E | **audit and blind running** | part 3, Section 1 |
| **Theorem 6(a), 7.3(a)** | part 3, Proposition G | **audit and blind running** | part 3, Section 3 |
| **Theorem 6(b), 7.3(b)** | part 3, Theorem H | **audit running; not in the blind brief** (statement-only supplement: `constructor_A4.md`, Section 2) | part 3, Section 4, with the two corrections of `constructor_A4.md` |
| Remark 7.5 (Radon transform) | part 3, Section 2 | audit running; checked numerically | short proof in the remark |

Fixes of the audits that are in the text: equality cases without smoothness (A 3.3), Theorem 3 with its existence statement instead of the unproved remark (A 3.2), credits to Lieb, Beckner, Fan–Li–Zhang,
Langharst and Adamczak et al. (A 3.1, 3.4), limit τ → dist(f_K) in the proof of Theorem 4(a) (A2 3.1), φ(t)/|t|^p in Lemma 6.3 (A2 3.2), credits to Christ and Figalli–Zhang (A2 3.3).

## What a referee should check first
1. Theorem 1: Lemma 4.1 (Plancherel for one shift), Lemma 4.2, and the sign argument in the equality case.
2. Lemma 6.3: all error exponents are > 1 because p < 2 < q; the components of φ₁ in H₀ and H₂.
3. If part 3 stays: Lemma 7.2 (stability at k = n/m from Christ's theorem, arXiv:1506.00157) and Step 5 in the proof of Theorem 7.3.

Sources opened while writing: KPZ 2011 (Theorem 1.3, Question 3), Yaskin 2024 (Theorem 5), Adamczak et al. (Theorem 2.2), Christ 2015 (Theorem 1.1), Haddad–Ludwig (Theorem 12), the abstracts of Fish et al. and of
Milman–Shabelman–Yehudayoff. Bibliographic data from Crossref and arXiv. Not opened: Oberlin–Stein, Lutwak–Zhang (both cited as in the audits), Beckner, Lieb, Burchard, Koldobsky's book (as in the companion).
Not in the paper: numerical experiments (`code_A2/` of the target); no counterexample to the conjecture was found for (5,2) in the classes tested.
