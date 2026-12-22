Curated by Paata Ivanisvili

# Statements for an independent blind reconstruction (negative part)

Setting as in `blind_statements_A.md` (Hytönen–Nazarov, *The local Tb theorem with rough test functions*, Adv. Math. 372 (2020), 107306; arXiv:1206.0907).
Notation: avg_Q is the mean value, <f,g> = int f g without conjugation, p' = p/(p-1), T* is the transposed operator with kernel K(y,x), and "Q dyadic" means Q in the standard dyadic grid of R^d.

**Claim A (small exponents).** Let d >= 3, p,q in (1,2) and 1/p+1/q > d/(d-1). There is a constant C* = C*(d,p,q) such that for every Lambda there is a real kernel K in C_c^infty(R^d x R^d) with

 |K(x,y)| <= C* |x-y|^{-d}, |grad_x K(x,y)| + |grad_y K(x,y)| <= C* |x-y|^{-d-1},

and functions b_Q^1, b_Q^2 (Q dyadic) with

 supp b_Q^i in Q, avg_Q b_Q^i = 1,
 ||b_Q^1||_{L^p} <= C* |Q|^{1/p}, ||1_Q T b_Q^1||_{L^{q'}} <= C* |Q|^{1/q'},
 ||b_Q^2||_{L^q} <= C* |Q|^{1/q}, ||1_Q T* b_Q^2||_{L^{p'}} <= C* |Q|^{1/p'},

but ||T||_{L^2 -> L^2} >= Lambda.

**Claim B (all exponents).** The same holds for all p,q in (1,infty) with 1/p+1/q > d/(d-1), d >= 3.

**Claim C (all cubes; optional).** For p,q in (1,2) the functions b_Q^1, b_Q^2 can be found for *every* cube Q with sides parallel to the axes, not only for the dyadic ones.

**Side question D (truncations).** Let T_delta be the truncated operator T_delta f(x) = int_{|x-y|>delta} K(x,y) f(y) dy of a standard kernel K that need not be bounded, let p,q in (1,infty) be arbitrary if d <= 2, and 1/p+1/q <= d/(d-1) if d >= 3. If T_delta has a (p,q')-accretive system and (T_delta)* has a (q,p')-accretive system (not buffered), with constants independent of delta, is ||T_delta||_{2->2} <= C with C independent of delta? The theorems of the source paper may be quoted, with their exact statements.

Rules. First try to prove or to refute each claim from the statements alone (level 1). If after a serious attempt you are stuck, you may open `blind_hints_B.md` (level 2, a rough idea without details); say in your report at which point you opened it. Do not open any other file of this folder except `blind_statements_A.md`, `blind_statements_B.md` and, if needed, `blind_hints_B.md`.
