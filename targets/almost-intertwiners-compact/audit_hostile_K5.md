Curated by Paata Ivanisvili

# Hostile audit of part (v) in constructor_K_v3.md (N013: X U_1 - U_2 X compact)

**Verdict (31 December 2026, 05:37 PT): VALID.** Statement and proof of (v) are correct, no gap. The word "dichotomy" is justified: (iii) is proved for every pair for which (b) fails, (v) for every pair for which (b) holds. One sentence should be added so that "finitely many explicit conditions" is literally true (G1). F1-F7 are entered correctly. Frozen file: md5 944ac1e9055b35aea2ae483a4e4a3fbd. Attacked: only the new parts.

## Fixes with exact new wording (all small)

**G1 (to be added; "finitely many").** (v.2) and (v.3) are conditions for ALL f, e in an eigenspace, which may have infinite dimension. The claim "finitely many explicit conditions" is true, but for a reason that is not said. *Add at the end of the bracket in (v):* "If lambda is not isolated in sigma(U_1), then lambda is in sigma_ess(U_1) and is an accumulation point, so by (b) it is not in sigma_ess(U_2), and ker(U_2 - lambda) has finite dimension; hence (v.2) has to be checked only for the finitely many vectors f of a basis. The same for (v.3) with the roles exchanged. So for every common point there remain (v.1) and at most finitely many integrals."

**G2 (wording of the comment on (iii)).** (iii) shows that the second case contains the problem of bounded sequences of matrices; it does not show that no explicit criterion exists there. *New:* "Together with (v) this is a dichotomy in the following sense: if (b) holds, finitely many explicit conditions decide which bounded K occur; if (b) fails, the question contains, already for trace class K, the question which sequences of matrices are bounded."

**G3 (cosmetic, proof of (v)).** After the choice of the arcs add: "Then I_lambda contains no other common point. (The end points of I_lambda may belong to the spectrum of the other operator.)" After "By Douglas' lemma" add: "(applied to (U_1 - lambda)^* Y^* = K'^*; injectivity is not needed)".

## What was attacked, and the result

| Point | Result |
|---|---|
| finitely many common points | an accumulation point of the common points lies in both essential spectra and is an accumulation point of the union, against (b): correct |
| no common point is an accumulation point of both spectra | same argument; so each one is isolated in one of them: correct |
| splitting into blocks | finitely many reducing subspaces, so bounded blocks give a bounded X: correct; without common points only the block (Q_0,P_0) = everything remains |
| end points of the arcs in a spectrum | sigma(U_1 on ran P_0) lies in sigma(U_1) and closure(E_0). A point common to the two spectra of a block (Q_lambda',P_0) or (Q_0,P_lambda') would be an end point of I_lambda and a common point; but I_lambda meets sigma(U_k) only in lambda, which is an interior point: correct for k = 1 and k = 2 |
| disjoint spectra | exactly one bounded solution for every bounded right side (Rosenblum): correct; zero subspaces are harmless |
| k = 2, reduction | I_lambda meets sigma(U_2) only in the isolated point lambda, so ran Q_lambda' = ker(U_2-lambda), and U_2Y = lambda Y: correct |
| Douglas' lemma, not injective | A^*C = K'^* has a bounded solution C if and only if ran K'^* is contained in ran A^*, for arbitrary bounded operators between Hilbert spaces; the kernel of A^* only makes C not unique. The uniform bound over infinitely many f comes from the lemma, so conditions for single f are enough: correct |
| range of (U_1-lambda)^* | multiplication by conj(zeta-lambda): no mass at lambda and int \|zeta-lambda\|^{-2} finite: correct; outside of I_lambda the weight is bounded, so the integral over all zeta != lambda is the same condition |
| (v.1) | P_{lambda}K^*f = 0 for all f in ker(U_2-lambda) is Q_{lambda}KP_{lambda} = 0: correct |
| k = 1, adjoints | L = U_1K^*U_2, P_{lambda}LQ_{lambda} = lambda^2P_{lambda}K^*Q_{lambda}; L^*e = U_2^*KU_1^*e = conj(lambda)U_2^*Ke has the spectral measure of Ke: gives (v.1), (v.3): correct |
| isolated in both spectra | both integrals are finite for every K; only (v.1) remains, also for infinite multiplicity; both choices of k(lambda) give this: correct |
| (v.2) or (v.3) automatic | integral <= dist(lambda, rest of the spectrum)^{-2} times the norm squared: correct |
| choice of w_N | operator norm <= Hilbert-Schmidt norm < w_N, and w_N > 0: correct; the systems are chosen after w_N |
| does (iii) apply whenever (b) fails? | yes: Cases 1, 2 and the passage to adjoints cover every lambda that violates (b) |
| F1-F7 | entered correctly; the count r N^2 was removed, which is fine |

Own small tests: eigenvalues exp(i/n) of U_1, U_2 = 1: the least norm of X stays bounded for K^*f = (n^{-1.6}) and grows for (n^{-1.4}), as (v.2) says; a finite example with common eigenvalues is solvable exactly when (v.1) holds. Not checked: the pages of Douglas and Rosenblum (both statements are standard), and the novelty claim.
