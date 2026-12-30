Curated by Paata Ivanisvili

# N027, the constant C(Q): setting and claims without proofs (constructor A)

**Setting.** d ≥ 1, N = 2^d, λ = 1/N, Q > 1. Regular N-tree; φ, ψ, ω are finite martingales on it (step functions); at every node J the difference of ψ is ε_J times the difference of φ, with |ε_J| ≤ 1 (or: ε_J = ±1; all claims are meant for both classes). ω > 0 and ⟨ω⟩_J ≤ Q·min_J ω for every node. For x, y real and m ≤ w ≤ Qm

V(x,y,w,m) = sup{ E[ω1_{ψ≥0}]−E[|φ|ω] : Eφ = x, ψ₀ = y, Eω = w, min ω = m } = m·U(x,y,w/m).

Coordinates a = −(y+x), b = x−y (so |x| = |a−b|/2, y = −(a+b)/2); write U(a,b,s), 1 ≤ s ≤ Q. C = C(Q) = inf{c > 0 : U(c,c,Q) = 0} (known: 0 < C < ∞).

*May be used without proof:* U(a,b,s) = s−|x| if min(a,b) ≤ 0; U ≥ −|x|; U is concave in a and in b; U(a,b,s)/s does not decrease in s; c ↦ U(c,c,Q) does not increase, is ≥ 0, and is 0 for c ≥ C.

**Claim 1.** U(a,b,Q) ≤ U(c,c,Q) with c = min(a,b), for all a,b ≥ 0.

**Claim 2.** U(c,c,Q) ≥ 2^{−d}·Q·(1−(c/C)^{1/2})² for all Q > 1 and 0 ≤ c ≤ C.

**Claim 3.** If 0 < c ≤ C and U(c,c,Q) ≤ η < 2^{−d}Q, then C ≤ c/(1−(2^dη/Q)^{1/2})².

**Claim 4.** *May be used:* there are functions W_K, K = 1, 2, …, given by a recursion of K steps, with 0 ≤ U(·,Q)−W_K ≤ Q(Q−1)/K. Let C_K = inf{c ≥ 0 : W_K(c,c) ≤ 0}. Then for K > 2^d(Q−1)

C_K ≤ C(Q) ≤ C_K/(1−(2^d(Q−1)/K)^{1/2})².

**Claim 5.** *May be used:* U_{Q′}(z,Q′) ≤ U_Q(z,Q)+Q′−Q for Q < Q′. Then C(Q) ≤ C(Q′) ≤ C(Q)/(1−(2^d(Q′−Q)/Q′)^{1/2})² if 2^d(Q′−Q) < Q′; so C is continuous.
