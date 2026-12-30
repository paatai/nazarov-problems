Curated by Paata Ivanisvili

# N162, status panel, member A (30 December 2026, 09:41 PT)

## Vote: GREEN, solved, the answer is "no". 80 to 20

For the case that audit 2 and blind reconstruction 1 of Theorem 12 find no error. Not "disproved", see below.

**Status sentence:**

> solved, the answer is no: the bound of Andrievskii and Nazarov for Leja points on the line does not extend to the plane. On the line the Lebesgue constants of Leja points grow subexponentially for every regular compact set, and at most like a power of n for uniformly perfect sets. In the plane the first statement remains true (Totik, for all sets of positive capacity). The second one is false: there is a uniformly perfect compact set in the plane for which every Leja sequence has Λ_n ≥ n^A for infinitely many n, for every A. For all uniformly perfect plane sets Λ_n ≤ exp(C log⁴ n), and the growth is polynomial for large classes, for instance for polygons and smooth curves. *Open:* polynomial growth for connected sets, for instance for all quasidiscs and for curves with cusps; the largest possible growth for uniformly perfect sets.

## What the source asks

arXiv:2111.04607, p. 5, after Theorem 1: "it is unclear how to generalize it to the complex setting. The main obstacle is that the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it." This is a remark about a technique. It contains no conjecture and names no class of plane sets. "It" can only mean what the technique gives, Theorem 1. The authors draw two consequences from Theorem 1: subexponential growth for regular K, and polynomial growth for uniformly perfect K. So the question is whether these hold for K ⊂ ℂ. The restatement on the sheet is this question and asks for no less.

## Reasons

1. **Part 1 is a theorem of Totik, with the answer yes.** I count it as settled by the literature, not as a result of this project. It must stand with his name in the status line. It does not keep the label at half, because nothing of it is open.
2. **Part 2 is decided by Theorem 12, with the answer no.** The failure is in substance: not a worse exponent, but growth beyond every power, for every Leja sequence, on a set of the class of the source. If a bound of the form of Theorem 1 held for this K, with any exponent C(K), then G(δ) = O(δ^β) would give polynomial growth. So no such bound exists.
3. **This also answers the sentence on the Key Lemma.** A substitute that is strong enough for uniformly perfect plane sets cannot exist, whatever its form.
4. **The answer is more than a counterexample.** The general bound exp(C log⁴ n) and the positive classes on the sheet show how far the generalization goes.

*Why not "disproved".* The authors say "it is unclear", they claim nothing. "Disproved" would tell a reader that a conjecture of theirs is false.

## The older record

`reverse_audit_3.md` (22 December, "grade B") names one missing item: "For every uniformly perfect K there is C with |w_n'(x_k)| ≥ n^(−C)‖w_n‖_K for all n ≥ 2, k < n", and adds "A fair reader will not accept less". Theorem 12 shows that exactly this statement is false. So the reason for "half" is not weakened, it is decided. The record also says that the two goals on the sheet "are ours; they are the results of the source on the line". I agree, and I use them only in this sense.

## The strongest objection against my vote

In the plane one thinks first of connected sets, curves and domains. The set of Theorem 12 is built from many small separate arcs and made for this purpose. For continua polynomial growth is open, even for quasidiscs. A reader who takes "the complex setting" as "natural plane sets" can say that the interesting half of the question is still open.

My answer: Theorem 1 is about all regular compact sets, and its polynomial consequence about all uniformly perfect sets, Cantor sets included ("as well as the classical Cantor set", p. 5). The source restricts nothing. For finite unions of intervals, its only other example, the plane counterparts with smooth or polygonal pieces are proved on the sheet. The case of continua is a good new question, but it is ours.

## What must be printed as open

1. Polynomial growth for connected K, or for finite unions of continua; quasidiscs and curves with cusps as test cases.
2. The true growth for uniformly perfect plane sets, between "faster than every power for some K" and exp(C log⁴ n).
3. A geometric condition on K that is equivalent to polynomial growth.

## For the sheet

1. The restatement says "prove … polynomial growth". It should become a question: "Do these bounds hold for K ⊂ ℂ?"
2. The words "Open: polynomial growth for general uniformly perfect K ⊂ ℂ" in the status line are answered now and must go.
3. Theorem 12 speaks about infinitely many n and not about all large n. The status line should keep this.

## How I worked

Order: the source (Sections 1 to 3); first opinion with four tests; the sheet and Theorem 12 (statement, idea, Sections 5 to 7), with hostile audit 1 and the table of blind reconstruction 2; second opinion, 80 to 20; then the older records. I took no part in the work on N162. Not opened: the reports of B and C. Audit 2 and blind reconstruction 1 had no verdicts yet when I looked. Not checked: the proof of Theorem 12 beyond Sections 5 to 7, and Totik's paper (quoted from the sheet).
