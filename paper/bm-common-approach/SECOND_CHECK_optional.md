Curated by Paata Ivanisvili

# Check of the optional additions (22 December 2026, 04:40 PT)

The second paper audit proposes no optional statement. The first one lists three optional points at the end of its Section 5.

**(a) In Theorem 1.6(ii) one can take c = 1.** Included, as one sentence after the theorem: "One can take c = 1: if c < 1, replace ℓ by ℓ + log(1/c), which does not increase the right side."
*Check.* Let (ii) hold for σ′ with Λ, ℓ and c.
- If c ≥ 1, the inequality with 1 in place of c is weaker, so it holds.
- If c < 1, let ℓ′ = ℓ + log(1/c). Then ℓ′ ≥ ℓ ≥ 1, ℓ′ is Lipschitz with the same constant, and ℓ′ ∈ L¹(P), because constants are in L¹(P). The density condition concerns only Λ and does not change.
- e^{−ℓ′} = c e^{−ℓ}.
- For |x−λ| < ℓ(x) the factor |x−λ|/ℓ′(x) is at most |x−λ|/ℓ(x). For ℓ(x) ≤ |x−λ| < ℓ′(x) there is a new factor, and it is less than 1. So the product for ℓ′ is at most the product for ℓ.
- Hence e^{−ℓ′(x)}∏_{|x−λ|<ℓ′(x)}|x−λ|/ℓ′(x) ≤ c e^{−ℓ(x)}∏_{|x−λ|<ℓ(x)}|x−λ|/ℓ(x) ≤ ω(x) for all x, also for x ∈ Λ, where both sides are 0.

Correct. The proof of (i)⇒(ii) in Section 13 gives c = 1 directly, and the blind reconstruction of the target has the same remark. So the statement has three readers.

**(b) Unused formula numbers.** Not changed; the numbers are quoted in the audits.

**(c) Survey of Y. Belov and V. Havin.** Added as [BeHa, § 1.5]. The text of arXiv:1309.7130 was opened: Section 1.5, "On the proofs of the BM-theorem", describes the energy proof of Beurling and Malliavin, later proofs and the real-variable proof. Bibliographic data: Crossref, 10.1007/978-3-0348-0667-1_2, pp. 581–607.
