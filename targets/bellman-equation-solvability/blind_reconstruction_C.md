Curated by Paata Ivanisvili

# Blind reconstruction C (level 1), target `bellman-equation-solvability`, problem N012, Claim N'

**Verdict: VALID.** Complete proof below. It uses Theorem 1 of the sheet as a black box, with exactly its hypotheses, and is otherwise self-contained.
Upper semicontinuity of g in Omega is used twice and cannot be dropped (examples in Section 4).

Notation: `C` is the closed cone of chord directions (it spans R^d), `K` the cone of drifts, `Omega = int D`.

## 1. Reduction to additive gains and internal moves

At the points of Omega admit the internal moves only (all of them are admissible by hypothesis), with the gains

    G_0(x,a) = min{ G(x,a), int_{-1}^{1} (1-|t|) f(x+ta,a) dt },    H_0(x,b) = min{ H(x,b), int_0^1 h(x-tb,b) dt }.

At the points of D \ Omega change nothing (same moves, same gains, same g). Let B_0 be the Bellman function of this new problem.

* The new gains are >= 0 and additive by definition. Since f is continuous and 2-homogeneous, the integral is
  |a|^2 (f(x,a/|a|) + o(1)) (uniform continuity of f on compact subsets of Omega x (C cap S^{d-1})), so G_0(x,a) >= f(x,a) - o(|a|^2);
  in the same way H_0(x,b) >= h(x,b) - o(|b|). So f, h are admissible infinitesimal gains for the new problem.
* g <= B_0 <= B on D: the tree without moves gives the first inequality; every tree of the new problem is a tree of the old one with gains
  that are not smaller, which gives the second one. In particular B_0 < inf on D.

**Step 1: B_0 > -inf on D.** If x is in Omega, B_0(x) >= g(x) > -inf. Let x be in D \ Omega. Since B(x) > -inf, there is a finite tree T of
admissible moves (old problem) from x with expected total > -inf. Every final position of T has positive probability, and the gains are finite, so
g > -inf at all final positions of T. Prune T: on every branch stop at the first position that lies in Omega. The pruned tree T' is finite, and all
its moves start in D \ Omega, so they are admissible in the new problem with the same gains. A final position of T' lies in Omega, where g is
finite, or it is a final position of T, where g > -inf. So the value of T' is > -inf, and B_0(x) > -inf.

Hence **B_0 is finite on D**. Concatenation of trees gives, for all x in Omega and a in C with [x-a,x+a] contained in Omega (an internal chord),

    B_0(x) >= (B_0(x+a) + B_0(x-a))/2 + G_0(x,a) >= (B_0(x+a) + B_0(x-a))/2.          (1)

## 2. B_0 is locally bounded in Omega

**Lemma 1 (one variable).** Let I be an open interval, v : I -> R midpoint concave, and v >= -n on a non-empty open interval J in I. Then v is concave.

*Proof.* By induction, v(lp+(1-l)q) >= l v(p) + (1-l) v(q) for all p, q in I and all dyadic l in [0,1]. Let s' < t < s'' in I. For e = 2^{-k} and
q in J put p = p(q) = (t - e q)/(1-e), so t = (1-e)p + e q. For k large p(J) is an open interval contained in (s',s''), so there is q in J such that
p = l s' + (1-l) s'' with a dyadic l = l_k. Hence

    v(t) >= (1-e) v(p) + e v(q) >= (1-e)( l_k v(s') + (1-l_k) v(s'') ) - e n.

As k -> inf we have p -> t (J may be taken bounded), so l_k -> l with t = l s' + (1-l) s'', and v(t) >= l v(s') + (1-l) v(s''). QED

**Lemma 2 (concavity on lines).** Let a in C, a != 0, and let I be an open interval with x + ta in Omega for all t in I. Then v(t) = B_0(x+ta) is concave on I.

*Proof.* By (1) and C = R C, v is midpoint concave, and it is finite. The function t -> g(x+ta) is finite and upper semicontinuous on I, so the sets
F_n = {t in I : g(x+ta) >= -n}, n = 1, 2, ..., are closed in I and their union is I. By the Baire category theorem some F_n contains a non-empty open
interval J. On J we have v >= g >= -n. Apply Lemma 1. QED

(The number n depends on the line, without any uniformity. This is harmless: only the qualitative conclusion "concave" is used below.)

**Step 2: local bounds.** Choose a basis a_1, ..., a_d of R^d in C. Let x_0 be in Omega and r > 0 so small that the closed box
Q = {x_0 + sum t_i a_i : |t_i| <= r} lies in Omega. Write u(t) = B_0(x_0 + sum t_i a_i). By Lemma 2, u is concave in each t_i separately on [-r,r]
(a slightly larger open interval is allowed, since Q is compact in Omega).

* *Lower bound.* A concave function on [-r,r] is at least the smaller one of its values at -r, r. Moving the coordinates one after the other to
  the ends, we get u >= -m on Q, where -m is the minimum of u over the 2^d vertices of Q. It is finite, because B_0 is finite.
* *Upper bound.* Put A_0 = u(0) and let A_k be the supremum of u over the points of Q with t_{k+1} = ... = t_d = 0. By (1) with the chord t_k a_k,
  u(..,t_k,0..) <= 2u(..,0,0..) - u(..,-t_k,0..) <= 2A_{k-1} + m, so A_k <= 2A_{k-1} + m and u <= 2^d u(0) + (2^d - 1) m on Q.

So B_0 is bounded on a neighbourhood of every point of Omega, hence **locally bounded in Omega**.

## 3. Conclusion

The new problem satisfies all assumptions of the Setting (g is upper semicontinuous in Omega, B_0 > -inf on D, B_0 is locally bounded from below in Omega,
f and h are infinitesimal gains for it), and the hypotheses of Theorem 1: the admissible moves from points of Omega are exactly the internal ones, and their gains are
additive. B_0 is finite on D and locally bounded in Omega. By Theorem 1, V = B_0 solves (P) for the new problem. The conditions (P1)-(P4) are the same for
both problems: (P1) involves g only; (P2) involves g, f, h, C, K; (P3) the internal moves; (P4) the moves that start in D \ Omega and their gains, which were not changed.
So V = B_0 solves (P) for the original problem, and V <= B on D. **QED**

## 4. Which hypotheses are used, and where

* *All internal moves are admissible:* Section 1 (the new problem is a restriction of the old one, so B_0 <= B), and (1).
* *g finite in Omega:* Step 1 (stopping at the entrance into Omega), and Lemma 2 (the sets F_n cover the line).
* *g upper semicontinuous in Omega:* Lemma 2 (F_n closed; only the restrictions to lines in the directions of a basis of R^d from C are needed), and inside Theorem 1.
* *B < inf:* B_0 is finite; this is used for (1), Lemma 1 and the upper bound at the centre of the box. *B > -inf on D:* Step 1, only at points of D \ Omega (in Omega it follows
  from g > -inf). It is also necessary for the conclusion: V is real valued and V <= B.
* *C spans R^d:* Step 2. Nothing else about C is used, so finite unions of lines are allowed.
* Not used: local bounds for g or B; anything about g on D \ Omega; convexity of D; connectedness of Omega.

**Upper semicontinuity cannot be omitted.** In both examples D = Omega = (-1,1), C = R, K = {0}, G = 0, f = 0, all chords with positions in D are admissible, so B is the least
midpoint concave majorant of g.
1. *g bounded, not upper semicontinuous at one point.* g(x) = -x^2 for x != 0, g(0) = -1. Then B(x) = -x^2. A continuous V with g <= V <= B equals -x^2. But V(0) = 0 > g(0), and
   phi = -x^2 touches V at 0 from above with phi''(0)/2 = -1 < 0, so V is not a subsolution there. So (P) has no solution V <= B. (V = 0 is a solution, but it is not <= B.)
2. *No solution at all.* Let g be a discontinuous additive function on R, restricted to (-1,1). It is finite and midpoint affine, so B = g is finite. But g is unbounded from above on every interval, so no
   continuous V satisfies V >= g.

## 5. Dangerous cases

* *g not bounded from below near a point of Omega.* D = (-1,1), G = 0, g(0) = 0, g(x) = -1/|x| for x != 0: g is finite and upper semicontinuous, B(x) = -|x|, which solves (P). The same with
  g = 0 on a Cantor set E and g = -1/dist(x,E) off E: g is unbounded from below near every point of E, but every line contains an interval where it is bounded, and this is all that Lemma 2 needs.
* *Dimension d >= 2.* Baire's theorem in R^d would only give a ball where g is bounded from below, and most lines miss it. The argument above applies Baire's theorem on every line separately;
  the uniform bounds come from the finitely many vertices of a box, not from g.
* *C a finite union of lines.* Only a basis from C is used; B_0 need not be concave in other directions, and this is not claimed.
* *g = -inf at points of D \ Omega.* Step 1. The point is that a tree that makes B(x) finite may use non-internal moves from Omega, which are forbidden in the new problem; stopping at the entrance
  into Omega avoids them.

## 6. Files opened

`targets/bellman-equation-solvability/blind_statements_C.md`; `/tmp/work/RULES_BLIND.md`; `problems/N012-is-solvability-of-the-interpreted-bellman-equati/problem.tex`. No other file of the repository was opened.
