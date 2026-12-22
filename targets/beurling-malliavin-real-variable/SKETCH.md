Curated by Paata Ivanisvili

# SKETCH: N151 (P038-Q2), real-variable proof of the Beurling-Malliavin energy theorem

Main problem of this task: **N151**. (N186 and N029 only if N151 is blocked.) Started 22:25 PT, 21 December 2026.
Sketch written 22:50 PT, 21 December 2026.

Notation. Omega >= 0, omega = exp(-Omega), dP = dx/(pi(1+x^2)), L(Omega) = int Omega dP, k = Omega/x,
E(k) = iint ((k(x)-k(y))/(x-y))^2 dx dy, H = Hilbert transform, h = the version of H on L^1(P),
|D|phi = (H phi)' = (1/pi) p.v. int (phi(x)-phi(y))/(x-y)^2 dy, P_y = Poisson kernel.

## What was known here
The two-step method of the source: (S1) find Omega_1 >= Omega in L^1(P) with h Omega_1 Lipschitz with small constant;
(S2) test: then exp(-Omega_1) is admissible. The first pass of this project showed that (S1) is impossible for some
weights of finite energy, already because (h Omega_1)' cannot be bounded ABOVE.

## Ideas, and how they fail or survive

**Idea 1 (better regularization, two-sided condition kept).** Replace Omega by P_{eps(x)} * Omega with a variable scale and
look for h Omega_1 Lipschitz. FAILS: the obstruction (a spike of height H costs H^2) does not see the scale of the
regularization as long as spikes have flat tops of width >= eps.

**Idea 2 (one-sided condition).** Ask only (h Omega_1)' >= -eta in the sense of distributions; the positive part of
(h Omega_1)' is then an arbitrary positive measure mu (atoms and large density allowed). SURVIVES. Two things are needed.

 (S1') Existence of Omega_1. Three routes were found.
   (a) *Duality (Hahn-Banach).* Omega_1 exists with small int Omega_1 dP iff for all test functions phi >= 0
       with |D|phi <= tP one has  - int Omega |D|phi <= eta (int phi + t).  This follows from ONE application of Cauchy-Schwarz:
       x|D|phi = |D|(x phi) - H phi,  so - int Omega |D|phi = - int k |D|(x phi) + int k H phi;
       E(x phi) = 2 pi int x^2 phi |D|phi + (int phi)^2 <= (int phi + t)^2  because int x phi H phi = (int phi)^2/(2 pi);
       and |H phi(x)| <= C(int phi + t)/|x| for |x| >= 1 because (H phi)' = |D|phi <= tP on one side.
       SURVIVES, and is half a page. Chosen as the main proof.
   (b) *Obstacle problem / minimization.* Minimize E-form(g) + 4 eta int_0^infty g dx/x over odd g >= k on (0,infty).
       Comparison with g = k bounds int g/x; the first variation gives |D|g >= -eta/x on (0,infty); the same commutator gives
       |D|(xg) >= -C eta. SURVIVES. In complex-analytic language (harmonic extension, Dirichlet space, Toeplitz kernels) this is
       the scheme of de Branges and of Makarov-Poltoratski, Section 5; to be credited.
   (c) *Atomized energy inequality on the dyadic tree.* For Delta >= 0 on dyadic intervals with sum Delta_Q^2 < infty, the projection of
       Delta onto the cone of measures mu(Q) in l^2 gives sum_{Q contains x} mu(Q) >= sum_{Q contains x} Delta_Q and mu(I) <= |Delta|_2.
       With Nazarov's regularized cells this gives a direct construction of Omega_1. SURVIVES (constants are lost; not needed for the theorem).

 (S2') The test for a one-sided Omega_1. The proof of the source uses the upper bound of (h Omega_1)' only to bound the local part of
       h(saw-tooth). Without it the local part is at most (1/pi) int_0^1 min(pi, mu(x-r,x+r)) dr/r, and this is exactly compensated by
       Omega_1(x) - P_eps*Omega_1(x) = int_0^eps P_y*mu dy - eta eps >= (1/pi) int_0^eps mu(x-r,x+r) dr/r - eta eps.
       So |f| <= C exp(-P_eps*Omega_1) up to powers of |x|. SURVIVES: this is the case p = infinity (weights omega_eps).

**Idea 3 (p < infinity).** (i) Variable regularization eps(x) -> 0 so fast that Omega - P_eps(x)*Omega is exponentially integrable: the loss
log(1/eps(x)) can be of order x^2. FAILS. (ii) Direct extremal problem in L^p_omega and a Jensen inequality for the extremal measure: no Jensen
inequality for a linear space of functions. FAILS. (iii) Majorize A*Omega with A > p instead of Omega. Then |f|^p exp(p Omega) <= |f|^p exp((p/A) Omega_1)
and the local loss becomes exp((p/A) g), g = int_0^1 min(1, mu(x-r,x+r)/pi) dr/r, whose integral over a unit interval is at most C(1+mu(I)^2)
when p/A < 1 (Vitali covering), and mu(I) grows polynomially. SURVIVES.

**Idea 4 (opposite direction).** Try to show that no real-variable two-step proof exists, by a finite-energy weight without a ONE-sided majorant
(trains of spikes with many scales, dense fractional spikes as in the first pass). FAILS: the dual inequality in 2(a) holds for every finite-energy weight
supported far from 0, so there is no such weight. The obstruction of the first pass is therefore exactly an obstruction to the upper bound.

## By-product
For Omega >= 0 L-Lipschitz, zero near 0: E(Omega/x) <= 16 L int Omega/x^2 + 4 (int Omega/x^2)^2 (three lines). So Theorem BM1 follows as well, by a
real-variable proof that is much shorter than the majorant theorem of the source.

## Plan
1. constructor_A.md: full proof (duality version), all facts about h proved from the L^2 isometry of H.
2. blind_statements_A.md, MAIN_READY.txt.
3. If time remains: the same dual inequality with a measure on the right side (zeros at a prescribed set Lambda), which would treat the second
   Beurling-Malliavin theorem by the same method (problem N150 of the collection).
