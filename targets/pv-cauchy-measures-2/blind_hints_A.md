Curated by Paata Ivanisvili

# N054, second target: hints (level 2; read only if level 1 of the blind reconstruction fails)

Statements of the key lemmas, without proofs. Notation as in `blind_statements_A.md`; mu=|nu|, nu=f mu.

**Reduction.** If Theorem 1 fails, blow up at a point x_0 of infinite density at which f is approximately continuous and almost all mass is good, at a radius r_0 with Theta(x_0,r)<=2Theta(x_0,r_0) for r>=r_0, and divide nu by Theta(x_0,r_0). One gets, for every eps>0, a measure with mu(B(0,1))=1, mu(B(0,r))<=2r (r>=1), a compact set F_0 with |C_r nu|<=eps(1+Theta(.,r)) on F_0 for r<=20, no atoms and infinite upper density on F_0, and int_{B(0,20)}(1_{F_0^c}+|f-1|)dmu<=eps. For small eps this is impossible.

**H1 (kernel).** Let Phi>0 be delta-Lipschitz, Phi(x,y)=(Phi(x)+Phi(y))/2, chi a smooth nondecreasing cut-off (0 on [0,1], 1 on [2,infinity)), k(x,y)=chi(|x-y|/Phi(x,y))/(x-y). The sum over the three vertices of Re k(x,y)conj k(x,z) is non-negative if Phi is constant, and at least -C delta Phi(x)^{-2} in general; the negative part comes only from triples of diameter <=C Phi(x).

**H2 (L^2 bound).** Let mu_0 live in a fixed disc, mu_0(B(x,r))<=A_1 r for r>=Phi(x), Phi>=delta dist(.,F), |T(f mu_0)|<=M_0 near the disc, and let the mean of |1-f| over B(y,r) with respect to mu_0 be at most eps_1^{1/2} for all y in F, r>0. If eps_1<=eps_1(delta), then T is bounded on L^2(mu_0) with a norm that depends only on delta, A_1, M_0 (not on inf Phi). (T1 theorem for non-doubling measures, BMO with a large dilation lambda(delta), absorption of T((1-f)mu_0).)

**H3 (stopping).** l(x) = the largest r<=1 with Theta(x,r)>=A, and Phi(x)=max(delta dist(x,F), sup_{y in F}(l(y)-delta|x-y|)). Then T nu_0=O(1+delta A) on F and O(A/delta) everywhere.

**H4 (limits).** A positive measure sigma of at most linear growth at infinity with int psi(|w-w'|)(w-w')dsigma(w')=0 for all w in supp sigma and all psi in C_c((0,infinity)) is supported by a point, by an arithmetic progression on a line, or is a multiple of length on a line. Near a stopped point mu is close, at scale l(x), to a multiple of length on a line: the first two cases are impossible because F_0 has no atoms (consider the smallest disc that contains 9/10 of the mass of an isolated cluster).

**H5 (energy).** int|T mu_0|^2dmu_0 is one third of the integral of the symmetrized kernel. The stopped discs contribute at least c A^2 with c independent of delta (cover F by discs of radius 10l(y_i)/delta around points y_i that have no much larger stopped disc within distance l/delta). On the other hand int|T mu_0|^2dmu_0<=C(1+delta^2A^2)+small.

**H6 (positive finite density).** The bound H2 with Phi=max(delta dist(.,F),t), t->0, gives finite Menger curvature of a part of mu; then use Leger's theorem.

**H7 (criterion).** At a point with an approximate tangent, Cnu(x+r zeta)=C_r nu(x) -+ i pi g(x)/tau(x)+o(1) in L^1(B(0,1)).

**H8 (explicit solutions).** exp((1/2)int_E dw/(z-w)) and its inverse change sign across E; their difference vanishes at infinity.
