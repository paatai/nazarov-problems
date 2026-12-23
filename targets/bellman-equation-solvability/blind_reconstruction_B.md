Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): Claim N, target `bellman-equation-solvability`, problem N012

## 0. Verdict

| Statement | Verdict | Where |
|---|---|---|
| **Claim N** | **VALID** | Section 2. Complete proof: Theorem 1 of the sheet, applied to an auxiliary problem with the same (P) |
| Claim N with fewer hypotheses: `g` real-valued and usc in Omega, `-inf < B < inf` on D | VALID | Section 3. Both local boundedness hypotheses are superfluous |
| Claim N without "g finite in Omega" | false; even solvability of (P) can fail | Example 4.1 |
| Claim N without "g usc in Omega" | false | Example 4.2 |
| Claim N without "B finite" | false | Example 4.3 |
| Claim N without "every internal move is admissible" | false (if (P3) is read literally, for all internal moves) | Example 4.4 |

No hypothesis is missing. The solution found is the **least** solution of (P).

## 1. Conventions

Gains are real numbers `>= 0`; trees are finite. A move from `x` in Omega is internal if the open segments from `x` to its end points lie in Omega; this is a property of the move and of Omega only, not of the gains or of the set of admissible moves. For internal moves from `x` in Omega put

    I(x,alpha) = int_{-1}^{1} (1-|t|) f(x+t alpha, alpha) dt,     J(x,beta) = int_0^1 h(x-t beta, beta) dt.

The integrands are continuous and `>= 0` on the open interval of integration (at `t = 1`, `t = -1` the point may lie in D minus Omega, where `f`, `h` are not defined; this is a null set). So `I`, `J` are well defined in `[0,+inf]`. The value `+inf` does occur, for internal moves that end at the boundary.

## 2. Proof of Claim N

**Step 1: the auxiliary problem (P~).** Keep `D, Omega, C, K, f, h, g`. The admissible moves are
* from points of Omega: exactly the internal moves, with the gains `G~ = min(G, I)`, `H~ = min(H, J)`;
* from points of D minus Omega: exactly the originally admissible moves, with the original gains `G`, `H`.

`G`, `H` are defined for all internal moves, because these are admissible in the original problem by hypothesis. Let `B~` be the Bellman function of the auxiliary problem. We show that `V = B~` has the required properties.

**Step 2: `g <= B~ <= B`.** The tree without moves gives `B~ >= g`. A tree of the auxiliary problem is a tree of the original problem (here we use that every internal move is admissible there), with the same positions, the same probabilities and the same bonus, and each gain is at most the original one. So its value is at most `B(x)`. Hence `B~ <= B`.

**Step 3: the auxiliary problem satisfies all assumptions of the setting.**
1. `D`, `Omega`, the closed cones `C`, `K` (with `C` spanning), and `f`, `h` (continuous, `>= 0`, homogeneous) are unchanged. All positions lie in D.
2. `0 <= G~ < inf` and `0 <= H~ < inf`, since `0 <= G, H < inf` and `I, J` are in `[0,+inf]`. So an infinite integral does no harm.
3. `g` is the same function; it is usc in Omega by hypothesis.
4. `B~ > -inf` on D and `B~` is locally bounded from below in Omega, since `B~ >= g`, `g` is finite on D and locally bounded from below in Omega.
5. *Infinitesimal gains.* Let `M` be a compact subset of Omega, and let `r > 0` be such that the closed `r`-neighbourhood `M_r` of `M` lies in Omega. Since `C` is closed, `M_r x {alpha in C : |alpha| = 1}` is compact, and `f` is uniformly continuous there, with a modulus `omega`. For `x` in `M` and `0 < |alpha| <= r`, homogeneity and `int (1-|t|) dt = 1` give

       |I(x,alpha) - f(x,alpha)| <= |alpha|^2 int_{-1}^1 (1-|t|) |f(x+t alpha, e) - f(x,e)| dt <= omega(|alpha|) |alpha|^2,   e = alpha/|alpha|.

   So `I >= f - o(|alpha|^2)`, locally uniformly in `x`. The same argument gives `|J - h| <= omega'(|beta|)|beta|`. If `G >= f - rho |alpha|^2` and `I >= f - omega |alpha|^2`, then `min(G,I) >= f - max(rho,omega)|alpha|^2`. Therefore `G~ >= f - o(|alpha|^2)` and `H~ >= h - o(|beta|)`, in the same sense (at each point, or locally uniformly) in which this is assumed for `G`, `H`. The two readings of the setting are both covered.

**Step 4: the hypotheses of Theorem 1 for the auxiliary problem.**
* The admissible moves from points of Omega are exactly the internal ones: by construction.
* Their gains are additive, that is `G~ <= I`, `H~ <= J`: by construction. Theorem 1 requires nothing of the moves that start in D minus Omega.
* `B~` is finite on D: `-inf < g <= B~ <= B < inf`. `B~` is locally bounded in Omega: from below by `g`, from above by `B`.

So Theorem 1 applies: `B~` is continuous in Omega and solves (P~).

**Step 5: (P~) is literally (P).**
* (P1): the same `g`.
* (P2): (E) contains only `C, K, f, h`, and the set `{x in Omega : V(x) > g(x)}` depends only on `V` and `g`. No gain `G`, `H` occurs.
* (P3): concerns the pairs `(x,y)` for which an internal move leads from `x` in Omega to `y` in D minus Omega. The set of internal moves is the same. (Also if one reads (P3) for *admissible* internal moves: in both problems all internal moves are admissible.)
* (P4): concerns only the admissible moves that start in D minus Omega. They are the same, with the same gains.

So `V = B~` solves (P), and `V <= B` on D by Step 2. This proves Claim N.

**Addition.** By the last part of Theorem 1 for the auxiliary problem, `B~ <= V` for every solution `V` of (P) = (P~). So `B~` is the least solution of (P). In particular it depends only on `f`, `h`, `g` and on the moves from D minus Omega, not on the choice of `G`, `H` in Omega.

## 3. Superfluous hypotheses

**Proposition.** Let every internal move from a point of Omega be admissible, let `g : D -> [-inf,inf)` be real-valued and usc in Omega, and let `-inf < B < inf` on D. Then `B~` is finite on D and locally bounded in Omega. So Steps 2 to 5 give a solution `V = B~ <= B` of (P).

So "g locally bounded from below in Omega" and "B locally bounded in Omega" may be omitted, and "g finite on D" may be weakened to "g finite in Omega" (`B > -inf` is an assumption of the setting).

*Proof.* Write `u = B~`.

(a) *Finiteness.* `u <= B < inf` by Step 2, and `u >= g > -inf` in Omega. Let `y` be in D minus Omega. Since `B(y) > -inf`, there is a tree from `y` in the original problem all of whose end points satisfy `g > -inf`. Stop every branch at its first position in Omega. The remaining moves start in D minus Omega, so they are admissible in the auxiliary problem, with the same gains; the new end points are old end points or points of Omega, where `g` is real. So `u(y) > -inf`.

(b) *Lower bound near `x0` in Omega.* Let `alpha_1,...,alpha_d` in `C` be a basis of R^d and `delta > 0` such that `Q = {x0 + sum t_i alpha_i : |t_i| < delta}` lies in Omega; use the coordinates `t` in `(-delta,delta)^d`. Chords with positions in `Q` are internal and gains are `>= 0`. Joining trees gives

    (3.1)   u(x) >= (u(x + s alpha_i) + u(x - s alpha_i))/2    if x, x + s alpha_i, x - s alpha_i lie in Q.

*Statement S_k, 0 <= k <= d:* every non-empty open box `W` in `(-delta,delta)^{d-k}` contains a non-empty open box `U` such that `u` is bounded from below on `U x (-eta,eta)^k` for some `eta > 0`.

* `S_0`: `W` is the union of the sets `{g >= -n}`, which are closed in `W` because `g` is usc. By Baire's theorem one of them contains an open box, and `u >= g`.
* `S_k => S_{k+1}`: let `W` be a box in `(-delta,delta)^{d-k-1}`. Apply `S_k` to `W x (0,delta)`; this gives `U_1 x (a,b)` with `0 < a < b < delta`. Apply `S_k` to `U_1 x (-delta,0)`; this gives `U_2 x (c,e)` with `U_2` in `U_1` and `-delta < c < e < 0`. So for some `M`, `eta` we have `u >= -M` on `U_2 x ((c,e) cup (a,b)) x (-eta,eta)^k`. By (3.1) the set `A = {t : u >= -M on U_2 x {t} x (-eta,eta)^k}` contains the midpoint of any two of its points, hence all dyadic convex combinations. Let `c < t < b`. Choose `p` in `(a,b)`, `q` in `(c,e)` with `q < t < p`, and write `t = lambda p + (1-lambda) q`. For a dyadic `mu` close to `lambda` we have `t = mu p' + (1-mu) q` with `p'` close to `p`, so `p'` is in `(a,b)` and `t` is in `A`. So `(c,b)` lies in `A`, and `S_{k+1}` holds with `U = U_2` and `min(eta, b, -c)`.

`S_d` says that `u` is bounded from below near `x0`.

(c) *Upper bound near `x0`.* Let `u >= -M`, `M >= 0`, for `|t_i| < eta`. Using (3.1) in the directions `alpha_1,...,alpha_d` one after the other, `u(x0) >= 2^{-d} sum_{signs} u(x0 + sum (+-) t_i alpha_i)`. So `u(x0 + sum t_i alpha_i) <= 2^d u(x0) + (2^d - 1) M`. QED

**Exact criterion.** Parts (a), (b) do not use `B < inf`. So if all internal moves from Omega are admissible, `g` is real-valued and usc in Omega and `B > -inf`, then Theorem 1 for the auxiliary problem gives: (P) has a solution if and only if `B~ < inf` on D. Finiteness of `B` is sufficient for this, but not necessary (Section 5, (a) and (c)).

## 4. The other hypotheses are needed

In all examples `K = {0}`, `C = R`, `d = 1`; "all chords" means all chords with positions in D. All hypotheses of Claim N that are not named in the heading hold (in 4.1 `g` is then of course not locally bounded from below).

**4.1 (g = -inf in a part of Omega).** `D = Omega = (-4,-2) cup (-1,1) cup (2,4)`, `f = G = 0`; `g(3+s) = g(-3+s) = log(1-s^2)` for `|s| < 1`, `g = -inf` on `(-1,1)`. Admissible: all internal chords, and for `x` in `(-1,1)` the chord from `x` to `x+3`, `x-3`. Let `W = g` on the outer intervals and `W(x) = log(1-x^2)` on `(-1,1)`. `W` is concave on each interval, and `(W(x+3)+W(x-3))/2 = W(x)` for `|x| < 1`. So `W` satisfies the main inequality, `W >= g`, and `B <= W`; one long chord gives equality. So `B = W` is finite and locally bounded, and `g` is usc. If `V` solves (P), then `V > g` on `(-1,1)`, so `V'' = 0` there in the viscosity sense, `V` is affine and bounded on `(-1,1)`. But `B(x) -> -inf` as `x -> 1`. So no solution satisfies `V <= B`. (Here (P) is still solvable: `V = g` on the outer intervals, `V = 0` on `(-1,1)`.)

*Solvability itself can fail as well.* Add to `D` the interval `(19,21)` and the isolated point `10`, with `g = 0` there; so D minus Omega is `{10}`. Admissible are, besides the moves above, the internal chords of `(19,21)` and the chords from `10` to `z` and `20-z`, `|z| < 1`, with the gain `G = -(1/2) log(1-z^2) >= 0`. Put `W = 0` on `(19,21)` and `W(10) = 0`. Since `(W(z)+W(20-z))/2 + G = 0 = W(10)`, again `B = W`; so `B` is finite on D and locally bounded in Omega, `g` is usc in Omega, all internal moves are admissible. If `V` solves (P), then `V` is affine on `(-1,1)`, so `V >= -c` there, `V >= 0` on `(19,21)`, and (P4) at `10` gives `V(10) >= -c/2 - (1/2) log(1-z^2)` for all `|z| < 1`. This is impossible for a real number `V(10)`. So (P) has no solution at all. The hypothesis that `g` is finite in Omega is essential, not only technical.

**4.2 (g not usc).** `D = [-1,1]`, `f = G = 0`, all chords; `g(x) = -|x|` for `x != 0`, `g(0) = -1`. Then `B = -|x|`. A solution `V <= B` satisfies `V = -|x|` for `x != 0`, and by continuity `V(0) = 0 > g(0)`. But `phi = -x^2` touches `V` from above at `0` and `phi''(0) < 0`. So `V` is not a subsolution at `0`, and there is no solution `V <= B`.

**4.3 (B not finite).** `D = [-1,1]`, `g = 0`, all chords, `f(x,alpha) = alpha^2 (1-|x|)^{-3}`, `G = min(I,f)`. If `V` solves (P), then `V + P` is concave on `(-1,1)`, where `P = (1-|x|)^{-1} - |x|` is C^2 with `P'' = 2(1-|x|)^{-3}`. So `V <= const - P -> -inf` at the end points, while (P3) and (P1) give `liminf_{s -> 1} V(s) >= V(1) >= 0`. So (P) has no solution. (Here `I = +inf` for the chords that end at `1` or `-1`; `B = +inf` at some point by Theorem 1 and Section 3.)

**4.4 (not all internal moves admissible).** `D = [0,1]`, `f = G = 0`, admissible: the chords with all positions in `(0,1)`; `g = 0` on `(0,1)`, `g(0) = g(1) = 1`. Then `B = 0` on `(0,1)`. If (P3) is required for all internal moves, a solution `V` is concave on `(0,1)` with lower limits `>= 1` at both ends, so `V >= 1 > B`. In the proof the hypothesis is used twice: for `B~ <= B`, and for the identity of (P3) in both problems.

## 5. Tests on Theorem 2, (a) to (c)

In all three cases `f = 0`, so `I = 0` and `G~ = 0` for the moves from Omega.

**(a)** The claim does not apply: `g = -inf` in Omega, and `B(a,3a^2) = inf` for some `a`. Still its conclusion holds. For `x` in Omega put `s = (x_2-x_1^2)^{1/2} < eps`. The chord with midpoint `x` and end points `(x_1 +- s, (x_1 +- s)^2)` is internal, since its height over the parabola is `s^2 - t^2`, `|t| <= s`. So `B~(x) >= e^{x_1} cosh s`, and `B~` is locally bounded from below. No chord starts at the lower boundary. By Theorem 1 for the auxiliary problem, `B~ <= b_eps`, because `b_eps` solves (P). So `B~` is finite and locally bounded and solves (P), with `e^{x_1} cosh s <= V = B~ <= min(b_eps, B)`. There is no contradiction with `B = inf`: the claim is one implication only, and (P) does not see the long chords.

**(b)** All hypotheses hold: `g` is finite, `-20 <= g <= -4`; it is usc, because `O` is closed, `g >= -10` is continuous on `O`, and `g = -20` elsewhere; `-20 <= B <= -4`; all internal chords are admissible. So `V = B~` (only internal chords from Omega, all chords from D minus Omega) solves (P) and `-20 <= V <= B`. Moreover `V(0,y) < B(0,y) = -4-y^2` for **every** `0 < y < 1`. Indeed, if `V = B` at `(0,y)`, then every test function that touches `B` from above there also touches `V` from above, and `V(0,y) > -20 = g`; so `B` would be a subsolution at `(0,y)`, which is false by Theorem 2(b). So the solution of Claim N is not `B`. The moves that start in D minus Omega matter here: the chord from `(0,0)` to `(2,0)`, `(-2,0)` starts in D minus Omega, so it stays in the auxiliary problem and gives `V(0,0) >= -4`, hence `V(0,0) = B(0,0) = -4`. If one dropped all moves that start in D minus Omega, the new Bellman function would be `g(0,0) = -20` at `(0,0)`, and (P4) would fail for this chord, since its end points have `g = -4`.

**(c)** `D = [-1,1]` is convex, so all chords are internal, and none starts at `1` or `-1`. In both cases `G~ = min(G,0) = 0`, so `B~ = 0` and `V = 0`. It solves (P): `V = g`, `V'' = 0`, (P3) is trivial, (P4) is empty. For `G = alpha^4 (1-|x|)^{-4}` the claim does not apply (`B = inf`), its conclusion is true. For `G = alpha^4` all hypotheses hold (`0 < B <= 1-x^2` inside), and `V = 0 <= B` although `B` itself does not solve (P). The solution `V = 1` is not `<= B`; so one cannot take an arbitrary solution.

## 6. Check of possible hidden failures

* *Infinite integrals for long internal moves:* they occur (4.3), but `min(G,I) <= G < inf`. Defining the new gain as `I` itself would be wrong: it can be infinite, and it need not be `<= G`.
* *`G~ >= f - o(|alpha|^2)`:* Step 3.5, uniformly on compact subsets as far as `I` is concerned.
* *Finiteness, local lower bound:* from `g` only (Step 3.4), or from Section 3. The lower bound of `B` alone is not enough, because `B~ <= B`; 4.1 shows that this is a real danger.
* *Long non-internal moves from Omega:* deleted. This only decreases the Bellman function, and (P) does not mention them.
* *Moves that start in D minus Omega:* kept with their gains, so (P4) is unchanged. Additivity is not needed for them in Theorem 1.
* *Is (P) the original problem?* Yes, literally (Step 5).
* *Dependence:* Theorem 1 of the sheet is used as a black box; I did not re-prove it. Claim N needs only its part "if B is finite on D and locally bounded in Omega, then B solves (P)". The converse and the minimality of B are used only in the Addition, in the exact criterion, in the parenthesis of 4.3 and in test (a).

## 7. Files opened

1. `targets/bellman-equation-solvability/blind_statements_B.md`
2. `/tmp/work/RULES_BLIND.md`
3. `problems/N012-is-solvability-of-the-interpreted-bellman-equati/problem.tex` (the whole sheet, including its "Proof in brief")

Besides, one directory listing of `/tmp/work/` was run; its output went to a log file that I did not open. No other file of the target folder, no paper, no status file, no git command. No code was written and no literature was searched.
