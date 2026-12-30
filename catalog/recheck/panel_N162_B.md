Curated by Paata Ivanisvili

# Panel, member B: N162 (Lebesgue constants of Leja points in the complex plane)

30 December 2026, first opinion 9:40 AM PT, report 9:42 AM PT. Valid only if Theorem 12 is correct (`n162_U_audit_version.md`, md5 17bed3ac…).

## Vote: GREEN solved, with the answer "no". About 80 to 20

Not "disproved" (reason 4). The first opinion, written before I read the older records, was the same.

**Status sentence that I would print.** "Solved; for uniformly perfect sets the answer is no. (The source states no conjecture.) On the line the source proves subexponential growth of Λ_n for regular sets and polynomial growth for uniformly perfect sets. In the plane the first statement remains true (V. Totik, J. Approx. Theory 287 (2023)). The second one fails: there is a uniformly perfect compact set, totally disconnected, such that for every Leja sequence and every A one has Λ_n ≥ n^A for infinitely many n. So the bound of the source has no analogue for all uniformly perfect plane sets, not even with a power that depends on the set. True for all of them is Λ_n ≤ exp(C log⁴n); polynomial growth is proved for many classes, for example polygons, smooth curves and arcs. Open: the largest possible growth, and polynomial growth for connected sets, for example quasicircles and curves with cusps."

## What the authors ask

One line: a remark on the limits of a technique; no question mark, no conjecture. P. 5, after the two conclusions from Theorem 1: "The disadvantage of our technique is that it is unclear how to generalize it to the complex setting. The main obstacle is that the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it." The case that is named is "the complex setting" of Theorem 1. The classes are those of the two conclusions: regular compact sets (subexponential) and uniformly perfect sets (polynomial).

## Reasons

1. **Both conclusions are decided in the plane.** Regular sets: yes (Totik). Uniformly perfect sets: no (Theorem 12). The failure is one of substance: every power is exceeded, for one fixed set and for all its Leja sequences.
2. **Theorem 1 itself cannot be generalized.** For a uniformly perfect set G(δ) = O(δ^β). So a bound of the form Λ_n ≤ Cn^C[diam(K)δ⁻¹e^{nG(δ)}]^C, even with C = C(K), would give polynomial growth.
3. **The second sentence is answered, too.** By the source, |L_{k,n}(x_n)| ≤ I_τ(x_k,…,x_n), and Leja points have distances at least n^(−C). So a Key Lemma with a power of D/Δ is false for the set of Theorem 12, even if it is asked only for pieces of its Leja sequences. There is no substitute of this strength for all uniformly perfect sets.
4. **"Solved" and not "disproved".** The authors claim and conjecture nothing; "prove polynomial growth" is the wording of our restatement (rule 2). One of the two parts is true. "Disproved" would suggest an error of the authors.

**Part 1 (Totik).** It is a theorem of the literature, later than the source, and no achievement of this project; the credit belongs in the status line. It does not keep the disk at half: by rule 3 the weakest part decides, and a part that is settled in print is not weak. What this project decides is the second part. I treated N084 in the same way (first part: a theorem of Wang; second part, a wish: true in one class, false in general).

## Recorded reasons for "partial" (no panel has voted before)

| Reason | Removed? |
|---|---|
| "The subexponential part is solved; the polynomial part is open." (openness record) | **Yes**: decided, the answer is no |
| "For every uniformly perfect K there is C with \|w_n'(x_k)\| ≥ n^(−C)‖w_n‖_K … A fair reader will not accept less, because squares are not covered" (reverse audit 3) | **Yes**: exactly this statement is false. (Squares are covered now, with polynomial growth.) |
| "Open: polynomial growth for general uniformly perfect K ⊂ ℂ, for instance for quasicircles or for curves with cusps." (sheet) | First half **yes**. The two examples stay open; they are ours, the source does not name them |

## Strongest objection against my vote

In the plane the natural sets are connected: quasicircles, Lipschitz graphs, curves with cusps. For them it is as unclear as before whether Λ_n grows polynomially, and no substitute for the Key Lemma is known. The counterexample is an artificial, totally disconnected set. So "how to generalize" is answered for the class, but not for the sets that people use.
My answer: the source chooses the classes itself, and it names "the classical Cantor set" as an example on the same page. For regular and for uniformly perfect sets both answers are known, and an upper bound that is close to polynomial, exp(C log⁴n), holds for all. The restriction to connected sets is a new question; it arises from the negative answer. It must be printed, and it is the reason for the 20.

## What would change my vote

An error in Theorem 12: then half, and the missing statement is again polynomial growth for all uniformly perfect plane sets, or a counterexample. If the panel reads "complex setting" as "connected sets", the disk stays half; then polynomial growth for connected K is missing, already for quasicircles, or a connected counterexample.

## What has to be printed as open

1. The largest growth for uniformly perfect plane sets: more than every power along a sequence of n, at most exp(C log⁴n). Theorem 12 gives no rate and says nothing about all n.
2. Polynomial growth for connected sets: quasicircles, Lipschitz graphs, piecewise smooth curves with cusps.
3. A geometric condition that is equivalent to polynomial growth.

## For the sheet

- The restatement asks to "prove polynomial growth" for all uniformly perfect sets. This is now false; write "Which of these bounds hold for compact K ⊂ ℂ?"
- "Still open" says that the Key Lemma for configurations generated by Leja sequences is open for τ = 1, and for τ < 1 with constants depending on K. By reason 3 it is false in general (I_τ ≥ I_1, and Leja sequences are τ-Leja). My short remark, not checked by others.
- Say that Theorem 12 concerns every Leja sequence (τ = 1) of K. It excludes a polynomial bound for all τ-Leja sequences, but it does not say that each of them is bad.

## How I worked

Order: the source (Sections 1 to 4), the sheet, the statement and construction of Theorem 12, first opinion; then the older records, hostile audit 1, the tables of the other checks, my report on N084, Pouchol (arXiv:2607.01836, p. 18). When I wrote this, hostile audit 1 and blind reconstruction 2 were complete and positive; hostile audit 2 and blind reconstruction 1 had no verdict yet. Not opened: the reports of A and C. I noticed no error. Not checked: proofs, novelty.
