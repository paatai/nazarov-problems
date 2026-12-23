Curated by Paata Ivanisvili

# Problem N125: a sum of n exponentials with frequencies in the unit disc has at most (n−1) + Cr zeros in every disc of radius r

Constructor A. Tuesday 22 December 2026; started 04:36 PT, first complete version 04:50 PT, re-read 04:53 PT.

**Status: PROVED (answer to the question of the sheet: yes).** There is an absolute constant δ > 0 as asked in Problem 1 of F. Nazarov (Zap. Nauchn. Sem. POMI 201 (1992), p. 120). The proof is elementary and self-contained: divided differences, Cauchy's estimates, Jensen's inequality for expectations, and the choice of two radii. It covers all n, all l and all centres at once; the known results for l = 1 and for l ≥ εn are not used. *Not claimed:* a good value of δ; anything on the question whether for r ≤ εn even one zero more than n−1 is possible (Section 5).

---

# 1. Claims

> **Notation.** D = d/dz. For a monic polynomial Q of degree n ≥ 1 let V_Q be the space of the entire functions p with Q(D)p = 0. If Q has the simple roots μ_1,…,μ_n, then V_Q consists of the sums Σ_k c_k e^{μ_k z}; in general it is spanned by the functions z^i e^{μz}, μ a root of Q of multiplicity > i. Zeros are counted with multiplicity.
>
> **Theorem 1.** There is an absolute constant C with the following property. Let n ≥ 1, let Q be a monic polynomial of degree n all of whose roots lie in one closed disc of radius Δ ≥ 0, and let p ∈ V_Q, p ≢ 0. Then every closed disc of radius r > 0 contains at most
>  (n−1) + CΔr
> zeros of p. (C = 3500 is admissible.)
>
> **Corollary 2 (Problem 1).** Let 0 < δ < 1/C. For all n, l ∈ ℕ no sum p(z) = Σ_{k=1}^n c_k e^{iλ_k z} ≢ 0 with λ_k ∈ ℂ, |λ_k| ≤ 1, has l+n−1 zeros in a disc of radius δl.
>
> **Corollary 3.** Let n ≥ 2 and p̃(z) = Σ_{k=1}^n c_k e^{λ̃_k z} ≢ 0 with |λ̃_k| ≤ n−1, let z ∈ ℂ, and let z_1, z_2, … be the zeros of p̃, enumerated so that |z−z_j| is nondecreasing. Then |z−z_j| ≥ γ (j−(n−1))/(n−1) for all j, with γ = 1/C.
>
> **Corollary 4.** (a) Let U ⊂ ℂ be a set of diameter d and let the roots of Q lie in a set of diameter d′. Then every p ∈ V_Q∖{0} has at most (n−1) + Cdd′ zeros in U. (b) Let p be as in Theorem 1, z_0 ∈ ℂ and m(t) = (2π)^{−1}∫_0^{2π} log|p(z_0+te^{iθ})| dθ. Then m(t_2) − m(t_1) ≤ (n−1) log(t_2/t_1) + CΔ(t_2−t_1) for 0 < t_1 < t_2.

**Claim ledger**

| # | Claim | Tag |
|---|---|---|
| 1 | Lemma 2.1 (identity), Lemma 2.2 (contraction inequality), Lemma 2.3 (Dirichlet averages), Lemma 2.4 (a sum) | [proved] |
| 2 | Theorem 1 | [proved] |
| 3 | Corollaries 2, 3, 4 | [proved] |
| 4 | Section 4: what is sharp | [proved] |
| 5 | Section 6: test of the identity and of the size of the operator for n ≤ 96 | [numerical], not used |

**Black boxes:** none beyond textbook facts (Newton interpolation, the Hermite–Genocchi formula, Cauchy's formula, Jensen's inequality, the Gamma representation of the uniform distribution on a simplex; for Corollary 4(b) Jensen's formula).

---

# 2. Four lemmas

**Setting.** n ≥ 1, N ≥ n are integers and q = N−n ≥ 0. Q(x) = ∏_{k=1}^n (x−μ_k) = Σ_{j=0}^n κ_j x^j. z_1,…,z_N ∈ ℂ, repetitions allowed, and B(z) = ∏_{j=1}^N (z−z_j). For w ∈ ℂ let

  G_w(x) = x^N ∫_{Δ_N} exp( x(t_0w + t_1z_1 + … + t_Nz_N) ) dt,

where Δ_N = {t ∈ ℝ^{N+1}: t_j ≥ 0, Σt_j = 1} and dt is the Lebesgue measure in (t_1,…,t_N), of total mass 1/N!. G_w is an entire function. Let F_w(x) = Σ_{k=0}^{n−1} F_k(w)x^k be the unique polynomial of degree < n for which (G_w−F_w)/Q is entire (the Hermite interpolation polynomial of G_w at the roots of Q).

**Lemma 2.1 (identity).** *Let p ∈ V_Q vanish at z_1,…,z_N (with multiplicity: p = Bh, h entire). Then for all w ∈ ℂ*

  h(w) = Σ_{k=0}^{n−1} F_k(w) p^{(k)}(0). (2.1)

*Proof.* Newton's formula with the nodes z_1,…,z_N reads p(w) = L(w) + B(w)·p[z_1,…,z_N,w], where L is the Hermite interpolation polynomial of p at these nodes. Here L = 0, so h(w) = p[z_1,…,z_N,w], first for w ∉ {z_j}, then for all w, since both sides are entire in w. By the Hermite–Genocchi formula

  h(w) = ∫_{Δ_N} p^{(N)}(t_0w + Σ_{j≥1} t_jz_j) dt. (2.2)

Write p(z) = Σ c_{μ,i} (∂_x^i e^{xz})|_{x=μ}, a finite sum over the roots μ of Q and 0 ≤ i < multiplicity of μ. For the function z ↦ e^{xz} the right side of (2.2) is G_w(x). So h(w) = Σc_{μ,i} G_w^{(i)}(μ) = Σc_{μ,i} F_w^{(i)}(μ) = Σ_k F_k(w) Σc_{μ,i} (∂_x^i x^k)|_{x=μ} = Σ_k F_k(w) p^{(k)}(0), because x^k = ∂_z^k e^{xz}|_{z=0}. ∎

**Lemma 2.2 (contraction inequality).** *Let M > max_k|μ_k| and ρ > 0, and put*

  Q⁺ = max_{|ζ|=M}|Q(ζ)|, Q⁻ = min_{|ζ|=M}|Q(ζ)|, B⁺ = max_{|z|=ρ}|B(z)|,
  Φ = max{ N! ∫_{Δ_N} exp(Re ζ(t_0w + Σ_{j≥1} t_jz_j)) dt : |ζ| = M, |w| = ρ },
  S = (Q⁺/Q⁻)·(B⁺/ρ^N)·Φ·Σ_{k=0}^{n−1} (n−k)(Mρ)^{N−k} k!/N!. (2.3)

*If S < 1, then no p ∈ V_Q∖{0} vanishes at z_1,…,z_N.*

*Proof.* Let p = Bh ∈ V_Q and H = max_{|z|=ρ}|h|. For |x| < M

  F_w(x) = (2πi)^{−1}∮_{|ζ|=M} (G_w(ζ)/Q(ζ))·(Q(ζ)−Q(x))/(ζ−x) dζ;

the right side is a polynomial in x of degree < n, and G_w(x) minus it is Q(x)·(2πi)^{−1}∮ G_w(ζ)/(Q(ζ)(ζ−x)) dζ. As (Q(ζ)−Q(x))/(ζ−x) = Σ_{j=1}^n κ_j Σ_{k=0}^{j−1} x^kζ^{j−1−k},

  F_k(w) = (2πi)^{−1}∮_{|ζ|=M} (G_w(ζ)/Q(ζ)) Σ_{j=k+1}^n κ_jζ^{j−1−k} dζ.

By Cauchy's estimate |κ_j|M^j ≤ Q⁺. So |F_k(w)| ≤ (n−k)M^{−k}(Q⁺/Q⁻) max_{|ζ|=M}|G_w(ζ)|, and |G_w(ζ)| ≤ (M^N/N!)Φ if |ζ| = M, |w| = ρ. Again by Cauchy's estimate |p^{(k)}(0)| ≤ k!ρ^{−k}B⁺H. We insert this into (2.1) and get |h(w)| ≤ S·H for |w| = ρ, that is H ≤ SH. If S < 1, then H = 0 and h ≡ 0. ∎

**Lemma 2.3.** *Let b_0,…,b_N be real numbers with b_j < N+1. Then N!∫_{Δ_N} exp(Σ_jt_jb_j) dt ≤ ∏_{j=0}^N (1 − b_j/(N+1))^{−1}.*

*Proof.* Let t be uniformly distributed on Δ_N, and let T be independent of t with density s^Ne^{−s}/N! on (0,∞). Then E_j = Tt_j, 0 ≤ j ≤ N, are independent with density e^{−s}, and 𝔼T = N+1. Put X = Σt_jb_j. By Jensen's inequality for the expectation in T, e^X = exp(X·𝔼T/(N+1)) ≤ 𝔼_T exp(XT/(N+1)). Hence 𝔼e^X ≤ 𝔼exp(Σ_jE_jb_j/(N+1)) = ∏_j(1−b_j/(N+1))^{−1}. ∎

**Lemma 2.4.** *Let 0 < β ≤ 1/(2e). Then Σ_{k=0}^{n−1} (n−k)(βn)^{N−k} k!/N! ≤ 4eβ^{q+1}.*

*Proof.* Let k = n−1−j, 0 ≤ j ≤ n−1. First N! ≥ (n−1)!·n^{q+1}. Secondly (n−1)!/(n−1−j)! ≥ ((n−1)/e)^j: for m = n−1 ≥ 1 the logarithm is decreasing, so Σ_{i=0}^{j−1}log(1−i/m) ≥ ∫_0^j log(1−x/m)dx = −(m−j)log(1−j/m) − j ≥ −j. Thirdly (n/(n−1))^j ≤ (1+1/(n−1))^{n−1} ≤ e. (For n = 1 only j = 0 occurs.) So k!/N! ≤ e(e/n)^j n^{−q−1}, and the term with index k is at most (j+1)(βn)^{q+1+j}e(e/n)^jn^{−q−1} = eβ^{q+1}(j+1)(eβ)^j. The sum over j is at most eβ^{q+1}(1−eβ)^{−2} ≤ 4eβ^{q+1}. ∎

We shall use for complex u with |u| ≤ 1/2

  |log(1−u) + u| ≤ Σ_{m≥2}|u|^m/m ≤ |u|²/(2(1−|u|)) ≤ |u|². (2.4)

---

# 3. Proof of Theorem 1

If Δ = 0, then p is e^{μz} times a polynomial of degree < n and has at most n−1 zeros. Let Δ > 0. Replacing p(z) by p(z/Δ) we may assume Δ = 1.

**Normalization.** Let p ∈ V_Q∖{0} have N ≥ n zeros z_1,…,z_N in a closed disc of radius r (N of its zeros, not necessarily all). Let μ̄ and z̄ be the arithmetic means of the μ_k and of the z_j. They lie in the closed discs that contain the μ_k and the z_j, respectively. Replace p(z) by e^{−μ̄z}p(z+z̄). The new function is in V_{Q_1}∖{0}, Q_1(x) = Q(x+μ̄), and vanishes at the points z_j−z̄. So we may and do assume

  Σ_kμ_k = 0, |μ_k| ≤ 2; Σ_jz_j = 0, |z_j| ≤ 2r. (3.1)

**Step 1 (r ≤ n/960).** *There are at most n−1+⌈190r⌉ zeros in a closed disc of radius r; if r ≤ 1/450, there are at most n−1.*

Let β = 1/60, so r ≤ βn/16. Let q = 0 if r ≤ 1/450 and q = ⌈190r⌉ otherwise, and suppose that there are N = n+q zeros. We apply Lemma 2.2 with

  M = (βn/r)^{1/2}, ρ = (βnr)^{1/2}, Mρ = βn.

Since βn/r ≥ 16, we have M ≥ 4 ≥ 2|μ_k| and ρ ≥ 4r ≥ 2|z_j|.

(a) *Q⁺/Q⁻.* For |ζ| = M, by (2.4) and Σμ_k = 0, |log|Q(ζ)| − n log M| = |Σ_kRe log(1−μ_k/ζ)| ≤ Σ_k|μ_k|²/M² ≤ 4n/M² = 4r/β. So Q⁺/Q⁻ ≤ e^{8r/β} = e^{480r}.

(b) *B⁺.* For |z| = ρ, by (2.4) and Σz_j = 0, log|B(z)| − N log ρ ≤ Σ_j|z_j|²/ρ² ≤ 4r²N/ρ² = 4rN/(βn) = 240r + 240rq/n ≤ 240r + q/4.

(c) *Φ.* Let |ζ| = M, |w| = ρ, b_0 = Re ζw, b_j = Re ζz_j. Then |b_0| ≤ Mρ = βn, |b_j| ≤ 2rM = 2(βnr)^{1/2} ≤ βn/2 for j ≥ 1, and Σ_{j≥1}b_j = 0. By Lemma 2.3 and (2.4)
 log Φ ≤ b_0/(N+1) + b_0²/(N+1)² + Σ_{j≥1}b_j²/(N+1)² ≤ β + β² + 4βnrN/(N+1)² ≤ β+β²+4βr ≤ 0.02 + r.

(d) *The sum in (2.3)* is at most 4eβ^{q+1} ≤ 0.182·60^{−q} by Lemma 2.4.

Together S ≤ 0.182·e^{0.02}·e^{721r}·(e^{1/4}/60)^q ≤ 0.19·e^{721r−3.8q}. If r ≤ 1/450 and q = 0, then S ≤ 0.19·e^{1.61} < 1. If q = ⌈190r⌉, then 3.8q ≥ 722r and S ≤ 0.19 < 1. In both cases this contradicts Lemma 2.2.

**Step 2 (all r > 0).** *There are at most max{2n, 64e⁴r} zeros in a closed disc of radius r.*

Suppose that there are N zeros, where N is an integer with N > max{2n, 64e⁴r}. We use (3.1) and apply Lemma 2.2 with M = 4 and ρ = 8r. Then |μ_k|/M ≤ 1/2, |z_j|/ρ ≤ 1/4 and Mρ = 32r.
As in (a) and (b), Q⁺/Q⁻ ≤ exp(2Σ|μ_k|²/M²) ≤ e^{n/2} and B⁺/ρ^N ≤ exp(Σ|z_j|²/ρ²) ≤ e^{N/16}. In (c) we have |b_0| ≤ 32r and |b_j| ≤ 8r; since N ≥ 64r, all |b_j| ≤ (N+1)/2 and log Φ ≤ 1/2+1/4+64r²N/(N+1)² ≤ 3/4+r.
For 0 ≤ k < n let m = N−k > N/2. Since N!/k! ≥ m!, we have (32r)^mk!/N! ≤ (32r)^m/m! ≤ (32er/m)^m. The function m ↦ (32er/m)^m is decreasing for m ≥ 32r, and N/2 ≥ 32r. So this is at most (64er/N)^{N/2} ≤ e^{−3N/2}. As Σ_{k<n}(n−k) ≤ n² ≤ e^n ≤ e^{N/2} and r ≤ N/3000,

  log S ≤ n/2 + N/16 + 3/4 + r + N/2 − 3N/2 ≤ (1/4+1/16+1/3000+1/2−3/2)N + 3/4 < −0.68N + 3/4 < 0,

because N ≥ 2. This contradicts Lemma 2.2.

**End of the proof.** Let ν be the number of zeros of p in a closed disc of radius r. If r ≤ 1/450 and r ≤ n/960, then ν ≤ n−1. If 1/450 < r ≤ n/960, then ν ≤ n−1+190r+1 ≤ (n−1)+640r. If r > n/960, then by Step 2 either ν ≤ 64e⁴r ≤ 3495r, or ν ≤ 2n ≤ (n−1)+2n ≤ (n−1)+1920r. In all cases ν ≤ (n−1)+3500r. ∎

**Proof of Corollary 2.** A disc of radius δl, open or closed, contains at most (n−1)+Cδl < (n−1)+l zeros, and the number of zeros is an integer. ∎

**Proof of Corollary 3.** The closed disc with centre z and radius |z−z_j| contains z_1,…,z_j. By Theorem 1 with Δ = n−1, j ≤ (n−1)+C(n−1)|z−z_j|. ∎

**Proof of Corollary 4.** (a) A set of diameter d lies in a closed disc of radius d. (b) If ν(t) is the number of zeros of p in the closed disc of radius t about z_0, then m(t_2)−m(t_1) = ∫_{t_1}^{t_2}ν(t)dt/t by Jensen's formula. ∎

**Remark 3.1 (why it works).** Q(D)p = 0 allows us to express the N-th derivative of p through the first n ones, and h = p/B is an average of N-th derivatives. The two radii M and ρ belong to the frequencies and to the zeros. After centring, Q and B are monomials up to factors e^{O(n/M²)} and e^{O(Nr²/ρ²)} on the circles of radius M and ρ. On the other hand the N-th derivative is small compared with the lower ones only if Mρ is at most a small multiple of n; then one gains β^{q+1}. With Mρ = βn both errors are at least of size r/β, and M = (βn/r)^{1/2}, ρ = (βnr)^{1/2} makes both equal to it. So the total loss is e^{O(r)}, independent of n, and it is paid by O(r) additional zeros. An argument with only one large circle (for the zeros, as in the applications of Jensen's formula and Turán's lemma) loses a factor e^{cn}.

**Remark 3.2 (mean square radii).** The proof uses only Σ|μ_k−μ̄|² and Σ|z_j−z̄|², besides crude bounds for the maxima. So with the root mean square spreads σ_μ, σ_z of the frequencies and of the N zeros the loss in Step 1 is e^{O(σ_μσ_z)}, if max|μ_k−μ̄| ≤ M/2 and max|z_j−z̄| ≤ ρ/2 for M² = βnσ_μ/σ_z, ρ² = βnσ_z/σ_μ.

---

# 4. What is sharp

- *The coefficient of n−1.* p(z) = (e^{iz/(n−1)}−1)^{n−1} (n ≥ 2) has the frequencies k/(n−1), 0 ≤ k ≤ n−1, and a zero of order n−1 at 0.
- *The term CΔr for r ≥ π(n−1).* p(z) = e^{−iz}(e^{2iz/(n−1)}−1)^{n−1} has n frequencies in [−1,1] and zeros of order n−1 at the points π(n−1)m, m ∈ ℤ. For r ≥ π(n−1) the closed disc of radius r about 0 contains (n−1)(1+2⌊r/(π(n−1))⌋) ≥ (n−1)+r/π zeros. So for r ≥ π(n−1) the maximal number of zeros lies between (n−1)+r/π and (n−1)+Cr.
- *Small r.* For r ≤ 1/450 (0.26 by `targets/exp-sum-zeros`) the maximal number is n−1. For constant < r ≤ εn we do not know whether n zeros are possible at all; see Section 5.

---

# 5. The question of the sheet, and what remains

Problem 1 asks for an absolute δ > 0 such that no p with n frequencies in the closed unit disc has l+n−1 zeros in a disc of radius δl, for any l ∈ ℕ. **Corollary 2 is a positive answer for all n and l.** Corollary 3 is the inequality with the universal constant γ in §4.1 of Nazarov's paper of 1993. Corollary 4(a) contains the uniform bound for the excess over n−1 in discs of radius 1, which the sheet lists as open, and answers for bounded sets the question about a bound for the excess that does not depend on the number of exponentials.

*Not decided here* (it is not part of the problem, but the sheet mentions it): the stable non-vanishing hypothesis (H): there is ε > 0 such that p has at most n−1 zeros in every disc of radius r ≤ εn. (H) is stronger than Theorem 1 for r ≤ εn. The loss e^{O(r)} in Step 1 is estimated by absolute values, so Step 1 cannot give (H).

---

# 6. Numerical test (evidence only)

For random centred frequencies in the unit disc and random centred points z_j in a disc of radius r the identity (2.1) (with p[z_1,…,z_N,w] on the left, which is valid for every p ∈ V_Q) was checked with up to 420 digits for (n,q,r) = (24,0,0.05), (24,1,0.2), (48,0,0.2), (48,2,0.4), (96,2,1): relative errors below 10^{−20}. The norm Σ_k|F_k(w)|k!ρ^{−k}·max_{|z|=ρ}|B| with β = 1/6 was between 10^{−5} and 10^{−2}, much smaller than the bound S.

---

# 7. Literature

**Read for this report.**
- The two sources, as quoted verbatim on the sheet N125.
- A. Khovanskii, S. Yakovenko, *Generalized Rolle theorem in ℝⁿ and ℂ*, J. Dynam. Control Systems 2 (1996), 103–123 (full text on the page of the second author). Theorem 2: excess ≤ π^{−1}𝓛(Λ) diam U for convex U, hence O(√n). §3.4, item 1: for a spectrum that fills a domain "It is not clear for the moment whether the Chebyshev excess indeed increases to infinity as #Λ → ∞." Corollary 4(a) answers this: for bounded U and bounded Λ the excess stays bounded. Item 2 there asks for the size of discs with excess 0; this is hypothesis (H) of Section 5 and stays open.
- A. J. van der Poorten, *On the number of zeros of functions*, Enseign. Math. 23 (1977), pp. 27–29 (text at e-periodica). Bounds quoted there for a sum of order σ with frequencies of modulus ≤ Ω in a disc of radius R: 3(σ−1)+4ΩR (Tijdeman 1971), 2(σ−1)+5ΩR (Waldschmidt), 2(σ−1)+(4/π)ΩR (Voorhoeve 1976, by a different argument), and σ−1 if R < 1/(8Ω) and σ > 4 (Voorhoeve, with an idea of Hayman). The bound of Voorhoeve with 2(σ−1) is not on the sheet.
- O. Friedland, arXiv:2606.24823 (June 2026), a new proof of the Turán–Nazarov inequality. Lemma B.1: at most C(m+σr) zeros. No bound with the coefficient 1.
- Tijdeman 1971, Hayman 1973, Claeys–Wielonsky 2013, Novak 2022: as on the sheet.

**Searched on 22 December 2026.** arXiv (8 queries: exponential polynomials, exponential sums, quasipolynomials with zeros, disc, number of zeros, Chebyshev excess, local valency), zbMATH Open (6), Crossref (3), web (3). No bound (n−1)+O(Δr), and no later text on Problem 1 or on the question of Khovanskii and Yakovenko. Not seen: M. Voorhoeve, *Zeros of exponential polynomials*, thesis, Leiden 1977, 72 pp.; its results are described in the survey of van der Poorten.

**Verdict.** Theorem 1 and Corollaries 2–4: NEW AS FAR AS WE CAN TELL. The tools (Newton interpolation, the Hermite–Genocchi formula, reduction of a functional modulo the characteristic polynomial) are classical; the choice of two radii, one for the frequencies and one for the zeros, seems to be new.

---

# 8. The steps an auditor should attack hardest

1. Lemma 2.1: the reduction of G_w modulo Q, in particular for multiple roots, and the order of the quantifiers (F_w depends on Z and w, not on p).
2. Lemma 2.2: the bound for F_k (Cauchy's estimate for κ_j on the same circle; the factor n−k), and the use of p = Bh on |z| = ρ. No information on h is used except H < ∞.
3. Step 1: the conditions M ≥ 2|μ_k|, ρ ≥ 2|z_j| (this is where r ≤ βn/16 is needed), and the exponent of β in Lemma 2.4: for q = 0 the sum starts with k = n−1 and gives β, not 1.
4. Step 1(b): the sum over N = n+q points, not over n.
5. Step 2: N ≥ 2n is used for m > N/2; N > 64e⁴r for the decay.
6. The normalization (3.1): the N selected zeros are centred at their own mean, so the disc of radius r becomes one of radius 2r.

---

# Errata after the audit

Audited version: md5 1371f2cb0c2ed142c3adeb8998c2c3e2. No step of a proof and no constant changes. Sources: `audit_hostile_A.md`, Section 7 (R1–R3), and `blind_reconstruction_A.md`, Section 4.

- **E1 (Corollary 3).** Theorem 1 is stated for r > 0. If |z−z_j| = 0, then j ≤ n−1, because the order of a zero is at most n−1, and the inequality is trivial.
- **E2 (Section 4).** The frequencies ω^k, ω = e^{2πi/n}, k = 0, …, n−1, show that C ≥ 1: for nonzero coefficients the disc |z| ≤ r contains (n/π)·sin(π/n)·r + O(1) zeros as r → ∞ with n fixed, and (n/π)·sin(π/n) → 1 as n → ∞. So δ ≤ 1 is necessary in Problem 1.
- **E3 (Section 7, last paragraph).** The thesis of M. Voorhoeve (Leiden 1977) was not seen, and the survey of van der Poorten, submitted in October 1976, does not mention it. The words "its results are described in the survey of van der Poorten" are withdrawn. Khovanskii and Yakovenko (1996) report from his work only the bound 2(n−1) + (4/π)Δr for discs of arbitrary radius.
- **E4 (Corollary 2).** ℕ means {1, 2, …}. For l = 0 the statement is false if a disc of radius 0 is a point: (e^{iz/(n−1)} − 1)^{n−1}, n ≥ 2, is a sum of n exponentials with frequencies in [0,1] and has n−1 = l+n−1 zeros at 0.
