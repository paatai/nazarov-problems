Curated by Paata Ivanisvili

# Blind reconstruction A — N165, target sqg-gradient-growth-4 (critical SQG, G(M) >= c M^alpha for alpha < 2/3)

FIRST VERSION, 22 December 2026, 13:05 PT (level 1: no hints file opened). Statements file md5 0bfa8aed15151d4103b0da3bb9250c80.

## Verdict table (first version)

| Statement | Verdict so far | What is proved here so far | What is missing |
|---|---|---|---|
| 2 (viscosity form, kappa^(-2/3+10 eps)) | NOT RECONSTRUCTED YET (mechanism found, the exponent 2/3 comes out of it) | key identity and key inequality (Section 2) | base flow, localisation, dissipation in full detail |
| 1 (G >= c M^alpha, alpha < 2/3) | follows from Statement 2 by scaling and Known fact (2) (Section 1, complete) | the reduction | Statement 2 |
| Optional | 2/3 is the limit of the method below | heuristic (Section 3) | |

## 1. Statement 2 implies Statement 1 (complete)

Let alpha < 2/3; take eps in (0,1/500] with 2/3 - 10 eps > alpha. For M large put kappa = C/M, with C the constant of Statement 2; kappa <= kappa_0 for M >= C/kappa_0. If Theta solves (E_kappa) with datum Theta_0, then theta(x,t) = kappa^{-1} Theta(x, t/kappa) solves (E_1) with datum Theta_0/kappa, and the quotient of Lipschitz norms is the same. ||theta_0||_inf <= C/kappa = M. The datum is not constant because the gradient of the solution becomes non-zero. So G_T(M) >= c kappa^{-2/3+10 eps}/C >= c' M^{2/3-10 eps} >= c' M^alpha. The datum has mean zero, so Known fact (2) gives G_R(M) >= sup_t ||grad theta(t)||/||grad theta_0|| >= c' M^alpha. QED

## 2. Mechanism found (level 1)

Class: Theta odd in x_1. The line x_1 = 0 is then invariant and Theta = 0 on it. The base flow has a hyperbolic point O on this line, contracting in x_1 and expanding along the line. Perturbation: a front eta of height a (eta = 0 on the line, eta = a at distance > r, monotone in x_1, independent of x_2), a about r about kappa^{1/3}. Put zeta = 1 - eta/a on x_1 > 0. First moment P = int int chi(x_2) x_1 zeta. For given areas of the level sets of eta, P is minimal when the level sets are straight strips. The excess V = P - P_min satisfies V' <= -V + C a |log kappa| (V + h sqrt V), where h about r e^{-t} is the thickness, because
 (i) the self-interaction int int v_1[zeta] zeta vanishes by antisymmetry of the kernel, so no derivative is lost, and
 (ii) the terms of first order in the deviation from straight strips vanish by the divergence theorem.
So V/h^2 <= C a^2 e^{t}, and the front stays straight until e^{t} = a^{-2}. Then the gradient is (a/r) e^{t} = a^{-2} = kappa^{-2/3}.

## 3. Natural limit of the method

a^{-2} <= a/kappa (dissipation: width >= kappa up to logarithms) gives a = kappa^{1/3} and the exponent 2/3.
