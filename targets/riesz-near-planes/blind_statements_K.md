Curated by Paata Ivanisvili

# Blind statements: zero fields near k-planes are regular at every point (constructor E, Theorem K*)

1<s<d, s not an integer, k=ceil(s)<=d, alpha=k+1-s in (1,2), K(z)=z|z|^{-s-1}. *Nice, reflectionless, D, A* as in `n050_EL_blind_statements.md`. For z in R^d, r>0: m_r(z)=int(1+|y-z|/r)^{-s-1}dnu(y), nu^{z,r}=nu(z+r.)/m_r(z). A *state* is a pair (lambda,sigma), lambda>=0 a measure on R^d, sigma>=0 a finite measure on the unit sphere, int(1+|y|)^{-s-1}dlambda+sigma(sphere)=1 (sigma=mass at infinity); states form a compact metrizable space. Z=closure of the set of the states (nu^{z,r},0), nu nice and reflectionless. For a state S=(lambda,0): S^{x,t}=(lambda^{x,t},0). F_k=set of the states (c_kH^k|_V,0), V a k-dimensional linear subspace; fl_k(S)=distance of S from F_k in a fixed metric.

**May be used without proof.** Theorem N (as in `n050_EL_blind_statements.md`), also for the elements of Z in the form: energies of pairs at small distance are uniformly small. Theorem K(a): no element of Z is a multiple of H^{k-1} on a (k-1)-plane. The Proposition on measures on planes. Improvement of heights: there are r_*, d_1>0 such that for (lambda,0) in Z with fl_k<=d_1 the quantity h^2=inf_W int dist(y,W)^2(1+|y|)^{-s-3}dlambda (W affine k-planes) satisfies h((lambda,0)^{0,r_*})<=h((lambda,0))/2.

**Theorem 2 (Liouville theorem).** There is omega_1=omega_1(s,d)>0 such that: if (lambda,0) in Z, lambda != 0, supp lambda in R^k, and fl_k((lambda,0)^{x,t})<=omega_1 for all x in supp lambda and all t>=2, then lambda=c H^k on R^k.

**Theorem K*.** For every omega>0 there is w=w(omega,s,d)>0 such that: if nu is nice and reflectionless, z_0 in supp nu, r_0>0 and fl_k(nu^{z_0,r_0})<w, then fl_k(nu^{x,r})<omega for all x in supp nu cap B(z_0,r_0/2) and all 0<r<=r_0/2.

**Corollary K1.** For every eta>0 there are w, C depending on eta, s, d such that fl_k(nu^{z_0,r_0})<w implies D(x,r)<=C(r/r_0)^{k-s-eta}(D+A)(z_0,r_0) for all x in supp nu cap B(z_0,r_0/2), 0<r<=r_0/2.

**Lemma (pairs).** In the situation of Theorem 2 let V be the potential int|x-y|^{1-s}dlambda(y) (regularized at infinity) on R^k. There are disjoint balls B(c_i,rho_i), rho_i<=2, such that for all x, z in R^k |V(x)-V(z)| is at most the sum of the oscillations of V on those balls B(c_i,5rho_i) that meet the segment [x,z].
