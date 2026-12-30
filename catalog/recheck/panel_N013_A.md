Curated by Paata Ivanisvili

# Panel member A: N013 (operators that almost intertwine two singular unitary operators)

29 December 2026, PT. Started 21:06; own opinion 21:09 (green, 65 to 35), before I opened the earlier votes; final 21:14. One sentence of each earlier vote I knew before, from `SHEET_READY.txt` and from my comparisons for N010 and N149. Reports of B and C not opened. Hostile audit 2 is still running (Theorem 1 preliminary VALID, Theorem 2 not finished); I assume that it ends VALID.

## Vote: GREEN, solved. About 75 to 25

**Status sentence.** "Solved (open-ended question). Let K = ZU₁ − U₂Z. If K has finite rank, Z is an exact intertwiner plus a limit of Cauchy transforms between the two matrix spectral measures. For a given K, a bounded Z exists if and only if these measures satisfy a joint Poisson-A₂ condition and the Cauchy transforms and their adjoints are bounded on arcs times polynomials of degree at most one. Rank one, the case that the source names, is due to others (Kapustin; Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey; Hytönen). If K is compact, Z is a multiple of an overlap of two unitary operators with a compact difference; for infinite rank no such criterion for the existence of Z is known."

## What the authors ask, word by word

Section 7, item 1, pp. 28–29 of the archived preprint. I could not open the journal version.

- *"what can be said about Z"*: an open-ended question about Z. No target and no conjecture is named.
- *"almost intertwines"*: "up to a compact operator".
- *"Even if 'almost' means 'up to rank-one operator' the question is quite interesting"*: the only special case that is named.
- *"it leads again to two-weight Hilbert transform and to the critirea of its boundedness"*: the kind of answer that they expect. At that time a general criterion was "yet to be found" (abstract).

## Reasons

1. **The named case is answered in the expected form, but in the literature.** So the label needs decisive facts beyond rank one.
2. **Part D gives them, and it is exactly of the expected kind:** for every finite rank, tests on arcs for the two spectral measures. It is a condition on the given objects. For N010 and N054 (half) this is missing: there the criterion needs an auxiliary function or an approximation for each object.
3. **For compact K all operators Z are described** (Part A), by an "if and only if" with an auxiliary pair of unitary operators. I do not use Parts B and C: they decide a later conjecture of Kapustin.
4. **Precedent:** N019 ("how one can bump …") is also open-ended and partly solved in the literature, and it is green because of a condition on the measures themselves.

## Earlier votes (22 December: three times "partial")

| Reason | Removed? |
|---|---|
| Panel 1: "for rank r ≥ 2 a criterion in terms of the two spectral measures (testing conditions instead of the existence of an analytic function) that says which K occur" | **Yes**, for every finite rank |
| Panel 2: "conditions on the two matrix spectral measures (for instance a matrix Poisson-A₂ condition with testing conditions) that are necessary and sufficient" | **Yes**, literally |
| Panel 3: the same for "2 ≤ r < ∞" | **Yes** |
| Panel 3 on Part A: "it moves the question to such pairs; it does not say which Z occur for given spectral measures" | Yes for finite rank. **No** for infinite rank; this is the objection below. |
| Panel 1: "no fixed target" | No, but all three say that then such a question "can never be closed". |

## Strongest objection against my vote

In the source "almost" means "up to a compact operator". For infinite rank no criterion is known, and Part A only leads to the same question with Z = I for a larger pair. This is the kind of auxiliary object that I did not accept for N010, and the weakest part decides (rule 3).

My reply: the source asks about Z. The criteria that it expects concern two-weight transforms, and these arise for finite rank. Two remarks of my own support this. They are elementary and checked by nobody else; my vote does not depend on them.

**(a) For infinite rank such a criterion cannot be expected.** Let b be a matrix with columns c_n and rows r_m in ℓ². Take distinct points ζ_n, ξ_m of the circle that tend to 1 so fast that Σ|ζ_n−1|‖c_n‖ and Σ|ξ_m−1|‖r_m‖ converge. Let U₁ = diag(ζ_n), U₂ = diag(ξ_m). Then K = ((ζ_n−ξ_m)b_mn) is of trace class, and Z = b is the only candidate. So a bounded Z exists if and only if b is bounded. A criterion for all compact K, or only for trace class, would decide which infinite matrices are bounded.

**(b) Z itself has a simple description.** K is compact if and only if 1_J(U₂) Z 1_I(U₁) is compact for all disjoint closed arcs I, J. This is Kasparov's lemma (1975; Higson and Roe, *Analytic K-Homology*, Lemma 5.4.7; I saw it only as quoted in later texts). "Only if": Zg(U₁) − g(U₂)Z is compact for continuous g; take g = 1 on I and 0 on J. "If": cut the circle into n equal arcs I_i with centres ω_i. Up to an error of norm 2π‖Z‖/n, K is the sum of the blocks (ω_i−ω_j)1_{I_j}(U₂)Z1_{I_i}(U₁). Blocks of arcs that do not touch are compact; those of neighbours add up to norm at most 4π‖Z‖/n. No auxiliary object is needed.

## What would change my vote

- *To "half":* a gap in Part D; or the decision that the word "compact" demands a criterion for every compact K. Then exactly this is missing: a condition, for K of infinite rank, that decides whether a bounded Z exists. By (a) it would contain the boundedness of arbitrary matrices.
- *To a safer green:* (a) and (b) checked and printed on the sheet.

## For the sheet

(i) If the disk changes, Section 2, bullet "Status", must change too: "so no theorem can settle it as stated" contradicts the label. (ii) The blind reconstruction proves C(r) = Cr^{5/2}; the sheet has only e^{Cr}. (iii) "Open-ended question" and the credits for rank one must stand next to the label. I noticed no error.
