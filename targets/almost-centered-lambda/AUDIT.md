Curated by Paata Ivanisvili

# AUDIT — target `almost-centered-lambda` (N029, question (b): the dependence on λ; 22 December 2026, PT)

## Verdict (22 December 2026, 03:10 PT): VERIFIED — partial result for N029

M_λ is the almost centred maximal operator of a centrally symmetric convex body K, ε*(n,p,λ) the best constant in ‖M_λf‖_p ≥ (1+ε)‖f‖_p, f ≥ 0.

| Statement | Hostile audit | Blind reconstruction (level 1) | Sheet N029 |
|---|---|---|---|
| **Theorem 1.** For all n ≥ 1, 1 < p < ∞ there is c(n,p) > 0 with ‖M_λf‖_p^p ≥ (1+cλ²)‖f‖_p^p for every K, 0 < λ ≤ 1, 0 ≤ f ∈ L^p | VALID, no fix | VALID, own proof | (xii) |
| **Theorem 2.** Balls, n ≥ 3, p > n/(n−2): c₁λ² ≤ ε*(n,p,λ) ≤ c₂λ² | VALID, no fix | VALID, own proof | (xii) |
| **Proposition 3.** Balls, n ≥ 3, p = n/(n−2): cλ² ≤ ε*(n,p,λ) ≤ (1+λ)ⁿ−1 | VALID, no fix | VALID | (xii) |
| **Theorem S.** n ≥ 3, f ≥ 0 superharmonic on ℝⁿ: t ↦ t^{n/(n−2)}·\|{f > t}\| is non-increasing on (0,∞) | VALID; one credit required | VALID, different proof | (xiii) |
| **Corollary S1.** Equilibrium potential u of a bounded smooth Ω: ∫_{∂Ω}dS/\|∂_νu\| ≥ (n/(n−2))\|Ω\|, equality for balls | VALID | VALID (even pointwise on ∂Ω) | (xiii) |
| **Corollary S2.** The same monotonicity for every 0 ≤ f ∈ L¹_loc with M₀f = f a.e., every K | VALID | VALID | (xiii) |

Together with the theorem of N023 (λ = 0; p < n/(n−2) or n ≤ 2; constants independent of K) the order of ε*(n,p,λ) as λ → 0 is known for balls, and for the constant that serves all K at once, for every p ≠ n/(n−2): it is 1 if n ≤ 2 or p < n/(n−2), and λ² if n ≥ 3 and p > n/(n−2).

## Files

| File | md5 | Role |
|---|---|---|
| `constructor_A.md` | 69b2b2d989201ca1b0866fe9699d1fbf | constructor A (audited version, unchanged) |
| `constructor_A2.md` | audited c7aa0fd1e00d33cff2331ecab8c07106; now d4b5c6be292c902ff8e4a7618628f2b0 (errata appended) | constructor A, addendum: Theorem S |
| `audit_hostile_A.md` | e8f93076596e2ba6e2816717595e7678 (file of 02:49 PT) | hostile audit of `constructor_A.md` |
| `audit_hostile_A2.md` | 2de961826423d0c9d50bc4027509a00b (file of 02:49 PT) | hostile audit of `constructor_A2.md` |
| `blind_statements_A.md`, `blind_statements_A2.md` | 635b6c82e1e93f52c9d1ca60e252fab5, 55c8d23f207d592f5e3977691c653451 | statements for the blind reader |
| `blind_reconstruction_A.md` | 0856a143f4ceba0744a13f61ea265c67 (02:04 PT) | blind reconstruction, level 1 |
| `blind_reconstruction_A2.md` | 027ae05daff11e8970343b235cda51e8 (02:05 PT) | blind reconstruction of Theorem S, level 1 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical evidence only.

## Checks

- **Hostile audit** (auditor different from the recorder): every inequality derived again; no gap; no required fix for Theorems 1, 2 and Proposition 3. For Theorem S one credit: the sharp inequality |∇N|² ≤ ((n−2)/n)N in Step 1 is due to V. G. Tkachev (2005).
- **Blind reconstruction** (level 1: complete own proofs from the statements alone). *Theorem 1:* another one-scale lemma (shifts of the centre gain cλr in the mean by telescoping, the averages lose only Cr² by duality with a cut-off function) and another summation over the levels. *Theorem 2:* a more general upper bound, M_λ(u^α) ≤ (1+Cλ²)u^α for every positive superharmonic u and 0 < α < 1 (Poisson kernel and Hölder's inequality). *Theorem S:* a two-point maximum principle for the torsion function and the equilibrium potential; it gives a pointwise form of S1.
  Disclosure of the reader: before this task he had seen, for other tasks, three dated lines of the openness file and one paragraph of a sweep report on λ = 0; nothing of them is used, and they contain nothing on the order in λ.
- **Recorder** (third reader): read all four reports and derived the proofs of both sides again: Lemma 1, Theorem 1, Theorem 2, Proposition 3, Theorem S (constructor), and the local lemma, the summation and the lemma on u^α (blind). No error found. The bibliographic data and the statements of the two new references (Tkachev; Błocki–Zwonek) were checked in the sources.

The sheet gives the idea of the blind reader's proof of the lower bound, his proof of the upper bound (nearly complete), and the idea of the constructor's proof of Theorem S.

## Fixes

Only the credit in Step 1 of the addendum: appended as an erratum to `constructor_A2.md`, and given on the sheet.

## Known and new

Known: a constant larger than 1 for every λ > 0, by a compactness argument (source, Theorem 1); fixed points of M₀ and their exponents (Korry; Martín–Soria; Zbarsky); λ = 0 (Zbarsky for n ≤ 2; N023); the upper bound in Proposition 3 in substance; Tkachev's inequality; the planar analogue of Theorem S (Błocki–Zwonek 2015). New as far as we can tell: Theorems 1 and 2; Theorem S and Corollaries S1, S2 for n ≥ 3.

## Not claimed

The dependence of the constants on n and p; the exact order at p = n/(n−2); sharpness of λ² for bodies that are not ellipsoids. Theorem S has no consequence for the order at p = n/(n−2).
Additions of the auditor (`audit_hostile_A.md`, Section 5: an explicit constant for λ → 0; other bodies; heuristics for the endpoint) were not checked by a second reader and are not on the sheet.

## Open (N029 after this pass)

Question (b): balls, n ≥ 3, p = n/(n−2), between λ² and λ (heuristics and numerics of three readers suggest λ); bodies that are not ellipsoids, n ≥ 3, large p; the joint dependence on n and λ. Question (a): see `targets/uncentered-balls-sharp/AUDIT.md`.

Recorded on the sheet N029, items (v), (xii), (xiii), head line, "Still open" and credits, at 03:04 PT. The sheet was corrected where it still called a quantitative lower bound as λ → 0 open.
