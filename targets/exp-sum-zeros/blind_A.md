# exp-sum-zeros — blind reconstruction A (level 1), claims A1, A4, A5, A6′

Role: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions were given; no lemma statements).
Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; Nazarov's archived draft of *Local estimates for exponential polynomials…*
(kept in /tmp, not in the repository): Theorem I (lines 411–423), §1.1 Turán's power-sum lemma (1.2) and its proof sketch
(lines 627–702), §4.1 interval statement (4590–4598) and Lemma 4.2 with proof (4632–4683).
Not read: `constructor_A.md`, `code_A/`, `NOTE.md` §§4–7, any audit/blind file other than this one, `AUDIT.md`.
Because the written proofs were not read, this file gives verdicts on the *claims* (independent reconstruction), not a line-by-line
comparison with the constructor's text.

Status: COMPLETE. Verdicts (level 1): **A1 VALID, A4 VALID, A5 VALID, A6′ VALID** (details and issues list in §6).

## 0. Conventions and tools (exact hypotheses)

𝓔_n(Λ), 𝓔_n, N_p(D), D(z_0,r) as in the task (open discs, zeros with multiplicity). "p has l zeros in D" means N_p(D) ≥ l.
log = natural logarithm. For a vector λ = (λ_1,…,λ_n) write ω(ζ) = ∏_k (ζ − λ_k), so ω′(λ_k) = ∏_{j≠k}(λ_k − λ_j).
Σ_{n−1} = {t ∈ ℝ^n : t_k ≥ 0, Σ t_k = 1}; "t uniform on Σ_{n−1}" means (t_1,…,t_{n−1}) uniform on
T_{n−1} = {t_i ≥ 0, Σ_{i<n} t_i ≤ 1} (Lebesgue measure of T_{n−1} is 1/(n−1)!), t_n = 1 − Σ_{i<n} t_i.

**Reduction R (used everywhere).** If p = Σ_{k=1}^n c_k e^{iλ_k z} ≢ 0, merging equal frequencies and dropping zero coefficients
gives p = Σ_{k=1}^{m} c′_k e^{iλ′_k z} with m ≤ n, λ′_k distinct, c′_k ≠ 0; exponentials with distinct exponents are linearly
independent, so this representation is unique. In particular, for distinct λ_1,…,λ_n, p = Σ c_k e^{iλ_k z} ≢ 0 ⇔ c ≠ 0.

**T1 (Turán's power-sum lemma; Turán 1953, as stated in Nazarov's draft, eq. (1.2)).** Let z_1,…,z_n ∈ ℂ with |z_j| ≥ 1
(repetitions allowed), b_1,…,b_n ∈ ℂ, S_k := Σ_j b_j z_j^k. Then for every integer m ≥ 0
  |S_0| ≤ n·(2e(m+n−1)/n)^{n−1} · max_{m+1≤k≤m+n} |S_k| ≤ (4e(m+n−1)/n)^{n−1} · max_{m+1≤k≤m+n} |S_k|.
*Proof (reconstructed in full from the sketch at draft lines 646–688).* Put P(z) = ∏_j (1 − z/z_j) = Σ_{s=0}^n P_s z^s and
∏_j (1 − z/z_j)^{−1} = Σ_{k≥0} β_k z^k (|z| < 1). Since |1/z_j| ≤ 1, |β_k| ≤ #{(i_1,…,i_n) ∈ ℤ_+^n : Σ i_j = k} = C(k+n−1, n−1),
and |P_s| = |e_s(1/z_1,…,1/z_n)| ≤ C(n,s). Let σ_m(z) = Σ_{k=0}^m β_k z^k and q = P·σ_m (degree ≤ m+n). For 0 ≤ s ≤ m the
coefficient of z^s in q equals Σ_{i=0}^{min(s,n)} P_i β_{s−i}, which is also the coefficient of z^s in P·Σ_{k≥0}β_k z^k ≡ 1; so
q(z) = 1 + Σ_{k=1}^n γ_k z^{m+k} with γ_k = Σ_{s=k}^{min(n,m+k)} P_s β_{m+k−s}. Since q(z_j) = 0 for all j,
0 = Σ_j b_j q(z_j) = S_0 + Σ_k γ_k S_{m+k}, so |S_0| ≤ (Σ_k |γ_k|) max_{m<k≤m+n}|S_k|. Now β-indices used are ≤ m, so
|γ_k| ≤ C(m+n−1, n−1) Σ_{s=k}^n C(n,s) and Σ_{k=1}^n |γ_k| ≤ C(m+n−1,n−1) Σ_{s=1}^n s C(n,s) = n 2^{n−1} C(m+n−1,n−1).
Finally C(m+n−1,n−1) = ∏_{j=1}^{n−1}(m+j)/j ≤ (m+n−1)^{n−1}/(n−1)! ≤ (e(m+n−1)/n)^{n−1}, because
(n−1)! = n!/n ≥ e(n/e)^n/n = (n/e)^{n−1} (from log n! ≥ ∫_1^n log x dx = n log n − n + 1). This gives the first inequality;
the second is n ≤ 2^{n−1}. ∎

**T2 (Turán's lemma on intervals, complex exponents).** Let p(t) = Σ_{k=1}^n c_k e^{a_k t} (c_k, a_k ∈ ℂ, t ∈ ℝ), let
J ⊂ I ⊂ ℝ be compact intervals with |J| > 0, σ := max_k |Re a_k|. Then
  sup_I |p| ≤ e^{σ|I|} (4e|I|/|J|)^{n−1} sup_J |p|.
*Proof.* n = 1: |p(t_0)|/|p(t)| = e^{Re a_1 (t_0−t)} ≤ e^{σ|I|}. Let n ≥ 2, t_0 ∈ I. If t_0 ∈ J there is nothing to prove.
Replacing p(t) by p(−t) (exponents −a_k, same σ; I, J reflected) we may assume J = [α, β] with t_0 < α. Put d = α − t_0 > 0,
h = β − α = |J|, m := max(0, ⌈d(n−1)/h⌉ − 1) ∈ ℤ_+, δ := (d+h)/(m+n), t_k := t_0 + kδ. Then t_{m+n} = β, and
t_{m+1} ≥ α ⇔ (m+1)(d+h) ≥ d(m+n) ⇔ (m+1)h ≥ d(n−1), true by the choice of m; so t_{m+1},…,t_{m+n} ∈ J. Also m ≤ d(n−1)/h,
hence m+n−1 ≤ (n−1)(d+h)/h ≤ (n−1)|I|/|J|. Apply T1 to p̃(t) := e^{σt}p(t) = Σ c_k e^{(a_k+σ)t} with
z_k = e^{(a_k+σ)δ} (|z_k| = e^{(Re a_k+σ)δ} ≥ 1), b_k = c_k e^{(a_k+σ)t_0}, so S_k = p̃(t_k):
|p(t_0)| e^{σ t_0} ≤ (4e(m+n−1)/n)^{n−1} max_{m<k≤m+n} e^{σ t_k}|p(t_k)| ≤ (4e|I|/|J|)^{n−1} e^{σ β} sup_J|p|,
and β − t_0 ≤ |I|. ∎ (This is exactly the inequality the draft states at lines 4590–4598 "by the same reasoning".)

**T3 (Jensen's formula).** f holomorphic on a neighbourhood of D̄(0,ρ), f(0) ≠ 0, zeros z_j in D(0,ρ) listed with multiplicity:
log|f(0)| + Σ_{|z_j|<ρ} log(ρ/|z_j|) = (1/2π)∫_0^{2π} log|f(ρe^{iθ})| dθ (valid also with zeros on |z| = ρ).

**T4 (pseudo-hyperbolic distance).** For a, b ∈ 𝔻: |a−b|/|1−āb| ≤ (|a|+|b|)/(1+|a||b|).
*Proof.* 1 − |a−b|²/|1−āb|² = (1−|a|²)(1−|b|²)/|1−āb|² ≥ (1−|a|²)(1−|b|²)/(1+|a||b|)² = 1 − (|a|+|b|)²/(1+|a||b|)²,
using (1+|a||b|)² − (1−|a|²)(1−|b|²) = (|a|+|b|)². ∎ Since (x+y)/(1+xy) is increasing in x and in y on [0,1), |a|,|b| ≤ s < 1
gives the bound 2s/(1+s²).

**T5 (Hermite–Genocchi).** For distinct z_1,…,z_n ∈ ℂ and f holomorphic on a convex open set containing them,
f[z_1,…,z_n] := Σ_k f(z_k)/∏_{j≠k}(z_k − z_j) = ∫_{T_{n−1}} f^{(n−1)}(Σ_k t_k z_k) dt_1⋯dt_{n−1}.
For f entire the right side is an entire function of (z_1,…,z_n) ∈ ℂ^n, symmetric, linear in f; it is used as the *definition* of
f[z_1,…,z_n] for arbitrary (possibly repeated) nodes. Standard consequences (for entire f, all nodes, by continuity from distinct
nodes): f[z] = f(z); the recurrence f[x_1,…,x_j,z] − f[x_1,…,x_{j+1}] = (z − x_{j+1}) f[x_1,…,x_{j+1},z].

**T6 (Harish-Chandra–Itzykson–Zuber).** For a, b ∈ ℝ^n each with distinct entries, dU the Haar probability measure on U(n):
∫_{U(n)} exp(tr(diag(a) U diag(b) U*)) dU = c_n det[e^{a_j b_k}]_{j,k=1}^n / (Δ(a)Δ(b)), c_n = ∏_{p=1}^{n−1} p!,
Δ(a) = ∏_{i<j}(a_j − a_i). (Checked by hand for n = 2 and numerically for n = 3, complex entries, §5.)

**T7 (elementary bounds).** Robbins: k! ≤ √(2πk)(k/e)^k e^{1/(12k)} (k ≥ 1). Modified Bessel function
I_0(x) = (1/2π)∫_0^{2π} e^{x cos θ}dθ satisfies I_0(x) ≤ e^x √(π/(8x)) for x > 0.
*Proof of the I_0 bound.* 1 − cos θ = 2 sin²(θ/2) ≥ 2θ²/π² on [0,π] (Jordan: sin y ≥ 2y/π on [0,π/2]), so
I_0(x) = (1/π)∫_0^π e^{x cos θ}dθ ≤ (e^x/π)∫_0^∞ e^{−2xθ²/π²}dθ = (e^x/π)·(π/2)√(π/(2x)) = e^x√(π/(8x)). ∎

## 1. Claim A1 (n = 2)

**Claim.** For p ∈ 𝓔_2 and every disc D(z_0,r): N_p(D(z_0,r)) ≤ ⌈2r/π⌉. Consequently Problem 1 holds for n = 2 exactly when
δ ≤ π/2.

**Proof.** Let p = c_1e^{iλ_1z} + c_2e^{iλ_2z} ≢ 0, |λ_k| ≤ 1. If λ_1 = λ_2 or c_1c_2 = 0 then p = ce^{iλz}, c ≠ 0, has no zeros.
Otherwise μ := λ_1 − λ_2 ≠ 0, |μ| ≤ 2, and p(z) = c_2e^{iλ_2z}(1 + (c_1/c_2)e^{iμz}). The zeros are the solutions of
e^{iμz} = −c_2/c_1 ≠ 0: fixing one solution z_* (take iμz_* = Log(−c_2/c_1)), they are exactly z_* + 2πk/μ, k ∈ ℤ, and each
is simple, since at a zero p′(z) = c_2e^{iλ_2z}(c_1/c_2)iμe^{iμz} = −iμc_2e^{iλ_2z} ≠ 0. So the zero multiset is an arithmetic
progression of simple points on a line L, with step s = 2π/|μ| ≥ π. L ∩ D(z_0,r) is empty or an open segment of length ℓ ≤ 2r.
If it contains m ≥ 1 zeros, the two extreme ones are at distance (m−1)s and lie in an open segment of length ℓ, so
(m−1)s < ℓ ≤ 2r, i.e. m < 2r/s + 1 ≤ 2r/π + 1; an integer m < y + 1 satisfies m ≤ ⌈y⌉. Hence N_p(D(z_0,r)) ≤ ⌈2r/π⌉. ∎

**Sharpness of the bound.** p(z) = sin z = (e^{iz} − e^{−iz})/(2i) ∈ 𝓔_2 (λ = ±1) has simple zeros kπ. For r > 0 and
m = ⌈2r/π⌉, the points 0, π, …, (m−1)π have diameter (m−1)π < 2r, so they lie in D((m−1)π/2, r): N = ⌈2r/π⌉. So the
inequality is attained for every r > 0.

**Consequence.** Problem 1 for n = 2 with constant δ reads: N_p(D) ≤ l for all l ∈ ℕ, p ∈ 𝓔_2, discs D of radius δl.
If δ ≤ π/2: N_p(D) ≤ ⌈2δl/π⌉ ≤ l. If δ > π/2: take l = 1, p = sin z, D = D(π/2, δ); it contains 0 and π
(|π/2| < δ), so N_p(D) ≥ 2 = l + 1. Hence Problem 1 holds for n = 2 iff δ ≤ π/2. ∎

*Remark (interpretation).* "Exactly when δ ≤ π/2" uses open discs (the NOTE's convention). With closed discs the threshold is
δ < π/2 (the closed disc of radius π/2 about π/2 contains 0 and π), and for δ < π/2 closed discs are fine since
N_closed(r) ≤ N_open(r′) ≤ ⌈2r′/π⌉ = l with r′ ∈ (δl, πl/2].

**Verdict A1: VALID** (level 1; elementary, every step above is complete).

## 2. Claim A4 ((1+ε) form)

**Claim.** For every K > 1, p ∈ 𝓔_n and disc D of radius r:
N_p(D) ≤ [(n−1) log(2e(K+1)) + (K+1) r] / log((K²+1)/(2K)). Hence for every ε > 0 there is C(ε) with
N ≤ (1+ε)(n−1) + C(ε) r, and Problem 1 holds for all l ≥ εn with some δ = δ(ε) > 0.

**Proof of the inequality** (= the intermediate inequality in the proof of Nazarov's Lemma 4.2 with R = Kr; reconstructed with
every step). Let D = D(z_0,r), R := Kr > r, λ := max_k|λ_k| ≤ 1, m := max_{D̄(z_0,r)}|p|, M := max_{D̄(z_0,R)}|p|
= max_{|z−z_0|=R}|p| (maximum principle). As p ≢ 0 is entire, m > 0.

*Step 1 (Turán, T2).* For ζ ∈ 𝕋 put g(t) := p(z_0 + tζ) = Σ_k (c_k e^{iλ_k z_0}) e^{(iλ_kζ)t}, t ∈ ℝ, an n-term exponential sum
with exponents a_k = iλ_kζ, |Re a_k| ≤ |λ_k| ≤ λ. With I = [−r, R] ⊃ J = [−r, r] (|I| = R+r, |J| = 2r), T2 gives
|p(z_0 + Rζ)| ≤ sup_I|g| ≤ e^{λ(R+r)} (4e(R+r)/(2r))^{n−1} sup_J|g| ≤ e^{λ(R+r)} (2e(R+r)/r)^{n−1} m,
since z_0 + Jζ ⊂ D̄(z_0,r). Taking the sup over ζ: M ≤ e^{λ(R+r)} (2e(R+r)/r)^{n−1} m.

*Step 2 (Blaschke factors).* Let ξ_1,…,ξ_N be the zeros of p in D(z_0,r), with multiplicity (N < ∞: isolated zeros in a
compact set); assume N ≥ 1. Put b_j(z) := R(z−ξ_j)/(R² − \overline{(ξ_j−z_0)}(z−z_0)); with Z = (z−z_0)/R, ξ′_j = (ξ_j−z_0)/R
(|ξ′_j| < r/R < 1) this is the disc automorphism (Z−ξ′_j)/(1−\bar ξ′_j Z): holomorphic for |Z| < 1/|ξ′_j| (a neighbourhood of
|Z| ≤ 1), unimodular on |Z| = 1, with a single simple zero at ξ_j. B := ∏_j b_j. Then F := p/B is holomorphic on a neighbourhood
of D̄(z_0,R) (each zero of B is a zero of p of at least the same multiplicity) and |F| = |p| ≤ M on |z−z_0| = R; by the maximum
principle |p(z)| ≤ M|B(z)| on D̄(z_0,R). For |z−z_0| ≤ r, T4 with |Z|, |ξ′_j| ≤ r/R gives
|b_j(z)| ≤ 2(r/R)/(1+r²/R²) = 2rR/(R²+r²) =: q. Hence m ≤ q^N M.

*Step 3.* m ≤ q^N e^{λ(R+r)} (2e(R+r)/r)^{n−1} m and m > 0 give N log(1/q) ≤ (n−1) log(2e(R+r)/r) + λ(R+r); here q < 1 because
R²+r²−2rR = (R−r)² > 0. With R = Kr: log(1/q) = log((K²+1)/(2K)) > 0, log(2e(R+r)/r) = log(2e(K+1)), λ(R+r) ≤ (K+1)r.
Dividing gives the claim (trivial if N = 0). ∎
(Step 2 also works for zeros on the circle |ξ−z_0| = r, so the bound holds for closed discs too. In the draft's display
(line 4673) the first factor is printed as {log(2rR/(R²+r²))}^{−1}; the correct factor is {log((R²+r²)/(2rR))}^{−1} > 0 —
a harmless sign slip in the draft, not in the claim.)

**Proof of the (1+ε) form.** Put g(K) := log(2e(K+1))/log((K²+1)/(2K)) and C_K := (K+1)/log((K²+1)/(2K)), so the inequality
reads N ≤ g(K)(n−1) + C_K r. As K → ∞, the numerator is log K + log(2e) + log(1+1/K) and the denominator is
log K − log 2 + log(1+K^{−2}), so g(K) → 1. Explicitly, for K ≥ 2: g(K) − 1 = [log(4e) + log(1+1/K) − log(1+K^{−2})]/
[log(K/2) + log(1+K^{−2})] ≤ (log(4e) + log(3/2))/log(K/2) < 2.8/log(K/2). So K_ε := 2e^{2.8/ε} gives g(K_ε) ≤ 1+ε, and
C(ε) := C_{K_ε} ≤ (K_ε+1)/log(K_ε/2) works (optimized numerical values in §5). Note g(K) > 1 for every K > 1
(2e(K+1) > K > (K²+1)/(2K)), so this method never gives the coefficient 1 in front of n−1.

**Problem 1 for l ≥ εn.** Let ε > 0 and δ(ε) := 1/(2C(ε/2)). If l ≥ εn, p ∈ 𝓔_n, D a disc of radius δ(ε)l, then
N_p(D) ≤ (1+ε/2)(n−1) + C(ε/2)δ(ε)l = (n−1) + (ε/2)(n−1) + l/2 < (n−1) + l/2 + l/2 = l+n−1,
because (ε/2)(n−1) < (ε/2)n ≤ l/2. As N_p(D) is an integer, N_p(D) ≤ l+n−2: no p ∈ 𝓔_n has l+n−1 zeros in D. ∎

**Verdict A4: VALID** (level 1). Dependencies: T1 (proved above from Turán's construction), T2 (derived from T1, including the
factor e^{|I|max|Re a_k|} — needed because |z_j| ≥ 1 is a hypothesis of T1), T4 (proved), maximum principle.

## 3. Claim A5 (HCIZ criterion)

**Claim.** Λ with distinct elements, D_Λ = diag(λ_1,…,λ_n), U Haar on U(n), d = diag(U D_Λ U*),
Φ_Λ(x) := E exp(iΣ_j x_j d_j), x ∈ ℂ^n. Then the multiset {x_1,…,x_n} is contained (with multiplicities) in the zero multiset of
some p ∈ 𝓔_n(Λ) iff Φ_Λ(x) = 0.

("Contained with multiplicities" = p *vanishes on the multiset*: ord_y p ≥ #{j : x_j = y} for every y ∈ ℂ.)

**Step 0 (Φ_Λ is entire).** d_j = Σ_k |U_{jk}|²λ_k and (|U_{jk}|²) is doubly stochastic, so |d_j| ≤ 1 and
Φ_Λ(x) = E exp(Σ_{j,k}(ix_j)λ_k|U_{jk}|²). The integrand is entire in x and bounded by e^{Σ|x_j|} uniformly in U, so Φ_Λ is
continuous and (Fubini + Morera in each variable, then Hartogs/Osgood for separately holomorphic continuous functions) entire on
ℂ^n. The same argument shows H(a,b) := ∫_{U(n)} exp(Σ_{j,k} a_j b_k|U_{jk}|²) dU is entire on ℂ^{2n}.

**Step 1 (HCIZ with complex arguments).** Note Σ_{j,k} a_jb_k|U_{jk}|² = tr(diag(a) U diag(b) U*). Let
Ω := {(a,b) ∈ ℂ^{2n} : Δ(a)Δ(b) ≠ 0}, open, dense and connected (complement of the zero set of a nonzero polynomial), and
R(a,b) := c_n det[e^{a_jb_k}]/(Δ(a)Δ(b)), holomorphic on Ω. By T6, H = R on Ω ∩ ℝ^{2n}, a nonempty open subset of ℝ^{2n}.
At a point x_0 of that set every complex partial derivative of H − R equals the corresponding real partial derivative, which
vanishes; so the Taylor series of H − R at x_0 is 0, H − R vanishes near x_0 in ℂ^{2n}, and by the identity theorem on the
connected Ω, H = R on Ω. Hence, for Λ distinct and x with distinct entries,
Φ_Λ(x) = H(ix, λ) = c_n det[e^{ix_jλ_k}]/(Δ(ix)Δ(λ)) = c_n i^{−n(n−1)/2} det[e^{ix_jλ_k}]/(Δ(x)Δ(λ)).

**Step 2 (divided-difference determinant).** Let f_k(z) := e^{iλ_kz} and, with divided differences defined by T5 (entire in the
nodes), N(x) := [f_k[x_1,…,x_j]]_{j,k=1}^n and G(x) := det N(x), an entire function on ℂ^n. For distinct x,
f[x_1,…,x_j] = Σ_{l≤j} f(x_l)/∏_{i≤j, i≠l}(x_l − x_i), so N(x) = L(x)F(x) with F(x) = [f_k(x_j)] and L(x) lower triangular with
L_{jj} = 1/∏_{i<j}(x_j − x_i); hence G(x) = det F(x)/Δ(x). By Step 1, Φ_Λ(x) = κ_Λ G(x) for all x with distinct entries, where
κ_Λ := c_n i^{−n(n−1)/2}/Δ(λ) ≠ 0 (Λ distinct). Both sides are entire and agree on the dense set {Δ(x) ≠ 0}, so
**Φ_Λ = κ_Λ G on all of ℂ^n**, including confluent x.

**Step 3 (Hermite interpolation lemma).** For entire f and arbitrary x ∈ ℂ^n: f vanishes on the multiset {x_1,…,x_n} iff
f[x_1,…,x_j] = 0 for j = 1,…,n.
*Proof.* Put π_j(z) := ∏_{i≤j}(z − x_i). Starting from f(z) = f[z] and applying the recurrence of T5,
f[x_1,…,x_j,z] = f[x_1,…,x_{j+1}] + (z − x_{j+1}) f[x_1,…,x_{j+1},z], for j = 0,…,n−1 gives the Newton–Hermite formula
f(z) = Σ_{j=1}^n f[x_1,…,x_j] π_{j−1}(z) + π_n(z) f[x_1,…,x_n,z], with z ↦ f[x_1,…,x_n,z] entire.
(⇐) If all f[x_1,…,x_j] vanish, f = π_n·(entire) vanishes on the multiset. (⇒) If f vanishes on the multiset, so does the
polynomial P := Σ_j f[x_1,…,x_j]π_{j−1} = f − π_n f[x_1,…,x_n,·]; P has degree ≤ n−1 and ≥ n zeros counted with
multiplicity, so P ≡ 0, and since deg π_{j−1} = j−1 exactly, all its Newton coefficients f[x_1,…,x_j] vanish. ∎

**Step 4 (conclusion).** Divided differences are linear in f, so for c ∈ ℂ^n and p_c := Σ_k c_k f_k,
N(x)c = (p_c[x_1,…,x_j])_{j=1}^n. Therefore: Φ_Λ(x) = 0 ⇔ G(x) = 0 ⇔ ∃c ≠ 0 with N(x)c = 0 ⇔ (Step 3) ∃c ≠ 0 such that p_c
vanishes on the multiset x ⇔ (Reduction R: for distinct Λ, c ≠ 0 ⇔ p_c ≢ 0 ⇔ p_c ∈ 𝓔_n(Λ)) some p ∈ 𝓔_n(Λ) vanishes on the
multiset x. ∎

*Remarks.* (a) Φ_Λ is symmetric in x (Haar measure is invariant under U ↦ PU, P a permutation matrix), consistent with
depending only on the multiset. (b) Distinctness of Λ is used twice: κ_Λ ≠ 0 and c ≠ 0 ⇔ p_c ≢ 0. (c) The content beyond linear
algebra is the probabilistic representation Φ_Λ = κ_Λ·G (G = generalized Vandermonde/Wronskian determinant in divided-difference
form); the zero criterion itself is the statement "n linear conditions on c have a nontrivial solution".

**Verdict A5: VALID** (level 1). Dependencies: T5, T6 (cited with hypotheses: real spectra, distinct entries, probability Haar
measure; extended to complex arguments in Step 1), identity theorem.

## 4. Claim A6′ (an (n−1)-fold zero)

**Claim.** If p ∈ 𝓔_n has a zero of order ≥ n−1 at a, then (i) p(a+u) = C u^{n−1} φ(u) with C ≠ 0 and φ(u) = E e^{iu⟨t,λ⟩},
t uniform on Σ_{n−1}; (ii) N_p(D(a,R)) ≤ (n−1) + eR for every R > 0, so p has no zero in D(a,1/e) other than a; (iii) for
n ≥ 64, p has no zero other than a in D(a, 0.29√n).

### (i)
Let q(u) := p(a+u) = Σ_k b_k e^{iλ_ku}, b_k := c_k e^{iλ_ka}. By Reduction R, q = Σ_{k=1}^{m} b′_k e^{iλ′_ku} with m ≤ n distinct
λ′_k and all b′_k ≠ 0. If q had a zero of order ≥ m at 0, then Σ_k b′_k(iλ′_k)^r = q^{(r)}(0) = 0 for r = 0,…,m−1, an
invertible Vandermonde system, so b′ = 0, contradicting q ≢ 0. Hence n−1 ≤ ord_0 q ≤ m−1, so m = n: **the n frequencies are
distinct, all c_k ≠ 0, and the zero has order exactly n−1** (this also makes "λ" in φ unambiguous).
The conditions q^{(r)}(0) = 0, r = 0,…,n−2, read Σ_k b_kλ_k^r = 0 (r ≤ n−2): an (n−1)×n Vandermonde system of rank n−1, so its
solution space is one-dimensional. It contains w_k := 1/ω′(λ_k): for ρ > max|λ_k| the residue theorem gives
Σ_k λ_k^r/ω′(λ_k) = (1/2πi)∮_{|ζ|=ρ} ζ^r/ω(ζ)dζ, independent of ρ, and the integral is O(ρ^{r+1−n}) → 0 (ρ → ∞) for r ≤ n−2.
So b = C′w with C′ ≠ 0, and q(u) = C′Σ_k e^{iuλ_k}/ω′(λ_k) = C′ f_u[λ_1,…,λ_n], f_u(ζ) := e^{iuζ}. By T5 (f_u entire,
f_u^{(n−1)}(ζ) = (iu)^{n−1}e^{iuζ}): f_u[λ_1,…,λ_n] = (iu)^{n−1}∫_{T_{n−1}} e^{iu⟨t,λ⟩}dt = ((iu)^{n−1}/(n−1)!) φ(u). Hence
p(a+u) = C u^{n−1} φ(u), C = C′i^{n−1}/(n−1)! ≠ 0. ∎ Also, for u ≠ 0 and any circle Γ enclosing Λ (counter-clockwise),
φ(u) = (n−1)! (iu)^{1−n} Σ_k e^{iuλ_k}/ω′(λ_k) = (n−1)! (iu)^{1−n} (1/2πi)∮_Γ e^{iuζ}/ω(ζ) dζ.   (**)

### (ii)
φ is entire, φ(0) = 1, and |φ(u)| ≤ E|e^{iu⟨t,λ⟩}| ≤ e^{|u|} because |⟨t,λ⟩| ≤ Σ_k t_k|λ_k| ≤ 1. Since φ(0) ≠ 0, the zero
multiset of p in D(a,R) is {a with multiplicity n−1} ∪ (a + zeros of φ in D(0,R)). Fix R > 0 and apply T3 to φ with ρ = eR:
Σ_{|u_j|<R} log(eR/|u_j|) ≤ Σ_{|u_j|<eR} log(eR/|u_j|) = (1/2π)∫_0^{2π} log|φ(eRe^{iθ})|dθ ≤ eR.
Every term on the left is > 1, so N_φ(D(0,R)) ≤ eR, with strict inequality whenever N_φ(D(0,R)) ≥ 1. Hence
N_p(D(a,R)) = (n−1) + N_φ(D(0,R)) ≤ (n−1) + eR. For R = 1/e, N_φ(D(0,1/e)) ≥ 1 would force N_φ(D(0,1/e)) < 1; so φ has no zero
in D(0,1/e), i.e. p has no zero in D(a,1/e) other than a. ∎
(Minor wording point: the inequality N ≤ (n−1)+eR at R = 1/e only gives N ≤ n; "so" needs the strict form above, which Jensen
provides. Not a gap in the claim.)

### (iii)
Let n ≥ 2 and put m := (1/n)Σ_kλ_k, μ_k := λ_k − m. Then Σ_kμ_k = 0, |μ_k| ≤ 2, and Σ_k|μ_k|² = Σ_k|λ_k|² − n|m|² ≤ n.
Fix u ≠ 0, r := |u|, and ρ > 2; take Γ = {m + w : |w| = ρ} in (**). For |w| = ρ, |μ_k/w| ≤ 2/ρ < 1 and
1/ω(m+w) = ∏_k (w − μ_k)^{−1} = w^{−n} e^{h(w)},  h(w) := Σ_k [−Log(1 − μ_k/w) − μ_k/w]
(principal Log; the subtracted terms sum to Σ_kμ_k/w = 0). Since (1/2πi)∮_{|w|=ρ} e^{iuw}w^{−n}dw = (iu)^{n−1}/(n−1)!,
φ(u)e^{−ium} − 1 = (n−1)!(iu)^{1−n} (1/2πi)∮_{|w|=ρ} e^{iuw} w^{−n} (e^{h(w)} − 1) dw.
Estimates on |w| = ρ, w = ρe^{iθ}: |e^{iuw}| = e^{−Im(uw)} = e^{−rρ sin(θ + arg u)} and ∫_0^{2π} e^{−rρ sin(θ+α)}dθ = 2πI_0(rρ);
|−Log(1−z) − z| = |Σ_{j≥2} z^j/j| ≤ |z|²/(2(1−|z|)) for |z| < 1, so |h(w)| ≤ Σ_k|μ_k|²/(2ρ²(1−2/ρ)) ≤ n/(2ρ²(1−2/ρ)) =: H;
|e^h − 1| ≤ e^{|h|} − 1 ≤ e^H − 1. Therefore
|φ(u)e^{−ium} − 1| ≤ (n−1)! (rρ)^{1−n} I_0(rρ) (e^H − 1).
Choose ρ := (n−1)/r (admissible when r < (n−1)/2). By T7,
B_n := (n−1)!(n−1)^{1−n} I_0(n−1) ≤ √(2π(n−1)) e^{−(n−1)} e^{1/(12(n−1))} · e^{n−1}√(π/(8(n−1))) = (π/2) e^{1/(12(n−1))},
and H = n r²/(2(n−1)²(1 − 2r/(n−1))).
Now let n ≥ 64 and 0 < r < 0.29√n. Since (n−1)/√n is increasing, (n−1)/√n ≥ 63/8, so r < (n−1)/2 and
2r/(n−1) < 0.58√n/(n−1) ≤ 0.58·8/63 < 0.07366; also n²/(n−1)² ≤ (64/63)² < 1.03201 and r² < 0.0841 n. Hence
H < 0.0841·1.03201/(2·0.92634) < 0.04685,  e^H − 1 < 0.04797,  B_n ≤ (π/2)e^{1/756} < 1.57288,
|φ(u)e^{−ium} − 1| < 1.57288·0.04797 < 0.0755 < 1.
So φ(u) ≠ 0 for 0 < |u| < 0.29√n, and φ(0) = 1: φ has no zero in D(0, 0.29√n), i.e. p has no zero other than a in
D(a, 0.29√n). ∎

*Remarks on (iii).* (0) **The hypothesis n ≥ 64 can be dropped.** For fixed c with 2c√n/(n−1) < 1, both H and the bound
(π/2)e^{1/(12(n−1))} for B_n decrease in n (n²/(n−1)² and √n/(n−1) decrease), so F(n,c) := (π/2)e^{1/(12(n−1))}(e^H − 1)
decreases in n. At n = 3, c = 0.29: r < 0.29√3 < 0.50230, 2r/(n−1) < 0.50230, H < 3·0.2523/(8·0.49770) < 0.1901,
e^H − 1 < 0.2094, B_3 ≤ (π/2)e^{1/24} < 1.6377, product < 0.343 < 1. Hence (iii) holds for every n ≥ 3; n = 2 is trivial
(remark (3)); n = 1 has no zeros. (1) The argument has more room: for n → ∞ it gives zero-freeness of D(0, c√n) for every
c < √(2 log(1+2/π)) ≈ 0.992 (the factor π/2 in B_n is an artefact of the crude I_0 bound; numerically B_n → 1, B_64 ≈ 1.0033).
For n ≥ 64 it gives c = 0.86 (numbers in §5). (2) The √n scale is a limitation of the method, not of the truth: numerically the nearest other
zero is at distance ≍ n (e.g. for n even, as n/2 frequencies tend to +1 and n/2 to −1, ⟨t,λ⟩ → 2T−1 with T ~ Beta(n/2,n/2)
and φ(u) → Γ(n/2+1/2)(u/2)^{(1−n)/2}J_{(n−1)/2}(u), whose first zero is j_{(n−1)/2,1} > (n−1)/2; by Hurwitz, nearby distinct
spectra have their first zero nearby); see §5. (3) For n = 2, (iii)-type statements are trivial: φ(u) = (e^{iuλ_1} − e^{iuλ_2})/(iu(λ_1−λ_2))
has zeros only at 2πk/(λ_1−λ_2), |·| ≥ π.

**Verdict A6′: VALID** for (i), (ii), (iii) (level 1). Dependencies: Reduction R, Vandermonde, residue theorem, T3, T5, T7.

## 5. Numerical sanity checks (evidence only; code in `code_blindA/`, outputs in `code_blindA/*.out`, fixed seeds)

**`check_turan_A4_A1.py`.**
- T1, 3000 random instances (n ≤ 6, m ≤ 5, |z_j| ≥ 1, some nearly coincident nodes): max of
  |S_0| / (n(2e(m+n−1)/n)^{n−1} max|S_k|) = 1.0000, attained only for n = 1, |z| = 1 (an equality case); over n ≥ 2: 0.33.
- T2, 400 random instances (n ≤ 5, complex exponents, random J ⊂ I = [0,1]): max ratio to the bound 0.98 (n = 1, where e^{σ|I|}
  is nearly attained); over n ≥ 2: 0.049.
- A4 constants: g(K) = log(2e(K+1))/log((K²+1)/(2K)) is decreasing and > 1 on [1.01, 10^9]; C_K is minimised at K ≈ 5.86
  (C ≈ 6.22, g ≈ 3.28); Nazarov's K = 6 gives g = 3.232, C = 6.217 (his rounded 4(n−1) + 7λr). Smallest admissible K and best
  C(ε): ε = 1: K = 22.6, C = 9.73; ε = 0.5: K = 238, C = 50.1; ε = 0.25: K = 2.8·10^4, C = 2.9·10^3; ε = 0.1: K = 4.6·10^10,
  C = 1.9·10^9. Resulting δ(ε) = 1/(2C(ε/2)) for Problem 1 in the range l ≥ εn: ε = 1: 0.0100; ε = 0.5: 1.7·10^{−4};
  ε = 0.25: 2.4·10^{−8}; ε = 0.1: 2.2·10^{−20}. (Since g(K) − 1 ≈ log(4e)/log(K/2), K_ε ≈ 2(4e)^{1/ε}: δ(ε) = exp(−Θ(1/ε))
  by this method.)
- A1: 2000 random n = 2 sums and discs: N − ⌈2r/π⌉ ≤ 0 always, with equality in 178 cases.

**`check_A5_hciz.py`** (Haar unitaries by QR of complex Ginibre matrices with phase correction, 4·10^5 samples).
- HCIZ with complex a, b: |MC − formula|/s.e. = 0.24 (n = 2), 0.75 (n = 3), 1.32 (n = 4).
- Criterion, distinct x (n = 2, 3, 4): x = (n−1 prescribed points, plus a further zero of the kernel element p):
  |κ_ΛG(x)| ≈ 10^{−16} and MC Φ_Λ(x) is 0 within 1.8 s.e.; for random x, MC agrees with κ_ΛG(x) ≠ 0.
- Confluent x = (y, y, x_3), n = 3 (p(y) = p′(y) = 0, x_3 a further zero): |κ_ΛG| ≈ 2·10^{−16}, MC = 0 within 1.6 s.e.;
  perturbed x_3 and a generic confluent x give nonzero values matching MC (|diff|/s.e. ≤ 2.05). Supports Φ_Λ = κ_ΛG on the
  confluent set.

**`check_A6.py`** (φ evaluated exactly from the divided-difference formula with adaptive multiprecision).
- Hermite–Genocchi: MC over the simplex (4·10^5 Dirichlet(1,…,1) samples) vs the exact formula, n = 6, u = 1.7 − 0.9i:
  agreement within 0.45 s.e.
- Constants of (iii): exact B_64 = 1.0033 (bound 1.5729), B_3 = 1.140 (bound 1.638). F(64, 0.29) = 0.07544. F(n, 0.29)
  decreases in n; F(3, 0.29) = 0.343; F(2, 0.29) = 2.6 (the method fails only at n = 2, which is trivial). Largest c with
  F(64, c) < 1: 0.863; for n = 10^7: 0.9923 (limit √(2 log(1+2/π)) = 0.9926).
- max_{|u| = 0.29√n} |φ(u)e^{−ium} − 1| (= sup over the closed disc, maximum principle), seven spectra (uniform in the disc,
  uniform on the circle, two clusters at ±1, equispaced on [−1,1], roots of unity, one point at −1 and the rest near +1, three
  clusters at the cube roots of unity), n = 64 and 128: largest value 0.040 (two clusters, which maximise |Σμ_k²| = n), matching the
  second-order prediction r²|Σμ_k²|/(2n(n+1)); the proof's bound is 0.0755.
- Nearest zero of φ, i.e. distance from a to the nearest other zero of p (argument principle on circles of radius
  0.25·1.1^k, bisection of the first bracket, secant step; then **independently confirmed** by `verify_A6_zeros.py` with a second
  evaluator, the Taylor series ψ(u) = Σ_j i^j (n−1)!/(n−1+j)! h_j(μ) u^j: Newton converges to the same zero, winding number 0
  on |u| = 0.98|z| and ≥ 1 on |u| = 1.02|z| in every case). Entries: |z| (and |z|/n).

| spectrum (|λ_k| ≤ 1) | n = 8 | n = 16 | n = 32 | n = 64 |
|---|---|---|---|---|
| uniform in the disc | 10.55 (1.32n) | 17.26 (1.08n) | 33.32 (1.04n) | 62.38 (0.97n) |
| uniform on the circle | 7.10 (0.89n) | 13.71 (0.86n) | 26.92 (0.84n) | 55.37 (0.87n) |
| two clusters at ±1 (radius 0.03, rescaled) | 7.07 (0.88n) | 11.97 (0.75n) | 21.04 (0.66n) | 38.73 (0.61n) |
| exact two-point limit: j_{(n−1)/2,1} | 6.99 | 11.66 | 20.54 | 37.69 |
| equispaced on [−1,1] (closed form, zero of order n−1) | 21.99 | 47.12 | 97.39 | 197.92 |
| roots of unity | 11.29 (1.41n) | 23.04 (1.44n) | 46.58 (1.46n) | 93.67 (1.46n) |
| one point at −1, the rest near +1 | 7.56 (0.95n) | 12.78 (0.80n) | 22.64 (0.71n) | 41.43 (0.65n) |
| three clusters at the cube roots of unity | 7.44 (0.93n) | 12.77 (0.80n) | 22.38 (0.70n) | 41.05 (0.64n) |
| for comparison: 0.29√n | 0.82 | 1.16 | 1.64 | 2.32 |

  Notes. (a) Equispaced spectrum λ_k = −1 + (k−1)h, h = 2/(n−1): φ(u) = e^{−iu}((e^{iuh} − 1)/(iuh))^{n−1} exactly (checked
  numerically), i.e. p(z) = e^{−iz}(e^{ihz} − 1)^{n−1}, whose zeros are π(n−1)ℤ, each of order n−1. The scan misplaced this
  high-order zero at n = 8 (21.95 instead of 21.99, a conditioning artefact) and correctly found no zero below 2n+10 for n ≥ 16;
  the table shows the exact value. This p also shows that Langer's collinear bound (n−1) + 2r/π (NOTE §3) is sharp: for every
  ε > 0 the disc D(π(n−1)/2, π(n−1)/2 + ε) contains the two zeros 0 and π(n−1) of order n−1, i.e. 2(n−1) zeros, while the bound
  is 2(n−1) + 2ε/π. (b) The clustered spectra are rescaled by 1/max|λ_k| ≈ 1/1.03, which raises
  their zeros slightly above the two-point Bessel values. (c) Every zero count seen (winding at 1.02|z| ∈ {1,2,3,n}) is far below
  e·1.02|z|, consistent with (ii). (d) Evidence only: over the tested spectra the nearest other zero is at distance ≳ 0.6n
  (decreasing towards the two-cluster value j_{(n−1)/2,1} ~ n/2), i.e. of order n, far beyond the proven 0.29√n.

## 6. Summary

| claim | verdict | level | key idea of the reconstruction |
|---|---|---|---|
| A1 | VALID | 1 | zeros of a 2-term sum form an arithmetic progression of step 2π/|λ_1−λ_2| ≥ π; sin z gives sharpness |
| A4 | VALID | 1 | Lemma 4.2 argument with R = Kr: Turán on segments through the centre plus Blaschke factors; K → ∞ gives 1+ε |
| A5 | VALID | 1 | HCIZ continued to complex arguments gives Φ_Λ = κ_Λ·det[f_k[x_1,…,x_j]] (entire); Newton–Hermite interpolation |
| A6′ | VALID | 1 | Vandermonde kernel ⇒ p(a+·) = C′·(divided difference of e^{iuζ}); Hermite–Genocchi; Jensen; contour integral about the centroid with ρ = (n−1)/|u| |

**Issues found (none fatal; items a written proof must contain):**
1. A1: "exactly when δ ≤ π/2" is for **open** discs; for closed discs the threshold is δ < π/2.
2. A4: the interval Turán lemma with complex exponents must carry the factor e^{|I|max|Re λ_k|}; its derivation from Turán's
   power-sum lemma needs the shift p ↦ e^{σt}p because that lemma assumes |z_j| ≥ 1 (done in T2). The draft's display of the
   Lemma 4.2 bound has a harmless sign slip inside the log.
3. A5: HCIZ is usually stated for Hermitian matrices; using it at x ∈ ℂ^n and complex Λ needs the analytic-continuation step
   (Step 1). The confluent case (repeated x_j) needs Φ_Λ = κ_Λ·G with G **entire** (Step 2) plus the Hermite-interpolation
   lemma (Step 3); "by continuity" alone would not give the "only if" direction for repeated points.
4. A6′(ii): the inequality N ≤ (n−1) + eR at R = 1/e only gives N ≤ n; the conclusion "no zero in D(a,1/e) other than a"
   needs the strict form of Jensen's inequality (each zero in D(0,R) contributes > 1).
5. A6′(iii): true as stated, and stronger than stated: it holds for every n (n ≥ 3 by the same estimate, n ≤ 2 trivially) and
   with 0.86√n for n ≥ 64. Numerically the true zero-free radius around an (n−1)-fold zero is of order n (table above).
