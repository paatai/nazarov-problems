Curated by Paata Ivanisvili

# Hostile audit C: Claim N' (Section 3 of `blind_reconstruction_B.md`), problem N012

## Verdict: VALID

The Proposition of Section 3, parts (a), (b), (c), is correct, and so is Claim N'. In the Proposition of the sheet the hypotheses "g locally bounded from below in Omega" and "B locally bounded in Omega" are superfluous, and "g finite on D" can be weakened to "g finite in Omega" (`B > -inf` on D is a standing assumption of the setting). No gap found; only points of wording, listed at the end. Theorem 1 of the sheet is used as a black box and was not re-audited here.

Notation: `u = B_0` is the Bellman function of the reduced problem.

## Steps checked

**(1) Part (a), finiteness: correct.**
- Trees are finite in the setting of the sheet ("supremum, over the finite trees of admissible moves"), and gains are real numbers `>= 0`. So the value of a tree is `-inf` if and only if one of its end points has `g = -inf` (all end points have positive probability, `g < +inf`).
- `u <= B < inf`: every tree of the reduced problem is a tree of (P)'s original problem (internal moves are admissible there), with gains that are not larger. `u >= g > -inf` in Omega: tree without moves.
- `y` in D minus Omega: `B(y) > -inf` gives a finite tree with all end points in `{g > -inf}`. Cut every branch at its first position in Omega. All moves that remain start in D minus Omega, so they are moves of the reduced problem with the same gains; new end points are old end points outside Omega (`g > -inf`) or points of Omega (`g` finite). So the value is `> -inf`. The case of a tree without moves (`g(y) > -inf`) is included.

**(2) Part (b), lower bound: correct.**
- A basis `alpha_1,...,alpha_d` in C exists, since a spanning set contains a basis. `s alpha_i` is in C for all real `s`, since `C = R C`; closedness of C is not used here. A chord is by definition symmetric (`x + alpha`, `x - alpha`, probability 1/2 each).
- `Q` is an open parallelepiped, so it is convex; a chord with its three positions in `Q` runs in `Q`, which lies in Omega. So it is internal, hence admissible in the reduced problem, with gain `min(G, I) >= 0` because `G >= 0`, `f >= 0`. Joining trees gives (3.1), also if a value is `+inf`.
- S_0: `g` is usc in Omega, so `{g < -n}` is open and `{g >= -n}` is relatively closed in Omega. `g` is finite in Omega, so these sets cover `W`; a non-empty open box is a Baire space.
- S_k => S_{k+1}, `0 <= k <= d-1`: the second application is to the smaller box `U_1`, so both lower bounds hold over `U_2` (contained in `U_1`); take the larger `M` and the smaller `eta`. The midpoint inequality is used in the coordinate `t_{d-k}` only, with the other `d-1` coordinates fixed; the two end points and the midpoint have the same last `k` coordinates in `(-eta,eta)`, so nothing is lost in the extra coordinates. For `k = d-1` the box `W` is a point; the argument is the same.
- Dyadic combinations: if A is closed under midpoints, then it contains `mu p + (1-mu) q` for dyadic `mu` (induction on the denominator). For `t` in `(c,b)` one has `p > t`, `p` in `(a,b)`, and `q < t`, `q` in `(c,e)`; `p' = (t-(1-mu)q)/mu -> p` as `mu -> lambda`, and `(a,b)` is open. So `(c,b)` lies in A. No measurability or continuity is needed. Since `c < 0 < b`, the interval contains `(-eta',eta')`.

**(3) Part (c), upper bound: correct.** The `2^d` points `x0 + sum (+-) t_i alpha_i` lie in the box where `u >= -M`; intermediate positions lie in the same box. `2^d u(x0) >= u(x) - (2^d-1) M` for each of these points, and `u(x0) <= B(x0) < inf` by (a).

**(4) Standing assumptions for the reduced problem: exactly what is proved.** Needed: `g` usc in Omega (hypothesis); `B_0 > -inf` on D (part (a)); `B_0` locally bounded from below in Omega (part (b)); `G_0 >= f - o(|alpha|^2)`, `H_0 >= h - o(|beta|)` (Step 3.5, uses only continuity and homogeneity). For Theorem 1 in addition: `B_0 < inf` on D and locally bounded in Omega (parts (a), (c)). `g = -inf` at points of D minus Omega is allowed by the setting. (P1) to (P4) are the same conditions for both problems.

**(5) Attempts at a counterexample: none works.**
- `d = 2`, C = the two coordinate axes, `g = -1/|x_1 x_2|` off the axes, `g = 0` on the axes. `g` is finite and usc, and unbounded from below near every point of the axes. But `u(x) >= (1/4) sum g(x_1 +- s, x_2 +- s)`, which is bounded from below near 0 for a fixed small `s`. Consistent with S_2.
- `g` finite and usc but unbounded from below in every open set: impossible by Baire.
- `g = -inf` on an open part of Omega: this is excluded, and it must be (Example 4.1 of the reconstruction).
