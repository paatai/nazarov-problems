# Paper audit 1 — `paper/sparse-matrix-weights/`

Referee: paper auditor 1 (of two). Version audited: `main.tex` md5 d47e5293b6ecb0d39dbbbb6a4c031cc4, `main.pdf` md5
6114672a713f11c49aadda7486ed0610 (23 pp.), `STATUS.md` of 2026-12-07 13:05. Scratch: `/tmp/audit1/` (sources downloaded
fresh from arXiv into `/tmp/audit1/src/`; nothing saved in the repository except this file).

Status of this file: **in progress** (saved incrementally).

---

## 1. Independent derivations of STATUS items 1–12

Method: for each item I first extracted the statement only (proof environments stripped by a script), wrote the derivation
below, and only then read the paper's proof and compared. Line numbers refer to `main.tex`.

### Item 7a — Remark 3.2 (general Gram formula), l. 245–247
*Statement.* For Tf = Σ_{k≤m} b_k ∫a_k f with bounded real a_k, b_k: ‖T‖²_W = ρ(G^b_W G^a_V), (G^b_W)_{kl} = ∫b_kb_lW,
(G^a_V)_{kl} = ∫a_ka_lV; ‖E_I‖²_W = ρ(W_IV_I) = ‖W_I^{1/2}V_I^{1/2}‖² ≤ [W].

*Derivation.* Factor T = BA with A: L²(W) → (C^d)^m, Af = (∫a_kf)_k (bounded: |∫a_kf| ≤ ‖a_k‖_∞‖f‖_W(∫tr V)^{1/2}) and
B: (C^d)^m → L²(W), Bc = Σb_kc_k. Then ⟨Bc,Bc'⟩_W = Σ_{k,l}⟨(∫b_kb_lW)c_k,c'_l⟩, so B*B = G^b_W (b real). From
⟨Af,c⟩ = ∫⟨f,Σa_kc_k⟩ = ⟨f, VΣa_kc_k⟩_W we get A*c = VΣa_kc_k (in L²(W) because V ∈ L¹, a_k bounded) and AA* = G^a_V.
Hence ‖T‖² = ‖A*B*BA‖ = ρ(A*(B*BA)) = ρ(B*B·AA*) = ρ(G^b_WG^a_V) (equal nonzero spectra of XY and YX). With
a = b = |I|^{-1/2}1_I one gets the 1×1 case ρ(W_IV_I) = λ_max(V_I^{1/2}W_IV_I^{1/2}) = ‖W_I^{1/2}V_I^{1/2}‖² ≤ [W].
*Comparison.* The paper says "the same proof" as Proposition 3.1 (factorisation W^{1/2}L_SW^{-1/2} = XY*); the factorisation
carries over verbatim with B replaced by the two maps above. **VALID.**

### Item 7b — Lemma 8.3 and "(H) forces N ≥ c₀Q", l. 836–846, 899
*Derivation.* For pairwise disjoint A, the summands ⟨f⟩_I ĥ_I (ĥ_I = 1_{I+} − 1_{I−}, ĥ_I² = 1_I) have disjoint supports, so
‖Π_Af‖²_W = Σ_I |I|⟨W_I⟨f⟩_I,⟨f⟩_I⟩ = Σ_I‖E_I(1_If)‖²_W ≤ max_I‖E_I‖²_W Σ_I‖1_If‖²_W ≤ [W]‖f‖²_W (item 7a).
Distinct intervals of S_n have equal length 4^{-n}, hence are disjoint; with [W] = Q (item 1), ‖Π_{S_n}‖ ≤ Q^{1/2}.
Since S_< = ⋃_{n=1}^N S_n (disjoint union), ‖Π_{S<}‖ ≤ NQ^{1/2}; with (H), c₀Q^{3/2} ≤ NQ^{1/2}, i.e. N ≥ c₀Q.
*Comparison.* Identical to the paper. (Equality ‖Π_{S_N}‖ = Q^{1/2} also holds since W_IV_I = Q·Id there; the code checks it.)
**VALID.**

### Item 4 — Theorem 3.4, l. 277–305
*Derivation (lower bound).* For J ∈ D, e ≠ 0, f := V1_Je has ‖f‖²_W = ∫_J⟨Ve,e⟩ = v_e(J). For I ∈ S: ⟨f⟩_I = V_Ie if
I ⊂ J; = (|J|/|I|)V_Je if I ⊋ J; and 1_I1_J = 0 otherwise. So 1_JL_Sf = F_Je + c_J V_Je 1_J with
c_J = Σ_{I∈S, I⊋J}|J|/|I| ≤ Σ_{k≥1}2^{-k} = 1, and ‖V_Je1_J‖²_W = |J|⟨V_JW_JV_Je,e⟩ ≤ Qv_e(J) by (2.3). Therefore
‖F_Je‖_W ≤ ‖L_S‖_W v_e(J)^{1/2} + Q^{1/2}v_e(J)^{1/2}, i.e. 𝔗 ≤ ‖L_S‖_W + Q^{1/2}. L_S is symmetric for the unweighted pairing
and L²(V) ≅ L²(W)* under it, so ‖L_S‖_V = ‖L_S‖_W; with [V] = [W] ≤ Q the same argument gives 𝔗* ≤ ‖L_S‖_W + Q^{1/2}.
*Derivation (upper bound).* f ↦ Vf is unitary L²(V) → L²(W), so ‖L_S‖_W = ‖f ↦ L_S(Vf)‖_{L²(V)→L²(W)}; apply Theorem 3.3
with U₁ = V, U₂ = W. (i): by the identity above 𝔗₁ ≤ 𝔗 + Q^{1/2}. (ii): f = c₊1_{J+} + c₋1_{J−} with
|J₊|V_{J+}c₊ + |J₋|V_{J−}c₋ = 0; for I ⊇ J, ⟨Vf⟩_I = |I|^{-1}∫_JVf = 0; for I ⊂ J_±, ⟨Vf⟩_I = V_Ic_±; so
1_JL_S(Vf) = F_{J+}c₊ + F_{J−}c₋ (disjoint supports) and ‖·‖² ≤ 𝔗²(v_{c₊}(J₊) + v_{c₋}(J₋)) = 𝔗²‖f‖²_V: 𝔗₂ ≤ 𝔗. Dually
𝔗₁* ≤ 𝔗* + Q^{1/2}, 𝔗₂* ≤ 𝔗*. Theorem 3.3: ‖L_S‖ ≤ (C^{1/2}+½)(𝔗+𝔗*+2Q^{1/2}) + 𝔗 + 𝔗* =
(C^{1/2}+3/2)(𝔗+𝔗*) + (2C^{1/2}+1)Q^{1/2}. Same constants as stated.
*BCTW specialisation* (checked in the arXiv TeX of arXiv:1611.06667, compiled in /tmp to read the numbering; Introduction
is §0): Theorem 4.1 (`well-loc-rel`) is stated for T_𝐖f = T(𝐖f): L²(𝐖) → L²(𝐕) with two arbitrary matrix measures, testing
conditions (i) on 1_Qe and (ii) on D^{𝐖,r}_Q = {Σ_{R∈Ch^rQ}Δ^𝐖_Rf}, bound (C(d)^{1/2}+½)(𝔗₁+𝔗₁*) + (r+1)^{1/2}(𝔗₂+𝔗₂*):
matches Theorem 3.3 with r = 0. Lemma 3.6 (`lem:well`) needs finitely many blocks with bounded kernels supported in Q×Q and
constant on R×S, R,S ∈ Ch^{r+1}Q (Definition 2.6, "has the structure of a generalized big Haar shift"): true for E_I.
For r = 0 the class D^{U,0}_J = {Δ^U_Jg} is exactly the paper's D^U_J: Δ^U_Jg is constant on J_± with ∫_JUΔ^U_Jg = 0, and
conversely such f satisfies E^U_{J±}f = c_±1_{J±}, E^U_Jf = 0. Example 1.2 is the restricted dyadic filtration (for
𝒳 = (0,1]^d, "Q₀ ∈ D_n for all n ≤ 0"), so the rank-(n<0) atoms are copies of I⁰ with Δ = 0: condition (ii) is void there and
(i) repeats J = I⁰. The formal adjoint is g ↦ L_S(U₂g) (real symmetric kernel). Theorem 5.5 (`cet`) and the starred remark
after it give C(d) = e·d³(d+1)² from [CT]. All as written in the paper (l. 252–264).
*Comparison.* The paper's proof is the same argument. **VALID.** (Cosmetic: λ_J in (3.1) clashes with the balance constants
λ_J of Corollary 6.3/Proposition 7.3 — optional O1.)

### Item 5 — Corollary 3.6 (two-sided form), l. 327–337
*Derivation.* Lemma 3.5: expanding ‖Σ_I1_IV_Ie‖²_W, the pair (I,I) gives |I|⟨V_IW_IV_Ie,e⟩; for I' ⊊ I the pairs (I,I')
and (I',I) give |I'|(⟨V_IW_{I'}V_{I'}e,e⟩ + conj) = 2|I'|⟨Re(V_IW_{I'}V_{I'})e,e⟩. Diagonal ≥ 0 and ≤ QΣ_{S(J)}v_e(I) ≤
4η^{-1}Q²v_e(J) (Lemmas 2.2–2.3). (a) For ½-sparse S and [W] ≤ Q: 2X_J(e) ≤ ‖F_Je‖² ≤ 𝔗²v_e(J) ≤ (N_d(Q)+Q^{1/2})²v_e(J)
by item 4, so 𝒳_d ≤ ½(N_d+Q^{1/2})². (b) ‖F_Je‖² ≤ (8Q²+2𝒳_d)v_e(J), so 𝔗 ≤ (8Q²+2𝒳_d)^{1/2}; the same for 𝔗* = 𝔗(S,V)
because V is admissible in the supremum defining 𝒳_d; item 4 gives N_d ≤ 2(C^{1/2}+3/2)(8Q²+2𝒳_d)^{1/2} + (2C^{1/2}+1)Q^{1/2}.
(c) For α ≥ 1: O(Q^α) for N_d ⇒ 𝒳_d ≤ ½(CQ^α+Q^{1/2})² = O(Q^{2α}); conversely 𝒳_d = O(Q^{2α}) and Q² ≤ Q^{2α} give
N_d = O(Q^α). Question 1.1 in dimension d: if N_d = O(Q^α), α < 3/2, take α' = max(α,1) and ε = 3 − 2α'; conversely take
α = (3 − min(ε,1))/2 ∈ [1, 3/2). (N_d is finite and nondecreasing, so "O(·)" and "≤ C_dQ^α for all Q ≥ 1" agree.)
*Comparison.* Same as the paper. **VALID.**

### Item 6 — Remark 3.7 (𝒳_d(Q) ≤ 64Q³), l. 339–345
*Derivation.* For I' ⊊ I in S, u := V_Ie ≠ 0: |⟨V_IW_{I'}V_{I'}e,e⟩| = |⟨W_{I'}^{1/2}V_{I'}e, W_{I'}^{1/2}u⟩| ≤
⟨V_{I'}W_{I'}V_{I'}e,e⟩^{1/2}⟨W_{I'}u,u⟩^{1/2} ≤ (Q⟨V_{I'}e,e⟩)^{1/2}⟨W_{I'}u,u⟩^{1/2}. Multiply by |I'|, sum, Cauchy–Schwarz:
≤ (QΣ_{S(I)}v_e)^{1/2}(Σ_{S(I)}w_u)^{1/2} ≤ (8Q²v_e(I))^{1/2}(8Qw_u(I))^{1/2}, and w_u(I) = |I|⟨V_IW_IV_Ie,e⟩ ≤ Qv_e(I). So the
inner sum is ≤ 8Q²v_e(I), and X_J(e) ≤ 8Q²Σ_{S(J)}v_e(I) ≤ 64Q³v_e(J). With item 5, N_d ≤ C_dQ^{3/2}.
*Comparison.* Identical (the remark contains its proof). **VALID.**

### Item 3 — Theorem 6.1 for general η, d, and the constants, l. 668–690, 708–717
*Derivation.* By (1.1) and (2.4), X_J(e) ≤ Σ_{I∈S(J)}γQ⟨V_Ie,e⟩Σ_{I'∈S(I)∖{I}}|I'| ≤ γQ(η^{-1}−1)Σ_{S(J)}v_e(I) (γ ≥ 0,
⟨V_Ie,e⟩ ≥ 0). With Lemma 3.5, ‖F_Je‖² ≤ Q(1+2γ(η^{-1}−1))Σ_{S(J)}v_e(I) ≤ 4η^{-1}(1+2γ(η^{-1}−1))Q²v_e(J) = κ²Q²v_e(J).
The dual condition is (1.1) for V, and [V] ≤ Q, so 𝔗* ≤ κQ. Item 4 and Q^{1/2} ≤ Q (Q ≥ [W] ≥ 1) give
‖L_S‖ ≤ (2C^{1/2}+3)κQ + (2C^{1/2}+1)Q^{1/2} ≤ K_d(η,γ)Q with exactly the K_d of Theorem 3.
Numbers (recomputed in Python, double precision): C(2)^{1/2} = (72e)^{1/2} = 13.98984; κ(½,γ) = (8(1+2γ))^{1/2} ≤ 4(1+γ)^{1/2};
K₂(½,γ) ≤ (30.9797·4 + 28.9797)(1+γ)^{1/2} = 152.90(1+γ)^{1/2} < 155(1+γ)^{1/2} (the true sup over γ ≥ 0 of
K₂(½,γ)/(1+γ)^{1/2} is ≈ 130.5, so 155 is loose but valid); K₂(½,1) = 30.9797·√24 + 28.9797 = 180.749 < 181;
C(1)^{1/2} = (4e)^{1/2} = 3.29744, K₁(½,1) = 9.59489·√24 + 7.59489 = 54.600 < 54.7 < 55.
Corollaries 6.2–6.4: commuting averages give V_IW_{I'}V_{I'} = V_I^{1/2}PV_I^{1/2} ≤ QV_I with P = W_{I'}V_{I'} ≤ Q·Id; balanced
averages give V_IW_{I'}V_{I'} = λ_{I'}V_I with λ_{I'} = ‖W_{I'}^{1/2}V_{I'}^{1/2}‖² ∈ [1,Q] (and V_{I'}W_{I'} = λ_{I'}Id by taking
adjoints); d = 1 is commuting. So γ = 1 in all three.
*Comparison.* Same argument and constants as the paper (l. 680–689, 696–717). **VALID.**

### Item 2 — Lemma 7.1, (7.4), (7.5), Definition 7.2, l. 728–778
*Derivation.* Induction hypothesis: α_n > β_n > 0, α_nβ^#_n = α^#_nβ_n = Q, α^#_n/β^#_n = α_n/β_n (true for n = 0 by the choice
of β^#_0, α^#_0). Put x = β_n/α_n ∈ (0,1), so δ² = q²x < q² and β^#_n = xα^#_n. Then
α̃ = α(1−q²x²)/(1−q²x), β̃ = β(1−q²)/(1−q²x), α̃^# = α^#(1−q²x²)/(1−q²x), β̃^# = β^#(1−q²)/(1−q²x), all > 0, and
α̃β̃^# = α̃^#β̃ = Q(1−q²)(1−q²x²)/(1−q²x)² =: s_nQ. Bounds: (1−q²x)² − (1−q²)(1−q²x²) = q²(1−x)² ≥ 0 gives s_n ≤ 1;
(1−q²x²) − (1−q²x)² = q²x(2 − x − q²x) ≥ 0 gives s_n ≥ 1−q² = 0.99. With r = 2 − 1/Q ∈ (3/2, 2): 1/r ∈ (½, ⅔), so
1 < 1.98 − ⅔ ≤ 2s_n − 1/r < 2. Stretching: α_{n+1}β^#_{n+1} = α̃β̃^#/s_n = Q, α^#_{n+1}β_{n+1} = Q, and
α_{n+1}/β_{n+1} = α^#_{n+1}/β^#_{n+1} = r²s_n(1−q²x²)/(x(1−q²)) = r²((1−q²x²)/(1−q²x))²·(1/x) > 1/x = α_n/β_n > 1. This closes
the induction. Martingales: from (7.6), ½(a_{I+}a*_{I+} + a_{I−}a*_{I−}) = (aa* + δ²bb*)/(1+δ²) and symmetrically for b; with
α̃ + δ²β̃ = α(1+δ²), β̃ + δ²α̃ = β(1+δ²) (and the same for #) this gives v_I = ½(v_{I+}+v_{I−}), w_I = ½(w_{I+}+w_{I−}); for
J = I_± (frame of J inherited by J₊): ½(r + 1/Q) = 1 and ½(1/(s_nr) + 2 − 1/(s_nr)) = 1 give v_J = ½(v_{J+}+v_T),
w_J = ½(w_{J+}+w_T). Leaves: w_Kv_K = Q·Id (K ∈ S_N), w_Tv_T = (2 − 1/(s_nr))s_n·Id = (2s_n − 1/r)·Id ≥ Id; on a leaf,
⟨W⟩_K = w_K and ⟨W^{-1}⟩_K = ½((1+μ)^{-1}+(1−μ)^{-1})w_K^{-1} = (1−μ²)^{-1}w_K^{-1} = λw_K^{-1} = v_K. Upward induction gives the
prescribed averages on all stopping intervals (gen ≤ N), halves (gen < N), terminal intervals.
*Against DPTV (arXiv:2402.06961, TeX compiled in /tmp for the numbering).* (4.8) = the tilde formulas (`e:wt alpha beta 02`);
(4.5) = α̃β̃^# = α̃^#β̃ = s_IQ, with s_I = (1−q²)(1−q²β²/α²)/(1−q²β/α)² in the unnumbered display after it; (4.10) = the
stretching recursion; (4.9) = the rotated frames; (4.7) = averages on the halves; (4.6) = x₋ = x/Q, y₋ = (2 − 1/(sr))y, which
with the pairs (α̃_n, β̃^#_n), (α̃^#_n, β̃_n) of §4.5.1 gives exactly v_T, w_T of the paper (V-eigenvalue α̃_n/Q and
W-eigenvalue (2 − 1/(s_nr))β̃^#_n on a_J; W-eigenvalue α̃^#_n/Q and V-eigenvalue (2 − 1/(s_nr))β̃_n on b_J). §4.5.1 defines
S_{n+1} = {I₊₊, I₋₊}, §4.5.2 the terminal intervals I₊₋, I₋₋ completed by Lemma 3.4. DPTV Lemma 3.4 (`l:stop`) rescales to
w = Id and puts (Id+Δ) on I₊, (Id−Δ) on I₋ with Δ² = Id − v^{-1}; after W ↦ w^{-1/2}Ww^{-1/2}, v ↦ w^{1/2}vw^{1/2} = λId when
wv = λId, so Δ = μId and the leaf weight is (1±μ)w on K_±, as in Definition 7.2. The quoted "finitely many terms that give us
the desired lower bound" is verbatim (end of §4.5.2). DPTV §4.4 itself states 1 ≤ x₋y₋ ≤ 2 (for s ≥ 0.9, Q > 2).
*Comparison.* The paper's proof (l. 740–749) is the same computation organised via E = α_n/β_n. **VALID.**

### Item 1 — Proposition 7.3 and Corollary 7.4, l. 782–805
*Derivation.* Every J ∈ D is (1) a stopping interval of gen n ≤ N, (2) a half of a stopping interval of gen n < N, (3) a
terminal interval of gen n < N, or (4) contained in a half of a leaf: take the largest n with J contained in some I ∈ S_n;
if n = N, J = I or J ⊂ I_±; if n < N, J = I, or J = I_±, or J ⊂ I_{±+} (excluded by maximality), or J ⊂ I_{±−} (a terminal
leaf T: J = T or J ⊂ T_±). In each case W_JV_J = w_Jv_J (item 2), and in the frame of J: (1) β^#_nα_n aa* + α^#_nβ_n bb* = Q·Id;
(2) β̃^#_nα̃_n aa* + α̃^#_nβ̃_n bb* = s_nQ·Id; (3) (2s_n − 1/r)·Id; (4) W is constant on J, so W_JV_J = Id. Hence
‖W_J^{1/2}V_J^{1/2}‖² = λ_J ∈ {Q, s_nQ, 2s_n−1/r, 1} ≤ Q (s_n ≤ 1, 2s_n − 1/r < 2 < Q), with equality at I⁰: [W] = Q. Corollary
7.4: every finite η-sparse F consists of balanced intervals, so Corollary 6.3 gives K₂(η,1)Q, ≤ 181Q for η = ½.
*Comparison.* Same as the paper (the paper's case analysis is by induction on length; equivalent). **VALID.**

### Item 8 — Lemma 8.2, l. 828–834
*Derivation.* For I ∈ S^{(N)} put E_I = I₊₋ ∪ I₋₋ (|E_I| = |I|/2). If I' ⊊ I are both in S^{(N)}, I' ⊂ I₊₊ ∪ I₋₊ (all later
stopping intervals descend from these), so E_{I'} ⊂ I' is disjoint from E_I; distinct intervals of the same generation are
disjoint. So S^{(N)} and all subfamilies are ½-sparse. For A_±: E_{I₊} = I₊₋ = (I₊)₋, E_{I₋} = I₋₋ = (I₋)₋, of measure ½|I_±|;
for I' ⊊ I in A, E_{I'_±} ⊂ I' ⊂ I₊₊ ∪ I₋₊, disjoint from E_{I_±}. Kernel of R^{−+}_A: Σ_I 2|I|^{-1}1_{I+}(x)1_{I−}(y) ≤
2Σ_I|I|^{-1}1_I(x)1_I(y) = 2K_{L_A}; nonnegative scalar kernel gives |R f| ≤ ∫K|f| ≤ 2L_A|f| for C^d-valued f ∈ L¹. Scalar weights:
L²(w) is a lattice, so ‖R^{∓±}_A‖_{L²(w)} ≤ 2‖L_A‖_{L²(w)} ≤ 2K₁(½,1)[w] < 2·54.7[w] < 110[w] (A finite, ½-sparse).
*Comparison.* Same as the paper. **VALID.**

### Item 9 — Lemmas 8.4–8.5, l. 848–886
*Derivation.* (1) By downward induction on n: for |ε| = N, σ(I_ε) = I_{−ε} by definition; for n < N, I_ε = I_{ε+} ∪ I_{ε−} ∪
(I_ε)₊₋ ∪ (I_ε)₋₋ is mapped onto I_{−ε−} ∪ I_{−ε+} ∪ (I_{−ε})₋₋ ∪ (I_{−ε})₊₋ = I_{−ε}; moreover (I_ε)₊ = I_{ε+} ∪ (I_ε)₊₋ ↦
I_{−ε−} ∪ (I_{−ε})₋₋ = (I_{−ε})₋, and likewise (I_ε)₋ ↦ (I_{−ε})₊. σ is a piecewise translation of leaves onto leaves of the same
length, hence a measure-preserving involution. (2) Induction from I⁰ (Ua₀ = a₀, −Ub₀ = b₀): if a_{σ(I)} = Ua_I,
b_{σ(I)} = −Ub_I then, since δ_n depends only on the generation, a_{σ(I)∓} = c(Ua_I ± δUb_I) = Ua_{I±} and
b_{σ(I)∓} = c(−Ub_I ± δUa_I) = −Ub_{I±}; next-generation stopping intervals inherit the frames and σ((I_±)₊) = (σ(I)_∓)₊.
(3) Coefficients depend only on n and λ (hence μ) only on n, (Ua)(Ua)* = Uaa*U, (−Ub)(−Ub)* = Ubb*U, so w_{σ(K)} = Uw_KU for
every leaf (terminal leaves K = J₋ have σ(K) = σ(J)₋ and the frame of J); translations preserve halves, so W∘σ = UWU.
Lemma 8.5: C = (f ↦ Uf∘σ) is unitary on L²(W) (‖Cf‖²_W = ∫⟨UWU f∘σ, f∘σ⟩ = ∫⟨(W∘σ)f∘σ, f∘σ⟩ = ‖f‖²_W), commutes with the
coordinatewise structure, and ⟨g∘σ⟩_E = ⟨g⟩_{σ(E)} for all measurable E; with σ(I_∓) = σ(I)_± (gen < N) and σ(A) = A one gets
C R^{−+}_A C^{-1} = R^{+−}_A. σ(S_n) = S_n, so A = S'_< qualifies. Gen-N intervals are excluded because σ translates them,
preserving their halves (this is exactly why Remark 8.6's asymmetry over S_< can occur).
*Comparison.* The paper factors my C as C_σ followed by g ↦ Ug; same proof. **VALID.**

### Item 10 — Theorem 8.7 (b), (d), the constants, and 182Q in Theorem 4, l. 901–920, 145–155
*Derivation.* (b) A, A_± ⊂ S^{(N)} or its halves are ½-sparse (item 8) and finite; all dyadic intervals are balanced (item 1),
so ‖L_A‖, ‖L_{A±}‖, ‖L_F‖ ≤ 181Q (Corollary 7.4). (d) Lemma 8.1 (⟨f⟩_I = ½(⟨f⟩_{I+}+⟨f⟩_{I−}); I ↦ I_± injective) and (b):
‖Π_A‖ ≤ ½(181Q + 181Q) + ½(‖R^{−+}_A‖ + ‖R^{+−}_A‖) ≤ 181Q + max; with A = S_< this is the max form. Π_{S<} = Π_{S'<} + Π_{S_N}
and Lemma 8.3 give ‖Π_{S'<}‖ ≥ c₀Q^{3/2} − Q^{1/2}; with A = S'_< and (c), ‖R^{−+}_{S'<}‖ ≥ c₀Q^{3/2} − 181Q − Q^{1/2} ≥
c₀Q^{3/2} − 182Q (Q^{1/2} ≤ Q). The ratio statement after Theorem 4 follows from ‖L_{S'<}‖ ≤ 181Q.
*Comparison.* Same as the paper. **VALID.**

### Item 11 — Corollary 8.8, l. 922–932
*Derivation.* Take (δ₀, N) from (H) and A = S'_<. For Q ≥ (724/c₀)²: ½c₀Q^{3/2} ≥ 362Q ≥ 181Q + Q^{1/2}, so
‖R‖ ≥ c₀Q^{3/2} − 181Q − Q^{1/2} ≥ ½c₀Q^{3/2}, and ‖R‖/‖L_A‖ ≥ ½c₀Q^{3/2}/(181Q) = (c₀/362)Q^{1/2}. (Q ≥ (364/c₀)² would
already suffice; the stated threshold is larger, hence also correct.) Scalar bound from item 8. **VALID.**

### Item 12 — Remark 8.9, last sentence, l. 934–936
*Derivation.* A bound ‖T‖_W ≤ F(Q) valid for all positive T whose kernel is ≤ C·(kernel of some sparse L_S), for any fixed
C > 0, applies to (C/2)R^{−+}_{S'<} (kernel ≤ C·K_{L_{S'<}}), so F(Q) ≥ (C/4)c₀Q^{3/2} for Q ≥ Q₁ under (H); since
F(Q) is then ≳ Q^{3/2}, such an argument cannot give N₂(Q) = O(Q^α) with α < 3/2. **VALID** as an interpretive remark.
(Wording: the sentence "Unconditionally, Corollary 7.4 shows …; by Theorem 8.7(d), … their Q^{3/2} is carried by R^{−+} and
R^{+−}" puts a statement that presupposes DPTV's lower bound after "Unconditionally" — optional O2.)

**Summary of §1: items 1–12 all VALID; no required fix. Two optional wording fixes (O1, O2).**
