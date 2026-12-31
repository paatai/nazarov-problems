Curated by Paata Ivanisvili

# Heat smoothing on the discrete cube, p > 2: the linear rate up to logarithms (N213, line T, 30 Dec 2026, version 2a)

**Final version, 31 December 2026** (integrator). Base: the audited text, md5 86851ff91f27cdcac3eca4fe96e1155a. Changes at the marks [Fix …] (none) and [I] (integrator). Checks: `AUDIT.md`.

Sections 1 to 4 were audited, because THEOREM_T8_product_spaces.md uses Section 4(a), (b), (e). The corollary and Section 5 were not audited.

**Attribution (added 20:26 PT).** This theorem is not new in the project: it is Theorem 1, 2 of heat-smoothing-8/constructor_P4b.md (15:36 PT, all p > 2); see also heat-smoothing-7/constructor_A.md (p <= 4) and Z/THEOREM_Z4.md. The proof below was found independently.

**Setting.** {-1,1}^n with the uniform measure, E = mean, w_S(x) = prod_(i in S)x_i, N w_S = |S|w_S, P_t = e^(-tN) (positive, contraction of every L^p), T_d = {f: f^(S) = 0 for |S| < d}. For a function u: u_i(x) = u(x^i) (coordinate i flipped), u_ij = (u_i)_j. N u = (1/2)Σ_i(u-u_i).
 Relabelling x -> x^i: E u_iv = E u v_i. Functions f have values in C or in a real or complex Hilbert space; <.,.> is the real inner product.

**Theorem 1.** Let p > 2 and let k >= 1 be the integer with 2^k < p <= 2^(k+1). There is c_p > 0 such that for all n, d >= 1, f in T_d and 0 < t <= 1
   **||P_t f||_p <= exp( -c_p d t/(1+log(1/t))^k ) ||f||_p.**      (2 < p <= 4: k = 1.)
**Corollary.** ||N f||_p >= c'_p d (1+log d)^(-k) ||f||_p for f in T_d.
The conjecture of Mendel and Naor (rate d t) is not proved here.

## 1. The basic identity
For t > 0 let a_t = 2/(e^(2t)-1) <= 1/t.
**Lemma 1.** Let f be a function on the cube, y a point, t > 0, r(b) = P_(t-b)(|P_bf|^2)(y), Θ = P_t(2^nδ_y), v_i = f_i-f, h = NΘ f-Θ Nf-N(Θf). Then at b = 0
   (i) r = EΘ|f|^2, r' = E<f,h> = -(1/2)Σ_i EΘ|v_i|^2 <= 0;     **(ii) r'' = EΘ^(-1)|h|^2+a_t r'.**
Proof. Θ(x) = prod_i(1+e^(-t)x_iy_i) > 0. With Θ_b = P_(t-b)(2^nδ_y), f_b = P_bf: r(b) = EΘ_b|f_b|^2, Θ' = NΘ, f' = -Nf. We use N|u|^2-2<u,Nu> = -(1/2)Σ_j|u_j-u|^2.
 (i) r' = E|f|^2NΘ-2EΘ<f,Nf> = E<f,h>, and = EΘ(N|f|^2-2<f,Nf>) = -(1/2)ΣEΘ|v_i|^2.
 (ii) (v_i)' = -Nv_i. The same computation for v_i gives r'' = (1/4)Σ_(i,j)EΘ|(v_i)_j-v_i|^2 = Σ_iEΘ|v_i|^2+(1/4)Σ_(i≠j)EΘ|w_ij|^2, w_ij = f_ij-f_i-f_j+f, because (v_i)_i = -v_i.
  Further Nf = -(1/2)Σv_i and N(Θf)-ΘNf = (1/2)Σ(Θ-Θ_i)f_i, so h = (1/2)Σ_i(Θ+Θ_i)v_i.
  Let i ≠ j. On the face x, x^i, x^j, x^(ij) put A = f_i-f, B = f_j-f, w = w_ij. The four values of <v_i,v_j> are <A,B>, -<A,B+w>, -<A+w,B>, <A+w,B+w>; their sum is |w|^2. Since |w_ij|^2 and Θ+Θ_i+Θ_j+Θ_ij are constant on the face,
   EΘ|w_ij|^2 = (1/4)E(Θ+Θ_i+Θ_j+Θ_ij)|w_ij|^2 = E(Θ+Θ_i+Θ_j+Θ_ij)<v_i,v_j> = EΘ^(-1)(Θ+Θ_i)(Θ+Θ_j)<v_i,v_j>,   because Θ is a product: ΘΘ_ij = Θ_iΘ_j.
  Hence all pairs i ≠ j cancel in r''-EΘ^(-1)|h|^2 = Σ_iE[Θ-(Θ+Θ_i)^2/(4Θ)]|v_i|^2. Let u = Θ_i/Θ; u is q or 1/q, q = (1-e^(-t))/(1+e^(-t)), so (1+u)^2 = (2+q+1/q)u and (Θ+Θ_i)^2/(4Θ) = ((1+q)^2/(4q))Θ_i.
  By relabelling EΘ_i|v_i|^2 = EΘ|v_i|^2. So the difference is -((1-q)^2/(4q))ΣEΘ|v_i|^2 = ((1-q)^2/(2q))r' = a_t r'. ∎
Remark. Equivalent: r(b) = Σ_U z^|U| |∂_Uf(e^(-t)y)|^2, z = e^(-2b)-e^(-2t), f = multilinear extension (expand f(v), v_i independent, mean e^(-t)y_i, variance z). So log r is convex in log z.

**Definition.** A smooth family r_a > 0 (a near 0) of functions on the cube is α-good (α >= 0) if at a = 0, at every point: r' = -e r with e >= 0, and r'' >= e^2r-α e r.
**Lemma 2.** (i) f ≠ 0, s >= 0, ρ > 0: r_a = P_(ρ-a)|P_(s+a)f|^2 is a_ρ-good.   (ii) If r_a is α-good, L >= 0, ρ > 0, then r~_a = P_(ρ-La)[(P_(La)r_a)^2] is α~-good, α~ = max(α, L a_ρ).
Proof. (i) Lemma 1 for P_sf and Cauchy-Schwarz: (r')^2 = (E<f,h>)^2 <= EΘ|f|^2 EΘ^(-1)|h|^2 = r(r''-a_ρr').
 (ii) Fix y, Θ_a = P_(ρ-La)(2^nδ_y), Q(a) = EΘ_au_a^2, u_a = P_(La)r_a. At a = 0, with R = r_0: u' = -LNR-eR, u'' = L^2N^2R+2LN(eR)+r_0'', Θ' = LNΘ, Θ'' = L^2N^2Θ. Let h_0 = NΘ R-ΘNR-N(ΘR).
  Q' = Q_1+Q_2, Q_1 = L E R h_0 <= 0, Q_2 = -2EΘeR^2 <= 0, by Lemma 1(i) for R.
  In Q'' = EΘ''R^2+4EΘ'Ru'+2EΘ(u')^2+2EΘRu'' the terms without e and r_0'' are L^2(EΘ^(-1)h_0^2+a_ρE R h_0) by Lemma 1(ii) for R; the terms linear in e with the factor L are -4L E eR h_0; and 2EΘRr_0'' >= 2EΘ(e^2-αe)R^2. So
  Q'' >= EΘ^(-1)(Lh_0-2ΘeR)^2+L a_ρQ_1+αQ_2 >= (Q')^2/Q+α~Q',   since Q' = E R(Lh_0-2ΘeR) and Q = EΘR^2. ∎

## 2. A four-point inequality
**Lemma 3.** Let 0 < κ <= 1, R > 0, b = R^κ. Then 𝖭(R) := (1-κ)E b N^2R+κE R^(κ-1)(NR)^2-E R^(1-κ)(Nb)^2 >= 0.
Proof. N = ΣN_i, N_iu = (u-u_i)/2, so 𝖭 = Σ_(i,j)𝖭_ij, 𝖭_ij = E[(1-κ)b N_iN_jR+κR^(κ-1)N_iR N_jR-R^(1-κ)N_ib N_jb]. For i ≠ j let A, B, C, D be the values of R at x, x^i, x^j, x^(ij). The mean over this face is 1/16 times
  (1-κ)[A^κD+D^κA+B^κC+C^κB]+κ[(A^(κ-1)+D^(κ-1))BC+(B^(κ-1)+C^(κ-1))AD]-[(A^(1-κ)+D^(1-κ))(BC)^κ+(B^(1-κ)+C^(1-κ))(AD)^κ];   all other terms cancel.
  By (1-κ)X+κY >= X^(1-κ)Y^κ with X = D^κA, Y = D^(κ-1)BC: X^(1-κ)Y^κ = A^(1-κ)(BC)^κ. The three pairs obtained by A<->D and by (A,D)<->(B,C) give the other terms; every term is used once. So 𝖭_ij >= 0.
  For i = j (N_i^2 = N_i) one gets the same expression with C = B, D = A. ∎

## 3. Growth of the logarithmic derivative
**Proposition 4.** Let r_a be α-good, L >= 0, 1 < q <= 2, Φ(a) = E(P_(La)r_a)^q. At a = 0: D := -(log Φ)' >= 0 and **-(log Φ)'' <= αD**.
Proof. κ = q-1, R = r_0, normalised by E R^q = 1; dm = R^q dx, b = R^κ, ξ = NR/R, ψ = (κξ+(Nb)/b)/q. E_mψ = E_mξ >= 0, since E R Nb = E b NR = (1/4)ΣE(b-b_i)(R-R_i). With u = P_(La)r_a: u' = -LNR-eR, u'' >= L^2N^2R+2LN(eR)+e^2R-αeR. So
  Φ' = -qE_m(Lξ+e) = -qE_m(Lψ+e),    Φ'' = qE b u''+q(q-1)E R^(q-2)(u')^2 >= qE b[L^2N^2R+2LN(eR)+e^2R-αeR]+qκE_m(Lξ+e)^2.
 Here the e^2-terms are q^2E_me^2, the Le-terms are 2qL E_me[(Nb)/b+κξ] = 2q^2L E_meψ, and the L^2-terms are qE bN^2R+qκE_mξ^2 = q^2E_mψ^2+𝖭(R)
  (because q^2E_mψ^2 = κ^2E_mξ^2+2κE NR Nb+E R^(1-κ)(Nb)^2, E NR Nb = E bN^2R, q-2κ = 1-κ, qκ-κ^2 = κ). Hence
  (log Φ)'' = Φ''-(Φ')^2 >= q^2Var_m(Lψ+e)+L^2𝖭(R)-αqE_me >= -αqE_me >= -αD,   as D = q(L E_mξ+E_me). ∎

## 4. Proof of Theorem 1
Write p = 2^kq, 1 < q <= 2. Let Λ > 0, L_0 = 1, L_j = (1+Λ)^j, λ_j = ΛL_(j-1) (so L_j = L_(j-1)+λ_j). For f in T_d, f ≠ 0, s >= 0 let R^1_s = P_(λ_1s)|P_sf|^2, R^(j+1)_s = P_(λ_(j+1)s)(R^j_s)^2, **Φ(s) = E(R^k_s)^q**, D = -(log Φ)'.
(a) Fix s > 0. R^1_(s+a) = P_(L_1a)r^1_a with r^1_a = P_(λ_1s-a)|P_(s+a)f|^2, and R^(j+1)_(s+a) = P_(L_(j+1)a)r^(j+1)_a with r^(j+1)_a = P_(λ_(j+1)s-L_ja)[(P_(L_ja)r^j_a)^2]. By Lemma 2 r^k_a is α-good with α = max_j L_(j-1)a_(λ_js) <= max_j L_(j-1)/(λ_js) = 1/(Λs).
   By Proposition 4: D >= 0, **D'(s) <= D(s)/(Λs)**, so D(σv) >= σ^(1/Λ)D(v) for 0 < σ <= 1.
(b) Φ(0) = ||f||_p^p, Φ(s) <= ||P_sf||_p^p (contractions), and Φ(s) >= ||P_(L_ks)f||_p^p, because R^j_s >= |P_(L_js)f|^(2^j) by induction (Jensen).
(c) Let T = 1+(1/2)log(p-1). By hypercontractivity ||P_Tf||_p <= ||P_1f||_2 <= e^(-d)||f||_2 <= e^(-d)||f||_p. So ∫_0^T D ds = log Φ(0)-log Φ(T) >= p d. (Hilbert space: |P_tf| <= P_t|f|.)
(d) For 0 < σ <= T: ∫_0^σD ds = (σ/T)∫_0^T D(σv/T)dv >= (σ/T)^(1+1/Λ)p d. With (b): **||P_((1+Λ)^kσ)f||_p <= exp(-d(σ/T)^(1+1/Λ))||f||_p for all Λ > 0, 0 < σ <= T.**
(e) Let 0 < t <= 1, Λ = 1+log(1/t), σ = t/(1+Λ)^k <= T. Then log[(σ/T)^(-1/Λ)] = [log(1/t)+k log(1+Λ)+log T]/Λ <= 1+k+log T, so d(σ/T)^(1+1/Λ) >= d t/(e^(1+k)T^2(2+log(1/t))^k). ∎
Corollary: ||f||_p-||P_tf||_p <= t||Nf||_p with t = C_p(1+log d)^k/d if this is <= 1; otherwise d <= C'_p and t = 1. ∎

## 5. Remarks
1. For fixed Λ the loss is only the exponent 1+1/Λ.  2. Lemma 1 is sharp (n = 1, f = a+bx). The logarithm comes only from α ~ 1/(Λs).  3. For q > 2 the inequality of Lemma 3 is reversed; this is why the levels are needed for p > 4.
4. Checks by computer: code/steps.py (all identities for k = 1), code/mono.py, code/level2.py (Lemma 2(ii), Proposition 4 for 4 < p <= 8).
