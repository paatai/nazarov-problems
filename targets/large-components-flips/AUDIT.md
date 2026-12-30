Curated by Paata Ivanisvili

# AUDIT — target `large-components-flips` (problem N091; 30 December 2026, PT)

**Subject.** Question 6.2 of Nazarov and Sodin (ICM 2010): the mean number of nodal components of the random spherical harmonic f_n that are much larger than the wavelength. N_R is the number of components of {f_n = 0} of diameter at least R/n.

## Verdict: VERIFIED (hostile audit and blind reconstruction passed)

π₄(r) is the probability that a saddle with the value 0 has four arms to the distance r (unit 1/n; Palm law).
1. **Theorem C.** There are absolute constants c, C > 0 and R₀ such that 𝔼N_R ≥ c n²(π₄(4R)/R)^C − C for all n and R₀ ≤ R ≤ cn. No upper bound for π₄ and no crossing estimate is used.
2. **Theorem B.** 𝔼N_{R/4} ≥ c n^{0.01}π₄(R) − 3 for R₀ ≤ R ≤ n^{0.4}.
3. **Corollary A.** c n²R^{−C} ≤ 𝔼N_R ≤ C n²R^{−1−c} for all n ≥ 1 and 1 ≤ R ≤ cn, with absolute constants. (Upper bound: item (1) of the sheet. Lower bound: Theorem C with the bound π₄(r) ≥ c r^{−C₂} of `targets/nodal-large-components-uncond`, and item (6) of the sheet for large R.)
4. **Corollary B′.** For α < 1 close to 1 the mean number of nodal components of diameter at least n^{−α} tends to infinity. This does not need the upper bound for π₄ from N096.

*Not claimed:* growth for all α ∈ (0,1); the exponent; a single dyadic window. For R ≥ n^{2/C} the lower bound in Corollary A is smaller than 1. The label of N091 stays "partial".

## Checks

| Claim | Hostile audit, 00:23–00:34 | Blind reconstruction, level 1, 00:23–00:42 |
|---|---|---|
| Theorem B | VALID | PROVED; different proof (f = (1−s²)^{1/2}f₁+sf₂, signs decided by f₂) |
| Theorem C | VALID WITH FIXES (F1, F2; both short, no exponent changes) | PROVED; different proof (joining radius, pinned functions, harmless flips instead of a path with events) |
| Corollary A | VALID (one wrong item number, F4) | not part of the statements |
| Corollary B′ | VALID | PROVED |
| Lemma on nodal domains and components | VALID | PROVED |
| Four arms, lower bound (input) | VALID, read again | verified before (`nodal-large-components-uncond`) |

Level 1: the reader received only the statements.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_S.md` | 53f03916b184cdc81e9330a6bb5857da | the audited text (version 2, 00:06) |
| `errata.md` | 7883f7710558e36468fb48723b663a52 | the corrections F1 to F5 |
| `blind_statements_S.md` | 57c4ce9391410b630d045c6edaa85190 | statements for the blind reader |
| `audit_hostile_S.md`, `code_audit/` | 7208ae040da2badd7e70d3edc109b9b8 | hostile audit, one program |
| `blind_reconstruction_S.md` | efbab6be5ea3469b0941c7f3f8a38833 | second complete proof |

## Fixes, and where they are carried out

F1, F2: `errata.md`; in the paper the steps do not occur. F3 (credit to Nazarov and Sodin 2020): sheet N091, "Credit and checks of (7)–(10)"; paper, Section 1.3 and Remark 7.10. F4, F5: sheet, `errata.md`.

## Paper

`paper/nodal-four-arms-projective/`, version 2.1 (20 pp., 30 December 2026, FINAL, passed two independent paper audits): Theorem 1.1 = Corollary A, also for the random plane wave; Corollary 1.2; Theorems 1.3, 1.4 = lower bounds for four arms; Theorem 1.5 (a) contains Theorem C with an explicit exponent, (b) contains Theorem B with better exponents.

**The proof in Section 7 of the paper is not one of the two audited proofs.** It is a simplification by the integrator, built from both: the set-up is that of the blind reconstruction; new is that critical points with |f| ≤ s^{1.12} are put into the bad set. Their number is small compared with the number of contacts. So the faces next to them can be discarded, and near the other faces no critical value changes its sign except at the corners. The integrator has checked this proof twice; both paper auditors derived it again step by step and found no gap. The results themselves do not depend on it.

## Known and new

Known: the scheme (few critical points with small values, independent signs, graph of degree four, Euler's formula, faces with few corners), Nazarov and Sodin 2020; four-arm saddles in the study of component counts, Beliaev, McAuley, Muirhead 2020. New as far as the auditors could see (one search, and the searches of the sheet): its use for large components through saddles with four long arms; the comparison for one domain at a time, which allows many more saddles than the dimension 2n+1; the power bound from below at all scales.

## Independence

Constructor, hostile auditor and blind reader are three different automated readers. The integrator read all three texts completely and found no error.
