Curated by Paata Ivanisvili

# N130: blind reconstruction of the statement (T) (removal of the outermost dyadic intervals)

Sources used: EX/blind_inputs/n130_stepT_blind_statement.md (md5 35007288fd33364b4158fd0e7294da36) and my own reports [BR1], [BR2], [BR3], [BR5] = EX/n130_5_..., n130_5b_..., n130_C3_..., n130_C5_blind_reconstruction.md.
Allowed black box: the coefficient estimate of the statement, called (CE). Started 11:42, finished 12:18 Pacific time, 30 December 2026.

## Verdict table

| Claim | Verdict | Level |
|---|---|---|
| (T) for one column (J = 1), with L as claimed | **PROVED** (Prop. 1) | 1 |
| (T) for all J with L' = kappa J + (kappa^2 J^2 a b m^2)^{1/3} (J^{2/3} instead of J^{1/3}), and the finer form T'' | **PROVED** (Theorem T', section 3) | 1 |
| (T) exactly as claimed (J^{1/3}) for large J | NOT PROVED, not refuted (exact point: section 4) | - |
| Is T'' enough? | Corollary R: yes, as stated. Theorem Q: yes if J <= C(N+1)^2; in general with (J+(N+1)^2)^2 in the hypothesis (section 5) | 1 |

## Notes (how the proof was found; the proofs are in sections 1-3, the consequences in section 5)

*Reduction.* As in [BR1, section 5] it is enough to prove ||1_{R_-}(D)[(1-beta)F]|| <= e^{-m+CL} and the same for F* = conj(F^). Then F' = beta(D)[beta F] has the level m-CL-log 5.

*First idea.* One-sided periodic multiplier: for a step l > 0 let g(xi) = sum_{k>=0} c_k e^{-2 pi i k l xi} be the outer function with |g| = e^{-m} on Sigma mod 1/l, |g| = 1 elsewhere; c_0 >= e^{-m b l}. Then g(D)F has negative frequencies of size e^{-m} only, and
g(D)F(x) = c_0F(x)+sum_{k>=1} c_kF(x-kl) uses only values of F to the left of x, where F lives on the small set E; for a random l in [l_0,2l_0] the points x-kl, k >= 1, meet E with probability <= C a/l_0.

*Obstacles noted.* (a) E, Sigma are arbitrary measurable sets, so no smearing of E is allowed (E may consist of very many tiny pieces); lattice samples x_k = t+kl are allowed. (b) (CE) needs a sequence that is sparse on the left (space) and whose periodisation is small for most theta; positive frequencies of F
spoil the second property, the projection to negative frequencies spoils the first. (c) Two-sided model case: step l, s = bl, n about a/l, loss C(n+sm), optimum (abm)^{1/2}.

*Right set-up for (CE).* Let u = (1-beta)F: it lives on E cap (-X,-Y/2) up to e^{-m} on ALL of R. For a step tau in the FREQUENCY variable, the sequence k -> u^(xi+k tau) has the periodisation (1/tau) sum_j u(x+j/tau)..., which is small unless x lies in E mod 1/tau (proportion s = a tau).
In the order from -infinity to the right the coefficients before a target xi_N < 0 are taken at points where F^ lives on Sigma (sparse), the coefficients after the target are arbitrary (positive frequencies!), exactly as (CE) allows.
Remaining difficulty: u^ = (1-beta)^ * F^ is a smearing of F^ by about m log m/Y, and Sigma may consist of pieces much smaller than that.

*Where the exponent 1/3 should come from.* Cut the frequency axis into cells of length rho_i = kappa m/X_i (X_i = 2^iY). The transform of a function living on |x| <= X_i is polynomial-like of degree about kappa m on a cell, so by Remez' inequality removing a set of relative measure eta from a cell costs only
exp(C eta^{1/2} kappa m) = e^{CL} for eta = (L/(kappa m))^2. The cells in which Sigma has density > eta have total length <= b/eta = b kappa^2m^2/L^2 =: b'. A lattice argument with a, b' costs about J a b'; equating with L gives L^3 = kappa^2 J a b m^2. To be made precise.

**Mechanism found (one column, F lives for x < 0 on E in (-4Y',0)).**
1. *Thin frequencies are empty.* F^ extends to the lower half-plane, F^(xi-it) = (F e^{-2 pi x t})^(xi), with growth e^{8 pi Y't}; it is e^{-m} on R_- \ Sigma. If Sigma has density <= eta near xi at all scales >= t, harmonic measure gives |F^(xi-it)| <= exp(-m+C eta m+CY't). With t = L/Y', eta = L/m
   the loss is CL. So at such xi the part of F in |x| <= 4Y' has practically no frequency xi. The other ("fat") xi form a union B of intervals with |B| <= C b/eta = C b m/L. No smearing problem any more.
2. *Lattice.* Apply (CE) to k -> u^(xi+k tau), u = (1-beta)F: s = a tau, n = number of k with xi+k tau in B, about |B|/tau. Loss C(a tau m + n) with tau = L/(am): n = C a b m^2/L^2. So L^3 = C a b m^2: this is the exponent 1/3 of the claim.
To do: several columns (the factor J), averages over xi and tau, exceptional sets, the logarithms kappa.

*Remarks on several columns.* The fat set for scales >= t has measure <= C b/eta for EVERY t (maximal function), so t = L/X (X = length of the whole range) is allowed in step 1 and J does not enter there. But u^ = (1-beta)^ * F^ leaks from B to distance rho = kappa m/Y, while the components of B
have length >= t only. If one simply enlarges B by rho (one column: rho/t = kappa m/L), |B| becomes C kappa b m^2/L^2 and the lattice step gives L^4 = C kappa a b m^3 (weaker, but still o(m) if ab << m/kappa). To reach 1/3 the leakage has to be avoided.

**Leakage solved (one column of length X).** Let t = L/X, om(xi) := int_Sigma P_t(xi-eta)d eta (harmonic measure of Sigma seen from xi-it); int om <= b. Step 1: |F^(xi-it)| <= exp(-m+m om(xi)+CL) (in the L^2 sense). The cut-off kernel decays like exp(-c X|eta|/kappa). So u^ is of size e^{-m+CL} at every xi with
m om(xi-eta) <= c X|eta|/kappa + L for all eta. The bad set is the union over dyadic lam in [1,m/L] of the C kappa lam t-neighbourhoods of {om > lam L/m}. By Harnack om is constant up to factors on intervals of length t, and |{om > lam L/m}| <= b m/(lam L); so each neighbourhood has measure
<= C kappa lam * b m/(lam L) = C kappa b m/L. Sum over lam: |B'| <= C kappa^2 b m/L. Hence L^3 = C kappa^2 a b m^2, the claimed form for J = 1.

*Several columns, first version.* Remove the columns one after another from the outside: column i (|x| about 2^iY, a_i = |E cap column|) costs L_i = C(kappa + (kappa^2 a_i b m^2)^{1/3}); the sum is <= C(kappa J + (kappa^2 J^2 a b m^2)^{1/3}) (Hoelder). So this gives J^{2/3} in place of J^{1/3}.
To get J^{1/3} one would apply (CE) once to the whole u with the union of the bad sets of all columns, |B'| <= C J kappa^2 b m/L; for this one needs step 1 for all columns with one loss L, without accumulation from column to column. (Open at this point.)

**Plan of the write-up (version with J^{2/3}, to be made rigorous first).**
*Proposition 1 (one column).* F has the level mu in [m/2,m] with (E,Sigma), E in (-2X,0), |Sigma| <= b, a' = |E cap (-2X,-X/2)|, c = 1 for x <= -X, c = 0 for x >= -X/2. Then ||1_{R_-}(D)(cF)|| <= e^{-mu+CL_1}, L_1 = kappa+(kappa^2a'bm^2)^{1/3}, if L_1 <= c m.
Then (1-c)F has the level mu-CL_1-1 with (E cap (-X,0),Sigma). Apply this for X = 2^iY, i = J-1,...,0 (the cut-offs are nested), then the same for conj(G^), G = beta F. Result: F' = beta(D)[beta F] has the level m-C sum L_1.

## 1. One column: the frequencies outside a small bad set

Setting: X >= m^3, m/2 <= mu <= m, 1 <= b <= m, F has the level mu with (E,Sigma), E in (-2X,0), |Sigma| <= b; l is a number with kappa <= l <= m, t := l/X; kappa = 1+log(8m+1). C = absolute constants.

**Cut-off.** psi := convolution of the uniform densities on [-h_i,h_i], h_i = 1/(8 kappa i), i = 1,...,8m (m integer or 8m replaced by its integer part). sum h_i <= 1/8. c_X := 1_{(-inf,-3X/4]} * psi(./X)/X: values in [0,1], = 1 on (-inf,-X], = 0 on [-X/2,inf); depends on m, X only.
As |sin(pi z)/(pi z)| <= e^{pi|Im z|}min(1,1/(pi|z|)), counting the i with 2 pi h_iX|eta| >= e gives for K_t := F[c_X e^{2 pi x t}] (integrate by parts; c_X' lives on x < 0)
  (1.1) |K_t(eta)| <= e(2 pi)^{-1}(t^2+eta^2)^{-1/2} exp(-min(8m, c_1X|eta|/kappa)), c_1 = pi/(4e);  and int_{|eta|>eta_m}|K_t| <= C e^{-8m} for eta_m := 8m kappa/(c_1X) (for large eta the product decays like |eta|^{-8m}).

**Lemma 1.1.** Let om(xi) := int_Sigma P_t(xi-eta)d eta + int_0^inf P_t(xi-eta)d eta, P_t(v) = t/(pi(t^2+v^2)), and GG := {xi < 0: mu om(xi-eta) <= c_1X|eta|/(2 kappa) + l for all |eta| <= eta_m}, B' := R_- \ GG. Then
  (a) ||(c_XF)^ 1_{GG}|| <= e^{-mu+15l} (m >= M_2);   (b) |B'| <= C_5 kappa^2 m b/l.
Proof. (a) F_a := F1_{(-2X,inf)}: ||F-F_a|| <= e^{-mu}, ||F_a^1_{R_-\Sigma}|| <= 2e^{-mu}. F_a^(xi-it) := F[F_ae^{-2 pi x t}](xi). e^{-4 pi i X zeta}F_a^(zeta) is in H^2 of the lower half-plane; with the outer function of modulus e^{mu} on R_-\Sigma, 1 elsewhere ([BR5, (2.1)])
  (1.2) int_R |F_a^(xi-it)|^2 e^{-2mu om(xi)}d xi <= 5e^{8 pi l-2mu}.
c_XF_a = (c_Xe^{2 pi xt})(F_ae^{-2 pi xt}), so |(c_XF_a)^(xi)| <= int |K_t(eta)||F_a^(xi-eta-it)|d eta. For xi in GG and |eta| <= eta_m insert e^{-mu om(xi-eta)}e^{mu om(xi-eta)}, use Young and (1.2): norm <= sqrt5 e^{4 pi l-mu+l} int |K_t|e^{c_1X|eta|/(2kappa)}, and the last integral is
<= C(1+log^+(kappa/(Xt))) = C (l >= kappa). The part |eta| > eta_m: <= Ce^{-8m+4 pi l}. Finally ||c_X(F-F_a)|| <= e^{-mu}.
(b) If xi in B', there are |eta| <= eta_m and a dyadic lam >= 1 with lam l <= c_1X|eta|/(2kappa)+l < 2lam l, mu om(xi-eta) > lam l; so |eta| <= C kappa lam t, lam <= 2m/l. Let om_1 be the Sigma-part of om, A_lam := {om_1 > lam l/(2mu)}. P_t(u+v) >= P_t(u)/3 for |v| <= t, so A_lam+(-t,t) lies in {om_1 > lam l/(6mu)}, which has
measure <= 6mu b/(lam l) (int om_1 = |Sigma|). Enlarging a union of intervals of length >= 2t by C kappa lam t multiplies its measure by at most 1+C kappa lam. So each lam contributes <= C kappa m b/l, and there are <= 3 kappa values of lam. The part int_0^inf P_t <= t/(pi|xi|) contributes an interval (-C kappa m/X,0) of length <= 1. QED

## 2. The lattice step

**Lemma 2.1.** Let v in L^2(R), ||v|| <= 1, v = 0 a.e. outside a bounded set E', |E'| <= a'' <= m; let R_- = GG cup B' (disjoint), |B'| < inf, GG contains some half-line (-inf,-X_1), rho_0 := ||v^1_{GG}|| <= 1; tau_0 > 0 with C_A 2a''tau_0 <= 1/2. Then for every xi_* in B'
  |v^(xi_*)| <= exp(C_A(8|B'|/tau_0+1)) (2+m+16/tau_0)^{1/2} (1+8/tau_0)^{1/2} rho_0^{1-2C_Aa''tau_0}.
Proof. v in L^1, v^ is continuous, |v^| <= a''^{1/2}. For tau in [tau_0,2tau_0] let n = #{k >= 1: xi_*-k tau in B'}, r^2 = sum_{k>=1}1_{GG}(xi_*-k tau)|v^(xi_*-k tau)|^2, A^2 = 1+sum_{k in Z}|v^(xi_*+k tau)|^2. For w >= 0 on R:
int_{tau_0}^{2tau_0} sum_{k>=1}w(xi_*-k tau)d tau = int w(y) sum_{k: k tau_0 <= xi_*-y <= 2k tau_0}(1/k)dy <= 2 int_{-inf}^{xi_*}w. So the averages over tau of n, r^2, sum_{k != 0}|v^|^2 are <= 2|B'|/tau_0, 2rho_0^2/tau_0, 4/tau_0; by Markov's inequality there is tau with
n <= 8|B'|/tau_0, r^2 <= 8rho_0^2/tau_0, A^2 <= 1+m+17/tau_0 (each fails with probability < 1/4 or <= 1/4; three conditions).
*Periodisation.* H(z) := sum_k v^(xi_*+k tau)z^k, z = e^{2 pi i tau x}; by Poisson's formula H = tau^{-1} sum_j v(x+j/tau)e^{-2 pi i(x+j/tau)xi_*}, which is 0 unless x lies in E' mod 1/tau: H = 0 on a set G of the circle with |G| >= 1-s, s = a''tau <= 2a''tau_0. Let h := H - sum_{k<0, xi_*+k tau in GG} v^(xi_*+k tau)z^k.
Then h has only finitely many coefficients with k < 0 (GG contains (-inf,-X_1)), at most n of them are nonzero, ||h||_2 <= A, int_G|h|^2 <= r^2, and the coefficient of z^0 is v^(xi_*). Multiply h by a power of z and apply (CE) to h/A with rho = max(r,eps)/A, eps -> 0 if r = 0:
|v^(xi_*)| <= A e^{C_A(n+1)}(r/A)^{1-C_As} <= A e^{C_A(n+1)} r^{1-C_As}. Insert the bounds (r^{1-C_As} <= (1+8/tau_0)^{1/2}rho_0^{1-C_As}, rho_0 <= 1). QED

**Proposition 1.** In the setting of section 1 let a' = |E cap (-2X,-X/2)| and L_1 := kappa+(kappa^2a'bm^2)^{1/3}. If L_1 <= c_4m, then ||(c_XF)^1_{R_-}|| <= e^{-mu+C_6L_1}.
Proof. l := L_1, a'' := a'+m^{-3}, tau_0 := (kappa^2b/(l a''))^{1/2}. v := c_XF1_E lives on E' = E cap (-2X,-X/2), ||c_XF-v|| <= e^{-mu}. GG, B' from Lemma 1.1: rho_0 <= 2e^{-mu+15l}, |B'| <= C_5kappa^2mb/l; GG contains a half-line, because Sigma is bounded. As kappa^2a''bm^2 <= l^3+kappa^2 <= 2l^3 (b <= m):
a''tau_0 m = m(kappa^2a''b/l)^{1/2} <= 2l, |B'|/tau_0 <= C_5 m(kappa^2a''b/l)^{1/2} <= 2C_5l; and 2C_Aa''tau_0 <= 4C_Al/m <= 1/2 for small c_4. All powers of m, tau_0^{+-1}, |B'| are <= e^{C kappa}. So Lemma 2.1 gives
||v^1_{B'}|| <= |B'|^{1/2} sup_{B'}|v^| <= exp(-(1-4C_Al/m)(mu-15l-1)+16C_AC_5l+C kappa) <= e^{-mu+Cl}. With ||v^1_{GG}|| = rho_0 the claim follows. QED

## 3. First result: (T) with J^{2/3}

**Theorem T'.** (T) holds with L' := kappa J+(kappa^2J^2abm^2)^{1/3} in place of L.
Proof. X_i := 2^iY, c_i := c_{X_i}, i = J-1,...,0; beta := 1-c_0 (= 1 on [-Y/2,inf), 0 on (-inf,-Y]; depends on m,Y). As 1-c_{i+1} = 1 on [-X_i,inf), which contains the support of 1-c_i, we have (1-c_i)(1-c_{i+1})...(1-c_{J-1}) = 1-c_i. Let F_J = F, F_i := (1-c_i)F_{i+1} = (1-c_i)F, a_i := |E cap (-2X_i,-X_i/2)|, sum a_i <= 2a.
Claim: F_i has the level mu_i := mu_{i+1}-C_6L_{1,i}-1 with (E cap (-X_i,0),Sigma), mu_J = m, L_{1,i} = kappa+(kappa^2a_ibm^2)^{1/3}. Indeed F_{i+1} lives (level mu_{i+1}) on E cap (-2X_i,0); F_i = F_{i+1}-c_iF_{i+1}; outside E cap (-X_i,0) on R_- it is bounded by |F_{i+1}| or 0;
on R_-\Sigma its transform is <= e^{-mu_{i+1}}+e^{-mu_{i+1}+C_6L_{1,i}} by Proposition 1. By Hoelder sum_i L_{1,i} <= kappa J+(2kappa^2J^2abm^2)^{1/3} <= 2L' <= 2c_3m, so all mu_i >= m/2. So beta F = F_0 has the level m-CL' with (E cap (-Y,0),Sigma).
Now apply the same to G := conj((beta F)^), which has the level m-CL' with (Sigma, E cap (-Y,0)) (G^ = conj(beta F)): beta G has the level m-2CL' with (Sigma cap (-Y,0),E cap (-Y,0)), and beta G = conj((beta(D)beta F)^). QED

**Finer form T''.** The proof gives the level m-C(kappa J + sum_{i<J}(kappa^2a_ibm^2)^{1/3} + sum_{i<J}(kappa^2b_iam^2)^{1/3}), a_i = |E cap (-2^{i+1}Y,-2^{i-1}Y)|, b_i = |Sigma cap (-2^{i+1}Y,-2^{i-1}Y)|, as long as this loss is <= c_3m.

*Is it enough for Theorem Q and Corollary R?* See section 5 for the exact accounting. The measures a_i add up to <= 4a over ALL blocks of [BR5, section 6]; so Hoelder gives the total loss C(kappa J* + (kappa^2J*^2abM^2)^{1/3}),
J* := sum_r J'_r <= C(J+(N+1)^2). This is o(M) if (J+(N+1)^2)^2 ab <= M/log^5 M. For J <= C(N+1)^2 this is the hypothesis of Q up to a constant; so T'' suffices for Corollary R (there J = N) and for Q in the range J <= C(N+1)^2.

## 4. Notes on the improvement J^{2/3} -> J^{1/3}

With one step tau_0 and one parameter l for all columns the lattice losses add up to C(a tau_0m + J kappa^2mb/(l tau_0) + J), minimum 2Cm(J kappa^2ab/l)^{1/2} <= l iff l^3 >= C J kappa^2abm^2: this is exactly the claimed L. So J^{1/3} follows if the loss e^{15l} of Lemma 1.1 is paid only ONCE and not once per column.
In column i it is paid because the already removed outer part U = c_{i+1}F has small but nonzero negative frequencies Delta, and Lemma 1.1 multiplies Delta by e^{Cl}. Needed: an estimate of the form Delta_i <= e^{Cl-m} + e^{C kappa}Delta_{i+1} (before the lattice loss).

*Idea for the improvement.* Let I = (1-c_{i+1})F be the inner part (x >= -2X_i) and U = c_{i+1}F the removed part, with ||U^1_{R_-}|| = Delta. On R_- \ Sigma: I^ = -U^+O(e^{-m}). Split U = U_near+U_far at a distance const X_i.
(1) U_near: put W := -(negative-frequency part of U_near); W lives essentially on the columns next to X_i and ||W|| <= Delta'. I-W has the data -U_far^ only; the correction c_iW costs a factor C, not e^{Cl}.
(2) U_far lives on x <= -T_2, I-W on x >= -T_1 with a gap T_2-T_1 >= const X_i. The function equal to (I-W)^ in the lower and to -U_far^ in the upper half-plane, times e^{-2 pi i T zeta}, T = (T_1+T_2)/2, decays like exp(-pi(T_2-T_1)|Im|) on both sides and is almost analytic across R_- \ Sigma: this gap should give a factor e^{-l}.
So Delta_i <= e^{Cl-m}+C Delta_{i+1} looks possible.

*Check of this idea.* (2) needs a gap between the supports of I-W and U_far, but the part of F in the gap has to be put somewhere; with W on x >= -T and U_far on x <= -T the gap is 0 and no factor e^{-l} appears. So the idea as stated does not work; another way to avoid the factor e^{Cl} in front of Delta_{i+1} is needed.

## 5. Consequences for Theorem Q and Corollary R: exact accounting

In [BR5, section 6], block r, Step T is applied to a function whose exceptional sets lie in (-2^{p_{r-1}},0) (after the cut at block r-1; Theorem P only makes them smaller), and it cuts at -2^{p_r}. So the columns used in block r see only E cap (-2^{p_{r-1}},-2^{p_r-1}); these ranges overlap for consecutive r in one dyadic interval only.
Hence the sum of all a_i over all columns of all blocks is <= 4a, that of the b_i <= 4b. With J* := sum_r J'_r <= C(J+(N+1)^2), T'' and Hoelder give the total loss of all Steps T:
  C(kappa J* + (kappa^2 J*^2 a b M^2)^{1/3}) <= C M/log M,  provided (J+(N+1)^2)^2(1+|E|)(1+|Sigma|) <= M/log^5 M.                    (5.1)
All other parts of [BR5, sections 6, 7] are unchanged. Therefore, with T'' in place of the black box (T):
* **Theorem Q holds if its hypothesis is replaced by (5.1)**; this is the original hypothesis (up to a constant) when J <= C(N+1)^2, and a stronger one when J is much larger than (N+1)^2.
* **Corollary R holds exactly as stated**: there J = N, so the left side of (5.1) is <= 4(N+1)^4M^{1-theta} <= 64M/log^8 M.

## 6. What was used, what was not checked

* Black box: (CE) only. Own earlier results: [BR1, section 5] (reduction), [BR5, (2.1)] (outer function), [BR5, sections 6, 7] (how (T) is used). Forbidden files were not opened. No numerics. The second reading was my own.
* Not proved: the claimed power J^{1/3}. It is not refuted either. The exact point: section 4 (the loss e^{Cl} of Lemma 1.1 is paid once per column, because it also multiplies the small negative frequencies of the part removed before).
