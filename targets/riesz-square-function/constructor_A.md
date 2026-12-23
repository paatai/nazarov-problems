Curated by Paata Ivanisvili

# The s-Riesz transform for 1 < s < d: an exact identity, square functions, and problems N037, N041, N045, N046, N050, N056

Constructor A. Started Monday 21 December 2026, 20:26 PT; this version (for the hostile audit): 21:45 PT; it was checked internally line by line before it was frozen. Later additions (search record for the literature, LaTeX for the sheets) are in `constructor_A2.md`.

**Status: PROVED for all good pairs (s,d); the good pairs are determined exactly.**
A pair (s,d), 1<s<d, is good if and only if

    (G)     Ψ(s/2) + Ψ((d-s)/2)  <=  Ψ(3/2) + Ψ((d+1)/2),        Ψ = Γ'/Γ.

All s in (1,d) are good if d <= 11; for every d they are good if min(s,d-s) <= 3. For good pairs we prove: the L^2 norm of the s-Riesz transform of a measure is a sum of non-negative square functions (exactly for bounded densities; up to an error CΛ^2μ(R^d) for truncations and general measures with growth Λ); the Mateu–Prat–Verdera
conjecture in the measure form and in the capacity form; the David–Semmes problem; rectifiability of sets of finite H^n measure with bounded Riesz transform; necessity of the Jones energy condition; a criterion of Menger curvature type.
**Not claimed:** anything for pairs that are not good, that is d >= 12 and s_d < s < d - s_d, where 3 < s_d < d/2 is the root of equality in (G) (s_12 = 5.354..., s_13 = 4.584..., s_d decreases to 3).
For these pairs the form used here is not positive (Theorem 2(d)).

What is taken from the earlier notes of the project: the identity, the multiplier and positivity for min(s,d-s) <= 3 (`SKETCH.md`, and independently `catalog/recheck/sweep2_B.md`, Section 0.1).
New in this file: the exact criterion (G) with a short analytic proof, hence all s for d <= 11 without computer; the truncated identity for measures (Proposition 5.2); direct proofs of Theorems 4 and 5(a) (rigidity plus one compactness argument);
the capacity form; the curvature-type criterion.

---

# 1. Claims

**Conventions.** d >= 2 is an integer, 1 < s < d, K(u) = u|u|^{-s-1} for u in R^d \ {0}. "Measure" means non-negative Borel measure on R^d, finite on bounded sets. B(x,r) is the open ball. For a finite measure ν and ε>0 put
R^s_ε ν(x) = ∫_{|x-y|>ε} K(x-y) dν(y). R^s_μ is *bounded on L^2(μ)*, with norm ||R^s_μ||, if ||R^s_ε(fμ)||_{L^2(μ)} <= ||R^s_μ|| ||f||_{L^2(μ)} for all ε>0 and all f in L^2(μ) with bounded support.
μ has *growth Λ* if μ(B(x,r)) <= Λ r^s for all x in R^d, r>0. For points x,y,z: p=|x-y|, q=|x-z|, r=|y-z|. (Y_{lm})_m is an orthonormal basis of the real spherical harmonics of degree l on S = S^{d-1}.
C is a constant that depends only on d and s, unless other arguments are indicated.

**Definition.** For an integer l>=0 and real τ != 0 let

    k_l(τ) = Γ((l+s+iτ)/2) Γ((l-1-iτ)/2) / [ Γ((l+d-s-iτ)/2) Γ((l+d+1+iτ)/2) ].

(s,d) is *good* if Im k_l(τ) > 0 for all l >= 0 and all τ > 0.

**Theorem 1 (which pairs are good).** (s,d) is good if and only if (G) holds. In particular:
(i) (s,d) is good if 1<s<=3 or d-3<=s<d;
(ii) (s,d) is good for all s in (1,d) if d<=11;
(iii) for d>=12 there is exactly one s_d in (3,d/2) with equality in (G), and (s,d) is good iff min(s,d-s) <= s_d; the numbers s_d decrease strictly to 3 as d -> ∞. For integers n, 1<n<d, d>=12, the pair (n,d) is good exactly in the following cases: min(n,d-n)<=3; min(n,d-n)=4 and d<=15; min(n,d-n)=5 and d=12.

**Theorem 2 (identity).** For distinct x,y,z put

    B_x(y,z) = p^{-s-1}(r^{1-s}-q^{1-s}) + q^{-s-1}(r^{1-s}-p^{1-s}) + (s-1)[ K(y-x).K(y-z) + K(z-x).K(z-y) ].

(a) Let dμ = ρ dx with ρ real-valued, ρ in L^1 ∩ L^∞(R^d) (in particular ρ smooth with compact support). Then ∬|B_x| |dμ||dμ| is bounded in x, and

    ∫ |R^s μ|^2 dμ = (1/(2(s-1))) ∫ ( ∬ B_x(y,z) dμ(y) dμ(z) ) dμ(x),      R^s μ = K * μ.

(b) If ρ is real-valued and bounded with compact support, then for every x in R^d

    ∬ B_x dμ dμ = Σ_{l,m} ∫_R b_l(τ) | ∫ |y-x|^{-s-iτ} Y_{lm}((y-x)/|y-x|) dμ(y) |^2 dτ,
    b_l(τ) = c(s,d) τ Im k_l(τ),     c(s,d) = π^{d/2-1} Γ((d+1-s)/2) / Γ((s-1)/2) > 0,

with b_l(0) := lim_{τ->0} b_l(τ); the series converges absolutely, and b_l is even, bounded and continuous.
(c) If (s,d) is good, then b_l(τ)>0 for τ != 0, b_1(0)>0, and b_l(0)=0 for l != 1. Moreover b_l(τ) >= c_l |τ|^{-(d+1-s)} for |τ|>=1; for |τ|<=1: b_1(τ)>=c_1, and for l != 1 b_l(τ)>=c_l τ^2, except if l=0 and equality holds in (G), when b_0(τ)>=c_0 τ^4. Here c_l>0 depends on d,s,l.
(d) If (s,d) is not good, there is a non-negative ρ in C_c^∞(R^d) with ∬ B_0 dμ dμ < 0.

**Theorem 2' (truncated identity for measures; no positivity needed).** Let 1<s<d, let ν be a finite measure with growth Λ, δ>0, and Q_{x,δ}(ν) = ∬_{|x-y|>δ, |x-z|>δ} B_x(y,z) dν(y)dν(z). This integral converges absolutely, and

    | ∫ Q_{x,δ}(ν) dν(x) - 2(s-1) ∫ |R^s_δ ν|^2 dν | <= C Λ^2 ν(R^d).

If (s,d) is good, then Q_{x,δ}(ν) = Σ_{l,m} ∫ b_l(τ) | ∫_{|y-x|>δ} |y-x|^{-s-iτ} Y_{lm}((y-x)/|y-x|) dν(y) |^2 dτ >= 0 for every x and δ.

**Theorem 3 (square functions).** Let (s,d) be good and let μ be a finite measure with growth Λ. Let ψ(u)=φ(|u|)Y(u/|u|), φ in C_c^∞(0,∞), Y a real spherical harmonic of degree l; if l != 1 suppose ∫_0^∞ φ(t)t^{s-1}dt = 0
(and, only in the exceptional case that l=0 and equality holds in (G), also ∫_0^∞ φ(t) t^{s-1} log t dt = 0). Such ψ are called *admissible*. With V^ψ_r μ(x) = r^{-s} ∫ ψ((y-x)/r) dμ(y),

    ∫∫_0^∞ |V^ψ_r μ(x)|^2 (dr/r) dμ(x) <= C(d,s,ψ) ( liminf_{ε->0} ∫ |R^s_ε μ|^2 dμ + Λ^2 μ(R^d) ).

The same holds for ψ(u) = u φ_0(|u|) with φ_0 smooth on [0,∞) and of bounded support.

**Theorem 4 (non-integer s).** Let (s,d) be good and s not an integer. W^μ(x) = ∫_0^∞ (μ(B(x,r))/r^s)^2 dr/r.
(a) If μ is finite with growth Λ, then ∫ W^μ dμ <= C ( liminf_{ε->0} ∫ |R^s_ε μ|^2 dμ + Λ^2 μ(R^d) ).
(b) If μ is non-atomic and R^s_μ is bounded on L^2(μ), then for every cube Q: ∫_Q ∫_0^∞ (μ(Q∩B(x,r))/r^s)^2 (dr/r) dμ(x) <= C ||R^s_μ||^2 μ(Q).
(c) If μ is finite, has growth Λ, H^s(supp μ)<∞ and R^s_μ is bounded on L^2(μ), then μ=0.
(d) If μ is finite and ||R^s μ||_{L^∞(R^d)} <= 1, then ∫ W^μ dμ <= C μ(R^d). Consequently γ_{s,+}(E) <= C C_{2(d-s)/3, 3/2}(E) for every compact E in R^d, where γ_{s,+}(E) = sup{ μ(E) : supp μ ⊂ E, ||R^s μ||_{L^∞(R^d)}<=1 } and
C_{α,p}(E) = sup{ (μ(E)/||I_α*μ||_{p'})^p : supp μ ⊂ E }, I_α(x)=c_{d,α}|x|^{α-d}; and γ_{s,+}(E) <= C sup{ μ(E) : supp μ ⊂ E, W^μ <= 1 on R^d }.

**Theorem 5 (integer s=n).** Let (n,d) be good, 1<n<d an integer.
(a) If μ is n-AD-regular (C_0^{-1}r^n <= μ(B(x,r)) <= C_0 r^n for x in supp μ, 0<r<=diam supp μ) and R^n_μ is bounded on L^2(μ), then μ is uniformly n-rectifiable, with constants that depend only on d, n, the regularity constant and ||R^n_μ||.
(b) If E is H^n-measurable, 0<H^n(E)<∞ and R^n is bounded on L^2(H^n|_E), then E is n-rectifiable.
(c) Let β_{μ,2}(x,r)^2 = inf_L r^{-n} ∫_{B(x,r)} (dist(y,L)/r)^2 dμ(y), L ranging over affine n-planes. If μ is finite with growth Λ, then

    ∫∫_0^∞ β_{μ,2}(x,r)^2 (μ(B(x,r))/r^n) (dr/r) dμ(x) <= C ( liminf_{ε->0} ∫ |R^n_ε μ|^2 dμ + Λ^2 μ(R^d) ).

If μ is non-atomic and R^n_μ is bounded on L^2(μ), then for every cube Q: ∫_Q ∫_0^∞ β_{μ|Q,2}(x,r)^2 (μ(Q∩B(x,r))/r^n) (dr/r) dμ(x) <= C ||R^n_μ||^2 μ(Q). By Girela-Sarrión's theorem this condition, together with growth, is also sufficient.

**Theorem 6 (criterion of Menger curvature type).** Let (s,d) be good, s integer or not, and let μ be non-atomic. Then R^s_μ is bounded on L^2(μ) if and only if there is a constant C_1 with
(i) μ(B(x,r)) <= C_1 r^s for all x, r, and (ii) sup_{δ>0} ∫_Q Q_{x,δ}(μ|_Q) dμ(x) <= C_1 μ(Q) for every cube Q.
All the numbers Q_{x,δ}(μ|_Q) are non-negative (Theorem 2').

**Corollary 7 (N056).** Let (s,d) be good and s not an integer. If all s-dimensional CZOs with homogeneous odd kernels are bounded on L^2(μ), μ non-atomic, then the Wolff energy condition of Theorem 4(b) holds.

---

# 2. Claim ledger

| Claim | Tag | Uses from the literature |
|---|---|---|
| Theorem 1 | [proved] | series for Ψ only |
| Theorem 2, 2' | [proved] | Hecke's identity, Funk–Hecke formula, Stirling |
| Theorem 3 | [proved] | nothing |
| Theorem 4(a),(b),(c) | [proved], self-contained | density theorem [Mat95, 6.9] in (c) |
| Theorem 4(d) | [proved] | Wolff's inequality [AH96, 4.5.4] for the capacity C_{α,p} |
| Theorem 5(a) | [proved] | David–Semmes: BWGL implies uniform rectifiability |
| Theorem 5(c), necessity | [proved] | Jaye–Nazarov–Tolsa 2018, Theorem 3.2 |
| Theorem 5(c), sufficiency | [known] | Girela-Sarrión 2019 |
| Theorem 5(b) | [proved] | 5(c) and Azzam–Tolsa 2015, Theorem 7.1 (stated there with a sketch of proof, see 8.3) |
| Theorem 6 | [proved] | non-homogeneous T1 theorem of Nazarov–Treil–Volberg |
| Corollary 7 | [proved] | Theorem 4 |
| numerical checks of Theorems 1, 2, 2' | [numerical] | `code_A/` |

---

# 3. Proof of Theorem 1

**3.1. Notation.** Fix τ>0, η=τ/2. log Γ is analytic in C \ (-∞,0] and real on (0,∞). For a in R put

    A(a) = A_η(a) = Im log Γ(a+iη),      T(a) = T_η(a) = arg(a+iη) in (0,π).

From log Γ(z+1) = log Γ(z) + Log z in the upper half-plane: A(a+1) = A(a)+T(a). From Ψ(z) = -γ + Σ_{n>=0} (1/(n+1) - 1/(n+z)):

    (3.1)    A'(a) = Im Ψ(a+iη) = Σ_{n>=0} η/((a+n)^2+η^2) > 0      for all real a.

Since Γ has conjugate values at conjugate points, a continuous argument of k_l(τ) is

    (3.2)    θ_l(τ) = A((l+s)/2) + A((l+d-s)/2) - A((l-1)/2) - A((l+d+1)/2).

θ_l is symmetric under s <-> d-s.

**3.2. θ_l(τ) > 0 for all l>=0, τ>0.** Put a=(l-1)/2 >= -1/2, M=(s+1)/2 > 1, N=(d-s+1)/2 > 0. The four arguments in (3.2) are a+M, a+N, a, a+M+N. So θ_l = ∫_a^{a+N} [A'(u)-A'(u+M)] du. For u>a and n>=0 let v=u+n > -1/2.
Then v+M > v, and v+M > -v because -2v<1<M. So v^2<(v+M)^2, and by (3.1) every term of the series for A'(u)-A'(u+M) is positive. Hence θ_l>0.

**3.3. A formula for π-θ_l.** Since A(a) = A(a+2)-T(a)-T(a+1),

    (3.3)    π - θ_l(τ) = [ π - T((l-1)/2) - T((l+1)/2) ] + E_l(η),
             E_l(η) = A((l+3)/2) + A((l+d+1)/2) - A((l+s)/2) - A((l+d-s)/2).

The bracket is 0 for l=0, because arg(-1/2+iη) = π - arg(1/2+iη). For l>=1 it is positive, because T((l-1)/2)<=π/2 and T((l+1)/2)<π/2.

**3.4. Lemma.** Let c>=0, η>0. The function ρ(u) = A_η'(u+c)/Ψ'(u) is strictly increasing on (0,∞).
Proof. Ψ'(u) = Σ_n (u+n)^{-2}. By (3.1), ρ(u) = η Σ_n w_n(u) g(u+n) / Σ_n w_n(u) with w_n(u)=(u+n)^{-2} and g(v) = v^2/((v+c)^2+η^2). Since 1/g(v) = (1+c/v)^2+η^2/v^2, g is strictly increasing on (0,∞).
Let 0<u<u'. Then w_n(u') = w_n(u) L_n with L_n = ((u+n)/(u'+n))^2 increasing in n. Hence, with w_n=w_n(u) and G_n=g(u+n) (increasing in n), by Chebyshev's inequality

    ρ(u')/η > Σ w_n L_n G_n / Σ w_n L_n >= Σ w_n G_n / Σ w_n = ρ(u)/η.     QED

**3.5. (G) implies E_l(η)>0 for all l>=0, η>0.** Let σ=min(s,d-s) and c=l/2, so E_l = A(3/2+c)+A((d+1)/2+c)-A(σ/2+c)-A((d-σ)/2+c).
*Case σ<=3.* A is strictly increasing, 3/2>=σ/2 and (d+1)/2>(d-σ)/2. So E_l>0. (Also Ψ is increasing on (0,∞), so (G) holds automatically.)
*Case σ>3.* Then 3/2 < σ/2 <= (d-σ)/2 < (d+1)/2. By Lemma 3.4 and (G), that is ∫_{3/2}^{σ/2} Ψ' <= ∫_{(d-σ)/2}^{(d+1)/2} Ψ',

    ∫_{3/2}^{σ/2} A'(u+c)du <= ρ(σ/2) ∫_{3/2}^{σ/2} Ψ'(u)du <= ρ((d-σ)/2) ∫_{(d-σ)/2}^{(d+1)/2} Ψ'(u)du < ∫_{(d-σ)/2}^{(d+1)/2} A'(u+c)du.

The left side is A(σ/2+c)-A(3/2+c), the right side A((d+1)/2+c)-A((d-σ)/2+c). So E_l>0. QED

By 3.2, 3.3 and 3.5, (G) implies 0<θ_l(τ)<π for all l>=0, τ>0, so (s,d) is good.

**3.6. Necessity of (G).** As η->0, A_η(a)/η -> Ψ(a) for a>0. If (G) fails, then E_0(η)/η -> Ψ(3/2)+Ψ((d+1)/2)-Ψ(s/2)-Ψ((d-s)/2) < 0. By (3.3), θ_0(τ)=π-E_0(τ/2) lies in (π,2π) for small τ>0, and Im k_0(τ)<0.
So (s,d) is not good. This proves the first statement of Theorem 1.

**3.7. The special cases.** (i) was shown in 3.5.
(ii) Ψ is strictly concave on (0,∞), so s -> Ψ(s/2)+Ψ((d-s)/2) is largest at s=d/2. So it is enough that g(d) := Ψ(3/2)+Ψ((d+1)/2)-2Ψ(d/4) >= 0. For real d>0, g'(d) = [Ψ'((d+1)/2)-Ψ'(d/4)]/2 < 0, since Ψ' is decreasing.
So it is enough that g(11)>0. With Ψ(3/2)=2-γ-2log 2, Ψ(6)=137/60-γ, Ψ(3/4)=-γ+π/2-3log 2 and Ψ(11/4)=Ψ(3/4)+4/3+4/7,

    g(11) = 4 log 2 - π + 2 + 137/60 - 80/21 = 4 log 2 - π + 199/420 > 2.772 - 3.142 + 0.473 > 0.

(The value is 0.1048...)
(iii) g(12) = Ψ(3/2)+Ψ(13/2)-2Ψ(3) = 13016/3465 - 1 - 4 log 2 < 3.7565-1-2.7725 < 0, so g(d)<0 for d>=12. For fixed d>=12, D(s) = Ψ(s/2)+Ψ((d-s)/2)-Ψ(3/2)-Ψ((d+1)/2) is strictly increasing on (0,d/2] (strict concavity and symmetry), D(3)<0 and D(d/2)=-g(d)>0.
So there is exactly one zero s_d in (3,d/2). For fixed s, D increases with d because Ψ' decreases; so s_{d+1}<s_d. For fixed s>3, Ψ((d+1)/2)-Ψ((d-s)/2) -> 0 as d->∞, so D(s)>0 for large d; hence s_d->3.
Integers, by the values of Ψ at integers and half-integers: for n=4 condition (G) reads 2log 2-1 <= Ψ((d+1)/2)-Ψ((d-4)/2). The right side is 363/140+2log 2-1126/315 = 0.4045... for d=15 and 0.3739... for d=16, the left side is 0.3862...;
so n=4 is good exactly for d<=15. For n=5: 2/3 <= Ψ((d+1)/2)-Ψ((d-5)/2); the right side is 2(1/7+1/9+1/11)=0.6897... for d=12 and 1/4+1/5+1/6=0.6166... for d=13. For n=6, d=12 (G) fails, since g(12)<0; then s_12<6, and s_d<6 for d>12. QED

Remark 3.8. The value l=0, τ->0 is critical: 3.4–3.5 show that the condition at τ=0 for l=0 implies everything for all τ and l.

---

# 4. Proof of Theorem 2

**4.1. (a).** Let J = sup_x ∫ |x-y|^{-s}|ρ(y)|dy <= C(||ρ||_∞+||ρ||_1) < ∞ (s<d). By the mean value theorem and |r-q|<=p, |r^{1-s}-q^{1-s}| <= (s-1) p (r^{-s}+q^{-s}). So

    |B_x(y,z)| <= 2(s-1) [ p^{-s}r^{-s} + q^{-s}r^{-s} + p^{-s}q^{-s} ],

and ∬|B_x||ρ(y)ρ(z)|dydz <= 6(s-1)J^2 for every x. Hence the triple integral of |B_x| converges, and also those of its separate terms p^{-s-1}(r^{1-s}-q^{1-s}), etc.
The function p^{-s-1}(r^{1-s}-q^{1-s}) changes its sign if x and y are exchanged (p is unchanged, q and r are exchanged). So its integral against dμ(x)dμ(y)dμ(z) is 0. In the same way the integral of q^{-s-1}(r^{1-s}-p^{1-s}) is 0 (exchange x and z).
By Fubini, ∭ K(y-x).K(y-z) dμdμdμ = ∫ |R^sμ(y)|^2 dμ(y), and the same for the last term. So ∫∬B_x dμdμdμ = 2(s-1)∫|R^sμ|^2dμ. QED (a)

**4.2. The kernel on the cylinder.** Let x=0 (translation), y=e^t ω, z=e^{t'} ω', ω,ω' in S. B_0 is homogeneous of degree -2s and rotation invariant, so B_0(y,z) = (|y||z|)^{-s} β(t-t', ω.ω'). Taking pq=1, p=e^{t/2}, q=e^{-t/2}, one finds with r_1^2 = 2cosh t - 2c = 4 sinh^2(t/2)+2-2c

    (4.1)   β(t,c) = (s+1) cosh((s+1)t/2) r_1^{1-s} - 2(s-1) sinh t sinh((s+1)t/2) r_1^{-1-s} - 2 cosh t.

(Indeed K(y-x).K(y-z) = (p^2+r^2-q^2)/(2p^{s+1}r^{s+1}), K(z-x).K(z-y)=(q^2+r^2-p^2)/(2q^{s+1}r^{s+1}), and p^2-q^2=2 sinh t, p^{-s-1}-q^{-s-1} = -2 sinh((s+1)t/2).) β is even in t. Bounds:

    (4.2)   |β(t,c)| <= C r_1^{1-s} for |t|<=1,       |β(t,c)| <= C e^{-|t|} for |t|>=1.

*Proof.* |t|<=1: r_1 is bounded and |sinh t sinh((s+1)t/2)| <= C t^2 <= C r_1^2. For t>=1 let h=e^{-t}<=1/e; r_1^2 = e^t(1-2ch+h^2) with 1-2ch+h^2 >= (1-1/e)^2, so r_1^{1-s} = e^{(1-s)t/2}(1+(s-1)ch+O(h^2)), r_1^{-1-s} = e^{-(1+s)t/2}(1+(s+1)ch+O(h^2)).
Also cosh((s+1)t/2) = (1/2)e^{(s+1)t/2}(1+O(h^2)) and sinh t sinh((s+1)t/2) = (1/4)e^{(s+3)t/2}(1+O(h^2)), because s+1>2. So β = e^t{ (s+1)/2 - (s-1)/2 - 1 + ch[(s+1)(s-1)/2-(s-1)(s+1)/2] + O(h^2) } = O(e^{-t}). QED

On R×S with the measure dt dσ, r_1^2 = 4 sinh^2(t/2)+|ω-ω'|^2 is comparable to the squared distance for |t|<=1, and s-1<d. So

    (4.3)   sup_ω ∫∫ |β(t,ω.ω')| dt dσ(ω') < ∞.

**4.3. Diagonalization.** Let ρ be bounded with compact support and H(t,ω)=e^{(d-s)t}ρ(e^tω). As d-s>0, H is in L^1∩L^2(R×S). With dy = e^{dt}dt dσ, ∬B_0dμdμ = ∬∬ β(t-t',ω.ω')H(t,ω)H(t',ω') dt dσ dt' dσ'. By (4.3) and Schur's test this is a bounded bilinear form on L^2(R×S).
Expand H=Σ h_{lm}(t)Y_{lm}(ω) in L^2. By the Funk–Hecke formula ∫β(t,ω.ω')Y_{lm}(ω')dσ(ω') = β_l(t)Y_{lm}(ω) for t != 0, with |β_l(t)| <= ∫|β(t,ω.ω')|dσ(ω'), β_l real and even, β_l in L^1(R). By Plancherel on R

    (4.4)   ∬ B_0 dμdμ = Σ_{l,m} (1/2π) ∫ β^_l(τ) |h^_{lm}(τ)|^2 dτ,     β^_l(τ)=∫β_l(t)e^{-iτt}dt,

absolutely convergent since |β^_l| is bounded uniformly in l and Σ||h_{lm}||_2^2=||H||_2^2. Here h^_{lm}(τ)=∫e^{-iτt}h_{lm}(t)dt = ∫|y|^{-s-iτ}Y_{lm}(y/|y|)dμ(y). It remains to show

    (4.5)   β^_l(τ) = 2C_1 τ Im k_l(τ),     C_1 = π^{d/2}Γ((d+1-s)/2)/Γ((s-1)/2);

then b_l = β^_l/(2π) = (C_1/π) τ Im k_l(τ), as stated in (b).

**4.4. The half kernel.** Since ∇|u|^{1-s} = (1-s)u|u|^{-s-1}, (s-1)K(y).K(y-z) = -|y|^{-s-1} y.∇_y|y-z|^{1-s}. So B_0(y,z)=A(y,z)+A(z,y) with

    A(y,z) = |y|^{-s-1}[ (1-y.∇_y)|y-z|^{1-s} - |z|^{1-s} ] = (|y||z|)^{-s} α(log(|y|/|z|), cos∠(y,z)),
    α(t,c) = e^{-t}[ (1-y.∇_y)|y-z|^{1-s} - 1 ]   at |z|=1, |y|=e^t.

*Bounds.* For |t|<=1, |α| <= C(1+|y-z|^{-s}), which is integrable on [-1,1]×S since s<d. For t<=-1, |y|<=1/e: the function (1-y.∇_y)|y-z|^{1-s}-1 of y is smooth in |y|<=1/e, it vanishes at y=0, and its linear part at 0 vanishes, because 1-y.∇_y annihilates linear functions. So |α|<=Ce^{t}.
For t>=1, |(1-y.∇_y)|y-z|^{1-s}| <= C|y|^{1-s}, so |α|<=Ce^{-t}. Let α_l be the Funk–Hecke coefficients of α. Then β_l(t)=α_l(t)+α_l(-t), and with

    Λ_l(ζ) = ∫_R α_l(t)e^{-ζt}dt,      analytic in |Re ζ|<1,

β^_l(τ) = Λ_l(iτ)+Λ_l(-iτ) = 2 Re Λ_l(iτ), as α_l is real. So (4.5) follows from

    (4.6)   Λ_l(ζ) = -ζ C_1 K_l(ζ)  for |Re ζ|<1,     K_l(ζ) = Γ((l+s+ζ)/2)Γ((l-1-ζ)/2)/[Γ((l+d-s-ζ)/2)Γ((l+d+1+ζ)/2)],

because K_l(iτ)=k_l(τ) and 2Re(-iτC_1k_l)=2C_1τ Im k_l. (At ζ=0 the right side of (4.6) means its limit; see 4.6.)

**4.5. The classical formula.** *For -s<Re ζ<-1 and b=d-s-ζ, y != 0,*

    (4.7)   ∫ |y-z|^{1-s}|z|^{-b}Y_l(z/|z|)dz = C_1 K_l(ζ)|y|^{1+ζ}Y_l(y/|y|),

*absolutely convergent* (at z=0: Re b<d; at ∞: Re b>d+1-s; at z=y: s-1<d).
*Proof.* Let 𝓕f(ξ)=f^(ξ)=∫f(x)e^{-2πix.ξ}dx. For 0<Re a<d and Schwartz functions G,

    (4.8)   ∫ |x|^{a-d}Y_l(x/|x|) G^(x)dx = γ_l(a) ∫ |ξ|^{-a}Y_l(ξ/|ξ|)G(ξ)dξ,    γ_l(a)=(-i)^l π^{d/2-a}Γ((l+a)/2)/Γ((l+d-a)/2):

by Hecke's identity, ∫e^{-πu|x|^2}P(x)G^(x)dx = (-i)^l u^{-d/2-l}∫e^{-π|ξ|^2/u}P(ξ)G(ξ)dξ for P(x)=|x|^lY_l(x/|x|), u>0; multiply by u^{(l+d-a)/2-1} and integrate over u in (0,∞).
Let a_1=d+1-s, a_2=d-b=s+ζ; then Re a_1, Re a_2, Re(a_1+a_2) are in (0,d). By homogeneity and rotation invariance (Funk–Hecke) the left side of (4.7) is κ|y|^{a_1+a_2-d}Y_l(y/|y|) with a constant κ. Let G in C_c^∞(R^d\{0}).
Then |.|^{a_1-d} * G^ = 𝓕(G_1) with G_1=γ_0(a_1)|ξ|^{-a_1}G in C_c^∞(R^d\{0}). By (4.8) used three times,

    κ γ_l(a_1+a_2)∫|ξ|^{-a_1-a_2}Y_lG = ∫(left side of (4.7))G^dy = ∫|z|^{a_2-d}Y_l 𝓕(G_1)dz = γ_l(a_2)γ_0(a_1)∫|ξ|^{-a_1-a_2}Y_lG.

So κ=γ_0(a_1)γ_l(a_2)/γ_l(a_1+a_2), and inserting γ gives κ=C_1K_l(ζ). QED

The distributional gradient of |u|^{1-s} is the locally integrable function (1-s)u|u|^{-s-1}; so y.∇_y may be applied to (4.7) under the integral sign for y != 0 (both sides are continuous there). As y.∇ multiplies |y|^{1+ζ}Y_l by 1+ζ, we get for -s<Re ζ<-1

    (4.9)   ∫ |y|^{-s-1}(1-y.∇_y)|y-z|^{1-s} |z|^{-b}Y_l(z/|z|)dz = -ζC_1K_l(ζ)|y|^{-s+ζ}Y_l(y/|y|).

Let α^0(t,c)=α(t,c)+e^{-t}; this is the kernel α without the subtraction of |z|^{1-s}. Then |α^0|<=Ce^{-st} for t>=1 and |α^0|<=Ce^{-t} for t<=-1. Its Funk–Hecke coefficients are α^0_l=α_l for l>=1 and α^0_0=α_0+|S|e^{-t}. In polar coordinates (4.9) says

    (4.10)  ∫_R α^0_l(t)e^{-ζt}dt = -ζC_1K_l(ζ)     for -s<Re ζ<-1.

**4.6. Continuation to the imaginary axis.** *l>=1.* α^0_l=α_l is O(e^{-st}) for t->+∞ and O(e^{t}) for t->-∞. So the left side of (4.10) is analytic in -s<Re ζ<1. The right side is analytic there too: the poles of Γ((l+s+ζ)/2) are at ζ=-l-s-2j;
the poles of Γ((l-1-ζ)/2) are at ζ=l-1+2j, j>=0, and only ζ=0 (for l=1) lies in the strip; it is cancelled by the factor ζ (-ζΓ(-ζ/2)=2Γ(1-ζ/2)). By uniqueness of analytic continuation (4.10) holds for -s<Re ζ<1. This is (4.6).
*l=0.* For -s<Re ζ<-1

    ∫_R α^0_0(t)e^{-ζt}dt = ∫_{-∞}^0 α_0(t)e^{-ζt}dt - |S|/(1+ζ) + ∫_0^∞ α^0_0(t)e^{-ζt}dt.

The first integral is analytic for Re ζ<1, the last one for Re ζ>-s. So the right side is meromorphic in -s<Re ζ<1 and equals -ζC_1K_0(ζ) there. For -1<Re ζ<1 we have |S|/(1+ζ)=∫_0^∞|S|e^{-t}e^{-ζt}dt, and the right side is
∫_{-∞}^0 α_0e^{-ζt}dt+∫_0^∞(α^0_0-|S|e^{-t})e^{-ζt}dt = Λ_0(ζ). This is (4.6) for l=0. So (4.5) and (b) are proved. b_l is even because k_l(-τ) is the conjugate of k_l(τ).

**4.7. (c).** Let (s,d) be good. b_l(τ)=c(s,d)τ|k_l(τ)| sin θ_l(τ)>0 for τ>0. For l != 1, k_l(τ) has a finite limit at 0, so b_l(0)=0. For l=1, by 4.6, b_1(0) = (2C_1/π)Γ((1+s)/2)/[Γ((1+d-s)/2)Γ((d+2)/2)] > 0.
*Large τ.* From log Γ(a+z)=(a+z-1/2)Log z-z+(1/2)log 2π+B_2(a)/(2z)+O(|z|^{-2}), B_2(a)=a^2-a+1/6, at z=iη: |k_l(τ)|η^{d+1-s}->1. In θ_l the terms linear in a cancel, and with a,M,N from 3.2
θ_l = (1/(2η))[B_2(a+M+N)+B_2(a)-B_2(a+M)-B_2(a+N)]+O(η^{-2}) = MN/η+O(η^{-2}). So b_l(τ)|τ|^{d+1-s} tends to a positive limit. By continuity and positivity on compact subsets of R\{0} the first bound of (c) follows.
*Small τ.* l=1: b_1(0)>0 and continuity. l>=2: k_l(0)>0 and θ_l(τ)/η -> Ψ(a+M)+Ψ(a+N)-Ψ(a)-Ψ(a+M+N) = ∫_a^{a+N}[Ψ'(u)-Ψ'(u+M)]du>0 (a=(l-1)/2>0). So b_l(τ)/τ^2 has a positive limit.
l=0: Im k_0=|k_0| sin E_0(η), |k_0(0)|>0. If (G) is strict, E_0(η)/η has a positive limit, so b_0(τ)/τ^2 has a positive limit. If equality holds in (G) (then σ>3), use A_η'(u)=η(Ψ'(u)-η^2Ψ'''(u)/6+O(η^4)):
E_0(η)/η^3 -> (1/6)[∫_{3/2}^{σ/2}Ψ'''-∫_{(d-σ)/2}^{(d+1)/2}Ψ''']. As in Lemma 3.4, now with the strictly decreasing function g(v)=v^{-2}, Ψ'''/Ψ' = 6Σw_n(u)g(u+n)/Σw_n(u) is strictly decreasing. Together with ∫_{3/2}^{σ/2}Ψ'=∫_{(d-σ)/2}^{(d+1)/2}Ψ' this shows that the limit is positive. QED (c)

**4.8. (d).** If (s,d) is not good, then (G) fails (3.5), and b_0(τ_0)<0 for some τ_0>0 (3.6). Let 0<=χ in C_c^∞(R), χ not 0, and ρ(u)=|u|^{s-d}(1+cos(τ_0 log|u|))χ(ε log|u|), extended by 0. Then ρ>=0, ρ in C_c^∞(R^d\{0}), and only h_{00}(t)=|S|^{1/2}(1+cos τ_0t)χ(εt) is not 0.
h^_{00} is a sum of three bumps of width ε at 0, τ_0, -τ_0 with amplitudes 1:1/2:1/2. Hence ε∫b_0|h^_{00}|^2dτ -> |S| ||χ^||_2^2 [b_0(0)+b_0(τ_0)/4+b_0(-τ_0)/4] = |S| ||χ^||_2^2 b_0(τ_0)/2 < 0 as ε->0. By (b), ∬B_0dμdμ<0 for small ε. QED

**4.9. Lemma (all bounded integrable densities).** *Let (s,d) be good, ρ in L^1∩L^∞ real, dμ=ρdx. Then for every x: ∬B_xdμdμ = Σ_{l,m}∫b_l(τ)|M_{lm}(τ)|^2dτ, M_{lm}(τ)=∫|y-x|^{-s-iτ}Y_{lm}((y-x)/|y-x|)dμ(y).*
Proof. Let M^R_{lm} belong to ρ1_{B(x,R)}. M^R_{lm}(τ)->M_{lm}(τ) as R->∞ for each τ, because |y-x|^{-s} is integrable against |ρ|. By (b), Σ∫b_l|M^R_{lm}|^2dτ is the form for ρ1_{B(x,R)}, which converges to ∬B_xdμdμ by dominated convergence (4.1).
Also by (b), Σ∫b_l|M^R_{lm}-M^{R'}_{lm}|^2dτ is the form for ρ1_{B(x,R)}-ρ1_{B(x,R')}, which tends to 0 as R,R'->∞. So (M^R_{lm}) is a Cauchy family in the Hilbert space ⊕L^2(b_ldτ) (b_l>=0), and its limit there is the pointwise limit (M_{lm}). QED

**4.10. Remark (codimension one; not used).** For s=d-1>1: k_l(τ)=4/[(l-1-iτ)(l+d-1+iτ)] and b_l(τ)=4dc(s,d)τ^2/[((l-1)^2+τ^2)((l+d-1)^2+τ^2)]. With U=|.|^{2-d}*μ, so ΔU=-(d-2)|S|μ, the identity takes the form

    ∫|R^{d-1}μ|^2dμ = d/((d-2)^2|S|) ∫dμ(x)∫_{R^d}[(X-x).∇U(X)-U(X)+U(x)]^2|X-x|^{-d-2}dX;

this is the integrated Weiss monotonicity formula. (By 4.4, ∬B_xdμdμ=2∫|X-x|^{-d}[V-(X-x).∇V]dμ(X), V=U-U(x). Put V=ϱf, ϱ=|X-x|=e^t: V-(X-x).∇V=-ϱf_t and ΔV=ϱ^{-1}[f_tt+df_t+(d-1)f+Δ_Sf]; only the term df_t^2 survives the integration over R×S: the boundary terms of (d-1)ff_t and f_tΔ_Sf at t->-∞, where f->ω.∇U(x), cancel, because ω.∇U(x) is a spherical harmonic of degree 1. Here ρ is bounded with compact support.)

---

# 5. Measures with growth: proofs of Theorems 2' and 3

**5.1. Elementary estimates.** Let ν have growth Λ. Then ν(closed ball of radius r)<=Λr^s, ν has no atoms, and for κ>0, by dyadic annuli,

    (5.1)   ∫_{|x-y|>r}|x-y|^{-s-κ}dν(y) <= C_κΛr^{-κ},      ∫_{|x-y|<=r}|x-y|^{-s+κ}dν(y) <= C_κΛr^{κ}.

From (4.2), as B_x(y,z)=(pq)^{-s}β(log(p/q),c) and r_1=r/(pq)^{1/2}:

    (5.2)   |B_x(y,z)| <= Cp^{-s-1}r^{1-s} if 1/e<=p/q<=e,      |B_x(y,z)| <= C(pq)^{-s}min(p/q,q/p) otherwise.

Hence, by (5.1) with κ=1 on each of the regions q<p/e, p/e<=q<=ep, q>ep,

    (5.3)   ∫|B_x(y,z)|dν(z) <= CΛ|x-y|^{-s}.

So Q_{x,δ}(ν) converges absolutely for finite ν: |Q_{x,δ}(ν)|<=CΛδ^{-s}ν(R^d).

**5.2. Proposition (first part of Theorem 2').** Let U={p>δ,q>δ,r>δ} and E={p>δ,q>δ,r<=δ} (sets of triples). U is invariant under permutations of x,y,z, and on U all separate terms of B_x are bounded. The antisymmetry argument of 4.1 on U gives
∭_U B_xdν^3 = (s-1)∭_U[K(y-x).K(y-z)+K(z-x).K(z-y)]dν^3 = 2(s-1)∭_U K(x-y).K(x-z)dν^3. Since ∫|R^s_δν|^2dν=∭_{p>δ,q>δ}K(x-y).K(x-z)dν^3,

    ∫Q_{x,δ}(ν)dν(x) - 2(s-1)∫|R^s_δν|^2dν = ∭_E B_xdν^3 - 2(s-1)∭_E K(x-y).K(x-z)dν^3.

On E, |p-q|<=r<=δ<min(p,q), so 1/2<=p/q<=2. By (5.2) and (5.1),
∭_E|B_x|dν^3 <= C∫∫_{p>δ}p^{-s-1}(∫_{r<=δ}r^{1-s}dν(z))dν(y)dν(x) <= C(Λδ)(Λδ^{-1})ν(R^d).
Also ∭_E|K(x-y)||K(x-z)|dν^3 <= 2^s∫∫_{p>δ}p^{-2s}ν({z:|y-z|<=δ})dν(y)dν(x) <= C(Λδ^s)(Λδ^{-s})ν(R^d). QED

**5.3. Proposition (second part of Theorem 2').** Let (s,d) be good, ν finite with growth Λ, x in R^d, δ>0, and let ν' be the restriction of ν to {|y-x|>δ}. Let φ_ε be a standard mollifier supported in B(0,ε), 0<ε<δ/2, and ν_ε=ν'*φ_ε, a measure with a density in L^1∩L^∞ and with support in {|y-x|>=δ/2}.
*Claim:* ∬B_xdν_εdν_ε -> ∬B_xdν'dν' = Q_{x,δ}(ν) as ε->0.
Proof. ∬B_xdν_εdν_ε=∬B_x^εdν'dν', where B_x^ε is the average of B_x(y+v,z+w) with weight φ_ε(v)φ_ε(w). For y != z in {|.-x|>δ}, B_x is continuous at (y,z), so B_x^ε(y,z)->B_x(y,z). The diagonal is a null set of ν'×ν' (no atoms).
Domination: by (5.2), |B_x(y,z)|<=C(δ)(1+|y-z|^{1-s}) for |y-x|,|z-x|>=δ/2; and the average of |y-z+v-w|^{1-s} is <=C|y-z|^{1-s}, uniformly in ε (clear if |y-z|>=4ε; if |y-z|<4ε it is <=Cε^{-d}∫_{|u|<=6ε}|u|^{1-s}du=Cε^{1-s}<=C|y-z|^{1-s}). Finally ∬|y-z|^{1-s}dν'dν'<∞ by (5.1). QED (Claim)
The same proof gives ∬B_xdν_εdν_ε' -> Q_{x,δ}(ν) as ε,ε'->0; so ∬B_xd(ν_ε-ν_ε')d(ν_ε-ν_ε')->0. For fixed τ, ∫|y-x|^{-s-iτ}Y_{lm}dν_ε -> ∫|y-x|^{-s-iτ}Y_{lm}dν', since the integrand is bounded and continuous on {|y-x|>=δ/2} and ν_ε->ν' weakly with convergence of the total mass.
By Lemma 4.9 for ν_ε and for ν_ε-ν_ε', and by the Cauchy argument in the proof of that lemma,

    (5.4)   Q_{x,δ}(ν) = Σ_{l,m}∫b_l(τ)|∫_{|y-x|>δ}|y-x|^{-s-iτ}Y_{lm}((y-x)/|y-x|)dν(y)|^2dτ >= 0.    QED

**5.4. Proof of Theorem 3.** Let ψ=φ(|u|)Y(u/|u|) be admissible, or ψ(u)=uφ_0(|u|) (then argue for each component; l=1, φ(t)=tφ_0(t)). Put κ(w)=e^{-sw}φ(e^{-w}), w in R. κ is in L^1∩L^2, and

    κ^(τ) = ∫κ(w)e^{-iτw}dw = ∫_0^∞φ(t)t^{s+iτ}dt/t =: φ~(τ).

φ~ decreases faster than any power of τ (integrate by parts; for φ=tφ_0 no boundary terms occur, as s+1>0). If l != 1, φ~(0)=∫φt^{s-1}dt=0, so |φ~(τ)|<=C|τ| for |τ|<=1; in the exceptional case of l=0 also the derivative of φ~ at 0 vanishes, and |φ~(τ)|<=Cτ^2.
By Theorem 2(c), therefore, |φ~(τ)|^2<=C(ψ)b_l(τ) for all τ in R.
Let ν be finite with growth Λ, x, δ and ν' as in 5.3. Let N_Y be the finite signed measure on R that is the image of |y-x|^{-s}Y((y-x)/|y-x|)dν'(y) under y -> log|y-x|. With r=e^v

    V^ψ_rν'(x) = e^{-sv}∫φ(|y-x|e^{-v})Y dν'(y) = ∫κ(v-t)dN_Y(t) = (κ*N_Y)(v).

By Plancherel and (5.4), for every x,

    (5.5)   ∫_0^∞|V^ψ_rν'(x)|^2dr/r = (1/2π)∫|φ~(τ)|^2|∫|y-x|^{-s-iτ}Ydν'(y)|^2dτ <= C(ψ)Q_{x,δ}(ν).

If φ has support in [a,b] with a>0, then V^ψ_rν'(x)=V^ψ_rν(x) for r>=δ/a. If ψ=uφ_0(|u|), then |V^ψ_rν'(x)-V^ψ_rν(x)|<=Cr^{-s}(δ/r)ν({|y-x|<=δ})<=CΛ(δ/r)^{s+1}, and the square of this has integral <=CΛ^2 over r>=δ with respect to dr/r.
So in both cases, integrating (5.5) and using 5.2, for every δ>0, with C'=1/a in the first case and C'=1 in the second one,

    (5.6)   ∫∫_{C'δ}^∞|V^ψ_rν(x)|^2(dr/r)dν(x) <= C(ψ)∫Q_{x,δ}(ν)dν(x)+C(ψ)Λ^2ν(R^d) <= C(ψ)(∫|R^s_δν|^2dν+Λ^2ν(R^d)).

Take δ along a sequence that realizes the liminf and use monotone convergence. QED

**5.5. Remark (the same by mollification).** With μ_ε=μ*φ_ε one has, for *every* x in R^d,

    (5.7)   |R^sμ_ε(x)-R^s_εμ(x)| <= CΛ,      |R^sμ_ε(x-v)-R^sμ_ε(x)| <= CΛ  if |v|<=ε,

since K*φ_ε is bounded by Cε^{-s} on B(0,2ε), differs from K by at most Cε|u|^{-s-1} for |u|>=2ε, and |∇(K*φ_ε)(u)|<=C(ε+|u|)^{-s-1}. So ∫|R^sμ_ε|^2dμ_ε<=2∫|R^s_εμ|^2dμ+CΛ^2μ(R^d). Apply Theorem 2(a), Lemma 4.9 and (5.5) with δ=0 to μ_ε (∫|y-x|^{-s}dμ_ε(y)<∞); V^ψ_rμ_ε=(V^ψ_rμ)*φ_ε -> V^ψ_rμ uniformly for r in compact subsets of (0,∞) and x in R^d; let ε->0. This gives Theorem 3 again. (5.7) is used in Section 7.

---

# 6. Proof of Theorem 4(a)–(c)

**6.1. Lemma (rigidity).** *Let 1<s<d, let ν != 0 be a measure such that ∫ψ(z-y)dν(z)=0 for all y in supp ν and all admissible ψ. Then either ν=aδ_{y_0}, or s is an integer and ν=cH^s|_L with an affine s-plane L and c>0.*
Proof. *Step 1: ν is homogeneous about each point of its support.* Fix y in supp ν and put T_{lm}(φ)=∫φ(|z-y|)Y_{lm}((z-y)/|z-y|)dν(z), φ in C_c^∞(0,∞). If l=1, T_{1m}=0. If l != 1, T_{lm} vanishes on the common kernel of one functional ∫φt^{s-1}dt (or of the two functionals ∫φt^{s-1}dt, ∫φt^{s-1}log t dt in the exceptional case l=0);
so T_{lm}(φ)=c_{lm}∫φt^{s-1}dt, or T_{00}(φ)=∫φ(t)(c+c'log t)t^{s-1}dt. In the last case T_{00} is a positive functional times a constant, so (c+c'log t) has a constant sign on (0,∞), and c'=0. Therefore T_{lm}(φ(./λ))=λ^sT_{lm}(φ) for all l,m,φ and λ>0.
The span of the functions φ(|u|)Y_{lm}(u/|u|) with φ in C_c^∞(a,b) is an algebra (products of spherical harmonics are finite sums of spherical harmonics on S); by the Stone–Weierstrass theorem it is dense in C_0({a<|u|<b}). So ∫f((z-y)/λ)dν(z)=λ^s∫f(z-y)dν(z) for all f in C_c(R^d\{0}), that is

    (6.1)   ν(y+λF)=λ^sν(y+F)     for y in supp ν, λ>0, F ⊂ R^d\{0} Borel.

*Step 2: no atoms.* If supp ν has only one point, ν=aδ_{y_0}. Otherwise let ν({y_1})>0 and choose y in supp ν, y != y_1. By (6.1), ν({y+λ(y_1-y)})=λ^sν({y_1}) for all λ in [1,2]: uncountably many atoms with masses bounded below in a bounded set, a contradiction. So ν has no atoms and (6.1) holds for all Borel sets F.
*Step 3: translations.* Let D(z)=y+λ(z-y), D'(z)=y'+λ^{-1}(z-y') with y,y' in supp ν. By (6.1), ν(D(F))=λ^sν(F) and ν(D'(F))=λ^{-s}ν(F), so D'D preserves ν. But D'D(z)=z+(1-1/λ)(y'-y). Since 1-1/λ takes all values in (-∞,1), and the translations that preserve ν form a group, ν is invariant under all translations by multiples of y'-y.
So ν is invariant under the linear span V of {y'-y: y,y' in supp ν}, and supp ν ⊂ y+V. By uniqueness of translation invariant measures, ν=cH^k|_{y+V}, k=dim V, c>0. By (6.1), λ^k=λ^s. So s=k. QED

**6.2. A finite family.** For each l let F_l be the set of φ in C_c^∞(0,∞) such that φ(|u|)Y_{lm}(u/|u|) is admissible. For each j the functions in F_l with support in [1/j,j] form a separable metric space for the sup norm. So there is a countable set F_l' ⊂ F_l such that every φ in F_l is a uniform limit of functions of F_l' with supports in a fixed compact subset of (0,∞).
Let ψ_1,ψ_2,... be an enumeration of all functions φ(|u|)Y_{lm}(u/|u|), φ in F_l', all l,m. This sequence depends only on d and s.

**6.3. Lemma (compactness).** *Let s be not an integer, A>=1. There are N>=1 and η>0, depending only on d, s, A, such that for every measure ν with*
(i) ν(B(0,1))=1, (ii) ν(B(0,R))<=AR^{s+1/2} for R>=1, (iii) there is a Borel set G ⊂ B(0,1) with ν(G)>=1/2 and ν(B(y,t))<=At^{s-1/2} for y in G, 1/N<=t<=1,
*we have* Σ_{j<=N}∫_{B(0,N)}∫_{1/N}^N|V^{ψ_j}_tν(y)|^2(dt/t)dν(y) >= η.
Proof. If not, then for every k=1,2,... the choice N=k, η=1/k fails: there is ν_k with (i)–(iii) for N=k and with Σ_{j<=k}∫_{B(0,k)}∫_{1/k}^k|V^{ψ_j}_tν_k|^2(dt/t)dν_k < 1/k. By (ii) a subsequence converges weakly (against C_c) to a measure ν. ν(closed B(0,1))>=limsup ν_k(closed B(0,1))>=1, so ν != 0.
For fixed j, V^{ψ_j}_tν_k(y)->V^{ψ_j}_tν(y) uniformly for (y,t) in compact subsets of R^d×(0,∞), because the functions ψ_j((.-y)/t) form a compact set in C_c(B(0,R')). So for χ in C_c(R^d), χ>=0, and R>1: ∫χ∫_{1/R}^R|V^{ψ_j}_tν|^2(dt/t)dν = lim_k∫χ∫_{1/R}^R|V^{ψ_j}_tν_k|^2(dt/t)dν_k = 0.
Since V^{ψ_j}_tν(y) is continuous in (y,t), it vanishes for all y in supp ν, t>0 and j. With t=1 and 6.2, ∫ψ(z-y)dν(z)=0 for y in supp ν and all admissible ψ. By Lemma 6.1 and s not an integer, ν=aδ_{y_0}; since ν(closed B(0,1))>=1, |y_0|<=1 and a>=1.
Let 0<ϱ<1/4. As ν(closed B(0,1) \ B(y_0,ϱ))=0, ν_k(B(0,1) \ B(y_0,ϱ))<1/2 for large k, so the set G_k of (iii) contains a point y_k in B(y_0,ϱ). For k>=1/(2ϱ): ν_k(B(y_0,ϱ))<=ν_k(B(y_k,2ϱ))<=A(2ϱ)^{s-1/2}. So a=ν(B(y_0,ϱ))<=liminf ν_k(B(y_0,ϱ))<=A(2ϱ)^{s-1/2}. With ϱ->0, a=0, a contradiction. QED

**6.4. Proof of Theorem 4(a).** All three terms are homogeneous of degree 3 in μ, so we may assume Λ=1. Let θ(x,r)=μ(B(x,r))/r^s<=1. Let 0<δ<1 and W_δ=∫∫_δ^∞θ(x,r)^2(dr/r)dμ(x). As θ(x,r)<=min(1,μ(R^d)r^{-s}), W_δ<∞. Let A_0>=1. Let x in supp μ, r>=δ; so θ(x,r)>0. The pair (x,r) is called
- *upper bad* if θ(x,t)>A_0(t/r)^{1/2}θ(x,r) for some t>=r;
- *lower bad* if μ(G')>μ(B(x,r))/2 for G'={y in B(x,r): θ(y,t)>A_0(r/t)^{1/2}θ(x,r) for some t in [δ,r]};
- *normal* otherwise. (All these sets are Borel: (x,r)->μ(B(x,r)) is lower semicontinuous, and t->μ(B(y,t)) is non-decreasing and left continuous, so countably many t suffice.)

*Upper bad pairs.* For t'∈[t,2t], θ(x,t)<=2^sθ(x,t') and r/t<=2r/t'. So θ(x,r)^2<=A_0^{-2}(r/t)θ(x,t)^2<=CA_0^{-2}∫_r^∞(r/t')θ(x,t')^2dt'/t'. Integrating dr/r over [δ,t'] we get ∫∫_δ^∞1_{upper bad}θ^2(dr/r)dμ<=C_1A_0^{-2}W_δ.
*Lower bad pairs.* As before sup_{δ<=t<=r}(t/r)θ(y,t)^2<=C∫_δ^{2r}(t/r)θ(y,t)^2dt/t, so μ(B(x,r))θ(x,r)^2/2<=∫_{G'}θ(x,r)^2dμ(y)<=CA_0^{-2}∫_{B(x,r)}∫_δ^{2r}(t/r)θ(y,t)^2(dt/t)dμ(y). We use

    (6.2)   ∫_{B(y,Mr)}dμ(x)/μ(B(x,r)) <= C(d)M^d,   M>=1:

cover B(y,Mr) by C(d)M^d balls B_i of radius r/2; for x in B_i, B_i ⊂ B(x,r), so ∫_{B_i}dμ(x)/μ(B(x,r))<=1 (integrals over supp μ). By Fubini and (6.2) with M=1,
∫∫_δ^∞1_{lower bad}θ^2(dr/r)dμ<=CA_0^{-2}∫∫_δ^∞θ(y,t)^2[∫_{t/2}^∞(t/r)dr/r](dt/t)dμ(y)<=C_2A_0^{-2}W_δ.
Fix A_0, depending only on d and s, with (C_1+C_2)A_0^{-2}<=1/2.
*Normal pairs.* Let N, η be given by Lemma 6.3 with A=A_0; they depend only on d and s. Let (x,r) be normal with r>=Nδ and ν(F)=μ(x+rF)/μ(B(x,r)). Then (i) holds; ν(B(0,R))=θ(x,Rr)R^s/θ(x,r)<=A_0R^{s+1/2} for R>=1; and for y in G:={y in B(0,1): x+ry not in G'}, 1/N<=t<=1 (so tr is in [δ,r]),
ν(B(y,t))=θ(x+ry,rt)t^s/θ(x,r)<=A_0t^{s-1/2}; ν(G)>=1/2. Since V^ψ_tν(y)=V^ψ_{rt}μ(x+ry)/θ(x,r), Lemma 6.3 gives

    ηθ(x,r)^2 <= μ(B(x,r))^{-1}∫_{B(x,Nr)}∫_{r/N}^{Nr}Σ_{j<=N}|V^{ψ_j}_tμ(y)|^2(dt/t)dμ(y).

Integrate over the normal pairs with r>=Nδ, use (6.2) with M=N and ∫_{t/N}^{Nt}dr/r=2log N, and t>=r/N>=δ. Adding the bad pairs and the pairs with δ<=r<=Nδ (θ<=1),

    W_δ <= W_δ/2 + (log N)μ(R^d) + C Σ_{j<=N}∫∫_δ^∞|V^{ψ_j}_tμ(y)|^2(dt/t)dμ(y).

As W_δ<∞, the first term is absorbed. By Theorem 3 for ψ_1,...,ψ_N, W_δ<=C(liminf_ε∫|R^s_εμ|^2dμ+μ(R^d)) with C independent of δ. Let δ->0. QED

**6.5. Growth from boundedness.** *If μ is non-atomic and R^s_μ is bounded on L^2(μ), 1<s<d, then μ(B(x_0,r))<=2^s||R^s_μ||r^s for all balls.*
Proof. Let B=B(x_0,r). By antisymmetry of K,

    ∫_BR^s_ε(1_Bμ)(x).(x-x_0)dμ(x) = (1/2)∬_{B×B,|x-y|>ε}K(x-y).(x-y)dμdμ = (1/2)∬_{B×B,|x-y|>ε}|x-y|^{1-s}dμdμ >= (1/2)(2r)^{1-s}(μ×μ)({(x,y) in B×B:|x-y|>ε}).

The left side is at most rμ(B)^{1/2}||R^s_ε(1_Bμ)||_{L^2(μ)}<=r||R^s_μ||μ(B). Let ε->0; the diagonal is a μ×μ-null set since μ has no atoms. So (1/2)(2r)^{1-s}μ(B)^2<=r||R^s_μ||μ(B). QED

**6.6. (b).** Let Q be a cube. μ|_Q is finite and has growth Λ=2^s||R^s_μ|| by 6.5, and ∫_Q|R^s_ε(1_Qμ)|^2dμ<=||R^s_μ||^2μ(Q). Apply (a) to μ|_Q. QED

**6.7. (c).** By (a), or (b) for large cubes, W^μ(x)<∞ for μ-a.e. x. Since ∫_r^{2r}(μ(B(x,t))t^{-s})^2dt/t>=c(μ(B(x,r))r^{-s})^2, μ(B(x,r))=o(r^s) for μ-a.e. x. By the density theorem [Mat95, Theorem 6.9(1)] (if limsup_{r->0}μ(B(x,r))(2r)^{-s}<=κ for x in F, then μ(F)<=2^sκH^s(F)), applied with F ⊂ supp μ of full measure and every κ>0, μ=0. QED

**6.8. Second route to Theorem 4(b) through published theorems.** Let S_μf(x)^2=∫_0^∞|∫(x-y)t^{-s-1}φ_0(|x-y|/t)f(y)dμ(y)|^2dt/t with the bump φ_0 of [JNT18] (φ_0=1 on [0,1), support in [0,2), smooth, non-increasing). By 6.5 and Theorem 3 (second class of ψ) for μ|_Q, ∫_Q|S_μ1_Q|^2dμ<=C||R^s_μ||^2μ(Q) for all cubes Q.
The kernels s_t(x,y)=(x-y)t^{-s-1}φ_0(|x-y|/t) satisfy the size and smoothness conditions of [MM14] with λ(x,r)=Cr^s and α=1. By [MM14, Corollary 1.4], S_μ is bounded on L^2(μ), and [JNT18, Theorem 1.3, (iii)=>(iv)] gives (b).
Part (a) follows from [JNT18, Theorem 3.1] without any boundedness assumption: *if s is not an integer, there are C, A>0 such that Σ_{Q in D}D_μ(Q)^2I_μ(Q)<=CΣ_{Q in D}S^A_μ(Q) for every measure μ with sup_Q D_μ(Q)<∞*, where D is a dyadic lattice,
I_μ(Q)=∫φ_Qdμ is a smoothed mass, D_μ(Q)=l(Q)^{-s}I_μ(Q), and S^A_μ(Q)=∫_{AB_Q}∫_{l(Q)/A}^{Al(Q)}|∫(x-y)t^{-s-1}φ_0(|x-y|/t)dμ(y)|^2(dt/t)dμ(x), B_Q=B(x_Q,4d^{1/2}l(Q)). The right side is <=C∫|S_μ1|^2dμ (bounded overlap, [JNT18, (3.1)] with f=1),
the left side is >=c∫W^μdμ for finite μ [JNT18, (2.3)]. Theorem 3 finishes the proof. So the step from the square functions to the Wolff energy has two independent proofs.

---

# 7. Proof of Theorem 4(d): the capacity form

**7.1. Growth.** *If μ is finite and ||R^sμ||_{L^∞(R^d)}<=1, then μ has growth C(d,s).* This is known ([MPV05, p. 217]; [ENV10, Section 11, Remark] for all 0<s<d). Proof: (4.8) holds for all G in L^1 with G^ in L^1, by the same proof; with l=1, a=d-s it gives 𝓕K(ξ)=-iκ_0ξ|ξ|^{s-d-1}, κ_0>0. Let 0<=χ in C_c^∞(R^d), χ>=1 on B(0,1), and define the vector field F_0 by 𝓕F_0(ξ)=-(i/κ_0)ξ|ξ|^{d-1-s}χ^(ξ).
The multiplier is homogeneous of degree d-s>0 and smooth off 0; decomposing it dyadically near ξ=0 gives pieces with inverse Fourier transforms of L^1 norm <=C2^{-j(d-s)}, j>=0, so F_0 is in L^1; it is also bounded and smooth. ∫K(x-y).F_0(x)dx has the Fourier transform (in y) iκ_0ξ|ξ|^{s-d-1}.𝓕F_0(ξ)=χ^(ξ), so it equals χ(y).
By scaling, with F_r(x)=r^{s-d}F_0((x-x_0)/r): ∫K(x-y).F_r(x)dx=χ((y-x_0)/r) and ||F_r||_1=r^s||F_0||_1. By Fubini μ(B(x_0,r))<=∫χ((y-x_0)/r)dμ(y)=∫R^sμ.F_rdx<=||F_0||_1r^s. QED

**7.2. The energy bound.** Let μ be as in 7.1. R^s(μ*φ_ε)=(R^sμ)*φ_ε is bounded by 1 everywhere. By (5.7), |R^s_εμ(x)|<=C for *every* x and ε>0. So sup_ε∫|R^s_εμ|^2dμ<=Cμ(R^d), and (a) gives ∫W^μdμ<=Cμ(R^d).

**7.3. Capacities.** Let μ be admissible for γ_{s,+}(E), m=μ(E)>0. For α=2(d-s)/3, p=3/2 (p'=3, d-αp=s) Wolff's inequality [AH96, Theorem 4.5.4] gives ||I_α*μ||_3^3<=C∫W^μdμ<=Cm. So C_{α,3/2}(E)>=(m/(Cm)^{1/3})^{3/2}=C^{-1/2}m. Take the supremum over μ.
For the last statement: ∫W^μdμ<=C_3m, so F={x in supp μ: W^μ(x)<=2C_3} is closed (W^μ is lower semicontinuous) and μ(F)>=m/2. Let μ'=μ|_F. W^{μ'}<=2C_3 on supp μ' ⊂ F, and for x outside supp μ', with a nearest point x' of supp μ', B(x,r)∩supp μ' != ∅ implies B(x,r) ⊂ B(x',2r), so W^{μ'}(x)<=2^{2s}W^{μ'}(x').
So a constant multiple of μ' is admissible for the last supremum. QED

**7.4. The seven formulations of sheet N041** (checked at the sources). (1) [ENV10, last paragraph of Section 11]: γ_{s,+}(E)<=C.C_{2(d-s)/3,3/2}(E): Theorem 4(d). (2) [JNV13, (1.3)]: ||R^sμ||_∞<=1 implies ∫W^μdμ<∞; and [JNV13, Section 7, Conjecture (7.4)], with the capacity defined by W^μ<=1: Theorem 4(d).
(3) [JN18, p. 2]: ∫W^μdμ<∞ if R^s_μ is bounded, μ finite and non-atomic: 4(b). (4) [JN19, (1.3)], (5) [JN16, (1.2)], (6) [JNT18, (1.4)], (7) [JNRT20, (1.1)]: the Wolff energy condition for all cubes: 4(b). All this for good (s,d), s not an integer. The converse of (1), of (7.4) in (2) and of (4)–(7) is known for all 0<s<d ([MPV05], [ENV10, Theorem 4.6, Corollary 11.4], [JN19, Appendix A]).

---

# 8. Proof of Theorem 5

**8.1. (a).** Let E=supp μ, C_0^{-1}r^n<=μ(B(x,r))<=C_0r^n for x in E, 0<r<=diam E. Then μ has growth Λ=C(d)C_0 (a ball that meets E lies in a ball of twice the radius centred on E; if E is bounded, cover E by C(d) balls of radius diam(E)/2 centred on E). For x in E, t>0 let bβ(x,t)=inf_P[sup_{y in E∩B(x,t)}dist(y,P)/t+sup_{y in P∩B(x,t)}dist(y,E)/t], P ranging over affine n-planes. Let ψ_1,ψ_2,... be the sequence of 6.2 for s=n.

*Lemma.* For every ε in (0,1) there are N, η>0, depending only on d,n,C_0,ε, such that bβ(x,t)>ε, x in E, 0<t<=diam E, implies Σ_{j<=N}∫_{B(x,Nt)}∫_{t/N}^{Nt}|V^{ψ_j}_rμ(y)|^2(dr/r)dμ(y)>=ηt^n.
Proof. Otherwise, after translation and dilation, there are n-AD-regular measures μ_k with the constant C_0, 0 in E_k=supp μ_k, diam E_k>=1, bβ_k(0,1)>ε, and with the sum for x=0, t=1, N=k less than 1/k. All μ_k have growth Λ; let μ_k->ν weakly along a subsequence. ν has growth Λ and ν(closed B(0,1/2))>=limsup μ_k(closed B(0,1/2))>=C_0^{-1}2^{-n}, so ν != 0.
As in 6.3, ∫ψ(z-y)dν(z)=0 for y in supp ν and all admissible ψ. By Lemma 6.1 (ν has no atoms) ν=cH^n|_L, c>0. Also 0 is in L, since ν(closed B(0,ϱ))>=C_0^{-1}(ϱ/2)^n for 0<ϱ<=1. We show bβ_k(0,1)->0 along the subsequence, using the plane L.
If y_k in E_k∩B(0,1), dist(y_k,L)>=ϱ (ϱ<=1) for infinitely many k, let y_k->y along a subsequence; then ν(closed B(y,ϱ/2))>=limsup μ_k(B(y_k,ϱ/4))>=C_0^{-1}(ϱ/4)^n>0, but dist(y,L)>=ϱ, a contradiction. If z_k in L∩B(0,1), dist(z_k,E_k)>=ϱ for infinitely many k, z_k->z in L, then ν(B(z,ϱ/2))<=liminf μ_k(B(z,ϱ/2))=0, a contradiction to z in supp ν. QED (Lemma)

Let x_0 in E, 0<R<=diam E, ε in (0,1), N,η from the Lemma, and let b be such that supp ψ_j ⊂ B(0,b) for j<=N. By the Lemma and Fubini (x in B(y,Nt), μ(B(y,Nt))t^{-n}<=C(N), t in [r/N,Nr])

    ∫_{B(x_0,R)}∫_0^R1_{bβ(x,t)>ε}(dt/t)dμ(x) <= C(N)η^{-1}Σ_{j<=N}∫_{B(x_0,(N+1)R)}∫_0^{NR}|V^{ψ_j}_rμ(y)|^2(dr/r)dμ(y).

For these y, r the number V^{ψ_j}_rμ(y) depends only on the restriction μ' of μ to B'=B(x_0,(N+1+bN)R). By Theorem 3 for μ' the right side is <=C(liminf_ε∫_{B'}|R^n_ε(1_{B'}μ)|^2dμ+Λ^2μ(B'))<=C(||R^n_μ||^2+Λ^2)μ(B')<=C'R^n.
So for every ε the set {bβ>ε} is a Carleson set: μ satisfies the bilateral weak geometric lemma (BWGL), with constants C(ε) that depend only on d,n,C_0,||R^n_μ||,ε. By the theorem of David and Semmes ([DS93, Part II, Chapter 2]; [Tol15, Theorem 2.5]: *an n-dimensional AD-regular measure is uniformly n-rectifiable if and only if it satisfies the BWGL*) μ is uniformly n-rectifiable. QED
Two remarks on the form of this theorem. (1) In [Tol15] the BWGL is stated with dyadic cubes Q of supp μ (the family {bβ(B_Q)>ε}, B_Q=B(z_Q,3l(Q)), is a Carleson family). This follows from the continuous form, since B_Q ⊂ B(x,t) and bβ(B_Q)<=4bβ(x,t) for x in Q, 6l(Q)<=t<=12l(Q).
(2) In [Tol15] AD-regularity is assumed for all r>0. If D=diam E<∞, apply the theorem to μ~=μ+H^n|_P, P an n-plane with dist(P,E)=D. μ~ is AD-regular at all scales (dist(x,P)<=2D for x in E). For t<=D the number bβ of μ~ is at most that of μ at points of E, and 0 at points of P; for t>=2D/ε it is <=ε (use the plane P);
the scales D<t<2D/ε contribute at most C(ε)R^n to the Carleson integral over a ball of radius R>D. So μ~ satisfies the BWGL and is uniformly rectifiable, and for x in E, r<=D, B(x,r) meets only E; so μ is uniformly rectifiable.

This argument uses neither the 2026 preprint on the higher codimension case nor, for n=d-1, the theorem of Nazarov–Tolsa–Volberg.

**8.2. (c).** Let μ be finite with growth Λ. [JNT18, Theorem 3.2]: *if s is an integer, there are C, A>0 such that Σ_{Q in D}β_μ(Q)^2D_μ(Q)^2I_μ(Q)<=CΣ_{Q in D}S^A_μ(Q) for every measure μ with sup_{Q in D}D_μ(Q)<∞* (D a dyadic lattice; D_μ, I_μ, β_μ(Q) smoothed density, mass and β-number of Q).
The hypothesis holds by growth. As in 6.8 the right side is <=C∫|S_μ1|^2dμ<=C(liminf_ε∫|R^n_εμ|^2dμ+Λ^2μ(R^d)) by Theorem 3 with ψ(u)=uφ_0(|u|).
By [JNT18, (2.2)] the left side is at least cJ(μ,R^d), J(μ,R^d)=∫∫_0^∞β_μ(B(x,r))^2(μ(B(x,r))r^{-n})^2(dr/r)dμ(x), where β_μ(B(x,r))^2=μ(B(x,r))^{-1}inf_L∫_{B(x,r)}(dist(y,L)/r)^2dμ(y). So β_μ(B)^2(μ(B)r^{-n})^2=β_{μ,2}(x,r)^2μ(B(x,r))r^{-n}: J is the energy in (c). This proves the first inequality.
The second one follows by applying the first to μ|_Q, with 6.5. The sufficiency is [GS19] in the form [JNT18, Theorem D]: growth and J(μ,Q)<=Cμ(Q) for all cubes imply that all n-dimensional singular integrals with smooth odd kernels are bounded on L^2(μ). QED

**8.3. (b).** Let μ=H^n|_E, a finite non-atomic Radon measure. By 6.5 it has growth, and by (c), ∫_0^∞β_{μ,2}(x,r)^2(μ(B(x,r))/r^n)dr/r<∞ for μ-a.e. x. Moreover 0<2^{-n}<=limsup_{r->0}μ(B(x,r))(2r)^{-n}<=1 for μ-a.e. x [Mat95, Theorem 6.2(1)].
[AT15, Theorem 7.1]: *let p>=0 and let μ be a finite Borel measure with 0<Θ^{n,*}(x,μ)<∞ μ-a.e. If ∫_0^1β_{μ,2}(x,r)^2(μ(B(x,r))/r^n)^pdr/r<∞ for μ-a.e. x, then μ is n-rectifiable.* With p=1, μ is n-rectifiable, that is, μ-almost all of E is covered by countably many Lipschitz images of R^n. QED
(For p=0 the theorem is [AT15, Theorem 1.1], with a full proof; the case p>0 is Theorem 7.1 there, with a sketch of the necessary changes. If the lower density of μ is positive μ-a.e., the case p=0 suffices. A second reference for the last step: [JNT18, Section 1.6] states the theorem of Mayboroda and Volberg [MV09a] in the form: *if μ is finite, H^s(supp μ)<∞ and S_μ(1)<∞ μ-a.e., then s is an integer and supp μ is s-rectifiable*; by Theorem 3 S_μ(1) is in L^2(μ). For this form exhaust E by compact subsets.)

---

# 9. Proof of Theorem 6 and Corollary 7

**9.1. Theorem 6.** Suppose R^s_μ is bounded on L^2(μ). (i) is 6.5. By Theorem 2' for ν=μ|_Q, ∫_QQ_{x,δ}(μ|_Q)dμ<=2(s-1)∫_Q|R^s_δ(1_Qμ)|^2dμ+CΛ^2μ(Q)<=C||R^s_μ||^2μ(Q). This is (ii).
Conversely, let (i), (ii) hold. By Theorem 2', ∫_Q|R^s_δ(1_Qμ)|^2dμ<=(2(s-1))^{-1}(C_1+CC_1^2)μ(Q) for all cubes Q and all δ>0. By the non-homogeneous T1 theorem of Nazarov, Treil and Volberg ([NTV97], [NTV03]; in exactly this form — growth and the bound for ||R^s_{μ,δ}1_Q||_{L^2(μ|Q)} for all cubes and all δ — it is quoted and used in [ENV10, Section 5, (5.3)]), R^s_μ is bounded on L^2(μ).
Non-negativity of Q_{x,δ} is Theorem 2'. QED

*Remark 9.1.* For s=1 the corresponding statement is ∫|R^1_δν|^2dν=(1/6)c_δ^2(ν)+O(Λ^2ν(R^d)) (Melnikov–Verdera), with the pointwise non-negative function c(x,y,z)^2. By Farag [Far99] no such pointwise non-negative function exists for the Riesz kernels of integer dimension >=2. This is no contradiction: in Theorem 6 only the quadratic form in (y,z) is non-negative, for each fixed x.
The equivalence in Theorem 6 holds for all 1<s<d, by the same proof; what is special for good pairs is that (ii) is a condition on non-negative quantities (sums of squares).

**9.2. Corollary 7.** The components K_j(x)=x_j|x|^{-s-1} are, up to a constant factor, homogeneous odd kernels Ω(x/|x|)|x|^{-s} with Ω in C^1(S), |K_j|<=|x|^{-s}, |∇K_j|<=C|x|^{-s-1}. If all homogeneous CZOs are bounded with one constant, or only each of these d operators is bounded, then R^s_μ is bounded, and Theorem 4(b) applies. QED

---

# 10. What is answered on the six sheets, and what stays open

Good range for real s: all of (1,d) if d<=11; min(s,d-s)<=s_d if d>=12. (For s in (0,1) and s=1 the corresponding results were known: Mateu–Prat–Verdera, Mattila–Melnikov–Verdera, Léger, Azzam–Tolsa.)

| Sheet | Question as asked | Answered completely | Open |
|---|---|---|---|
| N041 | R^s_μ bounded => W(μ,Q)<=Cμ(Q) for all cubes; γ_{s,+}<=C C_{2(d-s)/3,3/2}; s non-integer | yes for d<=11 (all non-integer s in (0,d)), in all seven formulations; for d>=12 if min(s,d-s)<=s_d | d>=12, s_d<s<d-s_d |
| N045 | no non-zero finite μ with growth, H^s(supp μ)<∞ and bounded R^s_μ; form ||R^sμ||_∞=∞ | the same range: 4(c); also the form "||R^sμ||_∞=∞ for every finite μ != 0 with H^s(supp μ)<∞": otherwise 7.1 gives growth, 4(d) gives W^μ<∞ μ-a.e., and μ=0 as in 6.7 | the same |
| N046 | n-AD-regular, 2<=n<=d-2, R^n_μ bounded => uniformly rectifiable | all n for d<=11; for d>=12: min(n,d-n)<=3, or =4 and d<=15, or =5 and d=12 | the other pairs (first one: n=6, d=12) in the refereed literature or by our method; an unrefereed 2026 preprint claims all pairs by another method |
| N050 | 0<H^n(E)<∞, R^n bounded on L^2(H^n|_E) => E n-rectifiable, 1<n<d-1 | the same integer pairs | the other pairs; the preprint does not treat this question |
| N037 | geometric or curvature-type criterion for R^m_μ, 1<m<n in R^n | for good pairs both forms: Jones energy (necessary and sufficient, Theorem 5(c)) and the curvature form (Theorem 6) | the other pairs |
| N056 | all homogeneous CZOs bounded => Wolff energy | all non-integer s for d<=11; good range for d>=12 | d>=12, s_d<s<d-s_d |

For N046 our result is independent of the preprint and remains new if the preprint is right: the proof is short, it gives an exact identity, and it covers measures without AD-regularity.

---

# 11. Literature (first version; see `constructor_A2.md` for the search record)

Read at the source for this file (arXiv versions; theorem numbers are those of the arXiv versions): [JNT18] arXiv:1612.04754 (Theorems 1.1–1.3, A–D, 3.1, 3.2, Sections 2.4, 2.7, 3.1); [MM14] arXiv:1212.3684v1 (Theorem 1.1, Corollary 1.4); [CPT] arXiv:1410.5272 (Theorem 1.1); [AT15] arXiv:1501.01572v2 (Theorems 1.1, 7.1); [GS19] arXiv:1505.07264v2 (Theorem 1);
[ENV10] arXiv:0801.1855 (Theorem 4.6 and its proof, Section 11, Corollary 11.4, formula (11.8)); [JNV13] arXiv:1204.2135; [JN18] arXiv:1409.8556; [JN19] arXiv:1507.08329; [JN16] arXiv:1604.02014; [JNRT20] arXiv:1602.02821; [Tol15] arXiv:1310.0658v4 (Theorem 2.5); [Tol21] arXiv:2106.00680v2 (Theorems 1.1, 1.2); [MV09a,b] arXiv:0906.2664, 0906.2666; [Far99] abstract and introduction.
Not available to me in full text (quoted through the papers above): [DS91], [DS93], [NTV97], [NTV03], [MPV05], [AH96], [Mat95].

*Verdict.* NEW AS FAR AS WE CAN TELL: Theorems 1, 2 (outside codimension one), 2', 3, 4 for s in (1,d-1), 5 for n in [2,d-2] (5(a) in the refereed literature), 6, Corollary 7. KNOWN: for s=d-1 the identity is the integrated Weiss monotonicity formula (its use for ∫|Rμ|^2dμ was not found);
Theorem 4 for s in (d-1,d) (Jaye–Nazarov–Reguera–Tolsa); Theorem 5 for n=d-1 (Nazarov–Tolsa–Volberg; Tolsa, Dabrowski–Tolsa).

*Credit.* The scheme "square functions bounded => energy bounds" is that of David–Semmes, Mattila–Preiss and Jaye–Nazarov–Tolsa; the choice of balls with almost maximal density in 6.4 is that of Jaye–Nazarov and Jaye–Nazarov–Reguera–Tolsa; symmetrization of ∫|R^sμ|^2dμ goes back to Melnikov and Verdera, and for s>1 to Mateu–Prat–Verdera and Eiderman–Nazarov–Volberg (upper bounds).
An unrefereed preprint of 2026 (*Riesz transforms and uniform rectifiability in higher codimension*, DOI 10.83295/x64v-efgw) claims Theorem 5(a) for all integers 2<=n<=d-2 by a different method (propagation of flatness by an energy of normalized heights, and packing).

---

# 12. Where an auditor should attack

1. Section 3: Lemma 3.4 and the chain of inequalities in 3.5; formula (3.3) for l=0. (Everything for d<=11 rests on it and on g(11)>0.)
2. 4.5–4.6: formula (4.7), the continuation across Re ζ=-1 for l=0 and the cancelled pole for l=1.
3. (4.2): the cancellation of the terms e^t and e^0 in β for t->∞, and the bound r_1^{1-s} near the diagonal (it is what makes (5.2), (5.3) true for singular measures).
4. 5.2: the region E; no positivity is used there.
5. 6.3–6.4: the quantifiers (N, η depend only on d, s), the use of (iii) to exclude a point mass, the absorption of the bad pairs, W_δ<∞.
6. 5.4: the inequality |φ~|^2<=C b_l near τ=0 (this is where the moment condition is used).
7. 8.2: [JNT18, Theorem 3.2] is used for a single measure with growth, not for a bounded operator.

# 13. Numerical checks (evidence only; scripts in `code_A/`, outputs in the `.out` files)

- `check_theorem1.py`: 1500 random pairs (s,d) (d real in [2,40]): sup θ_l<π exactly when (G) holds, and θ_l>0; g(11)=0.104805592460 in agreement with 4log 2-π+199/420; list of s_d and of the good integer pairs for d>=12.
- `check_multiplier.py`: (4.1) against the three-point definition of B_x at 2000 random triples (relative difference 3e-13); β^_l(τ) by direct quadrature of the kernel against 2C_1τ Im k_l(τ) for (d,s)=(2,1.3),(3,1.5),(3,2.6),(4,2),(5,3.7),(6,3),(12,6), l=0,1,2,3,5, τ=0.3,1,4: relative differences at most 1.2e-7 for l>=1 and 1.7e-5 for l=0 (error of the tail quadrature).
- `check_identity.py`: Theorem 2(a): Gaussian in R^3, s=1.4, 2, 2.6: relative differences 8e-15, 2e-14, 7e-10; two bumps in R^2, s=1.3, 1.7: 1e-9, 8e-10. Theorem 2(b) with the constant c(s,d): Q_x against the spectral sum for a Gaussian in R^3 at |x|=0, 0.5, 1.2, s=1.4, 2, 2.6: relative differences between 2e-14 and 1e-7.
- `check_truncated.py`: Theorem 2' for the natural measure of a self-similar Cantor set of dimension s=1.3 in the plane, δ=δ_0λ^k. The difference ∫Q_{x,δ}dν-2(s-1)∫|R^s_δν|^2dν (which is the integral over the set E in 5.2), computed by Monte Carlo for k=0,...,6: 0.309, 0.482, 0.566, 0.598, 0.609, 0.616, 0.617: it stays bounded, while ∫|R^s_δν|^2dν grows linearly in k.
  Direct triple sums over 1024 points give 0.317, 0.512, 0.696 for k=0,1,2 (with a discretization error that grows with k), and min_x Q_{x,δ}>0.

# 14. References

[AH96] D. R. Adams, L. I. Hedberg, *Function spaces and potential theory*, Springer, 1996. [AT15] J. Azzam, X. Tolsa, *Characterization of n-rectifiability in terms of Jones' square function: Part II*, Geom. Funct. Anal. 25 (2015), 1371–1412. [CPT] V. Chousionis, L. Prat, X. Tolsa, *Square functions of fractional homogeneity and Wolff potentials*, Int. Math. Res. Not. 2016, 2295–2319.
[DS91], [DS93] G. David, S. Semmes, Astérisque 193 (1991); *Analysis of and on uniformly rectifiable sets*, Math. Surveys Monogr. 38, AMS, 1993. [ENV10] V. Eiderman, F. Nazarov, A. Volberg, Proc. Lond. Math. Soc. (3) 101 (2010), 727–758. [Far99] H. M. Farag, Publ. Mat. 43 (1999), 251–260. [GS19] D. Girela-Sarrión, J. Anal. Math. 137 (2019), 339–372.
[JN16] B. Jaye, F. Nazarov, arXiv:1604.02014. [JN18], [JN19] B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators I, II*, J. Anal. Math. 135 (2018), 599–638; J. Eur. Math. Soc. 21 (2019), 549–583. [JNRT20] B. Jaye, F. Nazarov, M. C. Reguera, X. Tolsa, Mem. Amer. Math. Soc. 266 (2020), no. 1293. [JNT18] B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112.
[JNV13] B. Jaye, F. Nazarov, A. Volberg, St. Petersburg Math. J. 24 (2013), 903–938. [Mat95] P. Mattila, *Geometry of sets and measures in Euclidean spaces*, Cambridge Univ. Press, 1995. [MM14] H. Martikainen, M. Mourgoglou, Proc. Amer. Math. Soc. 142 (2014), 3923–3931. [MPV05] J. Mateu, L. Prat, J. Verdera, J. Reine Angew. Math. 578 (2005), 201–223.
[MV09a,b] S. Mayboroda, A. Volberg, C. R. Math. Acad. Sci. Paris 347 (2009), 1051–1056, 1271–1276. [NTV97] F. Nazarov, S. Treil, A. Volberg, Int. Math. Res. Not. 1997, no. 15, 703–726. [NTV03] F. Nazarov, S. Treil, A. Volberg, *The Tb-theorem on non-homogeneous spaces*, Acta Math. 190 (2003), 151–239. [Tol15] X. Tolsa, *Uniform measures and uniform rectifiability*, J. Lond. Math. Soc. (2) 92 (2015), 1–18. [Tol21] X. Tolsa, arXiv:2106.00680.

# Errata after the audit (22 December 2026, 00:08 PT)

From `audit_hostile_A.md`, Section 1. No proof changes.
1. *Credit.* The device "fix a centre, use the Mellin transform and spherical harmonics, find that a quadratic form with the Riesz transform is non-negative" is that of P. Balodis and A. Córdoba, Adv. Math. 214 (2007), no. 1, 1–39 (for a different form, for functions of constant sign, without measures).
2. *Credit (N046, N050).* Mayboroda and Volberg (C. R. Math. Acad. Sci. Paris 347 (2009), 1051–1056) had named the passage from bounded truncations to a finite square function as the missing step. Theorem 3 is an L^2 form of this passage.
3. *8.3.* Use Lemma A.4 of `constructor_A2.md` and [AT15, Theorem 1.1] instead of [AT15, Theorem 7.1].
4. *Section 10, row N046, and Section 11.* The preprint DOI 10.83295/x64v-efgw is now accepted as a solution of N046 for all pairs (proof checked independently twice; `catalog/recheck/deep_check_N046_A.md`, `deep_check_N046_B.md`). Theorem 5(a) is an independent proof for good pairs. For the pairs that are not good, the open part of N050 is the case of vanishing lower density, and the open part of N037 concerns measures that are not AD-regular.
