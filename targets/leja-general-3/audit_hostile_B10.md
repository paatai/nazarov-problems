Curated by Paata Ivanisvili

# N162, B10: hostile audit of `n162_B10_audit_version/constructor_B10.md` (md5 dcf0e7e8…)

Started Wednesday 30 December 2026, 14:06 PT. STATUS: final version. No gap found; six cosmetic remarks.

## 0. Verdicts (final)

| Statement | Verdict |
|---|---|
| Theorem 1 (continuum K_h, every Leja sequence from the tip x_0, every A) | VALID |
| Theorem 2 (one continuum with connected complement, one first point, every Leja sequence, all A) | VALID |
| Fact F, inequality (F2) | VALID; now certified with ball arithmetic (own program), for s ≥ 60 by hand |
| Lemmas 1–5, 8, Propositions 6, 7 | VALID (six cosmetic remarks) |

## 1. Table: step, what I checked, result

First pass, by hand, line by line. (B9 was audited by me before; its Sections 1, 2, 4 and Steps 1, 3, 4, 5 are used here.)

| Step | What I checked | Result |
|---|---|---|
| Φ, Φ_s, f, r_s | expansions at 0: Φ = 1/(2x)+O(x²), Φ_s = 1/(2x)−s/2+c(s)+O(x), f′(0) = 2, r_s′(0) = −s, r_s″(0) = s²+4sc(s) | ok |
| (F1) | coefficient 4k²+6k+2 = 2(2k+1)(k+1); 24ζ(3)/x ≥ 57.7 > 32 = 2R′(½)² | ok, complete proof |
| (F2), s ≥ 60 | d(½) = 1.386, d′(½) = 2.77, d″(½) = 16.83; Q_s″ ≥ s²Q_s, Q_s′ ≤ (s+2)Q_s; final constant 0.9/1.39³ = 0.335 | ok |
| (F2), 2 ≤ s ≤ 60 | logic of `f2_boxes.py`: monotonicities, end points in s for s^ke^{−sx}, sign cases, lower bound for the quotient | logic ok; numbers: own check, Section 5 |
| (1.1), (1.2) | partial integration, sums Σρ = Σπ_s = 1, asymptotics 1/(π²Λj²), s/(2π²j²); lower bound c s/(s²+j²) from [0,1/s] | ok |
| (1.3), (1.4) | Frullani integral, symmetrisation, l = 0, limit l′ → ∞ | ok |
| Lemma 1 | growth (1.7), potentials (1.8), local terms 2π(p_lV_l−v_lP_l), half-plane term πκγ_0; test functions log\|e^𝓏−1\| and log\|e^{−𝓏}−1\| satisfy (1.5), (1.6) exactly | ok |
| Lemma 2 | (i) extremal translate; (ii) comparison of ρ(q−i), ρ(q−l); (iii); (iv) concavity in both cases; (v) strip of width 2π | ok |
| Section 2 | (2.2) exponent 3ε′/32 > ε′/16; m ≫ M² log N; K_h compact, connected, complement connected; drift τ; (2.5) in the four regions | ok |
| Lemma 3 | (a) C_0 does not depend on a (teeth of length ≥ 1 are enough); (b) boundary estimate for 𝔤 | ok |
| Lemma 4 | cases D, C, B are exhaustive; every inequality of (B1)–(B4) recomputed | ok, see Section 3 |
| Lemma 5 | V+C_7ψ on ∂_1, ∂_2, ∂𝒩; no use of a margin τ_0 | ok |
| Prop. 6 | induction for an ARBITRARY maximum point x_t (ties); Steps 1, 3, 4, 5 with K^a, y^*, N^{−1/2} | ok |
| Prop. 7, Theorem 1 | n = N+pM−1 is the same for all sequences; τ(x_k)−τ(c_*) ≥ −(1+M)/20 | ok |
| Lemma 8, Theorem 2 | position of b_0, angles, order (arc, ϱ, p, M); (5.1) by compactness for all Leja sequences at once; hull K̂ | ok |

## 2. Issues (fatal / to be fixed / cosmetic) with fixes

Fatal: none. To be fixed: none. Cosmetic:
1. *(F2)* need no longer be called "double precision, no certified library": I certified it with ball arithmetic (Section 5). Proposed text: "for 2 ≤ s ≤ 60 it was verified with rigorous ball arithmetic on 4724 adaptive boxes".
2. *Lemma 8:* "a small open arc … far from b_0 and from the teeth" cannot be meant literally if G = ∂K_h, since teeth stand everywhere at 𝓏-distance 2π. Write: "an open subarc of ∂K^a between two neighbouring teeth, whose closure contains no foot of a tooth and not b_0". Its diameter is as small as needed.
3. *Remark 1 of my B9 audit* applies again to Steps 4 and 5 (h ≥ 0 is known only outside the discs D_l(½) of unvisited tips): use Harnack in {|z| < r_λX^{5/8}} and {|z| < X^{−1/8}r″}; here diam D_l(½) ≤ N^{−1/3}ϱ.
4. *Section 2:* at −r_λ four arcs of K_0 meet at right angles ("at most three arcs" is said only for 𝒪 ∪ [−3,0], which is correct). Lemma 7(a) covers it: speed sin(π/4) ≥ 0.7.
5. *Lemma 1:* take the cut-off η nonincreasing; then the absolute convergence of ΣρV_l, Σπ_sV_l is monotone convergence, because V_l+C_0 ≥ 0.
6. Worth stating: a Leja sequence is a τ-Leja sequence for every τ ∈ (0,1]. So Theorem 2 here contains Theorem 2 of B9, with one K and one sequence for all τ at once. And in Theorem 1 every tip of K_h can be taken as x_0.

## 3. The points that decide the validity, own derivations

### 3.1 Why every maximum lies at an unvisited tip: the comb (Lemmas 1, 2)

V = log(‖w_t‖/|w_t|)+log|e^𝓏−1| is harmonic except for poles +log|𝓏−𝓏_l| at the UNVISITED tips; V_l ≥ 0 there, because u ≥ 0 at tips. Formula (1.5) says V_i = Σρ(l−i)V_l+(κ−1_σ(i))/Λ. If i is unvisited, the left side is ≥ 0, so the weighted mean of the other values is ≥ (1−κ)/Λ: *an unvisited tip forces positive values in its surroundings.* If i is visited, V_i is a positive mean of these values, hence > 0. Formula (1.6) transports this to a point at depth s on any tooth: u ≥ Σπ_s(l−j)V_l+c(s)(1−Σ_σπ_s) > 0. So u = 0 is possible only at an unvisited tip. Everything rests on the signs ρ(j) > 0 (j ≠ 0) and π_s(j) > 0, i.e. on f″ < 0 and r_s″ > 0. I checked (1.5), (1.6) on V = log|e^𝓏−1| (κ_+ = 1), V = log|e^{−𝓏}−1| (κ_− = 1) by hand and on random periodic examples numerically (error ≤ 5·10^{−11}, also with κ_− > 0).
The body needs long teeth: for a = 0.1 and a = 0.5 the principle is false (Section 5), for a ≥ 1 I found no counterexample. The proof has "a large" in (v), so this is consistent.

### 3.2 From the infinite comb to K_h (Lemma 4)

In the coordinate 𝓏 = log q the set K_h is EXACTLY the comb inside |Re 𝓏| ≤ m/5, whatever the labyrinth looks like (arcs, junctions, dead ends): q = e^𝓏 by definition, the coordinate is conformal, and u, V are conformally invariant. The labyrinth and the landscape enter only through (α) V ≥ −C_0 (Lemma 3a), (β) u ≥ −C(a)(1+x^+) near x_0 (Lemma 3b), (γ) the exterior map of K_0 in (B3). For (α) the landscape term is ℓ(z)−E_zℓ(W_{T_h}); ℓ is harmonic near z and W meets K_h before it leaves this neighbourhood with probability ≥ 1−CN^{−c}; as |ℓ| ≤ CM² and N ≥ e^{cM}, the term is ≥ −1. So the local lemma does not see the size of the landscape.
Case B again, in words: z_0 is a zero of u ≥ 0 and all tips within R_v ≥ a² of z_0 are unvisited. (B1) If D²u were small, u would be negative at the tip next to z_0. (B2) So D²u is not small at depth a, but it is small at depth X_0 = C_ba (Harnack); by the two-constants theorem A = u(z_1) ≤ Se^{−cR/a}. (B3) A harmonic function that is exponentially small in one disc stays small along chains of discs; the chain has O(c_4log R), or O((ε′+c_4)log N), discs, so only a small power is lost. (B4) At the nearest visited tip there is a pole of mass one: the flux identity with Ψ = cos(ξy)e^{ξx} gives −2π ≥ −C(C_0)(a/R+R^{−c_4})−small, a contradiction. I recomputed every constant in (B1): ½−3η = 0.35 > 0 and 1−8η = 0.6 > 0 for η = 1/20. The order c_4, then a, then ε′ is consistent: a depends on c_4 through a^{2c_4} ≥ C, ε′ enters only through θ^J ≥ cN^{−1/4}.

## 4. The attack points of the task

1. *Ties, every Leja sequence.* Proposition 6 treats an arbitrary maximum point z_0 = x_t of |w_t| on K_h and shows that EVERY maximum point is an unvisited tip or lies in a well of a site c ∈ Λ_λ∖S. So every choice is covered. The second nodes c′ may differ from sequence to sequence; they are allowed to be any points of B(c,s_1|c|), and the drift τ is controlled for all of them. The index n = N+pM−1 is the same for all sequences.
2. *(F2).* Logic of the boxes correct; certified independently (Section 5). For s ≥ 60 the hand estimate is correct.
3. *Local lemma and the real landscape:* Section 3.2. The lemma lives in the coordinate 𝓏, where K_h is exactly the comb; the landscape enters only through Lemma 3, with an error CM²N^{−c}.
4. *Induction over the stages.* The property "every Leja sequence from x_0 is bad at the index n_j" is stable under small changes of (K,x_0), by compactness (limits of Leja sequences are Leja sequences). Therefore no margin τ_j is needed. Order in a stage: removed arc, ϱ (so 𝒪), p, M; ϱ^{−1} is absorbed by e^{−M/2}. Each stage adds a finite tree, so all constants C(p,𝒪) are finite.
5. *First point.* Proved for x_0 a tip of K_h (Theorem 1) and for one limit point x_0 (Theorem 2). The tip x_0 is used in (B3), (B4) (a visited tip must exist). Nothing is proved for other first points; the text says so.
6. *The set.* K_h is compact, connected, with connected complement (a closed Jordan domain and finitely many disjoint arcs, each meeting it in one end point). The Hausdorff limit K of the continua G_j is a continuum, but its complement may be disconnected; Theorem 2 is stated for the hull K̂, whose complement is connected. The passage is correct: for t ≥ 1 all maxima of |w_t| on K̂ lie on ∂K̂ ⊂ K.

## 4a. Consistency

- *B8 (upper bound, uniform for continua):* loss ≥ M, log n ≤ (5/ε′)(C_aP_0M/√p+C). A conflict would need M ≤ cε′²p/P_0² up to logarithms; M_0(p) is far larger. No conflict.
- *Positive theorems:* each K_h is a finite graph-like set with analytic pieces; for a fixed one the growth is polynomial, with a constant that depends on the set. No conflict. K̂ of Theorem 2 has no bounded geometry.
- *What it settles:* polynomial growth for Leja sequences (τ = 1) is false for continua in general, for a suitable first point. Open: all first points of one continuum; quasidiscs, John domains; a rate.

## 5. Numerical tests, own check of the computer-assisted part

Own programs in `code_n162_B10_hostile/`.

- *(F2), CERTIFIED* (`f2_certified.py`, output `out_f2_certified.txt`): rigorous ball arithmetic (arb, 80 bits) for 2 ≤ s ≤ 60, 0 ≤ x ≤ ½. R, R′, R″ from the power series, Q_s, Q_s′, Q_s″ from the exponential series, both with explicit tail bounds; monotone enclosures at the corners; 4724 adaptive boxes; r_s″e^{sx}/s² > 0.3 on every box. The closed formula was compared with high-precision numerical differentiation of r_s = Φ_s/(Φ+c) (random points: minimum 0.838). The author's program gives 0.3068 on 2.27·10⁶ boxes here as well. This item is a proof, not only evidence; everything below is evidence.
- *Kernels* (`kernels.py`, `extra_checks.py`): Λ = 0.44161744, masses 1.00000000, j²ρ(j) ∈ [0.218,0.355], (s²+j²)π_s(j)/s ≥ 0.0507 for s ≥ 1 (even positive for s = 0.3); (1.5), (1.6) on 36 random periodic functions, also with κ_− > 0: error ≤ 5·10^{−11}. Lower bound of V outside the discs: −0.41 for a = 1, 2, 4, 8, so C_0 does not depend on a.
- *Domination principle* (`domination.py`): all visited sets for n ≤ 11 (n = 3, 4, 6, 8, 10, 11), hill climbing for n = 24, 60, 150. For a ≥ 1 the maximum over the comb is always at an unvisited tip. For a = 0.1 and 0.5 it can lie on the body (excess 0.19 and 0.07). So a lower bound for a is necessary, as in the text.
- *True Leja process, τ = 1* (`thin_comb.cpp`): thin two-sided neighbourhood of [−2,2] with teeth, landscape with three wells of depth 7.4 to 9; N = 3000 (a = 2 and 6), N = 6000 (a = 6). −log|w| agrees with Re H−log|q−1| to 4·10^{−10}. The first 2900, 2905, 5957 nodes are all unvisited tips; the first six second visits of each run (further tips are visited in between) are at the centres of the wells (distance ≤ 0.002, width 0.08). Whenever the maximum is not at an unvisited tip, the nearest unvisited tip is ≥ 23 (N = 3000) and ≥ 76 (N = 6000) spacings away.
- *Targeted attack on Lemma 4:* all tips visited except 1, 2 or 5 neighbouring ones near the deepest well. With one unvisited tip the maximum leaves it for the first time at the distance 20, 59, 166 spacings (N = 3000, 6000, 12000; a = 6): the distance grows with N, as the lemma requires. With 2 or 5 tips no failure up to N/12 spacings. (720 arbitrary visited sets gave no failure either, but they were too easy: the maximum was always at an unvisited tip.)
- Not simulated: the labyrinth with teeth. Its dead ends need far more nodes than I can treat. For the labyrinth without teeth see my B9 audit.

## 6. Does it answer the question; novelty and credit

(1) `AUDIT_U.md` lists as open: polynomial growth for connected sets. B10 answers this for genuine Leja sequences: it fails for continua in general. Restriction: a suitable first point x_0. It does not say that all first points of one continuum are bad, and nothing about quasidiscs.

(2) The web search of today for B9 (connected sets, superpolynomial growth, Leja) covers this statement: nothing found. New as far as I can tell. Inside the project: labyrinth and wave from A2 and B9; new are the teeth, the two positive kernels on ℤ, the domination principle and the local lemma (unique continuation plus flux identity).

## 7. Not checked, log

Not checked: the other programs of the author (`star_test.py`, `lattice_identity.py` were read, not run; `comb_leja.py` was not read; I used own programs); B9, Sections 1, 2, 4 again (checked in my B9 audit, same md5). No explicit constants.
- 14:06 PT start; 14:14 first pass saved; 14:15 (F2) certified; until 14:23 tests and own derivations; 14:25 final version.
