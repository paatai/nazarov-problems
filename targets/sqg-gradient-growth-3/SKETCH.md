Curated by Paata Ivanisvili

# Sketch — sqg-gradient-growth-3 (problem N165), constructor

Started 02:14 PT, 22 December 2026. Working notes, not a proof.

## 0. The question in the form of the source
Kiselev–Nazarov–Volberg, after the Theorem: "At this moment we do not know how sharp the upper bound (1) is." (1) is ‖∇θ‖_∞ ≤ C‖∇θ₀‖_∞ exp exp{C‖θ₀‖_∞}. So the source asks for the sharpness of the double exponential.
Literally this is answered: it is not sharp (Miao–Xue 2012 on ℝ²; torus by comparison). What is open is the true order of G(M), now between c(M/log M)^{1/2} and Ce^{CM}.

## 1. Direction 1 (better upper bound): not attempted beyond heuristics
Best published power: exp(CM) (Miao–Xue; Dabkowski–Kiselev–Silvestre–Vicol). exp(CM^k) with k < 1 is not in the literature.
Heuristic against k < 1: a cascade of filaments of constant amplitude (numerics of Scott–Dritschel) loses only O(κ) of its amplitude per generation, κ = 1/M; this would give growth e^{cM}, as for the critical Burgers equation. Any proof of k < 1 must exclude this cascade.

## 2. Direction 2 (better lower bound). What limits the present example
The winding example stretches linearly in time: width 1/T at time T, and κT² ≲ 1. Two obstructions seen so far:
- odd–odd corner (θ = 0 on the stable manifold): growth is at most by the factor κ^{-1/2} again, since θ ≈ const·x₁x₂ near the corner is almost steady;
- hyperbolic point with θ NOT constant on the stable manifold: stretching is exponential, the width reaches κ·polylog, the gain is M/polylog. **Main candidate.**

Difficulty: the thin layer has its own velocity (amplitude a times log). It is tangential to the layer, but a layer is unstable to waves along it (rate a/ℓ at wavelength ℓ), so Sobolev estimates fail for ℓ ≲ a. Remedy: analyticity along the layer (Cauchy–Kovalevskaya on shrinking domains); the total loss is a·T·log ≪ 1 for a = (log M)^{-C}.

## 3. Beyond M
Active layers (Silvestre, December 2026, unrefereed): a layer with a slowly growing wave creates a new hyperbolic point with the much larger rate a/δ. J generations would give M^{J-}, and nested layers present at time 0 at most exp(c log² M). Needs control of unstable modes at each generation.
