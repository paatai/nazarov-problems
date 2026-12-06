# NOTE — large spaces: duality conjecture (P014-Q3 / N141) and finite subsystems (P014-Q4 / N142)

Status: locked note, version 1 (written from the local catalogue only: `catalog/papers/P014.md`,
`catalog/openness/E1_uncertainty.md` blocks P014-Q3/Q4, `problems/N139..N142/problem.tex`). The source TeX is not stored
locally; the catalogue read the archived AMS-TeX draft `coe.tex` (989 lines) in full and gives file line numbers.

## 1. Source

F. L. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287; English transl.
St. Petersburg Math. J. 9 (1998), no. 2, 407–419. No arXiv version. Locations = part + line numbers of `coe.tex`.

Definition (Part 1, lines 34–53): (T, μ) probability space; ψ_j: T → ℝ with ‖Σ c_jψ_j‖_2 ≤ (Σ c_j²)^{1/2}
(originally orthonormal); X a function space with ‖f‖_2 ≤ ‖f‖_X. "We will call the space X large (with respect to the system
{ψ_j}) if for every sequence {a_j} of positive numbers satisfying Σ_j a_j² = 1 there exists a function F ∈ X such that
|(F,ψ_j)| ≥ a_j for every j."

**Q3 (N141)**, Part 1 ("Possible introduction"), lines 70–100, verbatim:
> Which spaces are large and which are not ? There exists the following Conjecture: {\it $X$ is large iff there is a constant
> $c>0$ such that for every sequence $\{b_j\}$ of positive numbers satisfying $\sum_jb_j^2=1$ one can find $f\in X$ such that
> $$||f||_X=1 \text{\ \ and \ }\sum_jb_j|(f,\psi_j)|\ge c.$$}
> The conjecture means that the set of sequences $\{\,\{|(f,\psi_j)|\}: f\in X, ||f||_X\le 1\}$ (which is star-like with respect
> to the origin, but by no means convex) can be treated up to a certain extent as a convex set and one may switch from the
> problem to its dual and back. …
> Despite the conjecture above is quite old, there has been found no evidence of that the fact so general should hold. So, a lot
> of people now (me among them) believe that it is false.

**Q4 (N142)**, Part 3, subsection "From boundedness to continuity", lines 627–637, verbatim:
> Indeed, if the set $\{\psi_j\}$ is finite, all we need is to take the new function $F'\in C(T)$ sufficiently close to $F$ in
> $L^2$-norm. We can do it for any finite system with uniform estimate for the norm, the space $C(T)$ is complete and therefore
> $\dots$ nothing follows ! One of many strange things connected with the problem is that nobody can prove or disprove the result
> that general (namely, it is not known whether it is always enough to check that $X$ is large with respect to all finite
> subsystems of the system $\{\psi_j\}$ (which you may assume even exactly orthogonal) with uniform estimate for the norm to
> conclude that $X$ is large).

## 2. Precise statements (notation fixed here, used by all roles)

Setting. (T, μ) probability space; {ψ_j}_{j∈I} real, I countable; Bessel: ‖Σ c_jψ_j‖_2 ≤ ‖c‖_{ℓ²}. X ⊂ L²(T) a linear
subspace with a norm, ‖f‖_2 ≤ ‖f‖_X. Coefficient map Φ f = ((f,ψ_j))_{j∈I}; then ‖Φ f‖_{ℓ²} ≤ ‖f‖_2 ≤ ‖f‖_X.
Coefficient body K = Φ(B_X) ⊂ B_{ℓ²(I)} (symmetric, convex). S_+(J) = {a ∈ ℓ²(J): a_j > 0 ∀ j ∈ J, ‖a‖_2 = 1}.

- *large*: ∀ a ∈ S_+(I) ∃ F ∈ X with |(F,ψ_j)| ≥ a_j ∀ j.
- *C-large*: the same with ‖F‖_X ≤ C.
- *(D_c)* (dual condition): ∀ b ∈ S_+(I) ∃ f ∈ X, ‖f‖_X ≤ 1, Σ_j b_j|(f,ψ_j)| ≥ c. ("‖f‖_X = 1" in the source is
  equivalent: rescaling f up only increases the sum.)
- *finitely C-large*: ∀ finite J ⊂ I ∀ a ∈ S_+(J) ∃ F ∈ X, ‖F‖_X ≤ C, |(F,ψ_j)| ≥ a_j ∀ j ∈ J (F unconstrained off J:
  this is largeness of the coordinate *projection* P_J K, not of a section).

Finite-dimensional constants (K ⊂ B_2^m symmetric convex compact):
d(K) = inf_{b∈S_+} max_{v∈K} Σ_j b_j|v_j|,  L(K) = sup_{a∈S_+} inf{λ > 0 : ∃ v ∈ λK, |v_j| ≥ a_j ∀ j}.

**Problem Q3 (N141).** Does (D_c) for some c > 0 imply that X is large? The converse is trivial. Interpretation fixed:
**X a Banach space** (and w.l.o.g. {ψ_j} orthonormal). For merely normed X the conjecture is trivially false
(X = span{ψ_j} with the L² norm satisfies (D_c) for all c < 1 and is not large; constructor_A.md Prop. 4.1), so the
"normed space" wording of the N141 restatement must be read as "Banach space".
**Problem FD-Q3 (finite-dimensional form).** Is there φ: (0,1] → (0,∞) with L(K) ≤ φ(d(K)) for every m and every compact
symmetric convex set K ⊂ B_2^m (possibly lower-dimensional) with d(K) > 0?
**Problem Q4 (N142).** X Banach, {ψ_j} orthonormal, I infinite. Does "finitely C-large for some C" imply "large"?

Ambiguities resolved: "positive b_j / a_j" vs "nonnegative" changes nothing (perturbation); Bessel vs orthonormal changes
nothing at the level of coefficient bodies (realization lemma, ledger C2); "‖f‖_X = 1" vs "≤ 1" as above.

## 3. Known results (catalogue; exact constants)

1. Large ⟹ C-large for a C independent of a (Part 1, per N141 sheet); hence large ⟹ (D_{1/C}) (take a = b).
2. Nazarov (Part 2): L^p(T), 2 ≤ p ≤ ∞, is large for every Bessel system with ‖ψ_j‖_q ≥ β (1/p + 1/q = 1), with
   ‖F‖_p ≤ (3π/2)^{1−2/p} β^{−2} ≤ 5β^{−2}; sharp up to constants for small β (Remark 1, example T = {1,2}).
   For p = 2: ‖F‖_2 ≤ β^{−2}.
3. Nazarov (Part 3): C(T) is large (T topological, C(T) dense in L²) when ∫|ψ_j| ≥ β; proof by hand:
   |(F,ψ_j)| ≥ (β²/16) a_j / k(a_j) with k → ∞ arbitrarily slowly (finite convex hulls of the truncation ball + weighted Bang
   functional Σ_k Φ_{B(δ_k)}/(k(k+1))). The author stresses there is no general principle.
4. U(𝕋): large for orthonormal systems with sup‖ψ_j‖_∞ < ∞; for general Bessel systems with ∫|ψ_j| ≥ β only with loss
   a_j/|log a_j|^{γ/2}, γ > 2 (Kislyakov correction). H^∞(𝔻) in H²: open (N140).
5. K. Ball (Invent. Math. 1991; recorded in Part 5): ℓ¹ plank theorem in any Banach space Z: if ‖φ_j‖_{Z*} = 1 and
   Σ t_j < 1 then some z ∈ B_Z has |φ_j(z)| ≥ t_j ∀ j.
6. Q4 is yes when B_X is closed in L² (openness check; weak compactness: F_N for J = {1..N} has a weak L² limit in C·B_X
   and coordinatewise lower bounds pass to weak limits). Yes for C(T) (Part 3, by hand).
7. Openness: both STILL OPEN (openness check 2026-12-06; Verreault's 2025 survey §5.3 does not mention them). The author
   and "a lot of people" believe Q3 false.

## 4. Case split / sub-questions

Q3. (a) FD-Q3 is the core: a negative answer to FD-Q3 gives a counterexample to Q3 by gluing (ℓ²-sum of blocks), with X
Banach and {ψ_j} orthonormal (ledger C3a). A positive answer to FD-Q3 gives Q3 for every X for which Q4 holds, e.g. all
X with L²-closed ball (ledger C3b). Exactly: Q3 ⟺ FD-Q3 ∧ Q4 (ledger C7); a Q4 counterexample is a Q3 counterexample. (b) Classes where FD-Q3 holds: unconditional K (L = 1/d), ellipsoids (Hilbert X,
Nazarov p = 2: L ≤ d^{−2}), images of L^p balls (L ≤ 5 d^{−2}). A counterexample must be far from all of these.
(c) Mechanism needed: (D_c) ⟺ every a ∈ S_+ is dominated (times c) by a *convex combination* Σλ_i|v^{(i)}| of absolute
values of vectors of K; largeness needs domination by a single |v|. Counterexample = sign-incoherent K.
Q4. (a) L²-closed balls: yes. (b) lattices (unconditional norms): yes. (c) ℓ²-sums of finite-dimensional blocks: yes.
(d) Uniformly large interval sections of the closed coefficient body (one enumeration), e.g. uniformly bounded coordinate
projections on it: yes (ledger C8). (e) General: open; a counterexample needs "infinite coupling" of coordinates
(non-lattice, ball not L²-closed, not an ℓ²-sum of finite pieces, interval sections of the closure not uniformly large in
any enumeration); natural test spaces: disc algebra, U(𝕋), subspaces C_Λ of C(𝕋).

## 5. Forbidden / false routes

- Looking for Q3 counterexamples among lattices/unconditional bodies, Hilbert spaces (ellipsoids), L^p- or C(T)-type spaces
  with respect to *any* Bessel system: the conjecture holds there (Nazarov + ledger C4).
- Q4 counterexamples among lattice norms, spaces with L²-closed balls, ℓ²-sums of finite-dimensional blocks, or spaces
  whose closed coefficient body has uniformly large interval sections: impossible (ledger C5, C8). Sign freedom kills
  "summability" examples such as Y = cs ∩ ℓ² with norm ‖y‖_2 + sup_n|Σ_{k≤n}y_k| (greedy signs make Σ ε_k a_k converge
  with partial sums bounded by max a_k), which is large with C = 2.
- Q3 with merely normed X (trivially false, ledger C6) — not a real counterexample.
- For FD-Q3: the single mixed strategy for b = a is not enough (target-adapted widths fail even for L^∞,
  constructor_A §6.2); families whose (D)-witnesses allow disjointly supported decompositions are large up to √(log m)
  whatever the signs (§6.3).
- Do not treat numerics in small dimension as evidence of *unboundedness* of L(K) over m; they can only exhibit ratios.

## 6. Claims ledger (tags: [proved] with pointer / [conditional on X] / [numerical] / [failed] / [to prove])

All [proved] items below are written proofs by constructor A, NOT yet audited (protocol: needs AUDIT.md).
- C1 [proved, constructor_A §1 Lemma 1.1] Large ⟺ C-large for some C, for every normed X (monotone gluing).
- C2 [proved, §1 Lemma 1.4] Realization: every (V ⊂ ℓ²(I), ‖·‖_V ≥ ‖·‖_2) is the coefficient space of some X ⊂ L²[0,1]
  with an orthonormal system; X Banach iff V complete.
- C3 [proved, §2 Prop 2.1] (a) FD-Q3 negative ⟹ Q3 false with X Banach, {ψ_j} orthonormal (ℓ²-sum gluing).
  (b) FD-Q3 positive ⟹ (D_c) implies finitely φ(c)-large; then large if Q4 holds for X (e.g. L²-closed ball).
- C4 [proved, §2 Prop 2.2] FD-Q3 holds: unconditional K (L = 1/d); ellipsoids (L ≤ d^{−2}); L^p-images (L ≤ 5d^{−2})
  (the last two via Nazarov's theorems).
- C5 [proved, §3] Q4 holds for lattice norms, L²-closed balls, ℓ²-sums of finite-dimensional blocks.
- C6 [proved, §4 Prop 4.1] Q3 with merely normed X is false (span example); completeness is essential.
- C7 [proved, §4 Prop 4.3] Finitely C-large ⟹ (D_{1/C}); hence every Q4 counterexample is a Q3 counterexample, and
  **Q3 ⟺ FD-Q3 ∧ Q4** (for Banach X, orthonormal systems).
- C8 [proved, §5 Thm 5.1, Cor 5.2] Sections principle: if the interval sections cl K ∩ ℝ^B of the ℓ²-closure of the
  coefficient body are uniformly M-large (one enumeration), X is 8M-large. In particular Q4 holds when the initial-segment
  coordinate projections are uniformly bounded on cl K (constant 16·M_1·C).
- C9 [open] FD-Q3 (core of Q3) and Q4 in general: no counterexample and no proof; see constructor_A §6 for routes.
