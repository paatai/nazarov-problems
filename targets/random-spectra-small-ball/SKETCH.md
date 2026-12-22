Curated by Paata Ivanisvili

# N233, sparse polynomials: sketch of ideas (constructor A)

Started 10:32 PT, Tuesday 22 December 2026; this file 11:33 PT. Main and only problem of this target: **N233**, first the part about polynomials with few terms (steps 1–4 and 6 of `/tmp/coord/N233_notes.md`). Step 5 (many terms) belongs to a second worker.

Read: the sheet N233; `targets/random-sparse-zygmund/NOTE.md`, `random-sparse-zygmund-3/NOTE.md` and `-4/constructor_A.md` (first part), `dense-random-spectra/NOTE.md`; the sheet N132 and `zygmund-union-2/` (statement and status only); the brief and the rules of the wave.

Notation: T = R/Z, e(y) = e^{2πiy}, A = A_n a uniform subset of [1,n] with N = ⌊n^p⌋ elements, 1/2 < p < 1, δ = N/n. For P with spectrum S ⊂ A the bound "∫_E|P|² ≥ F(μ(E))‖P‖² for all E" is equivalent to a small-ball bound μ{|P| ≤ η‖P‖} ≤ ω(η) → 0.

## Ideas

**(a) Direct: S is a union of k ≈ 1/(1−p) sets without short relations; use the theorem for unions of Sidon sets.** Counting: with high probability every small S ⊂ A has few independent short additive relations, hereditarily; matroid partition (Rado–Horn) then splits S into k(p) = ⌊1/(1−p)⌋+1 Sidon sets. The union theorem of this project (N132, `paper/zygmund-union-large-sets`, Theorem 1.1) gives the bound uniformly in the number of terms for μ(E) > 1 − 1/k(p). **Survives** (Theorem 2). It stops at 1 − 1/k(p): the union theorem is a method with this exact threshold.

**(b) Lift to a torus.** The distribution of the vector (e(ax))_{a∈S}, x uniform, is close (at every fixed resolution) to Haar measure on the subtorus cut out by the short relations of S. So P behaves like a Laurent polynomial Q(w) = Σ c_a w^{M_a} on some T^t, and the exponents M_a form a union of k(p) linearly independent sets. The sparse part of N233 is then equivalent to a purely deterministic statement (D^{(k)}): *such Q are uniformly anti-concentrated*. **Survives** as an exact reduction in both directions (Theorem 3): (D^{(k)}) for one k > 1/(1−p) proves the sparse part; a counterexample to (D^{(k)}) for one k < 1/(1−p) gives a **negative** answer to N233 itself. For k = 2 this is necessary for every p > 1/2.

**(c) Conditional Gaussian law (outline, steps 3–4).** Condition on the phases of the popular differences; the rest should be close to a complex Gaussian with a variance V that is a trigonometric polynomial in these phases. **Stops** at the general structure: relations that are not explained by boundedly many popular differences can form long chains (for example paths u, u+d_1, u+d_1+d_2, … whose steps are popular elsewhere), so one cannot both bound the fibres and make the remaining multiplicities bounded; a recursion over scales of popularity is needed, and I have no proof that its depth is bounded. In the lifted form this is the same as (D^{(k)}).

**(d) Union bound over spectra (inverse counting).** If the s-subsets of [1,n] that carry an η-small polynomial were only n^{(1−p−ε)s} many, a union bound would give the whole question. This needs an inverse theorem for Turán's lemma (bad spectra are determined by few parameters). **Not available**; it is at least as hard as the full question.

**(e) Opposite direction: a counterexample with few terms.** All mechanisms that make a sparse polynomial small on a set of fixed measure at levels η → 0 (long progressions, Riesz products over cubes, products u(dx)g(x), nested products, polynomials in one variable) need sub-configurations of rank less than (1−p)·(size), which a random set does not contain. In the lifted form a counterexample is a family of Laurent polynomials on tori with exponent set a union of k independent sets, k < 1/(1−p), that violates (D^{(k)}). I tried products, sums of independent blocks, staircase polynomials, generic exponents and polynomials with flat coefficients; none works. By (b) a counterexample to (D^{(2)}) would refute N233 for every p > 1/2.

## Where the full sparse statement stops

Exactly at (D^{(k)}) for k > 1/(1−p): uniform anti-concentration of Laurent polynomials whose exponent set is a union of k linearly independent sets, for all small-ball levels (Theorem 2 gives only "small on at most a fraction 1 − 1/k + ε"). This is the generic, lifted form of Nazarov's union question (N132) for k Sidon sets.
