Curated by Paata Ivanisvili

# Blind statements, constructor B, third report, N162 (folder leja-general-3): setting and claims only

**Setting.** K is a compact subset of the plane. K is uniformly perfect if there is c > 0 such that K meets {c r <= |w-z| <= r} for all z in K, 0 < r <= diam K. K is uniformly disconnected if there is c > 0 such that for all z in K, 0 < r <= diam K there is
a relatively clopen subset Q of K with z in Q, diam Q <= r and dist(Q, K\Q) >= c r. For points x_0, x_1, ... of K let w_m(z) = (z-x_0)...(z-x_{m-1}), w_0 = 1. For 0 < tau <= 1 the sequence is a tau-Leja sequence of K if
|w_m(x_m)| >= tau max_K |w_m| for all m >= 1. Lambda_n is the Lebesgue constant of the nodes x_0,...,x_{n-1} (norm of the interpolation operator on C(K)).

**Claim 1 (main).** Let K be uniformly perfect and uniformly disconnected and 0 < tau <= 1. There is C = C(K,tau) such that for every tau-Leja sequence of K, all n >= 2 and 0 <= k < n
    Lambda_n <= C n^C,     |w_n'(x_k)| >= n^{-C} max_K |w_n| .

**Claim 2 (the tool).** Let K be as in Claim 1, mu its equilibrium measure and rho(z,w) = mu({v in K: |v-z| <= |z-w|}). There are s > 0, constants C, c > 0 and a symmetric Markov jump process on K, reversible with respect to mu, with a jump kernel J(z,w),
c rho^{-2-s} <= J <= C rho^{-2-s}, such that for every X in K the function f_X(z) = log|z-X| satisfies: f_X(Z_t) + int_0^t k_X(Z_u)du is a martingale up to the entrance into any neighbourhood of X, where c rho(z,X)^{-1-s} <= k_X(z) <= C rho(z,X)^{-1-s}.

Not claimed: quasicircles, general uniformly perfect sets, any explicit size of the exponent.
