# Blind reconstruction 2 (level 1)

Level: **1** (only the original hypotheses and the claimed conclusions were used; the only file read besides this one is
`problems/N036-.../problem.tex`, for the definitions; nothing else in `targets/weak-boundedness/` was read).

Earlier session: timed out, nothing saved; this file restarts from scratch.

## Setting (from problem.tex)
- mu Borel on R^2, mu(B(x,r)) <= r (d = 1). K symmetric (K(x,y) = K(y,x)), smooth CZ kernel of dimension 1.
- B_eps(E,F) := <T_eps chi_E, chi_F> = iint_{E x F, |x-y|>eps} K(x,y) dmu(x) dmu(y); every condition uniform in eps > 0.
- (W1): exists A >= 1, C: |B_eps(Q,Q)| <= C mu(AQ) for all squares Q.
- (W2)_a: exists A, C: |B_eps(aQ,Q)| <= C mu(AQ) and |B_eps(Q,aQ)| <= C mu(A aQ). For symmetric K the two left sides
  coincide, so (W2)_a <=> |B_eps(aQ,Q)| <= C mu(AQ).
- (W3), (W4)_a: the same with discs B.
- Claims to reconstruct: S' = (W1) & (W2)_a & not(W3) & not(W4)_a; R = (W2)_a & not(W1); R' = (W4)_a & not(W3);
  in R^2, d = 1, for every a > 1, with a smooth symmetric CZ kernel.

## Preliminary facts proved so far
**F1 (one scale costs at most C mu(E)).** For E, F Borel and r > 0, the pairs with r < |x-y| <= 2r contribute at most
C_K * mu(E) * sup_x mu(B(x,2r))/r <= 2 C_K mu(E). Hence |B_eps(E,F)| <= C mu(E) * (number of dyadic scales on which pairs
of E x F interact). Large values of |B(E,E)|/mu(AE) need many scales with coherent sign.

**F2 (single line: all four conditions are equivalent).** If mu = (1/2) H^1 on a line L, then for any CZ kernel
|B(J\I, I)| <= C |I| (1 + log(|J|/|I|)) for intervals I in J; cubes and discs cut L in intervals, aQ cuts L in the
concentric interval aI, the chord of aB contains the concentric interval of length a|I|, and mu(AE) is comparable to the
length of the relevant chord. So (W1) <=> (W2) <=> (W3) <=> (W4) on a line. Any construction must use 2-dimensional
geometry of supp mu.

**F3 (necessary structure for R and R').** B(aE,E) - B(E,E) = B(aE\E, E). At scale r only x in E with dist(x, dE) <= 2r
take part, so |B(aE\E,E)| <= C int_E (1 + log(l(E)/dist(x,dE))) dmu(x). For R / R' the sets E where B(E,E) is large must
carry a large part of their mass extremely close to their boundary, on both sides, interacting over many scales.

## Constructions
Not yet found in this session (see the work log below).

## Still missing (level 1 snapshot)
- S': measure + kernel; verification of (W1), (W2)_a for all squares; failure of (W3), (W4)_a.
- R: measure + kernel; verification of (W2)_a; failure of (W1).
- R': measure + kernel; verification of (W4)_a; failure of (W3).

## Work log
- 10:58 file created (level 1 snapshot).
