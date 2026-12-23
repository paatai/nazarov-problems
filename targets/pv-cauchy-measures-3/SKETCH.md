Curated by Paata Ivanisvili

# N054 (principal-value Cauchy transform vanishing a.e. on the measure), third attack: sketch and first decision

Written Tuesday 22 December 2026, before 08:15 PT. "Solution" = finite complex measure nu with C(nu)=0 |nu|-a.e.; f = Cnu is its Cauchy transform.

## What the sources ask for
* Jaye-Nazarov quote the problem from Melnikov-Poltoratski-Volberg (Publ. Mat. 52 (2008)). There (p. 290): "A full description of this class and the (disjoint) class of reflectionless measures remains an open problem." Reflectionless = complex, finite, no atoms, C(nu)=0 nu-a.e. So the class is a class of COMPLEX measures.
* The same paper, Section 5 (p. 306), asks: "Which comb-like domains correspond to reflectionless measures mu in M_+(R)? An answer would give a geometric description of reflectionless measures from M_+(R)." They answer it for rectifiable domains and say (p. 306, Remark 3): "For non-rectifiable domains we have no criteria to recognize which ones correspond to reflectionless measures."

## Ideas
1. *The linear condition* (idea of the reverse audit). f = s_E G with s_E = exp(b/2), b = int_E dw/(z-w); G has no jump. On one Lipschitz graph: pairs of Smirnov functions with equal boundary values. SURVIVES, about one page. Not explicit: nobody can list the pairs (G_+,G_-) on a curve, and nothing is said for countable unions of curves.
2. *List all solutions as limits of explicit ones.* Explicit solutions: finitely many disjoint arcs with end points a_i, b_i, f = P(z) prod ((z-a_i)(z-b_i))^{-1/2}, deg P < number of arcs. Claim: a complex measure without atoms is a solution if and only if it is a limit in total variation of explicit ones. This holds for all solutions in the plane, on arbitrary countable unions of curves. Closedness: weak type inequality on curves. Density: take a compact part K of E with most of the mass; the rest is small in norm; correct on K by Hahn-Banach. The dual problem is about bounded functions F = C(phi), |F|<=1 off K, and for them |int_K F dnu| <= |nu|(C\K). This is the whole point: the condition is dual to H^infinity of the complement, and there is no loss. SURVIVES, complete proof found.
   With atoms: the same, plus the condition C(nu)=0 at each atom.
3. *Positive measures on the line, analytic.* -f is a Herglotz function whose argument is 0, pi/2 or pi. Exponential representation: an explicit formula for all positive solutions on R. SURVIVES (short).
4. *Positive measures on the line, geometric (the question of 2008).* F = int f dz maps the half-plane onto {u+iv: 0<v<pi m, u>H(v)}. Claim: reflectionless if and only if limsup_{v'->v} (H(v')-H(v))/|v'-v| <= 0 for almost every v. Harmonic measure and length agree on the points where the domain contains a sector (McMillan); if the sector is a half-plane sector, then the conformal map can only have a vertical tangent. SURVIVES, complete proof found. The half of it that concerns absolute continuity is known for Green functions (Eremenko-Yuditskii, "Comb functions", Theorem 4).
5. *Opposite direction: is there no description at all for positive measures in the plane?* Approximation by positive explicit solutions in norm looks impossible in general: positive explicit solutions live on analytic arcs (trajectories of quadratic differentials), and a rectifiable set may meet every analytic arc in length zero. In the weak-* sense the closure of the positive explicit solutions is much too large (it contains all point masses). So for positive measures off a line I expect no description of this kind. Only the criterion with (Cnu)^2 and the cone condition in 1 remain.

## First decision (before 08:15 PT)
Go for 2 as main theorem, 3 and 4 as second theorem (they settle the line), 1 as third theorem (short, asked for in the task). No computation is needed.

## Outcome (08:05 PT)
Ideas 2, 3, 4 and 1 are written out as Theorems 1, 3 and 4 in constructor_A.md (ready 07:37 PT). Idea 5 was too pessimistic: positive solutions in the plane are limits of positive elementary ones, if a small Lipschitz motion of the plane is allowed (supplement_A.md, Theorem 5).
6. *How the positive case works.* Duality (idea 2) fails, because it only gives one-sided bounds. Instead: cut the curves into short cells; put into each good cell an arc of almost full length, into each bad cell a tiny arc, and let the lengths change slowly in between; prescribe the masses nu(cell). The solution with these masses is unique (linear algebra). A compactness argument reduces its size to an infinite periodic chain of segments, where a Liouville theorem holds. So near every arc the solution looks like the periodic one, which is positive; since the masses are real, the trajectory that starts at one end point hits the other one. SURVIVES, complete proof, and it gives the approximations in Theorem 1 explicitly (Theorem 6).
Still open: which rectifiable sets carry positive solutions.
