Curated by Paata Ivanisvili

# Hints (level 2) for `barker-larman-analytic`: main steps only, no proofs. Read `blind_statements_A.md` first.

Notation: varpi = 2 pi/N, beta = pi p/N, "small" = small depending on N, p only.

1. **Coordinates.** Describe the boundary by u -> (1 + iR(u))e^{iu}; R = tan(beta) is the disc of radius sec(beta). The chord on L_v is R(v) + R(theta) with theta + 2 arctan R(theta) = v. Let R have the period 2 varpi. Then l_K has the period varpi if the graph of R is invariant under
   F_f(u,S) = (u - g(S+f(u)), S + f(u)), g(S) = 2 arctan S - 2 beta, for some f of period varpi. (Here p odd is used.) So we need a map of period varpi with an invariant graph of period 2 varpi, not varpi.

2. **Pendulum.** Take f close to f_0(u) = -c delta^2 sin(Nu), delta small. F_{f_0} is close to the time-delta map of a pendulum. The graph should follow the upper separatrix over [0, varpi] and the lower one over [varpi, 2 varpi].
   For this f must close BOTH separatrix connections exactly. If f is analytic and both are closed, the graph is automatically real-analytic at the fixed points (it lies in a local stable or unstable manifold there).

3. **Two scalar equations.** In suitable coordinates the two connections are solutions y_+, y_- of
   Gamma_s(y(x+1)-y(x)) - Gamma_s(y(x)-y(x-1)) = phi(y(x)), y(-oo) = varpi, y(oo) = 0, s = + or -, with the same phi and Gamma_-(t) = -Gamma_+(-t), Gamma_+(t) = t + (tan(beta)/2) t^2 + ... . Look for y_s analytic in a strip |Im x| <= tau/delta with small tau.

4. **Approximate solutions.** With an interpolating Hamiltonian H = h_0 + delta h_1 + ... one gets y_s^0 in such a strip with an error O(delta^A) for every A. Multiply phi_0 by a constant 1 + O(delta^A), so that the error vanishes to second order at both ends.

5. **The time shift (key fact 1).** The same point is reached at the time x on y_+^0 and at the time psi(x) on y_-^0, and
   psi(x) - x = -(2/3) tan(beta) (y - varpi/2) + O(delta), also for complex x. It comes from the cubic term of h_1. So Im(psi(x) - x) depends on the point y: at the height Im(delta x) = -tau it is about -tau (8 tan(beta)/(3N)) at the middle of the connection and much smaller near the ends.

6. **The linear problem.** For given E_+, E_- with mean value 0 find ONE function V of period varpi with sum_n (V o y_s)'(x+n) = sum_n E_s(x+n) for both signs. Only the Fourier coefficients (frequency k, factor e^{-2 pi i k x}) matter.
   A simple pole of V at the point u = y_s(xi), Im xi < 0, contributes e^{-2 pi i k xi}, up to a constant.

7. **Two arcs of poles (key fact 2).** Put poles with a density on the arc y_+(s - i h_+), |s| <= 1 (middle), and on the arc y_-(1/delta + s - i h_-), |s| <= 1 (nearer to the end), with h_- = h_+ + d for a suitable constant d. By 5 the influence of each arc on the "wrong" sign is smaller by a factor e^{-2 pi k m}, m > 0 fixed, for every k >= 1. A density chi(s) sum_k g_k e^{2 pi i k s}, with a partition of unity chi, diagonalizes the rest.
   So the operator on l^1 + l^1 is a multiple of 1 + (norm < 1).

8. **Zeros at the ends.** Multiply the kernel cot(N(u-c)/2) by (sin(Nu/2)/sin(Nc/2))^4, so that corrections vanish at the fixed points and all functions decay.

9. **Newton iteration.** Correct phi by V', then correct y_s by y_s' z, where z solves two first-order difference equations (variation of constants; y_s' solves the linearized equation up to the error). The frequency k = 0 needs no condition: the mean value of y' times the error is 0 (exactness).
   The new error is quadratic, with a loss of finitely many powers of delta and of the width d_j = 2^{-j} d_0 of the strip that is given up in the j-th step.

10. **End.** phi is analytic in a strip of fixed width. The graph is within O(delta) of tan(beta) in a fixed complex neighbourhood of the real axis (near the fixed points use the normal form of the map on its stable manifold). This gives Theorem A and Addendum C. For Corollary B take N = 2^m.
