Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): a lower bound for the variance of invariant functionals of random spherical harmonics

Work started 21 December 2026, 21:47 PT. First version saved 21 December 2026, about 22:05 PT. Written from `blind_statements_A.md` alone.

STATUS: FIRST VERSION (complete proofs in short form; numerical checks and source checks still to be added).

## 0. Verdict table

| Claim | Verdict | Comment |
|---|---|---|
| Theorem 1 | VALID, proved | Cameron–Martin, averaging of the density over SO(3) × {±1}, removal of the second chaos, Cauchy–Schwarz |
| Theorem 2, inequality (all s > 0, n ≥ 2) | VALID, proved | cosh x − 1 − x²/2 ≤ (x⁴/24) cosh x and ∫₀¹P_n⁴ ≤ C log n/n²; C = 1 is enough |
| Theorem 2, asymptotics | VALID, proved | from P_n(cos θ) = (2/(πn sin θ))^{1/2}(cos((n+½)θ − π/4) + O(1/(n sin θ))) |
| Corollary 3 (i), (ii) | VALID, proved | direct from Theorem 2 |

No extra hypothesis is needed.

## 1. Theorem 1 (short form)

γ = law of f = f_n, m = 𝔼F(f). By Cameron–Martin 𝔼F(f+w) = 𝔼F(f)e^{⟨w,f⟩−|w|²/2}. Invariance of F and γ under SO(3) × {±1} allows to replace the density by Φ(f), Φ(u) = e^{−|w|²/2}∫cosh⟨gw,u⟩dg. Its second-chaos part Ψ(u) = ½∫(⟨gw,u⟩² − |w|²)dg is an invariant quadratic form minus its mean, that is Ψ(u) = (|w|²/(2(2n+1)))(|u|² − (2n+1)). F(f) is a function of f/|f|, hence independent of |f|, so F(f) − m ⟂ Ψ(f). Therefore D_F(w) = 𝔼(F(f)−m)(Φ(f)−1−Ψ(f)), and Cauchy–Schwarz gives D_F(w)² ≤ Var F(f) · 𝔼(Φ−1−Ψ)². With 𝔼e^{⟨v,f⟩−|v|²/2}e^{⟨v′,f⟩−|v′|²/2} = e^{⟨v,v′⟩}: 𝔼Φ² = ∫cosh⟨w,gw⟩dg, 𝔼ΦΨ = 𝔼Ψ² = ½∫⟨w,gw⟩²dg, 𝔼Φ = 1, 𝔼Ψ = 0. So 𝔼(Φ−1−Ψ)² = ∫(cosh⟨w,gw⟩ − 1 − ½⟨w,gw⟩²)dg. It is positive, because the integrand is ≥ ⟨w,gw⟩⁴/24, continuous, and positive at g = 1. ∎

## 2. Theorem 2 (short form)

⟨Z_s,gZ_s⟩ = s²P_n(e·ge) and e·ge is uniform on [−1,1], so the denominator is I_n(s) = ∫₀¹(cosh(s²P_n) − 1 − ½s⁴P_n²)dt ≤ (s⁸e^{s²}/24)∫₀¹P_n⁴dt, and ∫₀¹P_n⁴dt ≤ 1/(2n²) + (4/(π²n²))log(2n) ≤ 2 log n/n² for n ≥ 2.

Asymptotics: ∫₀¹P_n⁴dt = (4/(π²n²))·(3/8)·log n + O(n^{−2}) = (3/(2π²)) log n/n² + O(n^{−2}), ∫₀¹P_n⁶dt = O(n^{−2}), and (1/24)·3/(2π²) = 1/(16π²). (Details in the next version.)

## 3. Corollary 3 (short form)

(i) n²·n^{−2ε}/(C(ε log n)⁴n^ε log n) ≥ n^{2−4ε} for n ≥ n_0(ε). (ii) n²c²(log n)²/(Cs⁸e^{s²}log n) = c′n² log n. ∎
