Curated by Paata Ivanisvili

# Statements for a blind reconstruction: Theorem Z1 and Corollary Z2 (setting and claims only; no hints)

**Setting.** d>=3, 1<s<d real, K(z)=z|z|^{-s-1} on R^d minus {0}. A measure is a nonnegative Borel measure on R^d that is finite on bounded sets. A *zero field* of exponent s is a measure nu with nu(B(x,r))<=Lambda r^s for all x in R^d, r>0 (some Lambda<oo) and

(1/2)int int_{BxB}K(x-y).(psi(x)-psi(y))dnu(x)dnu(y)+int_{R^d minus B}[int K(x-y).psi(x)dnu(x)]dnu(y)=0

for all Lipschitz vector fields psi: R^d->R^d with compact support and int psi dnu=0 (B a ball that contains a neighbourhood of supp psi; both integrals converge absolutely). (Reflectionless measures for the s-Riesz transform in the sense of Jaye and Nazarov.)

Theta(z,t)=t^{-s/2}int exp(-|x-z|^2/2t)dnu(x), z in R^d, t>0. nu *has a density maximum at (0,1)* if 0<Theta(0,1) and Theta(z,t)<=Theta(0,1) for all z in R^d and all t>0. Then mu=Theta(0,1)^{-1}e^{-|x|^2/2}nu is a probability measure with mean 0 and covariance matrix C, 0<=C<=1, tr C=s. For an integer k let kappa_k(nu) be the sum of the d-k smallest eigenvalues of C.

**Theorem Z1.** Let 2<=k<=d-1 be integers. There is omega=omega(k,d)>0 such that: if |s-k|<=omega, nu is a zero field of exponent s with a density maximum at (0,1), and kappa_k(nu)<=omega, then s=k and nu=cH^k|_V with a k-dimensional linear subspace V and c>0.

**Statement (Z*)_{s,d}.** Every zero field of exponent s in R^d with a density maximum at (0,1) is of the form cH^s|_V, V a linear subspace of dimension s (for s not an integer: there is no such zero field).

**Corollary Z2.** (a) If (Z*)_{k,d} holds for an integer k with 2<=k<=d-1, then there is eps>0 such that for all real s with 0<|s-k|<eps the only zero field of exponent s in R^d is nu=0. (b) The set of the s in (1,d) for which (Z*)_{s,d} holds is open.

*May be used:* the facts on mu and C stated above; the compactness of zero fields under weak convergence (also for s_j->s) and the fact that a nonzero zero field can be replaced, by translations, dilations and a weak limit, by one with a density maximum at (0,1) (constructor_D6_main.md, Lemma B1 and steps (1), (2) of the proof of Theorem C). No other text of this project is needed.
