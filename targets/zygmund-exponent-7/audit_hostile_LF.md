Curated by Paata Ivanisvili

# N133: hostile audit of the third proof of the local theorem (Theorem LF)

Audited copy of n133_blind_local_3.md: md5 64a6ab9784f269c5d16815aa85dbc6e1 (version of 9:15 PM PT). The later version md5 aa3764bd8f3c83715944a6a99040090f (9:23 PM) differs only in the head, in the comparison with Claim 5 and in the new Section 9; the proofs are identical, and the new sentences were checked too (Section 5 below).
Started 29 December 2026, 9:15 PM PT; final version 9:27 PM PT. Sections 1-7 were written before any other audit of N133 was opened.

## 1. Verdicts
**No gap. Theorem LF, log sup_{I*}|p| ≤ C(nρ+1)log^{14}(en), is proved. One hypothesis (Lemma 7) must be worded correctly; the other remarks are editorial.**

| lemma | verdict |
|---|---|
| (N1), (N2) quotations | CORRECT as statements (see Section 4); the number "Theorem 1.5" was not verified |
| Lemma 1 (duality) | VALID |
| Lemma 2 (a), (b) | VALID |
| Theorem 3 (solid exceptional sets) | VALID |
| Claim 5 of version B | only in the ranges stated in the text; literal form not proved for C log(eq) < t < log^{14}(eq) (the text says so; it is not used) |
| Lemma 4, Lemma 5 | VALID (two half sentences to be added) |
| Lemma 6 | VALID |
| Lemma 7 | VALID WITH FIXES (hypothesis on the hull of S) |
| Lemma 8 | VALID |
| Section 6: a priori bounds, typical point (T1), (T2), top scale | VALID |
| Lemma 9, steps (1)-(9) | VALID; no circular choice of constants |
| Lemma 10 | VALID |
| Theorem LF, Claim 6 | VALID |

## 2. Issues and exact corrections
**F1 (to be fixed), Lemma 7.** "S a set of frequencies of f with hull of length ≤ nσ and distance ≥ σ from the other frequencies of f" is not enough: if another frequency lies INSIDE the hull [a_1,a_2] of S (at distance ≥ σ from S), then Ψ = 1 there and f∗k ≠ f_S. *Correction:* "S a set of frequencies of f whose hull [a_1,a_2] has length ≤ nσ and has distance ≥ σ from all other frequencies of f (so it contains no other frequency)". All applications satisfy this: S is a block of some Part(σ) (steps (3), (6), (8), Lemma 10), or, in step (5), the set of the frequencies of Q in one block g of Part(σ_{j+1}), and hulls of different blocks have distance > σ_{j+1}.
**F2 (editorial), Lemma 5.** (i) Say that 1−𝒫 has no constant term (all m_i ≥ 1), because Lemma 4 bounds φ^{(k)} only for k ≥ 1. (ii) In "Z_i ≤ 4LC_3·4c_3·2^iu/(ϑh)" one uses (4c_3)^{1/α} ≤ 4c_3, so add "c_* ≤ ½" (then 4c_3 ≤ 1 since L ≥ 2). (iii) C_3 is found before c_* (its proof uses only m_i ≤ 2c_3(2^iu)^α and α ≥ ½), so the choice of c_* is not circular; say so.
**F3 (editorial), Lemma 1.** F is used as the Laurent polynomial N^{−1}Σ_iR_i(z)R_i^#(1/z), R_i^# = polynomial with conjugate coefficients; the factor R_i(z) gives the order of the zeros at e(λτ).
**F4 (editorial), Section 6.** Assume c_j ≠ 0 (otherwise lower n), so that sup_I|p_S| > 0 in (T2). In Section 8 write u_+(a_k) ≤ … in the sum (8.1) (only for the last k can u(a_k) be < L⁴ or negative).
**F5 (editorial), Theorem 3.** If a cell is of both types, choose one; "the cells c−K, …, c−1" means those that exist.
**F6 (constants).** The order c_*, C_1, …, C_6 → c_8 → c_7 → C_8 → n_0 should be stated before Lemma 9 (the newer version has it in Section 9). None of them depends on ρ or p.
**F7 (editorial).** "E_n" (exponential sums with ≤ n different real frequencies) is used from Lemma 7 on but not defined in Section 0.

## 3. Step table (what I checked – result)
| step | my check | result |
|---|---|---|
| Lemma 1, F | dim 𝒱 ≥ N−q (orders added at coinciding points), kernel on the diagonal ≤ N, ∫F ≥ ¾, \|{F<½}\| ≤ ½ | ok |
| Lemma 1, lower bound δ | Chebyshev on G: \|G′\| ≥ ¼; (N1) with 316/(1/4) = 1264, b frequencies (exponent b−1); ∫_G\|h\|² ≤ 2∫F\|h\|²; δ^{−1} = 8·1264^{2(b−1)} | ok |
| Lemma 1, duality | ∫F\|h\|² = Σh_i h̄_j F̂(j−i), so the matrix is ≥ δ; a_j = Σ_ih_iF̂(j−i); support in 𝔅+(−N,N); Σ\|a_j\|² = ∫F²\|h\|² ≤ ∫F\|h\|² = Σ_jh̄_ja_j = h̄_0 ≤ \|h\| ≤ 1/δ; 2(b−1)·7.142+2.08 ≤ 20b | ok; tested on 300 random cases, also with multiplicities and clusters |
| Lemma 1, 𝔅 = {0} | Σ_{j≠0}\|F̂(j)\|² ≤ ∫(1−F)² ≤ ¼, divided by (¾)² | ok |
| (1.1) | integers in [Y/2,Y]: ≤ (Y/2+1)·2/Y ≤ 3 for Y ≥ 1, none for Y < 1 | ok |
| Lemma 2(a) | 4/9·3·8 = 32/3 < 11; \|jτ\| < 4q·d/(4q) | ok |
| Lemma 2(b) | Chebyshev: b ≤ 1+48q\|B∩W\|/s on a set of τ of measure ≥ τ_0/2; a_j ≠ 0 ⇒ \|j−i\| < 4q for some i ∈ 𝔅, x+iτ ∈ W; so x+jτ ∈ W_s∖(B∩W); mean over 𝒯 ≤ 2·3/τ_0·∫ψ | ok |
| Theorem 3, Step 0 | (5/4+1)·48 = 108; ℓ/s_0 = 4K/κ; "for all pairs (y_1,y_2)" ⇒ one side is large | ok |
| Theorem 3, step i | \|W\| ≤ (4K+2)s_{i+1} ≤ ⅓·16Ks_{i+1}; 48·7/3 = 112; b_cq/s_i = ξ/2; 1+56ξe^{20+960ξ} ≤ e^{20+1016ξ} | ok |
| windows in J | left end moves by ≤ R_i, ΣR_i = 2R_0 = κℓ/2 | ok |
| covering | c′ type R covers the cells c′+1..c′+K, type L the cells c′−K..c′−1; two uncovered cells at distance 2..K+1 give a cell of both types; clusters ≤ 2 cells, ≤ N_T/K+1 clusters; rest ≤ 3s_i ≤ 1.5\|T\|/K; overlap 2; Σ_i ≤ t·14κℓ/(64t) = 0.219κℓ | ok |
| total loss | dist(z,T^{(i+1)}) ≤ Σ_{j>i}R_j ≤ R_i, window ⊂ z±(3R_i+s_i); 1016·16·4 = 65024 | ok |
| end | \|𝒰′\| ≥ κℓ/8 > 3vℓ since v < κ/24; \|B+[−β,β]\| ≤ 3\|B\| because B is a union of cells of length β | ok |
| Lemma 4 | Σa_i = ϑhζ(1/α)/(2L) ≤ ϑh/2 because ζ(1+1/log n) ≤ 1+log n = L; shift ≤ ϑh/4; (k!)^{1/α} ≤ k^{k/α} | ok |

| Lemma 5, degrees | n_i ≤ c_1(2^{i+1}u)^α ≤ (c_3/10)(2^iu)^α ≤ m_i/10; m_i ≤ 2c_3(2^iu)^α by (i) | ok |
| Lemma 5, (3.1) | divided differences of z^{−m}: C(m+l−1,l) terms, each ≤ t_i^{−m−l}, also for nodes of both signs and multiple nodes; Σ_l6^l ≤ 6^{n_i} | ok; 300 random cases with 80 digits |
| Lemma 5, annihilation | 𝒫 vanishes at each λ to its multiplicity, 𝒫(D)(y^je(λy)) = 0 for j < mult; integration by parts, φ ∈ C_c^∞(J) | ok |
| Lemma 5, sum over I | k ≤ 2Σm_i ≤ 13.7m_{i_1}, k/k_i ≤ 28·2^{i_1−i}, Σk_i log(k/k_i) ≤ Σ_j4·2^{−j/2}(log 28+j log 2)m_{i_1} ≤ Ck; exponent 1/α ≤ 2, so C_3 is uniform in α ∈ [½,1); Z_i ≤ 16C_3c_*t_i ≤ t_i; Π(1+e^{−3m_i})−1 ≤ 4e^{−m_0} (m_i integers, m_i ≥ m_0) | ok |
| Lemma 6, t_0 | c_*C_4^αL^{α−1} ≥ 2 with C_4 = (3/c_*)², L^{−1/L} ≥ e^{−1/e} | ok |
| Lemma 6, Σ_2 | measurable (countable union of closed sets); t_ξ < (N/c_1)^{1/α}/(ϑh); disjoint intervals ⇒ ΣN(ξ_i,t_i) ≤ q; Σx_i^{1/α} ≤ (Σx_i)^{1/α}; c_1^{−1/α} ≤ (20/c_*)²·2L; G^{1/α} ≤ e³G (G ≤ n³), q^{1/α} ≤ e⁴q (q ≤ n⁴) | ok |
| Lemma 6, outside Σ | for ξ ∉ Σ: dist(ξ,Λ) > t_0 gives (i) of Lemma 5, ξ ∉ Σ_2 gives (ii); e^{2G}·e^{−c_3(ϑht_0)^α} ≤ 1 | ok |
| Lemma 6, (N2) | S = H (inside J), f = Qφ vanishes off J, ∫_{J∖H}\|f\|² ≤ he^{2B}; Lemma 2(a) with d = ϑh | ok |
| Lemma 7 | Ψ = 1 on the hull, 0 at distance ≥ σ; f_S = f∗k; ‖k‖_1 ≤ 2+(2/π)log(m(n+1))+1; tail (5C_0)^nn^{−2n³} | ok with F1 |
| Lemma 8 | contour shift for g(z+ζ); \|Im\| ≤ 3π resp. π/m, cosh(π/m)^m ≤ e^{π²/(2m)}; \|t+ζ\| ≥ \|t\|/2 for \|t\| ≥ 2/ω, a ≥ n⁴/ω; Cauchy; hω ≤ ½ | ok |
| (T1), (T2) | 6·5ρ/(120ρ) = ¼; ≤ 2n different blocks; 1580(en)^{−10} each; ¼+¼+1/20 < 1 | ok |
| top scale | ⌊8L⌋ steps, (1+θ)^{8L} ≤ e^{0.4} = 1.492; 2^{8L−1} > 7n | ok |
| Lemma 9 (1) | c_0 ≥ 1 because L⁴/4 ≥ log n; e^{J+1} > n; indices l, l+1 ≤ J+1, j+1 ≥ 1 | ok |
| (2), (3) | B(ϱ_4) ⊂ I; ω = nσ_j, a = n³/σ_j, hω = n^{−2}, n^{−2κ} ≤ e^{−2(D+D^↑)}; q ≤ K_+κ ≤ n³; N_0G+q ≤ CK_+D; typical ⇒ CLλ_0K_+D ≤ Cc_8D/L ≤ Δ/10 | ok |
| (4), (5) | each point in ≤ 3 windows J_{z_k}; (T1) at the radius ϱ_4 ≤ 2a, ϱ_4 ≤ 2, also for a = a_1; y ∉ V⁺ ⇒ three consecutive typical cells; σ_{j+1}h/2 = n⁷/2 | ok |
| (6) | the big block β of Part(σ_{−1}) is unique; all other λ ∈ S′ are charged; n⁷a ≤ 1, n⁶a+n⁷a ≤ n⁸a; (2n^{−2})^κ ≤ e^{−3(D+D^↑)/2}; for a_1 no replacement, Σq_g ≤ n = Ch(a_1) | ok |
| (7), (8) | v ≤ (C/c_8)ρL²K_+ ≤ (C/c_8)c_7L^{−6}; κ_0 ≥ c/L², t ≤ CL²: qvt²/κ_0 ≤ CL⁸ρK_+q; B_1 = u(a)−τ_l−Δ+log(2n) | ok |
| (9) | Σq_g ≥ K_−·cD/(L⁹ρK_+) ≥ cD/(eL⁹ρ); K_+κ-term ≤ C′c_7D | ok |
| Lemma 10, (7.2) | Lemma 7 twice: (p,g_r,r), (n⁵/r)·r = n⁵, and (p_{g_r},S_g,θa/4), S_g a block of Part(σ_0(a)); R_i+θa/4 stays in I; (T2) for the block g_r; e^{−10nL} ≫ e^{−n²}; log(4C_5²L²) ≤ 4L | ok |
| size class, 𝓡 | ≤ 2L classes, 𝒢 not empty also if N_* < 1; 𝓡 is a down-set; #g_r is constant on (a′−ε,a′] because a gap δ is bridged iff r ≤ n⁵/δ (closed condition), so sup 𝓡 is attained; r_j ∉ 𝓡; (7.3) at a′ by continuity of u_+; 20·2^ν+4 ≤ 24·2^ν | ok |
| case (B) | 𝓡 = ∅ ⇒ (7.3) for all r → 0, u_+(0+) = 0 since \|p(x)\| ≤ 1 | ok |
| gain of 𝒩 | cont(n⁵/a,λ) ⊂ g (n⁵/a ≤ σ_j(a)), so ⌊log_2⌋ grows by ≥ 1 for all λ ∈ ∪𝒢; Σ#g ≥ 2^ν#𝒢 | ok |
| Section 8, D_k | 𝒟(a_k) is an interval from L⁴ (monotonicity in D); every D ∈ 𝒟 satisfies the bound of Lemma 9, so the supremum does too, attained or not; min{2D_k,u(a_k)} ∉ 𝒟: 2D_k > D_k and u(a_k) ∉ 𝒟 by (iii) | ok |
| stopping | 𝒩 ∈ ℤ, 0 ≤ 𝒩 ≤ n log_2n, strictly larger after each (A) | ok |
| (a) | Σ2^{ν_k} ≤ (2L/N_*)(n log_2n+n) ≤ 6nL²/N_*; every term ≥ 1 bounds k_0−1 | ok |
| (b) | a_{k′} ≤ n^{−15(J+3)}a_k: 15(J+3)−3 ≥ 10(J+2); in one residue class #cont doubles at each charge, so ≤ log_2n charges per λ | ok |
| (c) | n⁸a_k ≤ a_{k−1}; all differences ≥ 0; ΣD^↑ ≤ 2u(a_1), /16 = u(a_1)/8 | ok |
| powers of L | L⁴·L^{10} (from (a)), L⁹·L², L·L^{10}: maximum 14 | ok |

## 4. The quoted theorems
(N1). The original article was not accessible. Compared with: C. Marx, summary of Nazarov 1993, Chapter 1 (Theorem 1 there: sup_I|p| ≤ e^{μ(I)max|Re λ_k|}(Aμ(I)/μ(E))^{n−1}sup_E|p| for every Borel set E ⊂ I, μ(E) > 0, n = order); F. Nazarov, M. Sodin, A. Volberg, arXiv:math/0108212 ("Turan's lemma … holds with A = 316, say", real frequencies). For real frequencies this is (N1), with sup norms and exponent q−1. Measurable sets: inner approximation by compact sets. Multiplicities: locally uniform limits; both sides converge. The proof uses (N1) with 𝕋 ≅ [0,1] (Lemma 1), for the case v ≥ κ/24, for the a priori bounds and for (T2); in each case |G| > 0. The value 316 matters only for explicit numbers (1264, 632, 1580, 7n); with another absolute constant A the proof is unchanged except for these numbers.
(N2). Compared with P. Jaming, arXiv:math/0612367 (abstract and introduction: in dimension 1 Nazarov's constant is Ce^{C|S||Σ|}, for all f ∈ L²(ℝ), S, Σ of finite measure, same normalization of the Fourier transform). Used once, in Lemma 6, with S = H, Σ = Σ_1∪Σ_2, f = Qφ. Correct.

## 5. The new sentences of the later version (md5 aa3764bd…)
Claim 5 for t ≥ log^{14}(eq): with I = [x−κℓ,x+κℓ] one has |B∩I| ≤ (v/(2κ))|I|, so Theorem LF applies for v ≤ κ/50 and gives C(qv/κ+1)log^{14}(eq); for v > κ/50 (N1) gives ≤ 323qv/κ. Since log(Cqℓ/(κβ)) ≥ ct ≥ c log^{14}(eq), the literal Claim 5 follows. Correct. "Consequence" (power 17): F(n,ρ) = C(nρ+1)log^{14}(en) is nondecreasing in both variables, and in Theorem C F([32n],3ρ)/ρ ≤ C(n+1/ρ)log^{14} ≤ C′n log^{14} because 1/ρ ≤ 2^{16}n; with log³ this is log^{17}. Correct, given Theorem C (audited elsewhere). The order of the constants given there is the right one.

## 6. The points that decide the validity (own derivations)

**D1. Theorem 3, why the loss is q v t²/κ.** Fix a cell I_c of a large interval at scale i and a point y ∈ I_c∩B. Lemma 2(b) controls |P(y)| by the L²-means on the two intervals E_1(y_1), E_2(y_2) of length s_{i+1} on both sides of an ARBITRARY window W ⊃ I_c, at the cost exp(960ξ), ξ = q|B∩W|/s_{i+1}. Since ⟨I_c⟩ is large, for every pair (y_1,y_2) one of E_1(y_1), E_2(y_2) is large; hence all E_1 or all E_2 are large, i.e. one whole side of length R_i = Ks_i is large at the next scale. The price at one scale, averaged over z, is q∫|B∩[z±4R_i]|dz/(s_{i+1}|𝒰|) = 16K·qvℓ/|𝒰| ≤ CKqv/κ, the same at every scale; t scales give CtKqv/κ. The cells of type L|R lose a share ≤ 7/K of the length per scale, so K ≥ Ct is necessary for this argument and K = 64t suffices: total Cqvt²/κ. The unlogged terms are t (one factor e^{21} per scale) and log q. At the last scale ≤ β the large values force B to be nearby on a set of measure κℓ/8 > |B+[−β,β]|.

**D2. Lemma 5, why multiplicities cost nothing.** A shell with n_i frequencies is killed by the factor 1−f_i(D) with f_i = z^{m_i}·(interpolation of z^{−m_i}), whose coefficients on |z| ≤ t_i are ≤ 6^{n_i}(2Z/t_i)^{m_i}; because n_i ≤ m_i/10 the factor 6^{n_i} is harmless, whatever the position or multiplicity of the points. The product of the factors is tested on a window with |φ^{(k)}| ≤ (4Lk^{1/α}/(ϑh))^k. The only danger is k^{k/α} for k = Σk_i; as the m_i grow at least like 2^{i/2}, Σk_i log(k/k_i) ≤ Ck, so the weight splits up to C_3^k. Each factor then contributes ≤ e^{−3m_i}, and the first one, m_0 ≈ c_3(ϑht_*)^α, gives the claim. For α = 1−1/L the loss is c_3 = c_*/L and nothing else.

**D3. Lemma 9, why no circle and why the number of clusters cancels.** With c_8 fixed, typical cells give |Q| ≤ e^{B_1+Δ/4} outside V⁺, |V⁺|/a ≤ C(c_8)L²ρK_+. A group g with q_g effective frequencies can climb from e^{B_1+Δ/3} to its true size e^{B_1+Δ−O(L)} only if Δ/3 ≤ C(c_8)·q_g·(L²ρK_+)·L⁴·L² (Theorem 3), i.e. q_g ≥ c(c_8)D/(L⁹ρK_+). There are K_− ≥ K_+/e disjoint groups, so Σq_g ≥ c(c_8)D/(eL⁹ρ) independently of K_±; and Σq_g ≤ Ch(a)+K_+κ with K_+κ ≤ (ec_7/(L⁸ρ))·CD/L, which is absorbed by choosing c_7 ≤ c_7(c_8). n_0 is chosen last (6L ≤ Δ/10, CL² ≤ Δ/3 with Δ ≥ L³/10). No condition on n_0 involves ρ, because ρ enters only through ρK_+ ≤ ec_7L^{−8}.

**D4. Section 8.** Every scale except the last is followed by a jump, which raises 𝒩 by ≥ 2^{ν}N_*/(2L); since 𝒩 ≤ n log_2n, Σ_k2^{ν_k} ≤ 6nL²/N_* = CnρL^{10}. This one sum pays for the additive terms L⁴ (number of scales) and for the T2-losses 24·2^νL. The terms D^↑/16 telescope to u(a_1)/8, the charges to CnL². This gives nρL^{14}.

## 7. Two final remarks
**(1) The question of the sheet.** The sheet asks for β*, in particular whether β* = 1. Theorem LF alone does not answer this; with the reduction theorem (Theorem C of version A, audited separately) it gives log C(E,Λ) ≤ C(R/μ(E))log^{17}(2eR/μ(E)), so β* = 1 with (N3) for the lower bound. Theorem LF covers what Theorem C needs: arbitrary real frequencies, H measurable with |H| ≤ ρ|5W|, ρ ≤ 1/100, F nondecreasing. Not addressed: the optimal power of the logarithm (nρ is necessary by Theorem B of version A; log^{14} is surely not optimal).
**(2) Credit.** External input: Nazarov's Turán lemma and his uncertainty principle (1993), Hörmander's window. The duality with Fejér-type kernels in Lemma 1 and the Gevrey window with interpolation in Lemma 5 are in the spirit of known proofs (Nazarov, Kovrizhkin, Mandelbrojt), but I know no source for Theorem 3, Lemma 6 in this form or for the scale bookkeeping.
After writing Sections 1-7 I read n133_A_audit_hostile_local.md (version A). No conflict; none of its remarks points to a problem here. Its credit remark applies to this text too: P. Borwein, T. Erdélyi, Math. Ann. 316 (2000), 39-60, and T. Erdélyi, arXiv:1602.02315 (pointwise Remez-type inequalities for exponential sums with REAL exponents, no logarithms) should be cited next to Theorem LF; they do not contain it.

## 8. Small tests (n133_LF_audit_code/check_lemmas_1_2_5.py, outputs.txt; no proof depends on them)
Lemma 1 on 300 random cases (1-3 points, multiplicities 1-2, clusters, coinciding points e(λτ), 1-7 prescribed indices): 0 ≤ F ≤ 1, F̂(0) ≥ 0.75, annihilation to 10^{−14}, prescribed zeros exact, Σ_{j≠0}|a_j|² ≤ 0.253 for 𝔅 = {0} (bound 4/9), log(Σ|a_j|²)/b ≤ 0.12 otherwise (bound 20). (1.1): the kernel is ≤ 1 (bound 3). Lemma 5: divided differences, vanishing of 1−f_i and (3.1) on 300 random cases with 80 digits, also with nodes at distance 10^{−12}: no violation. Σe^{−3m_i} ≤ 0.46e^{−m_0} (bound 0.65).

## 9. What I did not check
The reduction to C(E,Λ) (Theorem C), the necessity of nρ, Claims 1-4 and 7-9 of version B, and the statements of Section 9 of the later version about the hints. The original article of Nazarov was not accessible; only its statements in later papers were compared.
