Curated by Paata Ivanisvili

# N213, letter Z, notes 7 (30 Dec 2026, 23:00 PT): general reversible chains: a transfer from p' < 2 to p > 2

**Final version, 31 December 2026** (integrator). Base: the audited text, md5 d1e5ffda57a3330aaeace2ef41bd0a52. The fixes of the hostile audit (`audit_hostile_2.md`, I8) stand at the marks [Fix …], additions of the integrator at the marks [I]. Checks: `AUDIT.md`.
This version has Section 1 only. Sections 2 to 4 of the working text (numerical work on two and three levels) were not audited and are not part of this record.

## 1. Transfer theorem [proved, short; checked on 4000 random chains, code/htrans.py]
The failure of the full rate for all reversible chains was found first by M (22:45), then Q (22:48), P (22:49), R (22:58). Here is another proof, which starts from ANY counterexample for the exponent q = p' < 2, for example the cube.
Notation: finite irreducible reversible chain (X,pi,N), Spec[d,oo) = span of the eigenfunctions with eigenvalue >= d, x_p = |x|^(p-2)x.

**Theorem.** Let p > 2, q = p/(p-1), u in Spec[d,oo), a = ||Nu||_q/||u||_q. There are a finite reversible chain N^ on X x {1,-1} and f in Spec_(N^)[d+a,oo) with
   E f_pN^f <= 2(1+q)^(p-2) a E|f|^p.
**Consequence.** For 1 < q < 2 the cube has u in T_d with a <= eps d, eps -> 0 (Heilman-Ivanisvili, arXiv:2612.36345, preprint). So inf E f_pNf/(d E|f|^p) = 0 over all reversible chains, for every p > 2; the same with the extra term C E|f|^(p/2)N|f|^(p/2).

*Proof.* phi = |u|^q. Let h be the least function with h >= phi and (N+a)h >= 0 (it exists: constants are admissible, the minimum of two admissible functions is admissible). Then h > 0, and (N+a)h = 0 where h > phi. Where h = phi: (N+a)h <= (N+a)phi. So 0 <= (N+a)h <= ((N+a)phi)_+.
By convexity Nphi <= q u_qNu. Sum over pi: a E h <= a E phi+q E|u|^(q-1)|Nu| <= (1+q)a E phi. So **E h <= (1+q)E|u|^q and h >= |u|^q.**
New operator on X: h^(-1)(N+a)h = (Markov generator with rates w_xy h(x)h(y), reversible for h^2 pi)+(killing rate (N+a)h/h >= 0). On X x {1,-1} the killing k becomes jumps (x,s) -> (x,-s) with rate k/2, acting on odd functions. f(x,s) = s u(x)/h(x); u_lam/h is an eigenfunction with eigenvalue lam+a.
Since p+q = pq: |u|^p h^(2-p) = |u|^q theta^(2-p), theta = h/|u|^q >= 1, and the mean of theta with the weight |u|^q is <= 1+q. Jensen: E_(h^2pi)|f|^p = E|u|^p h^(2-p) >= (1+q)^(2-p)E|u|^q.
E_(h^2pi)f_pN^f = E u_p h^(2-p)(N+a)u <= E|u|^(q-1)|(N+a)u| <= 2a E|u|^q, because h^(2-p) <= |u|^(q(2-p)). QED

**Converse [proved, checked on 4000 random chains, code/htrans2.py].** Let f in Spec[d,oo), a = ||Nf||_p/||f||_p, h = least function with h >= |f|^p, (N+a)h >= 0. As above E h <= (1+p)E|f|^p. For u = f/h and N^ = h^(-1)(N+a)h: E_(h^2pi)|u|^q = E|f|^q h^(2-q) >= E|f|^p, and with theta = h/|f|^p and Hoelder
   E_(h^2pi)u_qN^u <= E|f|^(q-1)h^(2-q)|(N+a)f| <= (E|f|^p theta^(q(2-q)))^(1/q) 2a||f||_p <= 2a(1+p)^(2-q)E|f|^p  (Jensen, 0 < q(2-q) < 1).

*Meaning* [Fix I8]. For the class of all reversible chains the exponents p and p' are equivalent (Doob transform with a majorant of |u|^(p')). A proof for p > 2 must use something that is destroyed by a Doob transform. Reversibility and positivity are not destroyed; the levels are shifted from lam to lam+a. More exactly:
For an exponent r let A_r and K_r be the infima of ‖Nf‖_r/(d‖f‖_r) and of E f_rNf/(dE|f|^r). Then K_r ≤ A_r (Hölder), K_p ≤ 2(1+q)^{p−2}A_q and K_q ≤ 2(1+p)^{2−q}A_p. If A_r > 0, then ‖P_t‖ ≤ ½ on Spec[d,∞) for t = C/(A_rd) (N is sectorial on L^r), and the low energy lemma gives K_r > 0. More exactly K_r ≥ c_rA_r. So A_p, K_p, A_q, K_q are comparable with constants that depend only on p. The transfer keeps the number of levels. So the same is true for functions f with at most L levels (on all chains): K_p(L) and K_q(L) are comparable, uniformly in L.
For r < 2 the low energy lemma reads ‖f−P_tf‖_r^r ≤ C_r(t E f_rNf)^{r/2}(E|f|^r)^{1−r/2}.

[I] *A variant with the same constant in both directions* (blind reader, `blind_reconstruction_negative.md`, Section 3): take η = a(N+a)^{−1}(|(N+a)u/a|^r), r the exponent of u, in place of the least majorant h. Then (N+a)η = a|(N+a)u/a|^r ≥ 0, η ≥ |u|^r by Jensen's inequality, E η ≤ 2^r E|u|^r, and the same transform gives the factor 2^{1+p−q}·a for (q → p) and for (p → q).
