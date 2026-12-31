# Curated by Paata Ivanisvili

# N213, Task P4: heat smoothing on the discrete cube for p = 4 with the rate d t/log(1/t)

Folder `targets/heat-smoothing-8/`. Found and written Wednesday 30 December 2026, 15:15 PT.
**Version 2, 30 December 2026** (integrator). Base: the audited text `constructor_P4.md`, md5 b2bec6f896cb95a85d9e4f438d151c37. Changes only at the marks [Fix 1], [Fix 3], [c]; no formula was changed.
**Status: complete proof of Theorems 1 and 2; hostile audit: proofs VALID, the claim of novelty corrected; blind reconstruction PROVED (level 1). NOT claimed: the full rate exp(−c d t) (a logarithm is missing), nothing for p ≠ 4, and no new rate for p = 4.**

## 1. Claims
{−1,1}^n with the uniform measure, E = mean, w_S = Π_{j∈S}x_j, N w_S = |S|w_S, P_t = e^{−tN}. T_d = {f : f^(S) = 0 for |S| < d}. Functions are real, complex, or have values in a Hilbert space H (|·| = norm of H, ⟨·,·⟩ = scalar product).
f^j(x) = f(x with x_j replaced by −x_j), D_jf = f−f^j, Γ(f) = ¼Σ_j|D_jf|².

> **Theorem 1.** Let n, d ≥ 1, f ∈ T_d, r > 0, C > 0. Then
>  4E[Γ(f)·P_r|f|²] + (2+C)E[|f|²·N P_r|f|²] ≥ 4d(1−e^{−r})^{2/C} E[|f|²·P_r|f|²].

> **Theorem 2.** Let n, d ≥ 1 and f ∈ T_d. For all C > 0 and τ > 0
>  ‖P_{(1+C/2)τ}f‖_4 ≤ exp(−d∫_0^τ(1−e^{−Cs})^{2/C}ds)·‖f‖_4.
> Consequently ‖P_tf‖_4 ≤ exp(−(3/20)·d t/(2+log(1/t)))·‖f‖_4 for 0 < t ≤ 1, and ‖P_tf‖_4 ≤ exp(−(3/80)·d t)·‖f‖_4 for t ≥ 1.

No constant depends on n, d or H.

[Fix 1, text of the auditor] *Relation to item (ix) of the sheet.* Theorem 1 is the case q = 2 of the inequality −(∂_t+L∂_T)log B(t,T) ≥ 2qd(1−e^(−2T))^(1/L), B(t,T) = E(P_T|P_tf|²)^q, of item (ix) (put T = r/2, L = C/2; then B = E|P_tf|²P_r|P_tf|²), and Lemma 3 is the case q = 2 of the differential inequality there. Theorem 2 has the same rate as item (ix) for p = 4, with a better constant (3/20 against 1/27). Only the form of the proof and the constant are new.

[Fix 3, changed by the integrator] *Times t ≥ 1.* The linear rate for t ≥ 1 is not new, also not with explicit constants and without a factor in front. Known are, for f ∈ T_d: (a) Mendel–Naor, proof of Lemma 5.4 (Meyer's argument), formula (105), for all p ≥ 2 and t > 0: ‖P_tf‖_p ≤ exp(−2(p−1)(e^{2t}−1)·dt/(p((p−1)e^{2t}−1)))·‖f‖_p ≤ exp(−(2/p)(1−e^{−2t})·dt)·‖f‖_p; (b) Eskenazis–Ivanisvili, *Polynomial inequalities on the Hamming cube*, Theorem 11, formula (24), for all 1 < p < ∞ and t ≥ 0. For t ≥ 1 the bound (a) is better than the statement here for every p > 2. (The auditor proposed ‖P_{t+log(π/2)}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p, from the theorem on the torus; (a) is better than this for all p ≥ 2 and t ≥ 0.)

## 2. Notation and two elementary facts
Γ(f,g) = ¼Σ_jRe⟨D_jf,D_jg⟩, Γ(f) = Γ(f,f). From N = Σ_jN^j, N^jf = ½D_jf, one gets
 (2.1) 2Re⟨f,Nf⟩ = N|f|²+2Γ(f).
[For each j: Re⟨f,D_jf⟩ = ½(|f|²−|f^j|²)+½|D_jf|².] Put Γ_2(f) := Γ(f,Nf)−½NΓ(f). Then
 (2.2) Γ_2(f) = (1/16)Σ_{i≠j}|D_iD_jf|²+¼Σ_j|D_jf|².
*Proof.* Split Γ = ΣΓ^j, Γ^j(f) = ¼|D_jf|². For i ≠ j N^i commutes with D_j, so Γ^j(f,N^if)−½N^iΓ^j(f) = ¼[Re⟨D_jf,N^iD_jf⟩−½N^i|D_jf|²] = ¼Γ^i(D_jf) = (1/16)|D_iD_jf|² by (2.1) for N^i. For i = j: D_jN^jf = ½(D_jf−(D_jf)^j) = D_jf, so Γ^j(f,N^jf) = ¼|D_jf|², and N^jΓ^j(f) = 0 because |D_jf|² is invariant under x_j → −x_j. ∎

## 3. The local Bochner inequality
> **Lemma 1.** For every f, every point x and s > 0
>  (P_sΓ(f)(x))² ≤ P_s|f|²(x)·P_s[Γ_2(f)+κΓ(f)](x),  κ = 1/(e^{2s}−1).
[c] (This is Lemma 3.2 of the paper `heat-smoothing-one-logarithm`, because Γ_2+κΓ = (1/16)Σ_{i≠j}|D_iD_jf|²+Γ/(1−e^{−2s}); the proof here is different. Theorem 1 is the case q = 2 of Lemma 5.1 there.)
*Proof.* P_sF(x) = E_μF, where μ = μ_{x,s} is the law of a point y with independent coordinates, y_j = x_j with probability p = (1+e^{−s})/2 and y_j = −x_j with probability p′ = 1−p. Put
  N_μ = ΣN_μ^j, N_μ^jf(y) = ¼(1+μ(y^j)/μ(y))·D_jf(y),   y^j = y with y_j replaced by −y_j.
(a) E_μRe⟨g,N_μ^jf⟩ = ¼Σ_y(μ(y)+μ(y^j))Re⟨g(y),D_jf(y)⟩; the exchange y ↔ y^j changes the sign of D_jf, so this is ⅛Σ_y(μ(y)+μ(y^j))Re⟨D_jg,D_jf⟩ = ¼E_μRe⟨D_jg,D_jf⟩. So E_μΓ(f) = E_μRe⟨f,N_μf⟩.
(b) The factor μ(y^j)/μ(y) depends only on y_j. So for i ≠ j N_μ^j commutes with D_i, and by (a), used twice (first for the function N_μ^jf),
  E_μRe⟨N_μ^if,N_μ^jf⟩ = ¼E_μRe⟨D_if,D_iN_μ^jf⟩ = ¼E_μRe⟨D_if,N_μ^jD_if⟩ = (1/16)E_μ|D_jD_if|².
(c) i = j: |D_jf|² takes the same value on y and y^j. The two points of a pair have masses mp, mp′, so the pair contributes to E_μ|N_μ^jf|² the amount (1/16)|D_jf|²m²(1/(mp)+1/(mp′)) = (1/16)|D_jf|²m/(pp′) and to ¼E_μ|D_jf|² the amount ¼|D_jf|²m. As 4pp′ = 1−e^{−2s}, E_μ|N_μ^jf|² = (1−e^{−2s})^{−1}·¼E_μ|D_jf|² = (1+κ)·¼E_μ|D_jf|².
Sum of (b) and (c) and (2.2): **E_μ|N_μf|² = E_μΓ_2(f)+κE_μΓ(f).** With (a) and Cauchy–Schwarz (E_μΓ(f))² ≤ E_μ|f|²·E_μ|N_μf|². ∎

## 4. Almost log-convexity
Let f ≠ 0, r_0 > 0, C > 0, r = r(τ) = r_0+Cτ, u = P_τf, v = |u|², Γ = Γ(u), Γ_2 = Γ_2(u), and
  J(τ) = E[v·P_rv],   ⟨⟨a,b⟩⟩ = E[a·P_rb] = E[P_{r/2}a·P_{r/2}b]   (a positive semidefinite form, r = r(τ)).
J > 0, since P_rv > 0 everywhere. By (2.1) and the definition of Γ_2
 (4.1) ∂_τv = −Nv−2Γ,   ∂_τΓ = −2Γ(u,Nu) = −NΓ−2Γ_2.
Put W = (2+C)Nv+4Γ.
> **Lemma 2.** J′ = −⟨⟨W,v⟩⟩ and J″ = ⟨⟨W,W⟩⟩+8(⟨⟨v,Γ_2⟩⟩−⟨⟨Γ,Γ⟩⟩).
*Proof.* ∂_τ(P_rv) = P_r∂_τv−CNP_rv = −P_r[(1+C)Nv+2Γ]. So J′ = −⟨⟨Nv+2Γ,v⟩⟩−⟨⟨v,(1+C)Nv+2Γ⟩⟩ = −⟨⟨W,v⟩⟩. Further ∂_τW = −(2+C)N(Nv+2Γ)−4NΓ−8Γ_2 = −(2+C)N²v−(8+2C)NΓ−8Γ_2, and N is symmetric for ⟨⟨·,·⟩⟩:
 J″ = ⟨⟨(2+C)N²v+(8+2C)NΓ+8Γ_2,v⟩⟩+⟨⟨W,(1+C)Nv+2Γ⟩⟩
  = [(2+C)+(2+C)(1+C)]⟨⟨Nv,Nv⟩⟩+[(8+2C)+2(2+C)+4(1+C)]⟨⟨Nv,Γ⟩⟩+8⟨⟨Γ,Γ⟩⟩+8⟨⟨v,Γ_2⟩⟩
  = (2+C)²⟨⟨Nv,Nv⟩⟩+8(2+C)⟨⟨Nv,Γ⟩⟩+8⟨⟨Γ,Γ⟩⟩+8⟨⟨v,Γ_2⟩⟩, and ⟨⟨W,W⟩⟩ = (2+C)²⟨⟨Nv,Nv⟩⟩+8(2+C)⟨⟨Nv,Γ⟩⟩+16⟨⟨Γ,Γ⟩⟩. ∎
> **Lemma 3.** M(τ) := −J′(τ)/J(τ) ≥ 0, and M(τ)·(1−e^{−r(τ)})^{−2/C} is non-increasing in τ ≥ 0.
*Proof.* −J′ = (2+C)⟨⟨Nv,v⟩⟩+4⟨⟨Γ,v⟩⟩ ≥ 4⟨⟨Γ,v⟩⟩ ≥ 0, because ⟨⟨Nv,v⟩⟩ = Σ_S|S|e^{−r|S|}v^(S)² ≥ 0. Lemma 1 with s = r/2, κ = 1/(e^r−1), and expectation over x:
  ⟨⟨Γ,Γ⟩⟩ = E(P_{r/2}Γ)² ≤ E[P_{r/2}v·P_{r/2}(Γ_2+κΓ)] = ⟨⟨v,Γ_2⟩⟩+κ⟨⟨v,Γ⟩⟩.
 So J″ ≥ ⟨⟨W,W⟩⟩−8κ⟨⟨v,Γ⟩⟩ ≥ ⟨⟨W,W⟩⟩+2κJ′. By Cauchy–Schwarz J′² ≤ ⟨⟨W,W⟩⟩J. Hence M′ = −J″/J+J′²/J² ≤ 2κM.
 As (d/dτ)log(1−e^{−r}) = C/(e^r−1) = Cκ, the claim follows. ∎

## 5. Proof of Theorem 1
Let f ∈ T_d, f ≠ 0, r_0 = r. Put m = M(0)(1−e^{−r})^{−2/C}. By Lemma 3 M(τ) ≤ m for all τ, so J(τ) ≥ J(0)e^{−mτ}. On the other hand J(τ) ≤ E v² = E|P_τf|⁴ ≤ C_fe^{−4dτ}. So m ≥ 4d. As J(0)M(0) = −J′(0) = 4E[Γ(f)P_r|f|²]+(2+C)E[|f|²NP_r|f|²], this is Theorem 1. ∎

## 6. Proof of Theorem 2
Take r(τ) = r_0+Cτ as in section 4. For every τ Theorem 1 for u = P_τf ∈ T_d and r = r(τ) says −J′(τ) ≥ 4d(1−e^{−r(τ)})^{2/C}J(τ) ≥ 4d(1−e^{−Cτ})^{2/C}J(τ). So
  J(τ) ≤ exp(−4d∫_0^τ(1−e^{−Cs})^{2/C}ds)·J(0),   J(0) = E|f|²P_{r_0}|f|² ≤ E|f|⁴.
Since P_{r/2}|u|² ≥ |P_{r/2}u|², J(τ) = E(P_{r/2}|u|²)² ≥ E|P_{r/2}u|⁴ = ‖P_{τ+r_0/2+Cτ/2}f‖_4⁴. Let r_0 → 0.
*Second statement.* Let 0 < t ≤ 1, m = 1+log(1/t) ≥ 1, C = 2m, τ = t/(1+m). For τ/2 ≤ s ≤ τ: Cs ≥ mτ ≥ t/2, 1−e^{−Cs} ≥ 1−e^{−t/2} ≥ t/(2√e) (1−e^{−a} ≥ ae^{−a}), and (t/(2√e))^{1/m} = exp(−(log(1/t)+log 2+½)/m) ≥ exp(−1−(log 2−½)) = √e/(2e) = 1/(2√e) > .303
 [log(1/t)+log 2+½ = m+(log 2−½) ≤ m(1+log 2−½)]. So the integral is ≥ (τ/2)·.303 > (3/20)τ = (3/20)t/(2+log(1/t)). For t = 1 the factor is e^{−3d/40}; for t ≥ 1 P_t = P_{t−⌊t⌋}P_1^{⌊t⌋}, ⌊t⌋ ≥ t/2. ∎

## 7. Remarks
1. In Fourier coefficients (real f) J = Σe^{−τS−r t_12}f^(S_1)f^(S_2)f^(S_3)f^(S_4) over S_1△S_2△S_3△S_4 = ∅, S = Σ|S_i|, t_12 = |S_1△S_2|; with K = |S_1|+|S_2|, K′ = |S_3|+|S_4| one has (S+Ct_12)² = (2K+Ct_12)(2K′+Ct_12)+(K−K′)². The first part is a square for fixed S_1△S_2; the second is 8(⟨⟨v,Γ_2⟩⟩−⟨⟨Γ,Γ⟩⟩).
2. The same proof works in Gauss space (Γ = |∇f|², μ_x Gaussian with covariance (1−e^{−2s})Id, the same κ). There the full rate is known (Theorem G).
3. Where the logarithm comes from: the error 2κ(r) ≈ 2/r in Lemma 3, summed over the scales r between 1/d and 1.
4. Checked numerically by the author (code_P4/bochner.py, not part of the audited folder and not available here; n = 3, 4): the identity in Lemma 1 to 1e−15, Lemma 3 and Theorem 1 for optimised f.
