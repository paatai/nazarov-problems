Curated by Paata Ivanisvili

# Panel, member C: N149 (Nazarov, Peherstorfer, Volberg, Yuditskii 2005, Section 6.3)

29 December 2026, 21:04 PST. I did not open the reports of A and B. First opinion at 20:43, before I searched older panel reports; the auditor's own remarks on the status I read later, at 20:57. The vote assumes that the final verdict of the hostile audit agrees with the interim one (its list of issues has no fatal one).

**Vote: GREEN, solved.** About 70 to 30. The label must not stand without the last line of the status sentence; the auditor recommends the same (Section 5).

**Status sentence.** "Solved in the sense of the source, which states a belief and no precise conjecture. For every polynomial A ≥ 0, (47) is the linear part of an exact condition: Λ_A(J) < ∞ if and only if the coefficients of J tend to the free values and follow, up to errors in ℓ², a recursion given by one algebraic function Ψ_A; if A(2)A(−2) = 0, one more series has to converge. The form of Simon's conjecture, (47) and dj ∈ ℓ^r with one exponent r, is right for exactly four kinds of weights (r = multiplicity + 2); in general (47) is not even necessary. Not known: for many other weights, a condition as explicit as Simon's."

## What the authors ask, word by word (arXiv v3, p. 17)

No question and no conjecture; a belief, in the last paragraph of the appendix.

| Words | What they are | State |
|---|---|---|
| "We believe that … condition ⟨A(J₀)dj, dj⟩ < ∞, (47)" | a belief about one condition; A is any nonnegative polynomial | confirmed in the sense of the next line |
| "should play an important role" | the role is not described | known for every A: the linear part of the exact condition (Theorem 19) |
| "in a counterpart of Simon's conjecture" | an equivalence with a quadratic condition and one ℓ^r condition | decided for every A (Theorem 20): right for four kinds, no r for the others |
| "Specifically, in Laptev–Naboko–Safronov case … compare (37)" | the named case A = U_l² | settled in the source (Theorem 6.4) |

## Reasons

1. **The form that the sentence names is decided for every A.** Simon's conjecture and (37) consist of a quadratic condition and one exponent. Theorem 20 says for which A this is right and excludes it for all others. In N010 the kind of answer that the source uses was neither given nor excluded; here it is given or excluded for each A.
2. **What the authors say is missing is now there.** They call their criterion for all A "a kind of 'existence theorem'". The introduction of their later version (1 July 2004; also in the page proofs, not in arXiv v3) explains this: for each A there is a positive function of a few neighbouring coefficients whose sum decides. "This positive function hides the sum rules! But we use only its existence rather than how it looks like". Theorem 19 says how it looks, for every A. And they did not count on formulas: the "explicit form" of such sums "becomes very fast a quagmire of combinatorial nature".
3. **The condition is a test for a given J.** Ψ_A depends only on A and is computed from k neighbouring pairs. In N010 and N013 the criterion contains an unknown function or unknown operators. (In N010 I did not accept "the solution of an extremal problem". There it was infinite-dimensional and contained the whole given measure. Here it is one function of 2k variables, fixed by A.) *Own check:* for A = (x−√2)⁶ no explicit condition for all J is known. For the two sequences of Theorem 10(a), with amplitude r = n^(−s), 1/8 < s ≤ 1/6, I computed the error in the recursion of Theorem 21. It is of order r³ and r⁴ (local exponents 2.98 and 3.98 at r = 0.01). So the series diverges for the first and converges for the second, as Theorem 10(a) says.
4. **A co-author uses this standard.** On the Killip–Simon problem for several intervals Yuditskii writes: "we solve this problem completely" (arXiv:1505.00972). There the coefficients follow a law given by theta functions, up to errors in ℓ².

## Earlier votes

No panel report mentions N149. The reasons for "partial" are in the audit records.

- `jacobi-simon-counterpart-3`: "The question of the sheet (all J of the class, all A) is not answered completely." **Removed** by Theorem 19.
- `jacobi-higher-order-general`: "the problem is open exactly for the weights that are covered neither by Theorem 2 nor by Theorem 13". **Removed:** these weights have an exact condition now.
- New, in the header: "for many weights it is not explicit". Neither the sentence of the source nor our restatement asks for this; ours says "find the condition that has to replace them". It belongs into the status sentence. As a reason for "partial" it is weaker than the two that are gone (rule 4).

## Strongest objection against my vote

Simon's conjecture and (37) are explicit, and the literature counts only this. An abstract "if and only if" for every A was in the source already. Lukic (2013): such conditions are "in a more complicated form which hasn't been successfully related to conditions such as those discussed here". Yuditskii (2015): only for the Chebyshev family "we were able to convert the result … to explicit relations on the coefficients". For many weights this is still so. And Theorem 20 excludes only *one* exponent: for A = (2−x)⁴(2+x)² a condition with two exponents is conceivable and not decided (audit, issue 1).

*My answer.* Several exponents are Lukic's form of 2013, not Simon's. The sentence claims a role for (47), not a formula for each A. The conversion is a good new problem, but it is not the printed one.

## What would change my vote

- An error in Theorem 19 or in the "only if" part of Theorem 20.
- Reading "counterpart" as "finitely many ℓ^p conditions on explicit expressions in dj, for every A". Then it stays half. Missing, for all J: such a condition if A has an interior zero of multiplicity ≥ 6, and if A(2)A(−2) = 0 and A is not in the list of Theorem 20. Test cases: (x−√2)⁶ and (2−x)⁴(2+x)².

## Noticed

- **Sheet and audit disagree.** Header: (47) is the linear part "for every A". Audit, Section 5(b): for A(2)A(−2) = 0 this "is open". The proof is in blind reconstruction 1, Section 6, D(3), which the auditor has not seen. I checked it step by step and found no gap. My own test for A = (x−2)²: largest deviation from the linear part, divided by the distance to the free values: 1.43, 0.73, 0.35, 0.17 at the distances 10⁻², …, 10⁻⁵. So the header is right, but the auditor should confirm it. My status sentence uses it.
- **Source.** The sheet uses only arXiv v3. In print the numbers differ ((A.41), Theorem A.4), and the new introduction (reason 2) should be quoted. Author version: users.math.msu.edu/users/volberg/papers/Petya/imrnnewest.pdf. I saw page proofs, not the final print; the sentence on (47) is the same.
- **Header.** "Right for exactly four kinds of weights" needs the words "with one exponent r" (audit, issue 1).
