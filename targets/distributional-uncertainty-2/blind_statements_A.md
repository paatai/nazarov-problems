Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N130, folder distributional-uncertainty-2)

Definitions and claims only. No proof hints. The task: prove each claim from scratch, or find an error.

## Definitions

f^(xi) = int_R f(x) e^{-2 pi i x xi} dx. |.| is Lebesgue measure, R_- = (-infinity, 0). For f in L^2(R) and a, b > 0:
- alpha_f(a) = inf { int_{R_- \ E} |f(x)|^2 dx : E in R_- measurable, |E| <= a }.
- tau_f(a) = int_{-infinity}^{-a} |f(x)|^2 dx.
- beta_f(b) = alpha_{f^}(b) and sigma_f(b) = tau_{f^}(b).
A property holds for generic f if it holds on a subset of L^2(R) that contains a dense G_delta.
limsup_{a,b -> infinity} means: both a and b tend to +infinity, independently.

## Claims

S1. For every f in L^2(R), f != 0:
limsup_{a,b -> infinity} (1/(ab)) log ( 1 / (alpha_f(a) + sigma_f(b)) ) <= 4 pi^2,
and the same with tau_f(a) + beta_f(b).

S2. For generic f in L^2(R), f != 0, the limsup in S1 equals 4 pi^2, even with tau_f(a) in place of alpha_f(a).
In particular, for every C < 4 pi^2 and generic f, liminf_{a,b -> infinity} e^{Cab}(tau_f(a) + sigma_f(b)) = 0.

S3. Let K >= 1, C > 4 pi^2 K, a_k, b_k -> +infinity, and Sigma_k in (-K b_k, 0) with |Sigma_k| <= b_k. If
alpha_f(a_k) + int_{R_- \ Sigma_k} |f^(xi)|^2 dxi <= e^{-C a_k b_k} for all k, then f = 0.

S4. (Consequence for the source question.) The question asks whether there is an absolute C with
liminf_{a,b -> infinity} e^{Cab}(alpha_f(a) + beta_f(b)) > 0 for every f != 0. Claim: no C < 4 pi^2 has this property.

## Suggested checks for a reader
- S1 for the Gaussian e^{-pi x^2}: the limsup is 2 pi.
- S1 for functions supported in (-R, infinity): is the bound consistent with log-integrability of f^?
