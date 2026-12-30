Curated by Paata Ivanisvili

# Blind statements A (N165, target sqg-gradient-growth-7)

Statements only. Prove or refute each of them from this file alone.

## Setting
Lambda = (-Delta)^{1/2}. The critical SQG equation is theta_t + u.grad theta + Lambda theta = 0, u = grad^perp Lambda^{-1} theta, grad^perp = (-d_2, d_1), on T^2 = (R/2 pi Z)^2 (smooth data) or on R^2 (Schwartz data). For M > 0 let G_T(M) (on T^2) and G_R(M) (on R^2) be the supremum of
 sup_{t>=0} |grad theta(t)|_inf / |grad theta_0|_inf
over all non-constant smooth periodic data (all non-zero Schwartz data) with |theta_0|_inf <= M.
For kappa > 0 consider also
 (E_kappa) Theta_t + u.grad Theta + kappa Lambda Theta = 0, u = grad^perp Lambda^{-1} Theta.
(If Theta solves (E_kappa), then theta(x,t) = kappa^{-1} Theta(nu x, nu t/kappa) solves the first equation, for every nu > 0.)

## Claims
**Statement 1.** For every alpha < 1 there are c_alpha, M_alpha > 0 such that G_T(M) >= c_alpha M^alpha and G_R(M) >= c_alpha M^alpha for all M >= M_alpha.

**Statement 2.** For every eps in (0, 1/100] there are kappa_0, C > 0 such that for every kappa in (0, kappa_0] there are a flat torus (R/2D_2 Z)^2 and a smooth function Theta_0 on it, odd in x_1, with |Theta_0|_inf <= 1 and |grad Theta_0|_inf <= C log(1/kappa), whose solution of (E_kappa) satisfies |grad Theta(t)|_inf >= kappa^{-1+3 eps} at some time t <= C log(1/kappa).

## Known facts that may be used
1. Global smooth solutions exist for both equations (Kiselev-Nazarov-Volberg), |Theta(t)|_inf <= |Theta_0|_inf.
2. If theta_0 is smooth and 2 pi-periodic with mean zero and |theta_0|_inf <= M, then the periodic solution satisfies sup_t |grad theta(t)|_inf <= G_R(M) |grad theta_0|_inf (project paper sqg-gradient-growth, Theorem 1.3). So Statement 1 on R^2 follows from data with mean zero on T^2.
3. Known before: both statements with exponents below 2/3; G(M) <= C e^{CM}.

## Not claimed
Exponent 1 itself; anything beyond the power 1; one datum for all M.
