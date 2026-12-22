Curated by Paata Ivanisvili

# Paper audit 2: `paper/bm-common-approach`

Object: *One construction for the two theorems of Beurling and Malliavin*, `main.tex`, md5 fc4f957e4cc33a319c7f786bef125906 (draft 1, 24 pages). Started 22 December 2026, 03:45 PT; first version 04:27 PT; FINAL 04:35 PT, after a second complete reading. `AUDIT_paper_1.md` was opened only after Sections 1–10 had been saved (04:36 PT); Section 11 and one line of the table in Section 10 were written then; the verdict and the findings were not changed.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 8 (seven concern credit or bibliography; one replaces a normalization in the proof of Theorem 1.5, which is correct as it stands).

- Every proof in the paper was read line by line, twice, and is complete and correct, including the parts that are new in draft 1.
- There is no circular use of Theorem BM1, Theorem BM2 or the multiplier theorem.
- The explicit construction was tested numerically for a positive weight, for prescribed zeros, and for both together; it does what the paper says.
- Abstract and introduction claim exactly what is proved.
- No earlier proof of the harder half of Theorem BM2 without the multiplier theorem and no earlier common approach was found. The claim "as far as we know, the following is new" stands.

The fixes are in `code_audit2/fixes.diff` (tested; 24 pages, no warnings).

## 2. Circularity

| Statement | Uses |
|---|---|
| Theorem 1.1 | Lemmas 2.1, 2.2, 3.1, 4.1, 4.2, Fubini, Zygmund's estimate, Smirnov's theorem |
| Theorem 1.2 | the same, Lemmas 8.1, 8.2, 9.2 (Hahn–Banach in L²(I)), Proposition 9.1 |
| Theorem 1.3, (3)⇒(2) and (4) | the same |
| Theorem 1.3, (1)⇒(3) | Jensen's formula only (Lemmas 10.1, 10.2) |
| Theorem 1.4 | the construction, and the standard bound of log⁺\|F\| by a Poisson integral for functions of exponential type |
| Theorem 1.5 | Theorem BM2 only as its hypothesis, as stated; Lemmas 3.1 and 4.2, Schwarz lemma |
| Theorems 1.6, 1.7 | Theorem 1.1 or its construction, Jensen's formula, Phragmén–Lindelöf, Lemma 13.1 |

The theorem of Smirnov, Zygmund's estimate and the Poisson bound for functions of exponential type are proved in the textbooks without the theorems of Beurling and Malliavin. The elementary factor of small type, ((e^{2πiax}−1)/(2πiax))^K, is written down explicitly; it is not a multiplier in the sense of the multiplier theorem, and the paper says so openly in §1.5.

## 3. Proofs, statement by statement

"Complete and correct" means: every line was verified by hand, with all constants that matter.

| Statement | Result | Points that were checked with special care |
|---|---|---|
| Lemma 2.1 | complete and correct | sign of the harmonic part; use for every y > 0 |
| Lemma 2.2 | complete and correct | also numerically: 2πξk̂+b̂ = π up to 4·10⁻⁵, ∫b = 3.14159247 |
| Lemma 3.1 | complete and correct | order of the choices ε → B → A′ → ϑ → 𝓕 has no circle; (9/4)·16^{1/3} = 5.67 < 6; the bracket is ≤ ε; families with 40 scales tested |
| Remark 3.2, Lemma 3.3 | complete and correct | quotients at most 4.1 and 9.3 |
| Lemma 4.1 | complete and correct | Step 2: s = b is excluded by Step 1 |
| Lemma 4.2 | complete and correct | at most two intervals of the form [0,2^i), [−2^i,0) |
| Proposition 5.1 | complete and correct | (B) keeps the constant ρ(π+O(ε)); this gives the sharp condition σ > D*(Λ) |
| Proposition 6.1, Remark 6.2 | complete and correct | η+πa₁ = πσ₁; the gain in (2.9) pays for μ₀; κ = pθπ/2; f is not zero |
| Proposition 7.1, Theorem 1.1, Remark 7.2 | complete and correct | P₁*u ≥ (L−1)/4 ≥ 4Ω−C |
| Remark 7.3 (one reader so far) | complete and correct | boundary terms k(r/L)·2r → 0; kernel difference ≤ Cε/L(x) |
| Lemma 8.1 | complete and correct | 32π+8π = 40π |
| Lemma 8.2 | complete and correct | constants 33 and 160/δ; overlap 3 |
| Proposition 9.1 | complete and correct | δ₀ = π/(8C₁) |
| Lemma 9.2 | complete and correct | the last double integral is ≤ 2.23 < 4; E(G) ≤ 66E_I |
| Theorem 1.2 | complete and correct | 14θ²δ²\|c\|² ≤ 9·4^j E_c(κ) |
| Lemma 10.1 (new) | complete and correct | 36πσr³ ≤ 27π²σr³; 2400 random cases, no violation |
| Lemma 10.2 (new) | complete and correct | #𝒩·log 2 ≤ 12σr+a; same random cases |
| Theorem 1.3 | complete and correct | all four implications |
| Remark 10.3 (one reader so far) | complete and correct | |
| Proposition 11.1 | complete and correct | 1−τ−τ log(1/τ) ≥ 1−2√τ, since s(1+2 log(1/s)) ≤ 2e^{−1/2} |
| (11.1) (new), Theorem 1.4 | complete and correct | two steps with the heights −h/2 and h/2; tested, no violation |
| Theorem 1.5, Section 12 (new constants) | complete and correct | N_j ≤ σL_j/3; 1/6−2πe/240 = 0.0955 ≥ 1/12; D*(Λ_i) ≤ 5σ/(9m) < σ/m |
| Lemma 13.1, (13.2) (new) | complete and correct | \|b_j\| < 4ℓ₀(x) ≤ (16/3)ℓ₀(a_j) < 6ℓ₀(a_j) |
| Theorem 1.6 | complete and correct | (ii)⇒(i): \|z−t\| ≤ 2.5r ≤ 3r; the mean of −(π/2)r\|sin ϑ\| is −r |
| Theorem 1.7 | complete and correct | 7/16 ≥ 2/5; three families of J⁺; (14.1) with 10ℓ₀ and 11ℓ₀; the case σ ≥ 1 |

The examples in the introduction (Λ = ℤ, Λ = ℤ∖{0}, the function for σ ≥ 1, the logarithmic divergence if L is only Lipschitz) are correct.

## 4. Numerical tests

`code_audit2/construction_test.py`: the printed formulas (1.9), (6.2), (6.3) are evaluated for three examples. Column 3 compares log|O| from the formula with log|canonical product| computed independently from the zeros.

| Example | σ′ / σ | Largest deviation from a constant | Range of log\|O\| | Largest value of log\|O\|+P₁*u−Σlog\|x−λ\| (bounded by (6.5)) | Relative L² norm of f̂ outside [−0.03, σ+0.03] |
|---|---|---|---|---|---|
| (A) Λ = ∅, Lipschitz Ω with 5 peaks of height up to 14 | 0.827 / 0.90 | 6.7·10⁻² | −195 … −24 | 2.09 | 5.9·10⁻⁴ |
| (B) Ω = 0, 218 points in dense clusters | 0.451 / 0.80 | 6.8·10⁻³ | −130 … 0.7 | 1.72 | 1.6·10⁻⁴ |
| (C) both | 1.214 / 1.30 | 6.4·10⁻² | −371 … −60 | 2.66 | 3.6·10⁻⁴ |

`code_audit2/scale_test.py`: Lemma 3.1 for families with 40 scales that accumulate at one point, ε = 1/16. In the growth estimate (3.4) the left side is at most 0.25 of the right side. The excess of the integral in Lemma 3.1(d) over π becomes small when A′ is large and the family is thin, as in the proof (2.83 for q = 10⁻², 0.153 for 10⁻³, 0.0033 for 10⁻⁴, with A′/A = 32).

`code_audit2/jensen_test.py`: Lemmas 10.1 and 10.2, (11.1) and the constants of Section 12.

## 5. Findings

No FATAL and no MAJOR findings. All MINOR fixes are in `code_audit2/fixes.diff`; every old text below occurs exactly once in the audited `main.tex`.

**M1. [Be] has appeared.** Crossref: Trans. Amer. Math. Soc., published electronically 22 May 2026, doi:10.1090/tran/9844, no volume and pages yet.
- Old: `unrefereed preprint, arXiv:2509.21229 (2025).`
- New: `Trans. Amer. Math. Soc. (2026), published electronically, \href{https://doi.org/10.1090/tran/9844}{doi:10.1090/tran/9844}, arXiv:2509.21229.`

**M2. Pages of the main quotation.** It begins on p. 728 and ends on p. 729.
- Old: `p.~729 of the translation`
- New: `pp.~728--729 of the translation`

**M3. Open question (a) is partly covered by the dual criterion.** Theorem 1 of [KTK] holds for every σ > 0, so also for the critical length. It characterizes the zero sets of bounded functions, hence the case Ω = 0 of the question up to one point of Λ (divide by z − λ).
- Old: `in both cases $D^*(\Lambda)=1$. For which pairs`
- New: `in both cases $D^*(\Lambda)=1$. For $\Om=0$ the dual criterion of \cite{KTK} includes this case, up to one point of $\Lambda$, in terms of a supremum over a class of test functions. For which pairs`

**M4. Redheffer's problem.** On p. 41 of [Kh2], directly after the remark that the paper cites, Khabibullin reports that Redheffer had posed the problem of an elementary (in a reasonable sense) direct proof of Theorem BM2 without the multiplier theorem. This is the most relevant historical fact for the paper and should be mentioned.
- Old: `and that the multiplier theorem can in turn be derived from Theorem BM2. Bergman`
- New: `and that the multiplier theorem can in turn be derived from Theorem BM2. He adds that Redheffer had posed the problem of a direct proof of Theorem BM2 that is elementary in a reasonable sense and does not use the multiplier theorem. Bergman`

**M5. Hypothesis of Koosis.** In [Ko1] all weights are even and continuous.
- Old: `by Koosis \cite[\S5]{Ko83a} and by Makarov`
- New: `by Koosis \cite[\S5]{Ko83a} (for even continuous weights) and by Makarov`

**M6. Open question (d): missing credit.** Cohen (Ann. of Math. 202 (2025), 265–307, Theorem 1.4) proved a multiplier theorem in several variables before Vasilyev's paper appeared; for radial functions there are preprints of Bergman and Wei. Three references are added.
- Old: `(d) \emph{Several variables.} Vasilyev \cite{Va25} proved a version of Theorem BM1 in several variables.`
- New: `(d) \emph{Several variables.} Cohen \cite{Co} and Vasilyev \cite{Va25} proved versions of Theorem BM1 in several variables; for radial functions see also \cite{Be2,Wei}.`

**M7. Theorem 1.5, "It uses only the Schwarz lemma and covering arguments" (§1.3).** With the normalization |f_i| ≤ 1 on ℝ the bound in ℂ also needs the Phragmén–Lindelöf principle. With ∫|f̂_i|dξ ≤ 1 it is trivial, and the sentence of the introduction is literally true.
- Old: `and we may assume that $|f_i|\le1$ on $\R$. Then $|f_i(z)|\le e^{2\pi(\sigma/m)|\im z|}$ in $\C$.`
- New: `and we may assume that $\int_\R|\hat f_i|\,d\xi\le1$. By the inversion formula $|f_i|\le1$ on $\R$ and $|f_i(z)|\le e^{2\pi(\sigma/m)|\im z|}$ in $\C$.`

**M8. The test: a second classical way.** Section 6 passes from a superharmonic majorant to an entire function. Bourgain did this with Hörmander's L² estimates; see [Co, §2.1]. No zeros are prescribed there.
- Old: `is a classical device for the construction of entire functions; see \cite[\S3.4]{MNH}.`
- New: the same, followed by `Another way from subharmonic to entire functions, due to Bourgain, uses H\"ormander's $L^2$ estimates; see \cite[\S2.1]{Co}.`

Bibliography: [Be] gets the label [Be1]; new items [Be2] (arXiv:2512.07271), [Co] (doi:10.4007/annals.2025.202.1.4) and [We] (arXiv:2611.35593).

**Remark for the writer (no change needed).** For Ω = 0 the proof of Theorem 1.1 is a proof of the kind that Redheffer asked for, as far as "direct" and "without the multiplier theorem" are concerned. Whether it is "elementary" is a matter of judgement; the paper should not claim it.

No stronger statement and no answer to an open question of the paper was found, so there is no optional diff.

## 6. Abstract, introduction, claims

- The abstract claims Theorems 1.1, 1.2, 1.3, 1.5, 1.6, 1.7, each with its correct hypotheses. "Uses neither of the two theorems, nor the multiplier theorem" is true (Section 2).
- The paper says openly that Theorem 1.1 is not new as a statement and that only the proof is. This is correct and necessary.
- §1.5 says that it is a matter of judgement whether the question is answered. This is the right tone, because the question asks for an "approach".
- "As far as we know, the following is new" is used once, for a precise list.
- The remarks about the two critical examples, about σ ≥ 1 on the integers, and about the failure for scale functions that are only Lipschitz are correct.

## 7. Citations compared with the originals

| Source | Compared | Result |
|---|---|---|
| Mashreghi–Nazarov–Havin | the long quotation; §§0.2, 2, 3.1, 3.3, 3.4; Theorems 1, 2; energy theorem | correct, except the pages (M2) |
| Makarov–Poltoratski | the quotation in §1.1; §§4, 5 | correct |
| Khabibullin 2011 | pp. 40–41 | correct; addition M4 |
| Khabibullin 1994, Krasichkov-Ternovskiĭ, Limani 2026, Poltoratski 2026 | the use of the multiplier theorem in the proof of BM2 | correct |
| Khabibullin–Talipova–Khabibullin | Theorems 1, 2 and §6 | correct; addition M3 |
| Khabibullin–Khabibullin 2021 | Theorem 3 | correct |
| Redheffer 1977 | Theorem 78 and the remark after it | correct |
| Koosis 1983 (two papers), Koosis 1994 | (0.2), §3; §5; construction of the majorant | correct; addition M5 |
| Kahane | §§4, 5 | correct |
| Bergman 2026 | Theorem 2 | correct; M1 |
| Baranov–Havin | Theorem 1.2 (arbitrary integer-valued function k) | correct |
| Vasilyev 2024 | regularized systems of intervals | correct |
| Borichev–Nazarov–Sodin; companion papers | the theorem on Bernstein classes; Theorems 1.3 and 1.7, titles | correct |

All printed bibliographic data with a DOI agree with Crossref. Not opened: Vasilyev 2025 (Math. Ann.), Poltoratski 2013 and 2015, and the books. The sentences about them are standard.

## 8. Novelty

Searched on 22 December 2026: arXiv, Crossref, zbMATH, HAL, DataCite (with Zenodo), Hexagon, World Research State.

- No proof of the harder half of Theorem BM2 without the multiplier theorem was found, and no common approach to both classes of majorants.
- Read in full because their titles are close: Khabibullin–Kudasheva, *Subharmonic additions to the Beurling–Malliavin theorems. II. On the completeness radius* (2023/24). It contains a dual criterion, but no such proof.
- Checked for their use of the theorems: Belov–Borichev–Kuznetsov, arXiv:2412.20224 (uses both theorems); Lissy, arXiv:2502.04859 (positive Hölder weights only); Bergman, Cohen, Wei (positive majorants, or separated Λ with the uniform density).
- The Zenodo records of 2026 that match "Beurling–Malliavin" concern other subjects (judged by their titles).

The novelty claims of §1.6 can stay as they are.

## 9. House style and build

- Author line and `pdfauthor`: "Curated by Paata Ivanisvili". Disclosure sentence: exactly once, in the unnumbered Acknowledgments. No other product, company, model or assistant names; no e-mail addresses; no internal jargon.
- Audited version: 24 pages, no warnings, no overfull or underfull boxes. With `fixes.diff` (`patch -p1` in the folder of the paper): the same.

## 10. Files

| File | Content |
|---|---|
| `code_audit2/fixes.diff` | M1–M8, for the audited `main.tex` |
| `code_audit2/fixes_after_audit1.diff` | the same without M2 and M4, to be applied after `code_audit1/fixes.diff` |
| `code_audit2/construction_test.py`, `.txt` | the construction for one example of each class and for both together |
| `code_audit2/scale_test.py`, `.txt` | Lemma 3.1 with 40 scales |
| `code_audit2/jensen_test.py`, `.txt` | Lemmas 10.1, 10.2, (11.1), constants of Section 12 |

## 11. Comparison with audit 1 (written after the verdict)

- The two verdicts agree: ACCEPT WITH FIXES, FATAL 0, MAJOR 0. Both audits checked every proof independently.
- Common findings: M2 and M4 here are M4 and M3 there.
- I checked the other six findings of audit 1 and agree with all of them. The most useful ones: the second factor in (1.3) is not the indicator function of the complement of Λ, so "products of majorants of the two classes" in the abstract is loose and should be replaced as proposed there (this qualifies my statement in Section 1 about the abstract); and Theorem 1.2, like Theorems 1.1 and 1.4, is not new as a statement.
- The two diffs collide, since each paragraph is one line of the source. Order for the merge: first `code_audit1/fixes.diff`, then `code_audit2/fixes_after_audit1.diff`. Tested: both apply, 24 pages, no warnings.
