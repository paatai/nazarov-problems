Curated by Paata Ivanisvili

# Statements for the blind reconstruction (level 1): hypotheses and conclusions only

Allowed reading: this file, `targets/ROLES.md` (role "Blind reconstructor"), and published literature (keep downloads in /tmp).
Forbidden: every other file of this folder, the folders `targets/mini-observations`, `paper/mini-observations`, the sheet `problems/N023*`, git history, and keyword searches of the repository.

## Setting
K ⊂ ℝⁿ is a centrally symmetric convex body (the unit ball in the main case), and for a locally integrable f ≥ 0

    M_0 f(x) = sup_{r>0} |rK|^{-1} ∫_{x+rK} f(y) dy

is the centered maximal function. "Lerner's inequality for (n,p,K)" is the statement: there is A = A(n,p,K) > 1 with ‖M_0 f‖_{L^p(ℝⁿ)} ≥ A ‖f‖_{L^p(ℝⁿ)} for all 0 ≤ f ∈ L^p(ℝⁿ).

Question (P. Ivanisvili, B. Jaye, F. Nazarov, poster 2013): "Does Lerner's inequality hold for the centered maximal function operator when n = 1? n = 2? What about 1 < p < n/(n−2) and n ≥ 3?"
Known: for balls and n ≥ 3 it fails for p > n/(n−2) (f = min(|x|^{2−n},1) satisfies M_0 f = f), and it also fails for p = n/(n−2). For n = 1, 2 it holds for all 1 < p < ∞ (Zbarsky, J. Geom. Anal. 2021).

## Claims
**Theorem 1.** Let n ≥ 3 and 1 < p < n/(n−2). There is a constant C = C(n,p) such that for every 0 ≤ f ∈ L^p(ℝⁿ) and K the unit ball

    ‖f‖_p ≤ C ‖M_0 f − f‖_p .

Consequently Lerner's inequality holds, with A = (1 + C^{−p})^{1/p}. So for balls and n ≥ 3 it holds if and only if p < n/(n−2).

**Theorem 2.** The same holds for every centrally symmetric convex body K ⊂ ℝⁿ, n ≥ 3, and 1 < p < n/(n−2), with C = C(n,p) independent of K; and for n = 1, 2, all 1 < p < ∞ and all such K (this recovers Zbarsky's theorem).

**Lemma (sets).** Let n ≥ 3 and let K be the unit ball. There are c_0 = c_0(n) > 0 and, for every number M ≥ 1, an integer N = N(n,M) such that for every measurable E ⊂ ℝⁿ with 0 < |E| < ∞ the N-fold iterate of M_0 satisfies

    |{x : M_0^N 1_E(x) ≥ c_0 M^{−(n−2)/n}}| ≥ c_0 M |E| .

## What to deliver
Complete proofs or refutations, first Theorem 1, then the Lemma (you need not use the Lemma for Theorem 1), then Theorem 2, and a statement on the literature (is Theorem 1 known?).
