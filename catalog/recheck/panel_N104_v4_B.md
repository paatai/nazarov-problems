Curated by Paata Ivanisvili

# Panel, member B: N104 (from (1.1) to the sharp inequality (1.3)), fourth round

30 December 2026, first opinion 11:52 AM PT, report 11:56 AM PT. Text: `n104_D3_audit_version/constructor.md`, md5 819f63e6….

## Vote: GREEN solved. About 70 to 30. On 29 December I voted "half"

The first opinion, written before I opened the old votes, was the same.

**Status sentence that I would print.** "Solved, as a question about a derivation: one can go from (1.1) to (1.3), for all n, all convex bodies K, all Borel sets A and all δ. (1.1), used in all higher dimensions, only for half-space cuts and for one δ, contains the multiplicative Brunn–Minkowski inequality for convex bodies; homogeneity gives the additive form and the exponent 1/n; from there (1.3) follows by the known reduction to segments. No other inequality is used. For the volume all these inequalities are theorems, so one could also quote Brunn–Minkowski in place of (1.1). The implication has a content for homogeneous measures: for them (1.1) in all dimensions and the sharp inequality are equivalent, and both can fail. Open: a derivation without a decomposition into segments, or one that applies (1.1) to sets made from A."

## What the authors ask, and what the sheet asks (rule 8)

Half a sentence, a remark: "it is not clear whether one can go in the opposit direction". The model is printed: Brunn–Minkowski and "its log-concave variant". The sheet and the catalogue ask whether (1.3), for all K ⊂ Rⁿ and Borel A, can be deduced from (1.1) in all dimensions, in the way the additive Brunn–Minkowski inequality follows from its multiplicative form by homogeneity. Corollary 1 covers every n, K, A, δ (with |A_δ| > 0, as in the source's Theorem 1.1).

## Reasons

1. **(1.1) does the work.** For a cap the definition of A_δ says only where the core is. That the cap has a large volume comes from (1.1). Applied to bodies of revolution over (1−t)U₀+tU₁ it gives |δU₀+(1−δ)U₁| ≥ |U₀|^δ|U₁|^(1−δ). I checked this step by hand.
2. **The exponent comes out of it:** scale U₀ and U₁ to volume 1. Without homogeneity it does not come (Theorem 3(e)).
3. **The authors' comparison is literally the mechanism.** For caps, (1.1) in all dimensions is the log-concave variant, and (1.3) is Brunn–Minkowski.
4. **It is not an empty implication between two theorems.** For homogeneous measures (1.1) is necessary and sufficient (Theorems 1, 2), and it cannot be weakened (Theorem 3).

## The old objections, one by one (rule 9)

| Objection | Removed by a theorem? |
|---|---|
| Review: "the derivation doesn't need the dimension-free inequality" | **Yes**, Theorems 1 and 2. In the old derivation one could strike out (1.1) and keep the definition. Now it is the only inequality, and for homogeneous measures it is necessary. For the volume alone see the strongest objection |
| My 1, A 1, C 2: the step with (1.1) "returns the definition of A_δ" | **Yes**, Proposition 1 |
| My 1, C 3: "the exponent 1/n comes from Brunn-Minkowski" | **Yes**, Propositions 1, 2: Brunn–Minkowski itself comes from (1.1) |
| My 2, A 3, C 3: the strength of (1.1) does not matter, first order is enough | **Yes**, Theorem 3(c): first order is not enough |
| My 4, A 4: only n = 1 | **Yes**, all n |
| My 3, A 2, C 1: "The authors knew this route" | **Half.** They had the way from Brunn–Minkowski to (1.3). The link from (1.1) is new |
| The class of operations "is ours" (mine), "The frame is ours" (C), it "adds nothing to the statement" (A 3) | **Yes**, for the new class: the volume itself is covered (Corollary 1), and there (1.1) is used. The class only gives the implication a truth value |
| H, I: (1.1) should do "more than return the definition", 1/n should come "out of (1.1)" | **Yes**, Propositions 1, 2 |
| Record of 22 December: a derivation that "does not repeat the proof by localization" | **No.** The second half is this proof. None of us made this a condition (A: "The source does not forbid localization"; I: "I do not object to localization as a means") |

*What would change our votes.* Mine: "a proof of (1.3) that applies (1.1) or (1.2) to other bodies, sets or measures, also in higher dimensions, so that the exponent 1/n comes out of these applications". Met. A: a proof "that breaks down if (1.1) is replaced by the weaker inequality". Met, Theorem 3(c). C: other bodies "built from K and A". Met in the main: the bodies are built over parts of K that depend on A; the sets in them are caps.
*One point against me.* My test of 29 December also said that the proof should not contain "an independent proof of (1.3)". If Brunn–Minkowski is quoted, the second half is one. As the proof stands, it has no other source for Brunn–Minkowski than (1.1).

## Strongest objection against my vote

In the only case of the source, the volume, the chain is (1.1) ⇒ Brunn–Minkowski ⇒ (1.3). The second arrow is the authors' own proof, and Brunn–Minkowski is a theorem. So (1.1) only proves again what everybody knows. It is used for caps, where A ↦ A_δ is trivial, and never for A. This is not the self-improvement that the authors missed.
My answer: the sentence asks whether one can go, not by which way. The first arrow was missing, and it is new. That one can put Brunn–Minkowski in the place of (1.1) means that one can replace a hypothesis by an equivalent one; in the model of the source one can do this, too. (The difference is that here a known proof follows.) A specialist may call the way cheap. I do not think that he can say it is not a way. This I would defend; a bare "yes" I would not.

## What would bring me back to half

An error in Proposition 1 or Theorem 2, or a text of the authors that asks for a way without localization. Then this is missing: for n = 2, a derivation of (1.3) from (1.1) for all K, A without a decomposition into segments, or a theorem that excludes it in a defined class.

## Conditions for the label

1. The status line is a sentence like the one above, with the role of Brunn–Minkowski, the known second half and the two open points.
2. The corrections C3 and C4 of the hostile audit are made: "cannot be left out", and "needed in unboundedly many dimensions", only for the class of homogeneous measures.

## How I worked

Order: source (pp. 54–57), statement on the sheet and in the catalogue, new text, audit, verdicts of the reconstruction, first opinion; then the votes A, B, C, G, H, I and `reverse_audit_2.md`. Not opened: the reports of A and C of this round. Own test for |x|² dx in the plane (floating point): the sharp inequality fails for a cap; (1.1) holds for the tested caps with 10 to 1000 added dimensions and fails with 10⁵ and 10⁷; for the volume it holds. No error noticed. Not checked: the other proofs, novelty.
