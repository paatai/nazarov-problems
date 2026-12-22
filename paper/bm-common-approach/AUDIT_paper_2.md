Curated by Paata Ivanisvili

# Paper audit 2: `paper/bm-common-approach`

Object: *One construction for the two theorems of Beurling and Malliavin*, `main.tex`, md5 fc4f957e4cc33a319c7f786bef125906 (draft 1, 24 pages). Started 22 December 2026, 03:45 PT. This is the FIRST VERSION (04:30 PT); a second reading follows. `AUDIT_paper_1.md` was not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 6 (all of them credit or bibliography, none of them mathematical).

- Every proof in the paper was read line by line and is complete and correct, including the parts that are new in draft 1.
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
| Theorem 1.5 | Theorem BM2 only as its hypothesis, as stated; Schwarz lemma, covering |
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

No FATAL and no MAJOR findings.

