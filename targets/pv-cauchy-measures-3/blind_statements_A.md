Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Problem N054, target pv-cauchy-measures-3

**Notation.** All measures are finite Borel measures on C. For a complex measure nu and r>0 let C_r nu(x) = int_{|x-w|>r} dnu(w)/(x-w), C(nu)(x) = lim_{r->0} C_r nu(x) (principal value), and Cnu(z) = int dnu(w)/(z-w), which is defined for almost every z with respect to area. |nu| is the total variation measure and ||nu|| = |nu|(C). nu is a *solution* if C(nu)(x) exists and equals 0 for |nu|-almost every x. H^1 is length, dw the complex line element. A *C^1 arc* is the image of a compact interval under an injective C^1 map with nowhere vanishing derivative.

May be used without proof (known, or proved earlier in this project): every solution has the form nu = sum_j m_j delta_{z_j} + g H^1|_E with countably many points z_j, a countably 1-rectifiable Borel set E and g in L^1(H^1|_E).

**Elementary solutions.** Let gamma=(gamma_1,...,gamma_m), m>=0, be pairwise disjoint C^1 arcs with end points a_i, b_i, and let rho(z) = prod_i ((z-a_i)(z-b_i))^{1/2}, the branch that is holomorphic outside the arcs and asymptotic to z^m at infinity (rho=1 for m=0).
(E1) If P is a polynomial of degree less than m, then P/rho = Cnu for a measure nu carried by the arcs, dnu = (i/pi)(P/rho_+)dw, where rho_+ is the boundary value from the left side of the oriented arcs. nu is a solution without atoms.
(E2) More generally let R be a rational function with simple poles c_1,...,c_J, none of them on the arcs, with R/rho = O(1/z) at infinity, and let the constant term of the Laurent expansion of R/rho at each c_j be 0. Then R/rho = Cnu for a solution nu, which has atoms at the points c_j.
The measures in (E2) are called *elementary solutions*; those in (E1) are the elementary solutions without atoms.

**Theorem 1.** Let nu be a finite complex measure on C.
(a) If nu has no atoms, then nu is a solution if and only if for every eps>0 there is an elementary solution nu' without atoms with ||nu-nu'||<eps.
(b) In general nu is a solution if and only if C(nu)(z) exists and equals 0 at every atom z of nu, and for every eps>0 there is an elementary solution nu' with ||nu-nu'||<eps.
(c) If nu is a solution without atoms that is carried by the real line, then the arcs in (a) can be chosen as intervals of the real line; if moreover nu is real, then P can be chosen with real coefficients.

**Corollary 2.** Let E be a countably 1-rectifiable Borel set with H^1(E)<infinity, and g in L^1(H^1|_E). Then C(g H^1|_E)=0 H^1-almost everywhere on E if and only if there are elementary solutions nu_n without atoms, carried by finite unions gamma^n of disjoint C^1 arcs, with H^1((E\gamma^n) u (gamma^n\E)) -> 0 and ||nu_n - g H^1|_E|| -> 0.

**Theorem 3 (positive measures on the line).** Let nu be a finite positive measure on R, nu not 0.
(a) nu is a solution without atoms if and only if there are m>0 and disjoint Borel sets E, F in R with the following properties, where d = (1/2)1_E + 1_F - 1_{(0,infinity)}:
  (i) int_{|t|>1} |d(t)| dt/|t| < infinity;
  (ii) nu = g dx with g=0 off E and g(x) = (m/(pi|x|)) exp( p.v. int d(t)dt/(t-x) ) for almost every x in E;
  (iii) int_E g dx = m.
Then nu(R)=m and Cnu(z) = (m/z) exp( int d(t)dt/(t-z) ) for non-real z. For all (m,E,F) with (i) the function g in (ii) satisfies int_E g dx <= m.
(b) Let m=nu(R) and let Phi be a primitive of Cnu in the upper half-plane C_+, normalized so that 0 < Im Phi < pi m. Then Phi is injective and Phi(C_+) = {u+iv : 0<v<pi m, u>H(v)} with an upper semicontinuous function H:(0,pi m)->[-infinity,infinity). The measure nu is a solution without atoms if and only if for almost every v in (0,pi m)
    H(v) > -infinity  and  limsup_{v'->v} (H(v')-H(v))/|v'-v| <= 0.                                  (T)
Conversely, every m>0 and every upper semicontinuous H:(0,pi m)->[-infinity,infinity) occur for some nu, and nu is determined by (m, H up to an additive constant) up to the maps x -> ax+b, a>0, of the line.
(c) If nu is a solution without atoms, then there are solutions nu_n without atoms, nu_n>=0, nu_n(R)=nu(R), with
    Cnu_n(z) = m prod_{j=1}^{k-1}(z-l_j) / prod_{j=1}^{k}((z-a_j)(z-b_j))^{1/2},   a_1<b_1<a_2<...<b_k,  l_j in [b_j,a_{j+1}],
(k and the points depend on n), and ||nu_n-nu|| -> 0.

**Theorem 4 (one curve).** Let Gamma={t+i gamma(t)} be the graph of a Lipschitz function on R, oriented from left to right, Omega_+ and Omega_- the domains above and below it, E in Gamma a bounded Borel set with H^1(E)>0, b(z)=int_E dw/(z-w), s=exp(b/2) off Gamma. N^+(Omega_+-) is the Smirnov class. For g in L^1(E) let nu=g dw|_E. Then C(nu)=0 H^1-almost everywhere on E if and only if Cnu = sG, where
  (i) G is in N^+(Omega_+) and in N^+(Omega_-), and its boundary values from both sides agree almost everywhere on Gamma;
  (ii) the boundary values of sG are integrable on E;
  (iii) t H^1({w in Gamma: |s G(w)|>t}) is bounded for t>0 and tends to 0 as t->infinity.
Every G with (i)-(iii) occurs, and g = (1/pi) exp(b_pv/2) G on E, where b_pv is the principal value of b. So nu is positive if and only if tau exp(b_pv/2) G >= 0 almost everywhere on E, where tau is the unit tangent vector of Gamma (dw = tau |dw|).
