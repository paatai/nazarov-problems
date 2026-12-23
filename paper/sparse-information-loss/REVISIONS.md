Curated by Paata Ivanisvili

# Revisions — paper/sparse-information-loss

## Version 1.2 (22 December 2026, 19:35 PT): the dated note revised

1. `main.tex`, line 1024
   - Old:
```
\emph{Note added in version~1.1 (22 December 2026).} Items~1 …
```
   - New:
```
\emph{Note added in version~1.1 and revised in version~1.2 (22 December 2026).} Items~1 …
```
2. `main.tex`, line 1024
   - Old:
```
… with smooth kernels on $L^p(w)$, $1<p<\infty$. For one Riesz transform …
```
   - New:
```
… with smooth kernels on $L^p(w)$, $1<p<\infty$. For all real-analytic kernels of this kind the best power of $[w]_{A_p}$ is known \cite[Corollary~3]{SOF}. For one Riesz transform …
```
3. `main.tex`, line 1024
   - Old:
```
… this bound needs another argument; for $X=L^p(w)$ and one Riesz transform it is proved in \cite[Theorem~5]{SOF} up to a logarithm. The equivalences in \cite[Theorem~A]{Nie} …
```
   - New:
```
… this bound needs another argument; for one Riesz transform it is proved in \cite[Theorem~5 and Remark~9.3]{SOF}. Item~7 has been answered in part, too, for $m$-linear operators on one weight; see \cite[Section~14, item~6]{SOF} and the report quoted there. The equivalences in \cite[Theorem~A]{Nie} …
```

No theorem, proof or number of a statement changed. `main.tex` md5 `acaea414c89787b0c3fce3f7ff3e1a79`, `main.pdf` md5 `4f5b8d0a5f3d7ced537bb03440d7582f`, 26 pages.

## Version 1.1 (22 December 2026, 05:59 PT): a dated note

Before: `main.tex` md5 eaf16e99c44e3de667e6dea1eacea7c2. After: `main.tex` md5 52533a72406977ed888086f9799b76d8, 26 pages, 41 references. The exact change is `note_v1.1.diff`. No theorem, no proof and no open question was rewritten.

| Outdated place | Reason | Change |
|---|---|---|
| §10, item 1: "We do not know the largest loss on one weight in A₂ for other single operators, for instance for one Riesz transform in ℝⁿ, n ≥ 2." | for homogeneous smooth kernels the exponent of [w] is known now, ½ for one Riesz transform (`paper/sparse-loss-one-weight`, Theorems 1, 2) | covered by the note at the beginning of §10 |
| §10, item 2: "We do not know the analogue of Theorem 6 for p ≠ 2." | known now, with sharp exponents (Corollary 3 there) | covered by the same note |
| §1.4, "All operators": the bound C‖T‖² of Nieraeth, Theorem A, for every non-degenerate T | its proof uses [w]_{A₂} ≤ C‖T‖², which fails for one Riesz transform, n ≥ 2 (Theorem 4 and Section 1.5 there); whether the bound itself holds is not known | reference to the note, which says what is and what is not affected |
| References | | new entry [SOF] |

The other items of §10 stay as they are. The note depends on the checks of the new target; see `STATUS.md`.

## Final version (22 December 2026): paper audits 1 and 2 merged

Before (draft 1, the audited text): `main.tex` md5 62fd607aba36de1232a82e97d5b93fe9, 22 pages, 35 references. After: `main.tex` md5 eaf16e99c44e3de667e6dea1eacea7c2, 26 pages, 40 references.
Audit 1: ACCEPT WITH FIXES, fatal 0, major 0, minor 11 (M1–M11). Audit 2: ACCEPT WITH FIXES, fatal 0, major 1 (M1), minor 15 (m1–m15). All 27 points are applied. No theorem and no proof of draft 1 changed in substance; the numbers of Theorems 1–6, of the sections and of the propositions are the same.

**Fixes** ("1-M1" is point M1 of audit 1, "2-m1" is point m1 of audit 2)

| Request | Place | Change |
|---|---|---|
| 1-M1 | abstract, (1) | "and monotonically and quasi-subadditively on \|Tf\|" |
| 2-m10 | abstract, (2) | "all these operators, if they are normalized" |
| 2-m2 | §1.1 | place of the quotation: Section 14, p. 42 of the arXiv version (checked) |
| 2-m1 | §1.1 | version (1) is for m-linear operators, versions (2)–(4) are for linear ones; all weights are scalar |
| 1-M2 | §1.2 | subadditivity of ω is no restriction: explicit majorant (checked: ω*(t)/t does not increase, and the Dini integrals are comparable) |
| 2-m6 | §1.3 | the bound of Li needs a Hölder modulus (checked at the source, Definition 2.1) |
| 2-m9 | Theorem 3(c) | "for all weights σ, w" |
| 1-M3, 2-m7 | §1.3, "One weight" | A₂ theorem: Hytönen, Lerner, Lacey; one constant for 𝒦₀: Hytönen, Roncal and Tapiola, Theorem 1.3; sharpness: Petermichl |
| 1-M4 | §1.3, after Theorem 5 | for H alone Theorem 5 is false, even if σ = w^{−1}; reference to Theorem 6(b) |
| 1-M5, 2-m8 | §1.4, "All operators" | Rutsky: maximal function on X and X′; Nieraeth: sparse operators added; for L²(w) and H Theorem 6(a) improves the exponent 2 of his Theorem A to 3/2 |
| 1-M6 | §1.4, "Two weights" | second result of Rutsky, from X to Y (checked in the abstract of his paper) |
| 1-M7, 2-m3 | §1.4 | Tsutsui, Remark 2.7 |
| 2-M1 | §1.4, new paragraph "One-sided operators"; §10, item 1; references | larger losses for one-sided operators on one weight |
| 1-M8, 2-M1 | §1.4, new paragraphs "Homogeneous kernels" and "Matrix weights" | Honzík and Lerner; for which operators and sizes a power of the characteristic is lost |
| 2-m11 | (5.2) | R ∈ ⋃_{k<K} ℛ_k |
| 2-m13 | proof of (5.7) | the bound for T1_R is used twice |
| 2-m14 | proof of Theorem 2(c) | f in (b) is bounded, its support can be cut off |
| 2-m12 | Lemma 8.1 | what is measurable in u |
| 1-M9 | §10, item 1 | two weights: infinite loss for every single operator in 𝒦₀, by Theorem 2 |
| 2-m15 | §10, item 6 | the functional without (M2) |
| 1-M10, 2-m1 | §10, new item 7 | multilinear operators, matrix weights |
| 1-M11, 2-m4, 2-m5 | references | Hoang and Moen: Arch. Math. (Basel) 109 (2017); title of the paper of Domelevo, Petermichl, Treil and Volberg; new entry Honzík and Lerner |

**Optional additions of the auditors that are used** (complete check: `SECOND_CHECK_optional.md`)

| Addition | Place | Content |
|---|---|---|
| audit 1, `optional_exponents.diff` | Theorem 7, §8.4; abstract; §1.1 (3); §1.3 after Theorem 5; §1.5; §10, item 2 | Theorems 4 and 5 for all 1 < p < ∞ |
| audit 1, `optional_lambda.diff` | Remark 6.2 (the diff had it in §10, item 4) | the exponent C(Λ)δr has to grow linearly in Λ |
| audit 2, `optional_onesided.diff` | Remark 9.4 | one-sided operators: loss at least [w]^{1/2}, also for weights in A₂ |

**Wording and credit by the merger**
- §1.4: Green, Petrov and Wick (arXiv:2511.23313, November 2025) are cited; they noted before Lerner that sparse operators do not satisfy one-sided bounds.
- §1.4: the existence of one-sided operators in 𝒦₀ is shown by an elementary example. Lemma 1.4 of Aimar, Forzani and Martín-Reyes is not cited, because the paper was not accessible to me; their Theorem 2.1 is quoted as in the paper of Lerner.
- The long paragraph on other operators in the diff of audit 2 is divided into three. For homogeneous kernels both statements are kept: the square root of the Dini integral (audit 1) and the power 3/2 for rough kernels (audit 2).
- The comparison with Theorem A of Nieraeth is made once, in §1.4, and not again after Theorem 6.
- Remark 9.4: "no nondecreasing function of ‖T‖_{L²(w)}" in place of "no power".
- The proof of Theorem 7 is divided into three parts; formula (8.3) has a number.
