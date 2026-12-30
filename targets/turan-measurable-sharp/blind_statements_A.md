Curated by Paata Ivanisvili

# Blind statements A: the constant 4 in Turán's lemma for measurable sets of small relative measure

Statements only. Prove or refute each of them from this file alone.

## Setting and notation

* An *n-term sum* (n ≥ 2 an integer) is a function p(t) = Σ_{j=1}^n c_j e^{iλ_j t}, t ∈ ℝ, with distinct **real** frequencies λ_1, …, λ_n and arbitrary coefficients c_j ∈ ℂ. No separation and no bound for the frequencies is assumed.
* I ⊂ ℝ is a bounded interval, |·| is Lebesgue measure, "measurable" means Lebesgue measurable. sup_E|p| is the supremum over the points of E.
* T_k is the Chebyshev polynomial of degree k.

## Claims

**Theorem A.** For every η > 0 there is δ_0 > 0 (depending only on η) such that for all n ≥ 2, all n-term sums p, all bounded intervals I and all measurable sets E ⊂ I with 0 < |E| ≤ δ_0|I|

  sup_I|p| ≤ ((4 + η)|I|/|E|)^{n−1} sup_E|p|.

**Theorem A′** (equivalent level set form). For every η > 0 there is L_0 (depending only on η) such that for all L ≥ L_0, all n ≥ 2, all n-term sums p and all bounded intervals I

  |{t ∈ I : |p(t)| ≤ e^{−L(n−1)} sup_I|p|}| ≤ (4 + η)e^{−L}|I|.

**Theorem B.** For n ≥ 2 and 0 < δ < 1 let G_n(δ) be the supremum of sup_I|p|/sup_E|p| over all n-term sums p ≠ 0, all bounded intervals I and all measurable E ⊂ I with |E| = δ|I|. Then for every fixed n

  lim_{δ→0} δ^{n−1}G_n(δ) = 2^{2n−3}.

(This is the limit of δ^{n−1}T_{n−1}(2/δ − 1), the value for algebraic polynomials of degree n − 1.)

## Black boxes that may be used

Any theorem published in a refereed journal or a standard monograph, with an exact citation and a check of its hypotheses. In particular:

1. F. L. Nazarov (Algebra i Analiz 5 (1993), Theorem 1.5; English transl. St. Petersburg Math. J. 5 (1994)): for n-term sums with real frequencies and measurable E ⊂ I, |E| > 0: sup_I|p| ≤ (316|I|/|E|)^{n−1} sup_E|p|.
2. G. Halász (Studies in Pure Mathematics, 1983, Theorem 1): for real frequencies and 0 < a ≤ 1: |p(0)| ≤ 30n²e^{6n√a} max_{a≤x≤a+1}|p(x)|.
3. R. E. Langer's zero count (Bull. Amer. Math. Soc. 37 (1931)): if all c_j ≠ 0 and the frequencies lie in an interval of length S, then p has at most n − 1 + Sb/(2π) zeros in every open vertical strip of width b in ℂ.
4. E. J. Remez' inequality for algebraic polynomials P of degree ≤ m: sup_I|P| ≤ T_m(2|I|/|E| − 1) sup_E|P|.

## Not claimed

* Nothing better than Nazarov's constant 316 for sets E whose relative measure |E|/|I| is not small; in particular it is not claimed that the inequality with the constant 4 + o(1) holds for all measurable E.
* No value of δ_0 or L_0.
* Nothing for complex frequencies.
* Nothing about the behaviour of the best constant when |E| is close to |I|.
