Curated by Paata Ivanisvili

# Statements only: shock profiles of the Boltzmann equation for hard spheres at every Mach number (N183)

## Definitions

v = (xi, v_perp) in R x R^2, |v|^2 = xi^2 + |v_perp|^2, e_1 = (1,0,0). For v, v_* in R^3 and sigma in S^2:

    v' = (v+v_*)/2 + |v-v_*| sigma/2,    v_*' = (v+v_*)/2 - |v-v_*| sigma/2,

d sigma = normalized surface measure on S^2, f = f(v), f_* = f(v_*), f' = f(v'), f_*' = f(v_*'). Hard spheres:

    Q^+(f,f)(v) = int_{R^3} int_{S^2} |v-v_*| f' f_*' d sigma dv_*,   nu(f)(v) = int |v-v_*| f_* dv_*,   Q(f,f) = Q^+(f,f) - nu(f) f.

Equation:

    (1)   xi d_x f = Q(f,f),     x in R, v in R^3.

*Mild solution*: f >= 0 is measurable on R x R^3; for almost every v the functions Q^+(f,f)(.,v) and (nu(f) f)(.,v) belong to L^1_loc(R), f(.,v) is, after a change on a null set, locally absolutely continuous, and (1) holds for almost every x.

## Theorem 5 (main claim)

Let rho_-, u_-, T_- > 0 with u_-^2 > (5/3) T_-. Let (rho_+, u_+, T_+) be the solution different from (rho_-, u_-, T_-), with rho_+, T_+ > 0, of

    rho_+ u_+ = rho_- u_-,   rho_+ (u_+^2 + T_+) = rho_- (u_-^2 + T_-),   u_+^2 + 5 T_+ = u_-^2 + 5 T_-

(it exists and is unique). Let M_+-(v) = rho_+- (2 pi T_+-)^{-3/2} exp( -|v - u_+- e_1|^2 / (2 T_+-) ), and j = rho_- u_-, P = rho_- (u_-^2 + T_-), E = rho_- u_- (u_-^2 + 5 T_-).

Then (1) has a mild solution f with f > 0 almost everywhere such that:

(a) f depends on v_perp only through |v_perp|; for almost every x: int xi f dv = j, int xi^2 f dv = P, int xi |v|^2 f dv = E.

(b) int |v|^2 f(x,v) dv <= C_0 P for almost every x, where C_0 is an absolute constant. The density rho(x) = int f dv satisfies j^2/P <= rho(x) < infinity for almost every x, and rho is in L^1_loc(R). Moreover

    int_R int int int |v-v_*| (f' f_*' - f f_*) log( f' f_*' / (f f_*) ) d sigma dv dv_* dx < infinity.

(c) As x -> -infinity (sign -) and as x -> +infinity (sign +): int psi f(x,v) dv -> int psi M_+- dv for every continuous psi with compact support in {xi != 0}; and for every epsilon > 0 the measure of { x in [y,y+1] : || f(x,.) - M_+- ||_{L^1(R^3)} > epsilon } tends to 0 as y -> -infinity, +infinity.

There is no smallness condition: the statement is claimed for every Mach number u_-/sqrt(5 T_-/3) > 1.

## Intermediate statements that may be used as separate targets

Use the variable s with ds = rho dx, so that (1) becomes xi d_s f = rho^{-1} Q(f,f). Let D(f) = (1/(4 rho)) int int int |v-v_*| (f'f_*' - f f_*) log(f'f_*'/(f f_*)) d sigma dv dv_*.

**S1 (energy bound).** Let f be a solution of xi d_s f = rho^{-1} Q(f,f) on R that is axisymmetric in v, positive, smooth and rapidly decreasing in v uniformly in s, with int xi^2 f dv = P for all s. Then sup_s int |v|^2 f dv <= C_0 P with an absolute constant C_0.

**S2 (weak limits).** Let g_k be probability densities on R^3 that converge narrowly to a probability measure mu, and let int int int |v-v_*| (g_k' g_{k*}' - g_k g_{k*}) log( g_k' g_{k*}' / (g_k g_{k*}) ) d sigma dv dv_* be bounded. Then mu is a Dirac mass or absolutely continuous with respect to the Lebesgue measure.
