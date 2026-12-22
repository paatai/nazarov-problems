Curated by Paata Ivanisvili

# N234 (second problem of this run): short note, no result

Constructor of `targets/random-sparse-zygmund-3/` (N233 is blocked there, see its `NOTE.md`). Work on N234 from 03:20 to 03:50 PT, 22 December 2026, after the coordinator's fallback instruction. Another constructor works on N234 at the same time. **Status: no new result.** Two observations, recorded so that they are not lost, and the point where they stop. Notation and lemmas are those of `targets/halasz-gap-inequality/constructor_A.md` (Theorem 2, Lemmas 2–6).

## 1. Absorption

If |f(0)| = sup_{[-1,1]} |f| (0 is a maximum point), a lattice identity c(0) = -sum_k R^_k c(k/K) need not avoid E: it suffices that the total weight sum_{k : ±k/K in E} |R^_k| be at most 1/2. Then |f(0)| <= 2 sum_{k : ±k/K not in E} |R^_k| sup_{[-1,1]\E} |f|. This allows holes in the top region (the last 8n lattice points, which Theorem 2 must keep free of E) as long as the coefficients there are small. With the construction R = Psi S of Lemma 6, the coefficients are of size Lambda_J^{1/2} (n/K)^{1/2} on average, and Lambda_J is exponential in |J| ~ K|E|. So the absorption works only for |E| = O(1/n), which Corollary 6 of the addendum A2 already covers.

## 2. Cheap holes for sparse hole sets

In Lemma 6(c) the bound Lambda_J <= 128(4|J|+1) beta^{|J|} comes from Turán's lemma for trigonometric polynomials with frequencies in Lambda' = {0} cup J cup (-J). The same proof gives Lambda_J <= 16 sup{C(A, Lambda') : mu(A) >= 1/8}, where C(A, Lambda') is the best constant in ||q||^2 <= C int_A |q|^2 for q with spectrum in Lambda'. By Nazarov's quantitative Zygmund theorem in the form proved on the sheet N133 (log C(A, Lambda') <= C R(Lambda')^2 / mu(A)^2), Lambda_J <= 16 exp(C' R(Lambda')^2). So in Theorem 2 the factor C_2^{|J|} can be replaced by exp(C R(Lambda')^2), which does not depend on |J|. Here R(Lambda') is controlled by the number of representations of nonzero integers as j - j' and j + j' with j, j' in J; for a Sidon set J it is bounded. This helps only for hole sets without additive structure. Hole sets coming from a set E of measure x >> 1/n at a lattice of about 16n points have x K elements and, for intervals in E, contain long runs of consecutive integers, where the exponential cost is real (gaps cost e^{c n a}, Proposition 4).

## 3. Where it stops

Both observations leave the obstruction recorded in `targets/halasz-gap-inequality/constructor_A2.md`. The multiplier that carries the n prescribed zeros has Chebyshev degree of order n, so the lattice identity uses about 8n lattice points next to the ends of the window ±r, and these must avoid E or carry weight <= 1/2. If E has density x >> 1/n near every possible window end, both fail. Neither a larger K nor a random dilation helps: a larger K makes the top region shorter, but the number of holes grows like xK, and their cost (Section 2) is exponential for structured E. Choosing r at a Lebesgue density point of the complement of E makes the top region free only at a scale that depends on E, again with xK holes. What is missing is a representation of f(0) by values off E whose weights near the ends of the window are exponentially small, uniformly over the n exponents.
