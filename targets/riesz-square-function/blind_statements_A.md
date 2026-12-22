Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): s-Riesz transforms, 1 < s < d

Notation. d>=2, 1<s<d, K(u)=u|u|^{-s-1} on R^d, R^s mu(x)=int K(x-y)dmu(y), truncations R^s_eps (integration over |x-y|>eps). R^s_mu is bounded on L^2(mu) if the truncations f -> R^s_eps(f mu) are bounded on L^2(mu) uniformly in eps>0.
For three points x,y,z in R^d put p=|x-y|, q=|x-z|, r=|y-z|. Y_{lm} is an orthonormal basis of real spherical harmonics of degree l on S^{d-1}.

**Definition.** The pair (s,d) is *good* if for every integer l>=0 and every tau>0 the number
k_l(tau) = Gamma((l+s+i tau)/2) Gamma((l-1-i tau)/2) / [ Gamma((l+d-s-i tau)/2) Gamma((l+d+1+i tau)/2) ]
has positive imaginary part.

**Theorem 1 (which pairs are good).** (s,d) is good if 1<s<=3, or d-3<=s<d, or d<=11 (and 1<s<d arbitrary).
[Numerically the last statement is clear; a proof is wanted, computer-assisted with interval arithmetic if necessary. For d=12, s=6 the pair is not good.]

**Theorem 2 (identity).** Put
B_x(y,z) = p^{-s-1}(r^{1-s}-q^{1-s}) + q^{-s-1}(r^{1-s}-p^{1-s}) + (s-1)[ K(y-x).K(y-z) + K(z-x).K(z-y) ].
(a) For every smooth compactly supported density mu>=0 on R^d: int |R^s mu|^2 dmu = (1/(2(s-1))) int ( iint B_x(y,z) dmu(y) dmu(z) ) dmu(x).
(b) For such mu and every x: iint B_x dmu dmu = sum_{l,m} int_R b_l(tau) | int |y-x|^{-s-i tau} Y_{lm}((y-x)/|y-x|) dmu(y) |^2 dtau, where b_l(tau) = c(s,d) tau Im k_l(tau) with a constant c(s,d)>0. [Determine c(s,d) if possible.]
(c) If (s,d) is good, then b_l(tau)>0 for tau != 0, b_1(0)>0, and b_l(0)=0 for l != 1.

**Theorem 3 (square functions).** Let (s,d) be good, mu a finite positive Borel measure with mu(B(x,r))<=r^s for all balls, and psi(u)=phi(|u|)Y(u/|u|) with phi in C_c^infty(0,infty) and Y a spherical harmonic of degree l; if l != 1 suppose also int_0^infty phi(t)t^{s-1}dt=0. Then
int int_0^infty | r^{-s} int psi((y-x)/r)dmu(y) |^2 (dr/r) dmu(x) <= C ( sup_{eps>0} int |R^s_eps mu|^2 dmu + mu(R^d) ), with C depending only on d, s, psi.

**Theorem 4 (non-integer s).** Let (s,d) be good and s not an integer.
(a) If mu is a finite positive Borel measure with mu(B(x,r))<=r^s, then int int_0^infty ( mu(B(x,r))/r^s )^2 (dr/r) dmu(x) <= C(d,s) ( sup_{eps>0} int |R^s_eps mu|^2 dmu + mu(R^d) ).
(b) If mu is non-atomic and R^s_mu is bounded on L^2(mu), then for every cube Q: int_Q int_0^infty ( mu(Q cap B(x,r))/r^s )^2 (dr/r) dmu(x) <= C mu(Q).
(c) If mu is finite, mu(B(x,r))<=Lambda r^s, H^s(supp mu)<infinity and R^s_mu is bounded on L^2(mu), then mu=0.

**Theorem 5 (integer s=n).** Let (n,d) be good, 1<n<d.
(a) If mu is n-Ahlfors–David regular and R^n_mu is bounded on L^2(mu), then mu is uniformly n-rectifiable.
(b) If E in R^d has 0<H^n(E)<infinity and R^n is bounded on L^2(H^n|_E), then E is n-rectifiable.
(c) If mu is non-atomic and R^n_mu is bounded on L^2(mu), then for every cube Q: int_Q int_0^infty beta_{mu|Q,2}(x,r)^2 (mu(Q cap B(x,r))/r^n) (dr/r) dmu(x) <= C mu(Q), where beta_{mu,2}(x,r)^2 = inf_L r^{-n} int_{B(x,r)} (dist(y,L)/r)^2 dmu(y), L ranging over affine n-planes.

Published theorems may be used as black boxes for Theorems 4 and 5 (for example Jaye–Nazarov–Tolsa, *The measures with an associated square function operator bounded in L^2*, Adv. Math. 339 (2018); David–Semmes 1993; Mayboroda–Volberg 2009), but quote the exact statement used and check its hypotheses at the source.
