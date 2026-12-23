Curated by Paata Ivanisvili

# Statements only: shock profiles of the BGK equation at every Mach number, and of finite velocity models at every amplitude (N183)

## A. BGK equation (main claim)

*Definitions.* v = (xi, v') in R x R^{d-1}, d >= 1, e_1 = (1,0). For a function f = f(v) >= 0 with 0 < int f < infinity and finite energy let

    rho = int f dv,    rho u = int xi f dv,    d rho T = int |v - u e_1|^2 f dv,
    M[f](v) = rho (2 pi T)^{-d/2} exp( -|v - u e_1|^2 / (2T) ).

The stationary BGK equation in the frame of the shock is

    (1)   xi d_x f(x,v) = nu(rho,u,T) ( M[f] - f ),      x in R, v in R^d,

where nu is an arbitrary continuous positive function on (0,infinity) x R x (0,infinity) (rho, u, T are functions of x, computed from f(x,.)).

**Theorem 1.** Let rho_-, u_-, T_- > 0 with u_-^2 > ((d+2)/d) T_-. Let (rho_+, u_+, T_+) be the solution different from (rho_-, u_-, T_-) of

    rho_+ u_+ = rho_- u_-,   rho_+ (u_+^2 + T_+) = rho_- (u_-^2 + T_-),   u_+^2 + (d+2) T_+ = u_-^2 + (d+2) T_-,

with rho_+, T_+ > 0 (it exists and is unique). Let M_-, M_+ be the Maxwellians with these parameters. Then (1) has a solution f > 0 on R x R^d such that

(a) sup_v exp(c|v|^2) |f(x,v) - M_-(v)| -> 0 as x -> -infinity and sup_v exp(c|v|^2) |f(x,v) - M_+(v)| -> 0 as x -> +infinity, for some c > 0; f depends on v' only through |v'|; C^{-1} exp(-C|v|^2) <= f <= C exp(-c|v|^2); if nu = 1, f is C^infinity on R x R^d;

(b) x -> int xi f log f dv is nonincreasing and not constant;

(c) with a = u_- + T_-/u_-, for all x: rho(x) >= rho_- u_- / a, 0 < u(x) <= a, 0 < T(x) <= a^2/4.

There is no smallness condition: the statement is claimed for every Mach number u_-/sqrt((d+2)T_-/d) > 1.

*Solution* means: f is continuous on R x R^d, for every v with xi != 0 it is continuously differentiable in x, and (1) holds pointwise.

## B. Finite systems

*Setting.* K is a finite set; for k in K let xi_k be a real number, xi_k != 0, not all of them positive, and phi_k in R^m, such that the phi_k span R^m. J = sum_k g_k phi_k for some numbers g_k > 0. Let

    Lambda = { f in R^K : sum_k xi_k f_k phi_k = J },   P = { f in Lambda : f_k >= 0 for all k },   P° = { f in Lambda : f_k > 0 for all k }.

P is assumed to be bounded. N = (N_k) is a C^1 map from a neighbourhood of P in Lambda to R^K with sum_k N_k(f) phi_k = 0, and N_k(f) > 0 whenever f in P and f_k = 0. The equation is xi_k f_k' = N_k(f), k in K. h : P° -> R is C^1 and its derivative along the equation is negative at every point of P° that is not a rest point.

**Theorem 2.** If the set of the rest points in P is finite, then for every hyperbolic rest point M in P (hyperbolic: the linearization on the tangent space of Lambda has no eigenvalue with real part 0) there is a nonconstant solution f : R -> P° that tends to M at one of the ends -infinity, +infinity and to another rest point at the other end. In particular, if there are exactly two rest points M_1, M_2, one of them is hyperbolic and h(M_1) >= h(M_2), then h(M_1) > h(M_2) and there is a solution f : R -> P° with f(-infinity) = M_1, f(+infinity) = M_2.

## C. Finite velocity models

*Setting.* V = {v_1,...,v_n} in R^d, xi_i = first coordinate of v_i, xi_i != 0 for all i, both signs occur. phi : V -> R^m has linearly independent components, and the span of the components contains the functions 1 and xi. A Maxwellian is a vector M = (exp(alpha . phi_i))_i with alpha in R^m. It has flux J if sum_i xi_i M_i phi_i = J. It is nondegenerate if the m x m matrix sum_i xi_i M_i phi_i (x) phi_i is invertible. h(f) = sum_i xi_i (f_i log f_i - f_i), 0 log 0 = 0. J in R^m is admissible if J = sum_i g_i phi_i with some g_i > 0.

**Theorem 3.** Let J be admissible. For every f >= 0 with flux J there is exactly one Maxwellian M[f] with sum_i M_i[f] phi_i = sum_i f_i phi_i. Assume that exactly two Maxwellians M_-, M_+ have flux J, that one of them is nondegenerate, and h(M_-) >= h(M_+). Then h(M_-) > h(M_+), and the system xi_i f_i' = M_i[f] - f_i, i = 1,...,n, has a solution f : R -> (0,infinity)^n with f(-infinity) = M_-, f(+infinity) = M_+.

**Theorem 4.** Let Q_i(f) = sum_{j,k,l} G_{ij}^{kl} (f_k f_l - f_i f_j), where G_{ij}^{kl} = G_{ji}^{kl} = G_{kl}^{ij} >= 0, and assume that the functions psi : V -> R with psi_i + psi_j = psi_k + psi_l for all i,j,k,l with G_{ij}^{kl} > 0 are exactly the functions alpha . phi, alpha in R^m. Let J, M_-, M_+ be as in Theorem 3, and assume

(E) there is no f in [0,infinity)^n with flux J, with at least one component equal to 0, with Q(f) = 0 and h(M_+) <= h(f) <= h(M_-).

Then xi_i f_i' = Q_i(f), i = 1,...,n, has a solution f : R -> (0,infinity)^n with f(-infinity) = M_-, f(+infinity) = M_+. Moreover: call A in V closed if G_{ij}^{kl} > 0 and v_k, v_l in A imply v_i, v_j in A. If for every closed A different from V the vectors phi_i, v_i in A, do not span R^m, then (E) holds for all J outside a finite union of hyperplanes.
