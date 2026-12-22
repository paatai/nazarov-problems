Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): N130, folder distributional-uncertainty-2

Statements: `blind_statements_A.md`, md5 7d7ff0116990907ebdd95c32e608fcf7. First version 22 December 2026, 04:15 Pacific time.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| S1 (upper bound 4π², both forms) | **VALID** | Section 2 |
| S2 (generic f: equality, even with τ_f; liminf = 0 for C < 4π²) | **VALID** | Section 3 |
| S3 (set Σ_k in (−K b_k, 0), threshold 4π²K) | **VALID**; immediate from S1; the hypothesis \|Σ_k\| ≤ b_k is not needed | Section 4 |
| S4 (no C < 4π² has the property of the source question) | **VALID** | Section 5 |

The proofs are self-contained (Plancherel, maximum principle, Baire, |Γ(1/2+iλ)|² = π/cosh πλ).

**Route.** *S1*: cut \hat f at −b; the remaining function f_k extends to the upper half-plane with growth e^{2πby}. On R_− outside a set of measure a it is of size e^{−Cab/2}, and this set has harmonic measure at least about y/(πa) seen from x+iy. The two-constants theorem gives |f_k(x+iy)| ≤ C y^{−1/2} exp(by(2π − C/(2π) + o(1))) → 0 if C > 4π², and Cauchy's theorem brings this back to the real line. *S2*: the pair "supported in (0,∞)", "spectrum in (0,∞)" is diagonalised by the Mellin transform; the component with Mellin frequency λ has relative mass 1/(1+e^{2πλ}) on negative frequencies; a function located near the point (a,b) of the phase plane has λ ≈ 2πab. Cutting off λ < (1−δ)2πab changes it little and leaves mass ≤ e^{−4π²(1−δ)ab} on negative frequencies. Then Baire.

## 1. Notation and three lemmas

For f ≠ 0 let F(a,b) := (1/(ab)) log(1/(α_f(a)+σ_f(b))), with F = +∞ if the sum is 0. Then limsup_{a,b→∞} F = lim_{A→∞} sup_{a,b≥A} F(a,b). C_+ = {Im z > 0}, z = x+iy, P_z(t) = (1/π) y/((x−t)²+y²), ω_z(E) = ∫_E P_z(t)dt for E ⊂ R. Note P_z ≤ 1/(πy) and ω_z(R) = 1. ‖·‖ is the norm of L²(R).

**Lemma 1.** Let g ∈ L²(R), \hat g = 0 a.e. on (−∞,0), and g(z) := ∫_0^∞ \hat g(η) e^{2πizη}dη for z ∈ C_+. Then g is analytic in C_+, g(·+is) → g in L²(R) as s → 0+, and

 log|g(z)| ≤ ∫ P_z(t) log|g(t)| dt for every z ∈ C_+ (1.1)

(the right side may be −∞; then g(z) = 0).

*Proof.* The integral converges absolutely and locally uniformly in C_+, so g is analytic. The Fourier transform of g(·+is) is \hat g(η)e^{−2πsη}, which tends to \hat g in L². Let s, ε > 0 and v(z) := log(|g(z+is)|²+ε). By Cauchy–Schwarz |g(z+is)| ≤ ‖g‖(4πs)^{−1/2} for Im z ≥ 0, so v is bounded and continuous on the closed half-plane, and it is subharmonic in C_+, being the logarithm of a sum of squares of moduli of two analytic functions. The function v − P[v|_R] is bounded and subharmonic in C_+ and has boundary values 0 on R, so it is ≤ 0 (Phragmén–Lindelöf for bounded subharmonic functions). So v(z) ≤ ∫P_z(t)v(t)dt. Let s → 0: |g(·+is)|² → |g|² in L¹(R), |log(A+ε) − log(B+ε)| ≤ |A−B|/ε for A,B ≥ 0, and P_z ≤ 1/(πy); so log(|g(z)|²+ε) ≤ ∫P_z(t) log(|g(t)|²+ε)dt. Let ε ↓ 0 and use monotone convergence (log(|g|²+1) ≤ |g|² is integrable against P_z). ∎

**Lemma 2.** Let z = x+iy, y > 0, a ≥ 2|x|, a > 0, and let E ⊂ R_− be measurable with |E| ≤ a. Then ω_z(R_− \ E) ≥ ω_z((−∞,−a)) = (1/π) arctan(y/(a+x)).

*Proof.* Let I := (−a,0). P_z(t) is a decreasing function of |t−x|. For t ∈ I we have |t−x| ≤ max(|x|, a+x) = a+x because a ≥ 2|x|; for t ≤ −a we have |t−x| = x−t ≥ a+x. So P_z ≥ P_z(−a) on I and P_z ≤ P_z(−a) on (−∞,−a]. As |E| ≤ |I|, |E\I| ≤ |I\E|, so ω_z(E\I) ≤ P_z(−a)|E\I| ≤ P_z(−a)|I\E| ≤ ω_z(I\E), i.e. ω_z(E) ≤ ω_z(I). The last equality is an integration: (1/π)(π/2 − arctan((a+x)/y)). ∎

**Lemma 3.** For h ∈ L²(0,∞) let Uh(λ) := (2π)^{−1/2}∫_0^∞ h(x) x^{−1/2−iλ}dx, λ ∈ R (the Fourier transform of h(e^t)e^{t/2} in the variable t, so U is unitary from L²(0,∞) onto L²(R)). Extend h by 0 to R. Then

 ∫_{−∞}^0 |\hat h(ξ)|²dξ = ∫_R |Uh(λ)|² (1+e^{2πλ})^{−1} dλ. (1.2)

*Proof.* Both sides are continuous in h ∈ L²(0,∞), so let h ∈ C_c^∞(0,∞); then \hat h is a Schwartz function. Let h_−(ξ) := \hat h(−ξ), ξ > 0. For ε > 0, Fubini gives

 ∫_0^∞ h_−(ξ) ξ^{−1/2−iλ} e^{−εξ}dξ = ∫_0^∞ h(x) ∫_0^∞ ξ^{−1/2−iλ} e^{−(ε−2πix)ξ}dξ dx = Γ(1/2−iλ) ∫_0^∞ h(x)(ε−2πix)^{−1/2+iλ}dx

(principal branch). Let ε → 0: the left side converges by dominated convergence, the right side because the integrand converges uniformly on the support of h. Since (−2πix)^{−1/2+iλ} = (2πx)^{−1/2+iλ} e^{−(iπ/2)(−1/2+iλ)} and |e^{−(iπ/2)(−1/2+iλ)}| = e^{πλ/2}, we get

 |Uh_−(λ)|² = |Γ(1/2−iλ)|² (2π)^{−1} e^{πλ} |Uh(−λ)|² = (e^{πλ}/(2cosh πλ)) |Uh(−λ)|².

Integrate over λ, use ‖h_−‖ = ‖Uh_−‖ and replace λ by −λ: e^{−πλ}/(2cosh πλ) = 1/(1+e^{2πλ}). ∎

## 2. S1

**Theorem 1.** *Let f ∈ L²(R), C > 4π², a_k, b_k → +∞ and α_f(a_k)+σ_f(b_k) ≤ e^{−C a_k b_k} for all k. Then f = 0.*

This is S1 for α_f+σ_f: if limsup F > 4π², there are C > 4π² and a_k,b_k → ∞ with F(a_k,b_k) ≥ C, that is α_f(a_k)+σ_f(b_k) ≤ e^{−Ca_kb_k}.

*Proof.* Put ε_k := e^{−Ca_kb_k/2}. Choose measurable E_k ⊂ R_−, |E_k| ≤ a_k, with ∫_{R_−\E_k}|f|² ≤ 2ε_k². Let f_k be the function with \hat f_k = \hat f·1_{(−b_k,∞)}. Then ‖f−f_k‖² = σ_f(b_k) ≤ ε_k², ‖f_k‖ ≤ ‖f‖, and

 ∫_{R_−\E_k}|f_k|² ≤ 2·2ε_k² + 2ε_k² = 6ε_k². (2.1)

g_k(t) := e^{2πib_kt}f_k(t) has the Fourier transform \hat f_k(η−b_k), which vanishes for η < 0. So Lemma 1 applies to g_k, and f_k(z) := e^{−2πib_kz}g_k(z) is an analytic extension of f_k to C_+ with |f_k(z)| = e^{2πb_ky}|g_k(z)|.

*Step 1: estimate in C_+.* Fix R > 0 and let |z| < R, y > 0, a_k ≥ 2R. Put δ := ω_z(R_−\E_k) ∈ (0,1). By (1.1), by Jensen's inequality for the probability measures P_zdt/δ on R_−\E_k and P_zdt/(1−δ) on the complement, by P_z ≤ 1/(πy) and by (2.1),

 log|g_k(z)| ≤ (δ/2) log( 6ε_k²/(πyδ) ) + ((1−δ)/2) log( ‖f‖²/(πy(1−δ)) )
 ≤ −(δ/2)Ca_kb_k + (1/2)log 2 + (1/2)log⁺(M/y), M := max(6,‖f‖²)/π, (2.2)

because δ log(1/δ)+(1−δ)log(1/(1−δ)) ≤ log 2. By Lemma 2 and arctan t ≥ t/(1+t²),

 a_kδ ≥ (1/π) a_k y (a_k+x)/((a_k+x)²+y²) ≥ (y/π)(1−η_k), 1−η_k := a_k(a_k−R)/((a_k+R)²+R²) → 1.

So log|f_k(z)| ≤ b_ky(2π − (C/(2π))(1−η_k)) + (1/2)log 2 + (1/2)log⁺(M/y). As C > 4π², there are c > 0 and k_0(R) such that

 |f_k(z)| ≤ 2^{1/2} max(1,(M/y)^{1/2}) e^{−cb_ky} for |z| < R, y > 0, k ≥ k_0(R). (2.3)

*Step 2: back to the real line.* Let p < q, let γ be the half-circle in the closed upper half-plane with diameter [p,q], and R > |p|+|q|+1. For 0 < s < 1, Cauchy's theorem for f_k(·+is) gives ∫_p^q f_k(x+is)dx = −∫_γ f_k(z+is)dz (γ from q to p). Let s → 0: the left side tends to ∫_p^q f_k dx by Lemma 1; by (2.3) the integrand on the right is bounded by C'(Im z)^{−1/2}, which is integrable with respect to arc length on γ. So ∫_p^q f_k dx = −∫_γ f_k(z)dz for k ≥ k_0(R). For k → ∞ the right side tends to 0, by (2.3) and dominated convergence with the same majorant (b_k → ∞). The left side tends to ∫_p^q f dx as ‖f−f_k‖ → 0. So ∫_p^q f dx = 0 for all p < q, and f = 0. ∎

*The second form of S1.* Let h be the complex conjugate of \hat f. Then \hat h is the complex conjugate of f, so α_h(b) = β_f(b) and σ_h(a) = τ_f(a). Theorem 1 for h, with the roles of a_k and b_k exchanged, gives: if C > 4π² and τ_f(a_k)+β_f(b_k) ≤ e^{−Ca_kb_k} with a_k,b_k → ∞, then f = 0. ∎

## 3. S2

For C, A > 0 let O(C,A) := {f ∈ L²(R): τ_f(a)+σ_f(b) < e^{−Cab} for some a,b > A}. For fixed a,b the function f ↦ τ_f(a)+σ_f(b) is continuous on L²(R), so O(C,A) is open.

**Theorem 2.** *If C < 4π², then O(C,A) is dense for every A. More precisely: for every f_0 ∈ L²(R), δ ∈ (0,1) and e > 0 there is B such that for all a,b ≥ B there is f with ‖f−f_0‖ < e, f = 0 on (−∞,−a) and σ_f(b) ≤ e^{−4π²(1−δ)ab}(‖f_0‖+e)².*

*Proof.* We may assume f_0 ∈ C_c^∞(−R,R) (approximate first, with error e/2). Let a > R, b > 0, h(x) := e^{2πibx}f_0(x−a), a smooth function with support in (a−R,a+R) ⊂ (0,∞), and Λ := (1−δ)2πab.

*Claim:* ∫_{−∞}^Λ |Uh(λ)|²dλ ≤ C(δ,f_0)/b for a ≥ max(1,2R/δ), b > 0. (3.1)
We have Uh(λ) = (2π)^{−1/2}∫G(x)e^{iφ(x)}dx, G(x) := f_0(x−a)x^{−1/2}, φ(x) := 2πbx − λ log x. Let λ ≤ Λ, m := 2πb+|λ|/a and |x−a| < R; note a−R ≥ (1−δ/2)a ≥ a/2 and a+R ≤ 2a. If 0 ≤ λ ≤ Λ, then λ/x ≤ 2πb(1−δ)/(1−δ/2) ≤ 2πb(1−δ/2), so φ'(x) = 2πb−λ/x ≥ πδb ≥ (δ/4)m, as |λ|/a ≤ 2πb. If λ < 0, then φ'(x) ≥ 2πb+|λ|/(2a) ≥ m/2. So φ' ≥ (δ/4)m in all cases, and |φ''(x)| = |λ|/x² ≤ 4|λ|/a² ≤ 4m/a. Integrate by parts once:

 |∫Ge^{iφ}| ≤ ∫( |G'|/φ' + |G||φ''|/φ'² )dx ≤ C(δ) m^{−1}∫(|G'|+|G|)dx ≤ C(δ,f_0) a^{−1/2}m^{−1}.

Hence ∫_{−∞}^Λ|Uh|²dλ ≤ C a^{−1}∫_R(2πb+|λ|/a)^{−2}dλ = C/(πb).

Now let h_1 := U^{−1}(1_{(Λ,∞)}Uh) ∈ L²(0,∞), extended by 0, and f(x) := e^{−2πib(x+a)}h_1(x+a). Then f = 0 on (−∞,−a), and since f_0(x) = e^{−2πib(x+a)}h(x+a), ‖f−f_0‖² = ‖h_1−h‖² ≤ C(δ,f_0)/b, which is small for b ≥ B. Moreover |\hat f(ξ)| = |\hat h_1(ξ+b)|, so by Lemma 3

 σ_f(b) = ∫_{−∞}^0|\hat h_1|²dξ = ∫_Λ^∞|Uh(λ)|²(1+e^{2πλ})^{−1}dλ ≤ e^{−2πΛ}‖h‖² = e^{−4π²(1−δ)ab}‖f_0‖². ∎

If C < 4π², take δ with 4π²(1−δ) > C; for large a,b the bound is < e^{−Cab}, so O(C,A) is dense.

**S2.** By Baire's theorem 𝒢 := {f ≠ 0} ∩ ⋂_{j,m≥1} O(4π²−1/j, m) is a dense G_δ. Let f ∈ 𝒢. For all j,m there are a,b > m with τ_f(a)+σ_f(b) < e^{−(4π²−1/j)ab}, so limsup_{a,b→∞}(1/(ab))log(1/(τ_f(a)+σ_f(b))) ≥ 4π². As α_f ≤ τ_f and β_f ≤ σ_f, the limsups in both forms of S1 are at least as large, and by S1 all of them are ≤ 4π². So all three are equal to 4π². If C < C' < 4π², then there are a,b arbitrarily large with e^{Cab}(τ_f(a)+σ_f(b)) ≤ e^{−(C'−C)ab}, so the liminf in S2 is 0. ∎

## 4. S3

Since Σ_k ⊂ (−Kb_k,0), we have (−∞,−Kb_k) ⊂ R_−\Σ_k, so with b_k' := Kb_k → ∞

 α_f(a_k)+σ_f(b_k') ≤ e^{−Ca_kb_k} = e^{−(C/K)a_kb_k'}, C/K > 4π²,

and Theorem 1 gives f = 0. ∎ (The bound |Σ_k| ≤ b_k and K ≥ 1 are not used. For K = 1 and Σ_k = (−b_k,0), S3 is S1.)

## 5. S4

Let C < 4π². By S2 there is f ≠ 0 with liminf_{a,b→∞}e^{Cab}(τ_f(a)+σ_f(b)) = 0. As α_f+β_f ≤ τ_f+σ_f, liminf_{a,b→∞}e^{Cab}(α_f(a)+β_f(b)) = 0. So C does not have the property. ∎ (For C ≤ 0 this is trivial, since α_f(a),β_f(b) → 0.)

S4 says nothing about C ≥ 4π²; whether some C has the property is not decided by S1–S4. S1 decides it only if one of the two exceptional sets is the interval next to 0.
