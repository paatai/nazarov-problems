Curated by Paata Ivanisvili

# N129: statements for a blind reconstruction (fifth text of constructor C). No proofs, no hints.

Notation. Lambda = list of n = m+1 >= 2 real numbers (repetitions allowed), S = max-min, H = span of x^k e^{i lambda x}, lambda in Lambda, k < multiplicity (complex coefficients). I_Lambda(X) = int_{U(n)}exp(i tr(diag(Lambda) U diag(X) U*))dU, X in C^n; known: det(e^{i lambda_jx_l}) = c prod_{k<l}(x_l-x_k) I_Lambda(X), c not 0, for different lambda_j.
Allowed: for intervals F in I and p in H: sup_I|p| <= (49/60)^{1/2}(4|I|/|F|)^m sup_F|p|.

S1. Let J be an open interval such that I_Lambda(X) is not 0 for X in J^n and Re[ I_Lambda(s,s,T')I_Lambda(x,x*,T')/(I_Lambda(s,x,T')I_Lambda(s,x*,T')) ] >= 0 for all T' in J^{m-1} and s, x, x* in J with s, x on the same side of x*. Then sup_I|p| <= n(49/60)^{1/2}(4|I|/|E|)^m sup_E|p| for all p in H, all compact intervals I in J and all measurable E in I, |E| > 0.

S2. Let w be meromorphic and univalent in the unit disc and -R <= s, x, x* <= R < 1, different. The branch of log[ w'(s)(w(x)-w(x*))(s-x)(s-x*)/((x-x*)(w(s)-w(x))(w(s)-w(x*))) ] that is 0 for x = s has modulus <= 2 log((1+R^2)/(1-R^2)).

S3. Let 0 < c <= 1 and suppose that every function not 0 in H has at most m zeros (with multiplicity) in every open disc of radius cm/(2S) in the complex plane. If S|I| <= 0.64 cm, then sup_I|p| <= n(49/60)^{1/2}(4|I|/|E|)^m sup_E|p| for all p in H and all measurable E in I, |E| > 0.

S4. Let Lambda = -Lambda, S > 0, T = {t_1..t_m} different real numbers, q in H real on R, not 0, q(T) = 0. For each k let the functions of H that vanish on T minus t_k have no other common real zero, only simple ones, and form a space of dimension 2, and let no function not 0 in the span for the list Lambda minus {S/2,-S/2} vanish on T minus t_k.
    Let r_k be the function in the span for Lambda minus {S/2} that vanishes on T minus t_k, normalised so that r_k/q has residue 1 at t_k. Then r_k/q = omega_k(cot theta_k-i) on R with a real constant omega_k and a real analytic theta_k, theta_k(t_k) = 0, and sum_k omega_k = S/2.

S5. Let Lambda = -Lambda in [-mu,mu], nu = [n/2]-1/2, and g in H with g(x) = x^m/m!+O(x^{m+1}). Then g(x)m!/x^m = E F(x^2U) for a random variable U with values in [0,mu^2], F(y) = prod_{k >= 1}(1-y/j_{nu,k}^2) (j_{nu,k} the positive zeros of J_nu). So it is positive and decreasing for 0 <= x < j_{nu,1}/mu.

S6. Let 0 < c <= 1 be a number such that for every n >= 2 and every list of n real numbers every function not 0 in H has at most m = n-1 zeros in every open disc of radius cm/(2S). Then there is a constant C (depending only on c) such that for all n >= 2, all lists, all bounded intervals I with S|I| <= 0.44 cm, all compact sets E in I with positive logarithmic capacity and all p in H:
    sup_I|p| <= C n (|I|/cap E)^{n-1} max_E|p|.

S7. Let c be as in S6 and phi(y) = m!y^{-m}g(y), g in H with g(y) = y^m/m!+O(y^{m+1}). There is C = C(c) such that |phi(y_2)| <= C|phi(y_1)| for 0 < y_1 < y_2, S y_2 <= 0.44 cm.
