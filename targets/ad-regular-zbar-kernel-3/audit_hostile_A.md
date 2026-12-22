Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N053, third attack)

**FINAL, 08:57 PT**, 22 December 2026 (first version 08:56 PT; since then only F6, Section 6, the credits and the wording of some remarks were changed, no verdict). Object: `constructor_A.md`, frozen 08:36 PT, md5 `891148217080ec4af2d64287bbd6bf64`. [K2] = `targets/ad-regular-zbar-kernel-2/constructor_A.md` with its errata, md5 `cdf0f05844f390c49dba6694591eed77`.

## 1. Verdicts

| Claim | Verdict | Fixes |
|---|---|---|
| **Theorem 1** (a blow-up limit with constant densities of all orders, not in a line) | **VALID WITH FIXES** | F1, F2 (both minor, inside the proof of Lemma 4.5). It rests on [K2], Sections 5.1–5.3 and 5.5, which I read again; Theorem C of [K2] also has a second, independent proof. |
| **Theorem 2** (gamma is meromorphic; a pole forces a line) | **VALID** | none. It uses [K2, Theorem D] in the last step. |
| **Theorem 3** (a uniformly non-flat limit with entire gamma) | **VALID** | none |
| **Corollary 4** (a flat piece in every disc at a comparable scale) | **VALID** | none |
| **Corollary 5** (one flat limit is enough) | **VALID** | none |
| Header, Sections 6 and 10 (meaning, proposed sheet text) | wording to be corrected | F3–F6 |

The status of N053 is **partial**. The case "gamma entire, nu uniformly non-flat" is open. The two results of Section 6 below are mine; they need another reader.

## 2. Required fixes

- **F1 (Section 4.4, Claim 2).** Read "Let rho > 4r_0 + 8A" for "Let rho > 4r_0". The bound for f_i(0) and g_i(0) goes through the mean over Q_i^*, which lies in B(0,2A) in the scaled coordinates; this disc must lie in B(0,rho/2), where the derivatives of f_i, g_i are bounded. (This is erratum F2 of [K2]; the old text was copied.)
- **F2 (same place, "exp( t(f_i+jg_i)(z_P) + o(1) )").** The error is multiplied by the product over the near atoms, whose coefficients are unbounded functions of P. So one needs o(1) in C^1(B(0,r_0)), not only uniformly: then the error is a sum of divided differences of psi_i eps_i with ||psi_i eps_i||_Lip -> 0, and (4.5) applies. This is true, since for r >= 2 the sums of m_{P'}^r |grad k(z-z_{P'})^r| over |z_{P'}| >= rho are at most C(rho) max m_{P'}. Add this sentence.
- **F3 (header, Section 6).** "The missing statement of the second attack is proved for every measure that has one flat blow-up limit": the open statement (Q) of [K2] is about measures with constant h. What is proved is about measures with constant densities of *all* orders. For the question of the sheet this is no loss (Theorem 1 gives all orders), but the sentence must say it. Delete "most of the open part is removed".
- **F4 (header).** "No AD-regular set that has a nearly flat piece in every bounded range of scales": say "in every disc centred on the set, at a scale comparable with the radius", as in Corollary 4.
- **F5 (Section 10, idea of the proof).** "Its period over a small cell of size sigma is O(sigma^{2-})" is right only for cells that do not meet the given curve. For the others the proof gives O(sigma^{3/2-}). Write "O(sigma^{3/2-epsilon})"; the count with O(1/sigma) cells still works. Also delete "(fifth pass)".
- **F6 (the word "uniformly non-flat").** Usage in the literature is not uniform. David (Publ. Mat. 48 (2004), 187–225, (1.2)), after Bishop and Jones, uses the one-sided condition beta_infinity(x,r) >= epsilon_0, as here; Azzam (arXiv:1811.03769, (1.2)) uses the weaker bilateral one. So define it wherever it is used, and cite David's paper for the notion.

## 3. The points named in the task

**Proposition 3.4 (moments at a pole): correct.** The three critical places:
 (a) *Second order on a cell.* For a closed curve b of bd R_i, int_b lambda_s = int_b lambda_{s+N} = 0 (Lemma 3.3(b)), so G and z^k may be replaced by G-G(p) and z^k-p^k. By (3.9) with exponents N and s the first product is at most C sigma^{3/2}exp(Re((N+s)V_i)). The large factors e^{Re(NV_i)} and e^{Re(sV_i)} are not small separately; only their product enters. This works for every k, with the same n.
 (b) *Smallness of |s+N| only.* |V_i| <= C_U(1+log(1/sigma)) with C_U independent of sigma. For fixed s with 0 < |s+N|C_U <= 1/4 the sum over C_U/sigma cells is C_s sigma^{1/4} -> 0. -N may itself be a pole of gamma (for a line it is), so a punctured neighbourhood is needed, and it is used.
 (c) *From s near -N to s = 0.* D(s) involves only bd U, where e^{sC} is integrable for |s| <= 2n and G is bounded. So D is meromorphic in |s| < |N|+1 <= n-1, a connected set containing -N and 0. The additive constants of G on the components of bd U may depend on sigma, but they multiply int lambda_s = 0.
 *Test:* for unit masses at the integers gamma has a pole at N = 1 and all periods of lambda_t vanish; the moment k = 0 of e^{NC} vanishes, the moment k = 1 does not (`row.py`). So the proof must use that cells can be made small, and it does, through (3.0) and the number of cells.

**Lemma 3.2 (circles that cross the support): correct.** The means f_Q of C^eta are a martingale with increments <= C_4(C_0); (3.6) uses the oddness of c_eta and the small boundary property. The Azuma bound with threshold K_1+kappa_1 m has sum eps(K_1) -> 0 for *every fixed* kappa_1 > 0; this is what makes kappa = 1/(32n) possible, although C_4 is not small. The bad cubes do not depend on eta (monotone limit eta -> 0). Their total length is <= C eps(K_1)sigma, so they are met by few circles. (T1) then holds at all scales rho <= sigma at the same time. The exponents fit: 2n·2kappa = 1/8 in (3.9), Hölder with exponent 4, (T2) with exponent 1/2.
 *Test* on a 4-corner and a turned 3-corner Cantor set, where C is unbounded: the constant that serves 75 % of the circles does not grow with the generation; the worst circle gets worse (`circles.py`).

**Lemma 4.5 (compactness): correct with F1, F2.** Claim 1: the part phi(z_{Q'}) gives the factor t(U_{Q'}-U_i)+sum t^m chi_{Q'}^{(m)} -> chi_*(t) uniformly in Q' for fixed g; the part psi is estimated by Lemma 4.1 with theta = C delta^g; S_i does not depend on g. Claim 2: the limit is identified by Lemma 4.4. *Test:* for two crossing segments of different density and a non-trivial outer field the sums S_i converge to D(e^{tW}) with error O(1/N), coefficients t^0,...,t^3, both parts (`limit_identification.py`).

**Existence of C, u and of principal values.** No principal value is used. C_nu and u_nu converge absolutely almost everywhere and are in L^p_loc, p < infinity. T_K need not be bounded on L^2(nu) for Theorem 2. By (3.1) u is bounded off the support for every AD-regular nu with the law of order t^2.

**Products such as u e^{tC}, integrability for complex t.** |e^{tC}| <= e^{|t||C|} is locally integrable in the plane only for small |t|. The text uses area integrals only in (1.1) (coefficients in L^p_loc) and for |t| < tau_0/4 (Lemma 3.1). For large |t| it uses e^{tC} only on admissible curves, by (3.5), and on compact parts of the complement. The step from formal power series to an identity for small t is right: for each test function both sides are analytic with the same Taylor coefficients.

**Convergence of the law under blow-up; dependence on subsequences.** C and u scale without factors (nu has degree 1), and d, dbar scale by the same factor. So gamma does not change, and no rescaling of t occurs. In the limit C is only determined up to a constant, which does not matter; lambda is determined by the coefficient of t^2. The passage M -> infinity needs that the lower bound eps_0 for the distance to lines does not depend on M (it comes from [K2, Corollary 5.6]) and that |gamma_m| <= C_m(C_0) (recursion B = t gamma A with [A]_1 >= c). Both are proved. The limit depends on the subsequence; the theorem claims only existence.

**Normalization of gamma.** gamma_1 = -pi^2 h/3 agrees with the constant h of [K2]. For a line of direction e^{i alpha}: t gamma(t) = e^{-2i alpha}(s cot s-1), s = pi D e^{-i alpha}t, poles t = k e^{i alpha}/D, k = ±1, ±2, ... Recomputed by hand and tested.

**"Uniformly non-flat".** The compactness argument is right: a violation gives a limit nu' with supp nu' ∩ B(0,1) in a line, hence a blow-up at a density point which is a multiple of length on a line, with the same gamma; that gamma has poles. The constant c depends on nu; no bound in terms of C_0 is claimed.

**Do the corollaries follow?** Yes. Corollary 4: the discs B(y_i,rho_i s_i), rho_i >= 1/N, give a disc of positive radius in the limit in which nu is c rho/8-close to a line. For bounded E only s_i <= diam E is needed. Corollary 5: Mattila's Theorem 6.2(2) is applied to supp nu \ Gamma, which has locally finite length by AD-regularity.

## 4. Other steps checked

- (3.0)–(3.3), (3.6); Lemma 3.1 (closedness: d a - dbar b); Lemma 3.3: P'(0) = 2 pi i nu(B(x,r)) ≠ 0, Fubini by (T2); the germ of gamma does not depend on n, so gamma is meromorphic in the plane. (3.7), (3.8): on the cells closedness of w is not needed, only on W.
- Section 3.5: Cauchy's formula on W, polynomial approximation of 1/(zeta-z_1) on the cells; q is integer valued and real, and depends only on the coordinate transversal to e^{i beta}. Near a zero of F* only finitely many parallel pieces occur; equal densities follow from constant h; one-sided ends are excluded by the logarithm in u. So [K2, Theorem D] applies.
- Section 4.0: (4.1)–(4.4) recomputed. Lemma 4.1: induction over m with weights L(S)^p, each step costs one logarithm. Lemma 4.2: the local Lipschitz bound also holds for p_r, r >= 2; the mean of w^ext over Q is W_Q because k is odd. Lemma 4.3: exponents (1/2)(1-2^{1-m'})+1/2 <= 1-2^{1-m}; only B_1 <= C uses the boundedness of T_K.
- Lemma 4.4, (4.5): b runs up to (M-1)(p-1) < 1/2 < 1.
- Section 4.5: the last sum in [K2, 5.5] is now at most C_M mu(R')(1+V(R'))^theta, theta = 1-2^{1-M} < 1, so V is bounded, and UR follows as in [K2].
- [K2], used parts: 5.1 (cubes; the source, arXiv:1012.1985, Theorems 2.2 and 4.1, needs 12 delta <= 1 and 96 delta <= 1, true for delta = 1/100), 5.2, Lemmas 5.4, 5.5, Corollary 5.6, Section 5.5, Theorem D. No objection; errata F1 and F3 of [K2] remain in force.
- Section 5, last paragraph: Corollary 4 contains Corollary E of [K2]. Correct.
- Section 7 (heuristics) is marked as such. I did not check it; nothing of it should go on the sheet.

## 5. Numerics (`code_audit_A/`, evidence only)

- `law.py`: (1.1) for lines of random direction and density, tested against smooth functions by area quadrature, complex t up to 2.5√2/D (first pole at 1/D): relative error 6·10^{-14}. Point masses on a line reproduce the Taylor coefficients of t gamma(t) up to order 8.
- Non-flat candidates: on a smooth arc of density theta and principal value u_pv the local function is t u_pv + e^{-2i alpha}(s cot s-1), s = pi theta e^{-i alpha}t. For the circles |z| = x^i, i in Z, x = (3-√5)/2, the law holds at order t^2 and fails at order t^3 (periods over a curve crossing the circles: 3·10^{-14} and 5.97). The three lines at 60° also fail at order t^3. The area measure of a disc satisfies all orders with gamma = 0 (2·10^{-14}); it is not AD-regular.
- `cumulants.py`: on three Cantor-type sets the maxima of |lambda^{(m)}|, |chi^{(m)}|, m = 2,...,5, do not grow with the number of generations, while max|V_Q| does. The quotients of the two sides in Lemma 4.3 are at most 0.17. chi^{(m)} is visibly not constant on these uniformly non-flat sets (they are excluded by earlier results on the sheet).

## 6. Complements (auditor's; another reader is needed)

**Z1 (dichotomy).** *Let nu be AD-regular with unbounded support and constant densities of all orders. Either nu = D H^1|_L for a line L, or gamma is entire, nu is uniformly non-flat and supp nu is purely unrectifiable.*
Proof. If nu is not of the form D H^1|_L, gamma is entire by Theorem 2. The proof of Theorem 3 uses of nu only that gamma is entire; so nu is uniformly non-flat. By Corollary 5 no rectifiable curve meets supp nu in positive length. ∎

**Z2 (the open statement is equivalent to the question).** *The answer to the question of the sheet is yes if and only if there is an AD-regular nu with unbounded support and constant densities of all orders which is not a multiple of length on a line.*
Proof. "Only if": an example mu has bounded T_mu(1) off its support, so T_K is bounded on L^2(mu) (Jaye–Nazarov 2018, p. 2, with reference to Nazarov, Treil and Volberg); a purely unrectifiable mu is not UR; use Theorem 3. "If": E = supp nu is purely unrectifiable by Z1. It contains no continuum with more than one point: such a continuum in E would have finite and positive length (nu is comparable with length on E), so it would lie in a rectifiable curve. So E is locally compact and totally disconnected, and there is a non-empty compact A ⊂ E that is open in E. Let delta = dist(A,E\A) > 0 and mu = nu|_A. For x in A and r <= diam A, B(x,min(r,delta)) ∩ E ⊂ A, so mu is AD-regular; A has finite length. Let z be outside A. If dist(z,A) >= delta/2, then |K*mu(z)| <= 2nu(A)/delta. Otherwise z is outside E, and K*mu(z) = u_nu(z) - int_{E\A}[K(z-w)+1_{|w|>1}K(w)]dnu(w) - int_{A,|w|>1}K dnu; u_nu is bounded off E by (3.1), and the integral over E\A is bounded, because |z-w| >= delta/2 there and z stays in a bounded set. So ||T_mu(1)|| is finite off A, and mu is an example. ∎

## 7. Novelty and literature (own search, 22 December 2026, 08:44–08:57 PT)

*Searched:* arXiv listings sorted by date ("Huovinen"; "reflectionless measure(s)"; "purely unrectifiable" with "singular integral"; "uniformly rectifiable" with "kernel"; "bianalytic capacity"); all works that OpenAlex lists as citing Jaye–Nazarov 2018 (16, the newest of May 2026), Jaye–Merchán 2022 (4) and Jaye–Nazarov 2019 (16, up to December 2026); five web searches; the text of Tolsa's survey arXiv:2607.16457 (July 2026) for this kernel (not mentioned there). I read titles, abstracts and extracts, not whole papers.
*Found:* no theorem on this kernel for general AD-regular sets, no AD-regular example, no form of (1.1), no generating function of densities, nothing like Theorem 2.
*Nearest:* Jaye–Merchán, arXiv:2103.01155, Theorem 1.5: boundedness together with closeness to symmetric measures at almost every point as r -> 0 implies rectifiability (no AD-regularity, but a condition at all small scales; Corollary 4 asks only for some flat disc in each disc). Jaye–Nazarov, arXiv:1507.08329, Proposition 3.1 (rigid operators). arXiv:2609.32179 (September 2026): rigidity of reflectionless measures for Riesz transforms, among others for measures that are flat outside a compact set. Melnikov–Poltoratski–Volberg, arXiv:0704.0621: measures with vanishing Cauchy transform.
*Verdict:* Theorems 1–3 and Corollaries 4, 5 are new as far as I can tell. The scheme of Theorem 1 is that of [K2]; new are all orders at once and Theorem 2.

## 8. Wording accepted for the sheet

**Definition.** "Let nu be AD-regular with unbounded support, C = C_nu, u = u_nu - lambda. We say that nu has *constant densities of all orders* if there are numbers lambda, gamma_1, gamma_2, ... such that, with gamma(t) = sum_{m>=1} gamma_m t^m, dbar(t u e^{tC}) + d(e^{tC}) = t gamma(t) dbar(e^{tC}) as formal power series in t whose coefficients are distributions. The coefficient of t^2 says that nu is reflectionless, the coefficient of t^3 that h is constant (gamma_1 = -pi^2 h/3). For length of density D on a line of direction e^{i alpha}, t gamma(t) = e^{-2i alpha}(s cot s - 1) with s = pi D e^{-i alpha}t."

**Theorem F (blow-up limits).** "Let mu be AD-regular and T_K bounded on L^2(mu). If mu is not uniformly rectifiable, then mu has a blow-up limit nu with constant densities of all orders whose support is not contained in a line." (It contains Theorem C.)

**Theorem G (rigidity).** "Let nu be AD-regular with unbounded support and constant densities of all orders. Then gamma converges near 0 and extends to a meromorphic function in the plane. If it has a pole, then nu is a constant multiple of length on a line."

**Theorem H.** "In Theorem F one can choose nu such that gamma is entire and, for some c > 0, for all x in supp nu, all r > 0 and all lines L, some point of supp nu ∩ B(x,r) has distance at least cr from L."

**Corollary I.** Corollary 4 as stated, with the words "for every epsilon > 0 there is N such that ...". "It contains Corollary E, in particular Huovinen's set." And Corollary 5: "If nu as in Theorem G has one blow-up limit, at any sequence of points and scales, that is length on a line, then nu itself is a multiple of length on a line; this is so if supp nu meets a rectifiable curve in positive length."

**What remains open.** "Whether there is an AD-regular measure with unbounded support and constant densities of all orders that is not a multiple of length on a line. If there is none, the answer to the question is no. The measure in Theorem H has a purely unrectifiable support." After a second reading of Z1 and Z2 one may write instead: "The answer to the question is yes if and only if there is such a measure; its function gamma is then entire, its support is purely unrectifiable and at no point and no scale close to a line, and compact pieces of it are examples."

*Not accepted:* "most of the open part is removed"; "constructions of Huovinen type are excluded" without the hypothesis of Corollary 4; anything from Section 7 of the audited file; "the case is settled".

## 9. Record

Rules: hostile audit. Files read: the audited file, [K2] with errata and its audit, the sheet N053 (md5 `0a3f54bee4168991c6473e5cfa29e469`), `MAIN_READY.txt`, `code_A/checks.py`, and `blind_statements_A.md`, which the task names. The hints file, `SKETCH.md` and any reconstruction of this target were not opened. (Of the reconstruction of the *previous* target [K2] I saw some lines, mainly its verdict table, through a text search at 08:56 PT, after the first version was written.) No git command that writes was used.
