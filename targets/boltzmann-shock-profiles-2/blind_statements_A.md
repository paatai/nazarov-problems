Curated by Paata Ivanisvili

# Statements only: bounds for shock profiles of the Boltzmann equation, hard spheres (problem N183)

Level 1. The existence statement (Theorem 5) and all definitions are in `../boltzmann-shock-profiles/blind_statements_A2.md`: notation v = (xi, v_perp), equation (1) xi d_x f = Q(f,f), normalized measure d sigma, mild solutions, the states (rho_+-, u_+-, T_+-), M_+-, and
j = rho_- u_-, P = rho_-(u_-^2+T_-), E = rho_- u_-(u_-^2+5T_-), with u_-^2 > (5/3) T_-. Put a = P/j = u_- + T_-/u_- and rho(x) = int f(x,v) dv.
"Absolute constant": depends on nothing. Other constants depend only on (j,P,E).

**Theorem 6.** The mild solution f in Theorem 5 can be chosen such that in addition
- (d) for every real s >= 2 and a.e. x: int |v|^s f(x,v) dv <= C_s P a^{s-2}, C_s depending only on s;
- (e) int_I rho dx <= C_1 (1+|I|) for every interval I, and int_R rho log_+(rho/R_1) dx <= C_1;
- (f) int |v|^3 f(x,v) dv >= c_1 > 0 for a.e. x.

**Theorem 7.** The same solution satisfies
- (g) int (exp(c_4 |v|^2/a^2) - 1) f(x,v) dv <= C j^2/P for all x, with absolute constants c_4, C > 0;
- (h) j^2/P <= rho(x) <= R_2 for all x; int f(x,xi,v_perp) dv_perp <= R_3 for all x and a.e. xi; int |v-v_*| f(x,v_*) dv_* >= c_9 (1+|v|) for all x, v;
- (i) f belongs to C^{1/2}(R; L^1(R^3)), and for every b < c_4/a^2: int e^{b|v|^2} |f(x,v) - M_+-(v)| dv -> 0 as x -> +-infinity;
- (j) int_I int f |log f| dv dx <= C_14 (1+|I|) for every interval I.

**Proposition A (a priori bound; may be used as a first target).** Let f be a solution of (1) on R x R^3, invariant under rotations about the xi axis, positive, smooth and rapidly decreasing in v uniformly in x, with int xi^2 f dv = P for all x and inf rho > 0. Then
int_I rho(x) (int |v|^2 f dv) dx <= P (8 + 9 int_I rho dx) for every interval I, and sup_x int |v|^2 f dv <= C_0 P with an absolute constant C_0.

**Not claimed:** uniqueness, monotonicity, smoothness, L^infinity bounds, stability; other collision kernels; values of the constants; uniformity of R_1, R_2, R_3, c_1, c_9, C_1, C_14 as the Mach number tends to infinity.
