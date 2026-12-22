Curated by Paata Ivanisvili

# Blind reconstruction S (level 1): two very different degrees, and very lacunary sequences

*Statements:* `blind_statements_S.md`, md5 36b1f7e43bbdc1d7b56c18032a2c2c5d. *Final version*, 22 December 2026, 15:55 PT (first version 15:52 PT; since then: the second proof of S1, the numerical check and the literature; the proofs of version 1 are unchanged).

*What I have read:* the statements file; on the sheet N148 (md5 2d6d29ef3558cf7c1887c5b6d6aa50e4) the paragraph "Setting" and Theorem 2. *Disclosure:* before I read the rules I listed the file names of the target folder (no content). To find Theorem 2 on the sheet I printed the first 46 characters of the heads of all paragraphs; two of them were "Theorem 4 (two very different degrees)" and "Theorem 4. We use Theorem 2 with N=n'". Nothing else of Theorem 4 was read.

## Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| S1 | **VALID** | c = 1/256; the hypothesis m ≤ cβ² can be weakened to m ≤ 1/e |
| S2 | **VALID** | with exactly the stated constants |
| S3 | **VALID**, if "height j" is read as "height j + O_β(1)" | for the lower bound of 1/M_j a shift of the height by at most C/β is needed, and a shift of at least c/β cannot be avoided (Section 3) |

*Imported:* only Theorem 2 of the sheet (as allowed; the second proof of S1 does not use it, but Pólya's, Bernstein's and Harnack's inequalities): *Let ‖f‖ = 1, 5 ≤ s ≤ Λ < ∞, N ≥ 1, E_N(f) ≤ e^{−Λ}, 0 < ε ≤ 1, h = min(1, εs/(4N)), p = (Λ−1)/((1+ε)(s+2)). If |L_s(f)| ≤ h/4, then |L_Λ(f)| ≤ 2h(2|L_s(f)|/h)^p. If ε = 1 and p ≥ 2, then always |L_s(f)| ≥ |L_Λ(f)| + min(|L_Λ(f)|, h/32).*

Notation: L_s = L_s(f). If s ≥ s′, then L_s ⊂ L_{s′}.

## 1. Proof of S1

Let c = 1/256. I prove more: *the conclusion of S1 holds for 0 < m ≤ 1/e.* Since ℓ′ ≥ ℓ, we have m′ ≤ m.

*Case A: β/256 < m ≤ 1/e.* Then log(1/m′) ≥ log(1/m) ≥ 1 > cβ/m ≥ cβ·min(n′/n, 1/m).

*Case B: m ≤ β/256.* Put s = max(ℓ, 32n′m). Then

- s ≥ ℓ ≥ 5, and s ≤ ℓ′/8, because ℓ ≤ ℓ′/8 and 32n′m ≤ βn′/8 ≤ ℓ′/8. In particular ℓ′ ≥ 40.
- s/(4n′) ≤ ℓ′/(32n′) ≤ 1/16. So for ε = 1, N = n′ the number h of Theorem 2 is h = s/(4n′) ≤ 1/16, and h ≥ 8m.
- |L_s| ≤ |L_ℓ| = m ≤ h/8 ≤ h/4.

Theorem 2 with ε = 1, N = n′, Λ = ℓ′ gives m′ ≤ 2h(2m/h)^p ≤ 4^{−p} with p = (ℓ′−1)/(2(s+2)). As s+2 ≤ (7/5)s and ℓ′−1 ≥ (39/40)ℓ′, we have p ≥ (39/112)·ℓ′/s, so

  log(1/m′) ≥ p·log 4 ≥ 0.48·ℓ′/s.  (1.1)

If s = ℓ ≤ 2n, then ℓ′/s ≥ βn′/(2n), and log(1/m′) ≥ 0.24·β·n′/n. If s = 32n′m, then ℓ′/s ≥ β/(32m), and log(1/m′) ≥ 0.015·β/m. Both numbers are larger than 1/256. ∎

*Remarks.* (1) The idea: the level s between ℓ and ℓ′ is chosen so large that the natural length s/(4n′) of Theorem 2 exceeds m. (2) No assumption on E_n(f) is used. (3) Some upper bound for m is necessary: let β = 1, n′ ≥ 40, ℓ′ = n′, n = ℓ = 5. The trigonometric polynomial f(x) = T_{2n′}(sin(x/2)/sin(3/4))/T_{2n′}(1/sin(3/4)) has degree n′ and norm 1, and |f| ≤ 2e^{−1.86n′} ≤ e^{−ℓ′} on an arc of length 3. So m′ ≥ 3 and log(1/m′) < 0.

**Second proof of S1, without Theorem 2** (with a smaller c). *Lemma.* Let ‖f‖ = 1, s ≥ 5, Λ ≥ 8s, N ≥ 1, E_N(f) ≤ e^{−Λ}, h = min(1, s/(4N)) and |L_s(f)| < h. Then |L_Λ(f)| ≤ 520·e^{−Λ/(4.73s)}.

*Proof.* Let P ∈ 𝒯_N, ‖f−P‖ ≤ e^{−Λ}; so ‖P‖ ≤ 2. Let J be a closed arc of length h. It contains a point x₀ with |f(x₀)| > e^{−s}, so |P(x₀)| ≥ ½e^{−s}. Let F(z) = P(x₀+z). By Bernstein's inequality |F(z)| ≤ 2e^{N|Im z|} ≤ 2e^{2s} for |z| ≤ 8h. Let z_1, …, z_ν be the zeros of F in |z| ≤ 4h, and let F = b·g with the Blaschke product b of these zeros for the disc |z| < 8h. Then |g| ≤ 2e^{2s} in this disc and |g(0)| ≥ 2^ν|F(0)| ≥ 2^ν·½e^{−s}. So 2^ν ≤ 4e^{3s} and ν ≤ 4.73s. The function u = log(2e^{2s}) − log|g| is harmonic and ≥ 0 in |z| < 4h, and u(0) ≤ 3s + log 4. By Harnack's inequality u ≤ (5/3)u(0) for |z| ≤ h, so |g| ≥ 2^{−7/3}e^{−3s} ≥ e^{−3.33s} there. For real x with |x| ≤ h we have |b(x)| ≥ ∏|x−z_i|/(8.5h). On L_Λ(f) ∩ J, |P| ≤ 2e^{−Λ}. So for x₀+x ∈ L_Λ(f) ∩ J
∏|x−z_i| ≤ (8.5h)^ν·2e^{−Λ+3.33s} ≤ (8.5h)^ν·e^{−(Λ−3.47s)}
(for ν = 0 this is impossible). Pólya's inequality (the set of real x with |p(x)| ≤ (r/4)^ν has measure at most r for every monic polynomial p of degree ν ≥ 1) gives |L_Λ(f) ∩ J| ≤ 34h·e^{−(Λ−3.47s)/ν} ≤ 71h·e^{−Λ/(4.73s)}. At most 2π/h + 1 ≤ 7.3/h arcs J cover 𝕋. ∎

*S1 from the lemma.* Let m ≤ β/256 (Case A is as before) and s = max(ℓ, 32n′m). As before 5 ≤ s ≤ ℓ′/8 and |L_s(f)| ≤ m < s/(4n′) = h. So with q = ℓ′/s, log(1/m′) ≥ q/4.73 − log 520; also log(1/m′) ≥ log(1/m) ≥ 1. The larger one of these two numbers is at least q/35. As q ≥ βn′/(2n) or q ≥ β/(32m), S1 follows with c = 1/1120. ∎

## 2. Proof of S2

**The recursion.** Let t_j = ρ_{j−1}n_j/48, so d_j = ⌊t_j⌋. We have t_1 = n_1/48 ≥ 10. For j ≥ 2, n_j ≥ 144βn_{j−1}/ρ_{j−1} gives t_j ≥ 3βn_{j−1} ≥ 3βn_1 ≥ 15. If t ≥ k for an integer k ≥ 1, then ⌊t⌋ ≥ (k/(k+1))t. So

  d_1 ≥ 10,  d_j ≥ (10/11)t_j for all j,  d_j ≥ (15/16)·3βn_{j−1} ≥ 2.8βn_{j−1} ≥ βn_{j−1} + 9 for j ≥ 2.  (2.1)

As βn_j ≥ 5, βn_j + 2 ≤ (7/5)βn_j. So (βn_j+2)/(2d_j) ≤ (7/5)·(11/10)·24·β/ρ_{j−1} = 36.96·β/ρ_{j−1} ≤ 68β/ρ_{j−1}. This is the first claim. Note that ρ_j < ρ_{j−1}/17.

**Two families of polynomials.** (a) For an even integer m ≥ 2 let K_m(x) = (sin(mx/2)/(m·sin(x/2)))². This is an even trigonometric polynomial of degree m−1 with 0 ≤ K_m ≤ 1, K_m(0) = 1, K_m(π) = 0, and

  1 − K_m(x) ≤ m²x²/12 for all real x;  K_m(x) ≤ (π/(mx))² for 0 < |x| ≤ π.  (2.2)

Indeed, D = sin(mx/2)/(m·sin(x/2)) is the mean of the m numbers cos(kx), k = −(m−1)/2, …, (m−1)/2. As cos u ≥ 1 − u²/2 and the mean of k² is (m²−1)/12, D ≥ 1 − (m²−1)x²/24, and D² ≥ 2D − 1. The second bound follows from |sin(x/2)| ≥ |x|/π.

(b) For an integer d ≥ 1 let G_d(y) = Σ_{k=d}^{2d−1} C(2d−1,k)·y^k(1−y)^{2d−1−k}. This is a polynomial of degree at most 2d−1. For 0 ≤ y ≤ 1 we have 0 ≤ G_d(y) ≤ 1, 1 − G_d(y) = G_d(1−y) (replace k by 2d−1−k), G_d(0) = 0, and

  G_d(y) ≤ 4^{d−1}y^d,  1 − G_d(y) ≤ 4^{d−1}(1−y)^d,  (2.3)

because the sum of C(2d−1,k) over d ≤ k ≤ 2d−1 is 4^{d−1} and y^k ≤ y^d.

**The function.** Let m_j be the largest even integer with m_j ≤ 1 + 12/ρ_{j−1}. As ρ_{j−1} ≤ 1,

  11/ρ_{j−1} ≤ 12/ρ_{j−1} − 1 < m_j ≤ 13/ρ_{j−1}.  (2.4)

Let v_j = G_{d_j}(K_{m_j}(x)), f_0 = 1, f_j = f_{j−1}(1−v_j). All these functions are real, even trigonometric polynomials with values in [0,1].

*Degree.* deg v_j ≤ (2d_j−1)(m_j−1) ≤ 2d_j·12/ρ_{j−1} ≤ n_j/2. As n_{i+1} ≥ 2n_i, deg f_j ≤ ½(n_1+…+n_j) ≤ n_j.

*Near 0.* Let |x| ≤ ρ_j. By (2.2), (2.3), (2.4)
1 − v_j(x) ≤ ¼·(4·(13x/ρ_{j−1})²/12)^{d_j} = ¼·((13/√3)·|x|/ρ_{j−1})^{2d_j} ≤ ¼·(17ρ_j/ρ_{j−1})^{2d_j} = ¼·e^{−βn_j−2}.
All factors are in [0,1], so

  0 ≤ f_i(x) ≤ ¼·e^{−βn_j−2} for all i ≥ j and |x| ≤ ρ_j.  (2.5)

*Away from 0.* Let j ≥ 2 and ρ_{j−1} ≤ |x| ≤ π. Then K_{m_j}(x) ≤ (π/11)² < 0.082, and by (2.3) and (2.1)
v_j(x) ≤ ¼·(0.328)^{d_j} ≤ ¼·e^{−d_j} ≤ ¼·e^{−βn_{j−1}−9}.

*Convergence.* Let j ≥ 2. For |x| ≤ ρ_{j−1} we use (2.5) for f_{j−1}, for the other x the last bound. So ‖f_j − f_{j−1}‖ = ‖f_{j−1}v_j‖ ≤ ¼·e^{−βn_{j−1}−2}. As βn_{i+1} ≥ βn_i + 5, the sequence f_j converges uniformly to a real even f ∈ C(𝕋) with 0 ≤ f ≤ 1, and for all j ≥ 1

  ‖f − f_j‖ ≤ ¼·e^{−2}·Σ_{i≥j} e^{−βn_i} ≤ ¼·e^{−2}·e^{−βn_j}/(1−e^{−5}) < e^{−βn_j}.

So E_n(f) ≤ e^{−βn_j} for all n ≥ n_j. By (2.5) |f| ≤ e^{−βn_j} for |x| ≤ ρ_j. Finally K_{m_j}(π) = 0, so v_j(π) = G_{d_j}(0) = 0, f_j(π) = 1 for all j, f(π) = 1 and ‖f‖ = 1. ∎

*Remark.* The constants have room: 17 can be replaced by 8, and 68 by 37.

## 3. S3

*Precise statement.* Let 0 < β ≤ 1, n_1 ≥ 480, βn_1 ≥ 5, let ρ_j be as in S2, and let n_{j+1} ≥ (144/ρ_j)·n_j for all j ≥ 1 (then the hypotheses of S2 hold, and n_{j+1} ≥ 2448n_j). Let 𝓕 be the set of all f ∈ C(𝕋) with ‖f‖ = 1 and E_n(f) ≤ e^{−βn_j} for all n ≥ n_j and all j ≥ 1, and let M_j = sup{|L_{βn_j}(f)| : f ∈ 𝓕}. Write exp^{(0)}(x) = x, exp^{(k+1)}(x) = exp(exp^{(k)}(x)). Then

(a) 1/M_j ≤ 1/(2ρ_j) ≤ exp^{(j)}(150) for all j ≥ 1;
(b) log(1/M_{j+1}) ≥ (β/256)/M_j if M_j ≤ 1/e;
(c) there is a number j_0 = j_0(β) ≤ C/β with 1/M_j ≥ exp^{(j−j_0)}(6) for all j ≥ j_0.

So for fixed β both bounds are iterated exponentials, of height j + O(1) and j − O_β(1).

(The supremum is a maximum: 𝓕 is compact in C(𝕋), and f ↦ |L_s(f)| is upper semicontinuous.)

*Proof of (a).* The function of S2 belongs to 𝓕, so M_j ≥ 2ρ_j. Let Y_j = 1/ρ_j, Y_0 = 1. By S2, 150Y_j ≤ 2550·Y_{j−1}·exp(68Y_{j−1}) ≤ exp(150Y_{j−1}), because 2550y ≤ e^{82y} for y ≥ 1. Induction gives 150Y_j ≤ exp^{(j)}(150).

*Proof of (b).* Let f ∈ 𝓕, m = |L_{βn_j}(f)| ≤ M_j ≤ 1/e, m′ = |L_{βn_{j+1}}(f)|. If m′ = 0, there is nothing to prove; otherwise m ≥ m′ > 0. S1 (in the form m ≤ 1/e) for n = n_j, n′ = n_{j+1}, ℓ = βn_j, ℓ′ = βn_{j+1} gives log(1/m′) ≥ (β/256)·min(n_{j+1}/n_j, 1/m) ≥ (β/256)·min(n_{j+1}/n_j, 1/M_j). By (a) 1/M_j ≤ 1/(2ρ_j) ≤ n_{j+1}/n_j. Take the supremum over f.

*Proof of (c).* First, for all j ≥ 1

  M_{j+1} + min(M_{j+1}, β/520) ≤ M_j.  (3.1)

Let f ∈ 𝓕, Λ = βn_{j+1}, N = n_{j+1}, ε = 1 and s = (Λ−9)/4, so p = 2 in Theorem 2. As Λ ≥ 2448βn_j ≥ 12240, we have s ≥ 0.249Λ ≥ βn_j ≥ 5 and h = s/(4N) ≥ 0.0622β, h/32 ≥ β/520. Theorem 2 gives |L_Λ| + min(|L_Λ|, β/520) ≤ |L_s| ≤ |L_{βn_j}| ≤ M_j. Take the supremum over f.

By (3.1), as long as M_{j+1} ≥ β/520, the step from j to j+1 lowers M_j by at least β/520. As M_1 ≤ 2π, there is an index i ≤ 2 + 1040π/β with M_i < β/520. The sequence M_j is nonincreasing; so by (3.1) M_{j+1} ≤ ½M_j for all j ≥ i. Let a = β/256 and w_j = a/(2M_j). Then w_i ≥ 1 and w_{i+q} ≥ 2^q. Let q be the smallest integer with 2^q ≥ log(2/a), and let j_0 = i + q. Then j_0 ≤ C/β and w_{j_0} ≥ log(2/a) = log(512/β) > 6. If w_j ≥ log(2/a), then by (b) w_{j+1} ≥ (a/2)·e^{2w_j} ≥ e^{w_j} ≥ w_j. So w_{j_0+k} ≥ exp^{(k)}(6), and 1/M_j ≥ w_j because a/2 < 1. ∎

*The shift is necessary.* For small β the numbers 1/M_j do not grow at all at first: *if (j+1)·55β ≤ 1, then M_j ≥ 2π − 110(j+1)β.* So in (c) j_0(β) ≥ c/β.

*Proof.* Let w = 55β, a_i = π − (i+1)w for i ≥ 0, and let J be the given index. For 1 ≤ i ≤ J let m = ⌈4π/w⌉, r = ⌊n_i/(2m)⌋, κ = K_m^r/∫K_m^r (here m may be odd), and let V_i(x) be the integral of κ(x−y) over |y| ≤ a_i + w/2. By (2.2), ∫_{w/2≤|t|≤π}K_m^r ≤ w·(2π/(mw))^{2r}/(2r−1) ≤ w·4^{−r}/(2r−1), and ∫K_m^r ≥ (2/(m√r))·(1−1/(12r))^r ≥ 11/(6m√r). As mw ≤ 4π + w < 13.6, the mass of κ on w/2 ≤ |t| ≤ π is at most 8·4^{−r}. As n_i/(2m) ≥ 55βn_i/27.2 ≥ 2βn_i, r ≥ 2βn_i − 1 ≥ 9, and the mass is at most 32·16^{−βn_i} ≤ δ_i := e^{−βn_i−5}. So V_i is an even trigonometric polynomial of degree at most n_i/2 with values in [0,1], 1−V_i ≤ δ_i for |x| ≤ a_i, V_i ≤ δ_i for a_{i−1} ≤ |x| ≤ π. Let f_i be the product of 1−V_1, …, 1−V_i. As in Section 2, deg f_i ≤ n_i, ‖f_i−f_{i−1}‖ ≤ δ_{i−1} for i ≥ 2, f_i ≤ δ_i for |x| ≤ a_i, and f_J(π) ≥ 1 − Σδ_i ≥ 0.99. So f = f_J/‖f_J‖ belongs to 𝓕, and |L_{βn_J}(f)| ≥ 2a_J. ∎

## 4. Numerical check (evidence only)

With 80 digits I computed f_1, f_2, f_3 of Section 2 with exactly the constants of S2 for four parameter sets (β, n_1) = (5/480, 480), (1/20, 480), (1, 480), (1/1000, 5000), two or three levels, with n_{j+1} as small as S2 allows, at about 900 points each (on all scales ρ_j and on a uniform grid). The degrees, (2.5), the bound for |f_j−f_{j−1}| and ‖f‖ = 1 hold with a large margin. The first claim of S2 was checked for 4000 random parameter sets; the exponent never exceeded 36.97β/ρ_{j−1}. Examples: for β = 5/480 the numbers log₁₀ρ_j are −1.38, −5.26, −19848 (n_j = 480, 1.7·10⁴, 4.8·10⁹); for β = 1 they are −11.7, −5.2·10¹².

## 5. Literature (searched after the proofs were written)

Eight arXiv queries and one web search on 22 December 2026. The closest source is A. Borichev, F. Nazarov, M. Sodin, *Lower bounds for quasianalytic functions, II. The Bernstein quasianalytic functions*, Math. Scand. 95 (2004), 44–58, arXiv:math/0301217 (read in full). It treats algebraic polynomials on [−1,1].

- *S1* is a quantitative form of its Theorem A: if E_{n_j}(f) ≤ e^{−βn_j} and n_{j+1}/n_j → ∞, then log m_f at the level of n_{j+1} divided by log m_f at the level of n_j tends to ∞; the Corollary says that log|log m_f|/j → ∞. Theorem A has no rate.
- *S2* is an explicit form of its Theorem B (deep zeros of prescribed flatness: E_n(f) ≤ ψ(n) and |f| ≤ e^{−n} for |x| ≤ φ(n), n = n_j, for a suitable sequence n_j that is not specified). The construction there (Taylor polynomials of n·sin((1/n)·arcsin w)) is different. Here the sequence n_j is given, and the flatness is explicit.
- *S3* in this form is not in that paper; it says that the bound depends on the number of the level only, as a tower. The polynomials G_d(K_m) belong to the well-known "fast decreasing" polynomials.

No other source for S1–S3 was found (arXiv:2606.04530 and 2606.08183 treat other quasianalytic classes; only the titles and abstracts were seen). New as far as I can tell: the rate in S1, the explicit form of S2, and S3.
