Curated by Paata Ivanisvili

# Statements for a blind check (constructor E; random reflectionless measures)

**Setting.** 0<s<d (s real, d an integer), Lambda>=1. All measures are non-negative Borel measures on R^d. N_Lambda = set of the measures nu with nu(B(x,r))<=Lambda r^s for all x in R^d, r>0, with the weak topology. nu-y is the image of nu under z->z-y; for l>0 nu^l(A)=l^{-s}nu(lA).
A *stationary law* is a Borel probability P on N_Lambda such that
(S1) nu^l has the law P for every l>0;
(S2) E int h(nu,y)dnu(y)=E int h(nu-y,-y)dnu(y) for all Borel functions h>=0;
(S3) E int e^{-|y|^2/2}dnu(y)=1.
For 0<a<2 let K_a(z)=z|z|^{-s-a} on R^d minus {0}. A measure nu in N_Lambda is *K_a-reflectionless* if for every Lipschitz function phi with compact support in B(0,q) and int phi dnu=0, and for R>=2q,
0=1/2 int int_{B(0,R)^2}K_a(x-y)(phi(x)-phi(y))dnu(x)dnu(y)+int phi(x)int_{|y|>R}(K_a(x-y)-K_a(-y))dnu(y)dnu(x).
(The integrals converge absolutely and the value does not depend on R. a=1 is the s-Riesz transform.)

**Theorem E1.**
(i) Let s be not an integer. There is a_0=a_0(s,d,Lambda) in (0,1) such that for every a in (0,a_0) and every a in (2-a_0,2) there is no stationary law on N_Lambda under which nu is almost surely K_a-reflectionless.
(ii) Let s be an integer, and let P_j be stationary laws on N_Lambda under which nu is almost surely K_{a_j}-reflectionless, where a_j->0 or a_j->2. Then every weak limit of (P_j) is the law of a random measure cH^s|_V with a (random) linear subspace V of dimension s and a (random) number c>=0.

**Lemma P.** Let P be a Borel probability on N_Lambda with (S2) (no other assumption), h: N_Lambda->[0,1] a Borel function, e a unit vector, r_0>0, r_k=4^kr_0. Then for all K>=1, with a constant C=C(s,d),
(1/K) sum_{k=1}^K E[h(nu) r_k^{-s/2} int(1-(y.e)^2/r_k)e^{-|y|^2/(2r_k)}dnu(y)] >= -C Lambda ((1+log K)/K)^{1/2}.

**Task.** Decide whether the claims are true, and prove or refute them independently.
