# Blind reconstruction B2 — N053, level 2 (L1–L6, Theorem B, Corollary B′) and level 3 (M1–M4)

Role: blind reconstructor, **level 2** (lemma statements without proofs), continuing `blind_reconstruction_B.md`.

**Read:** `targets/ROLES.md`, `blind_statements_B2.md`, `blind_statements_B.md`, `NOTE.md` §§1–3, `blind_reconstruction_B.md`
and `code_blind_B/`. Also the TeX source of Chousionis–Mattila, arXiv:1012.2281 (= J. reine angew. Math. 691 (2014); "CM"),
§2: Theorem 2.3 is `\label{unb}` in the TeX and the cylinder/ball lemma is `\label{compop}`. The TeX was kept in `/tmp`,
outside the repository.

**Cited, with hypotheses checked:** Hurewicz–Wallman, *Dimension Theory* (1941) ("HW"); Cotlar's inequality
(Nazarov–Treil–Volberg, IMRN 1998 no. 9; Tolsa's book, Ch. 2); Mattila–Melnikov–Verdera, Ann. of Math. 144 (1996) ("MMV");
Mattila, *Geometry of Sets and Measures in Euclidean Spaces* (approximate tangents of rectifiable sets); Birkhoff's ergodic
theorem; Lusin's theorem; Weyl's lemma.

**Not read:** `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, `audit_hostile_B.md`, `code_hostile_B/`,
NOTE §4 onward, and git history. So no comparison with the constructors' written proofs was possible. Every verdict below
refers to my own reconstruction. Scratch code is in `code_blind_B2/` (§14).

## 0. Verdicts and level reached

| statement | verdict | where |
|---|---|---|
| L1 (CM criterion for w ∈ W_0, rotations/reflections allowed) | **[proved]** | §2. Proved in a vector-valued form L1′ (isometric twist), which is also used for B′. A table lists exactly which CM steps change. |
| L2 (cone fields) | **[proved]** | §3 |
| L3 (cone measure, bianalytic extension) | **[proved]** | §4. Proved for any word J whose linear part is a rotation ("spiral cones"); this is reused in M3. |
| L4 (real-analytic rigidity; connected complement) | **[proved]** | §5. The connectivity part cites HW: the sum theorem and non-separation by 0-dimensional sets. |
| L5 (∂²_z̄ K = −π∂_zδ_0; recovery of ν) | **[proved]** | §6. Also L5′, which covers every kernel in span{K, K̄, C, C̄}, via a support-rigidity Lemma R. |
| L6 (the cones differ) | **[proved]** | §7. Commutator argument; also covers spiral cones. |
| Theorem B (finite G) | **[proved]** | §8 |
| Corollary B′ (real kernels, finite G) | **[proved]** | §8. Proved for every non-zero k ∈ span_ℂ{K, K̄, C, C̄}. Two hints in the statements file are not sufficient as written; see the next paragraph. |
| M1 | **[proved]** | §9 |
| M2 (Livšic step) | **[proved]** | §10 |
| M3 (spiral cones; Theorem B∞) | **[proved]** | §11 |
| M4 (rotation averaging; all kernels in the span) | **[proved]** | §12 |

**Level reached: 3.** Every statement L1–L6, Theorem B, Corollary B′ and M1–M4 has a complete proof here, and I believe
none of them is false. Consequently, by this reconstruction, the claims S2, S3 and S4 of `blind_statements_B.md` hold
(§12.3). "[proved]" refers to the proofs written here; the hostile audit and the comparison with the constructor's proof
are separate steps that I could not do.

The two hints that are not sufficient as written both concern Corollary B′ only. Both are repaired in §8.
1. For a real kernel k, the transport step of CM (moving the estimate into a cylinder S_v(E)) is not an isometry when
   L_v ≠ id: one gets the different kernel k∘L_v. Restricting the fixed-point word to L_w = id, as the hint suggests, does
   not address this. Fix: apply L1′ to the vector kernel (k∘g)_{g∈G}, whose twist is a permutation, hence an isometry.
2. For a real kernel no power of ∂_z̄ reduces k to a derivative of δ_0. The operator ∂_z²∂_z̄² does, but the resulting
   third-order operator Q(∂) is never elliptic when k is real. Its symbol is a real odd trigonometric polynomial, so it
   vanishes in some directions. The Weyl-lemma step of L5 therefore fails for real kernels. Fix: Lemma R in §6, a support
   argument that uses only that C_J^ext ∪ C_{J′}^ext has empty interior and contains no line.

## 1. Setting, notation, standing facts

S_j(z) = r_jL_jz + b_j (j = 1, …, m; m ≥ 2), where L_j ∈ O(2) acts ℝ-linearly on ℂ as Lζ = ωζ (rotation) or Lζ = ωζ̄
(reflection), |ω| = 1. We assume SSC, Σ r_j = 1, D := diam E, μ := H¹|_E/H¹(E), and G := ⟨L_1, …, L_m⟩.

Words u = u_1⋯u_n (|u| = n ≥ 0) define S_u = S_{u_1}∘⋯∘S_{u_n}, r_u, L_u and E_u := S_u(E), with E_∅ = E. Juxtaposition
denotes concatenation. For |w| ≥ 1, x_w is the fixed point of S_w. We write r_max = max r_j and r_min = min r_j.

**Twists.** For L ∈ O(2) put ε_L(c) = ω^{−3}c if Lζ = ωζ, and ε_L(c) = ω^{−3}c̄ if Lζ = ωζ̄. Then K(Lζ) = ε_L(K(ζ)): for
example K(ωζ̄) = ω̄ζ/(ω²ζ̄²) = ω^{−3}·conj(K(ζ)). Also K(tζ) = t^{−1}K(ζ) for t > 0. Since K maps ℂ∖{0} onto ℂ∖{0}, the
map L ↦ ε_L is a homomorphism into the ℝ-linear isometries of ℂ. Put ε_u := ε_{L_u}. Then W_0 = {w : ε_w = id} = {w : L_w is
a rotation by a cube root of unity}, and W_00 := {w : L_w = id} ⊂ W_0. If G is finite, {ε_u} is a finite group.

**Coding.** Σ = {1, …, m}^ℕ carries the Bernoulli measure P with weights (r_j), and π(i) := ⋂_n E_{i|n}. For x = π(x_1x_2⋯)
write x|n = x_1⋯x_n and σx := π(x_2x_3⋯) = S_{x_1}^{−1}x.

**Cylinder integrals.** For a word u and p ∉ E∖E_u, let Ψ_u(p) := ∫_{E∖E_u} K(p − y) dμ(y), with Ψ_∅ = 0. In this
notation Φ(w) = Ψ_w(x_w), F_J = Ψ_J, T^{(n)}1(x) = Ψ_{x|n}(x) and F(x) = Ψ_{x_1}(x).

**F1 (measure, coding).** 0 < H¹(E) < ∞ (Hutchinson; SSC ⇒ OSC; similarity dimension 1). For Borel A ⊂ E,
μ(S_uA) = r_uμ(A), because H¹ scales under similarities with any linear part. Hence

  (CV) ∫_{S_uA} g dμ = r_u ∫_A g∘S_u dμ.

The generation-n cylinders partition E and μ(E_u) = r_u, so π is a homeomorphism onto E (SSC) with π_*P = μ. Moreover
supp μ = E and μ has no atoms.

**F2 (separation; CM display (disj)).** Let δ_1 := min_{i≠j} dist(E_i, E_j) > 0. Then dist(E_u, E∖E_u) ≥ r_uδ_1 for every
word u. Indeed E∖E_u = ⊔_{k<n} S_{u|k}(E∖E_{u_{k+1}}), and each piece is at distance
≥ r_{u|k}δ_1 ≥ r_uδ_1 from E_u. In particular every E_u, and every finite union of cylinders, is relatively clopen in E.
Only the fact that S_v scales distances by r_v is used, which holds for any linear part.

**F3 (growth).** There is A ≥ 1 with μ(B(z,s)) ≤ As for all z ∈ ℂ and s > 0, and μ(B(x,s)) ≥ s/A for x ∈ E and 0 < s ≤ D
(Schief; CM §2). Short proof: the "stopping" cylinders E_v with r_vD ≤ s < r_{v^−}D partition E. They have mass ≤ s/D and
pairwise distance ≥ r_min δ_1 s/D (F2), so a bounded number of them meet B(z,s); and the one containing x ∈ E lies in
B(x,s). Consequently

  ∫_{|y−z|≥s} |y − z|^{−2} dμ(y) ≤ Σ_{i≥0} (2^is)^{−2}·A2^{i+1}s = 4A/s.

**F4 (twisted change of variables; key formulas).** By induction on |u|, K(S_ua − S_ub) = r_u^{−1}ε_u(K(a − b)). With (CV)
this gives ∫_{S_uA} K(S_up − y) dμ(y) = ε_u ∫_A K(p − y′) dμ(y′) whenever dist(p, A) > 0. Since
E∖E_{uv} = (E∖E_u) ⊔ S_u(E∖E_v), for all words u, v and p ∈ E_{uv}:

  (KF) Ψ_{uv}(p) = Ψ_u(p) + ε_u Ψ_v(S_u^{−1}p).

Now let J be a word with L_J a rotation by ω_J. Then S_J(z) = v_J + a_J(z − v_J) with a_J = r_Jω_J and v_J = x_J ∈ E. Put
χ_J := ω_J^{−3}, so that ε_{J^l} = χ_J^l. Iterating (KF), for p ∈ E_{J^n}:

  (KF′) Ψ_{J^n}(p) = Σ_{l=0}^{n−1} χ_J^l Ψ_J(S_J^{−l}p).

(Numerical check of (KF), (KF′) and the twist: `code_blind_B2/bookkeeping_identities.py`, `twist_cone_check.py`.)

**F5 (regularity of Ψ_u).** Ψ_u is real-analytic on ℂ∖(E∖E_u), which contains the neighbourhood
N_u := {p : dist(p, E_u) < r_uδ_1/2}. On N_u: |Ψ_u| ≤ 2/(r_uδ_1), and |∇Ψ_u| ≤ ∫ 3|p − y|^{−2} dμ ≤ 24A/(r_uδ_1) by F3. The
factor 3 comes from |∂_zK| + |∂_z̄K| = 3/|ζ|², which gives |K(a) − K(b)| ≤ 3|a − b| max_{[a,b]} |ζ|^{−2}. Moreover, for
p, p′ ∈ E_u:

  |Ψ_u(p) − Ψ_u(p′)| ≤ C_osc := 52AD/δ_1.

To see this, let ρ = |p − p′| ≤ r_uD; points y ∈ E∖E_u satisfy |y − p|, |y − p′| ≥ r_uδ_1. The part with |y − p| < 2ρ
contributes ≤ 2Aρ·2/(r_uδ_1) ≤ 4AD/δ_1. The rest contributes ≤ 12ρ·4A/max(2ρ, r_uδ_1) ≤ 48AD/δ_1.

**F6 (Cotlar).** Let ν have linear growth and let k (scalar- or ℂ^d-valued) satisfy |k(ζ)| ≤ c/|ζ| and
|∇k(ζ)| ≤ c/|ζ|². If the truncations T_{k,ε}f(x) = ∫_{|x−y|>ε} k(x − y) f(y) dν(y) are uniformly bounded on L²(ν), then
T*_k f := sup_ε |T_{k,ε}f| is bounded on L²(ν) (NTV 1998; Tolsa's book Ch. 2; componentwise for vector kernels). Here μ is
finite, so T*_k 1 ∈ L²(μ). All kernels in span{K, K̄, C, C̄} satisfy the hypotheses.

**F7 (other AD-regular measures).** If μ′ is AD-regular with supp μ′ = E, then μ′ = gμ with c ≤ g ≤ C. This follows from
Besicovitch covering and differentiation in ℝ², since both measures are comparable to s on balls centred on E. Then
T_{μ′,ε}f = T_{μ,ε}(fg), so uniform L²-boundedness for μ′ and for μ are equivalent. Below it suffices to treat μ.

**F8 (topology of E).**
(a) E is not contained in finitely many lines. Suppose E ⊂ ℓ_1 ∪ ⋯ ∪ ℓ_N with N minimal. If N = 1 this contradicts the
hypothesis (which in any case follows from SSC and Σ r_j = 1: tiles of a segment would touch). If N ≥ 2, pick x ∈ E∩ℓ_1
outside ⋃_{i≥2} ℓ_i; this is possible by minimality. A small cylinder E_u ∋ x avoids ⋃_{i≥2} ℓ_i, so E = S_u^{−1}(E_u)
lies in the line S_u^{−1}ℓ_1, again a contradiction.
(b) The cylinders E_{x|n} are relatively clopen neighbourhoods of x of diameter r_{x|n}D → 0. Hence E is totally
disconnected, ind E = 0 (HW Ch. II), and E contains no segment.
(c) m_2(E) = 0, since H¹(E) < ∞.

**F9 (cylinder vs. ball truncation; replaces CM Lemma `compop`).** Let k be V-valued (V = ℂ or ℂ^d with the Euclidean
norm) with |k(ζ)| ≤ c_0/|ζ|. Let v be a prefix of v′ and p ∈ E_{v′}. Then

  |∫_{E_v∖E_{v′}} k(p − y) dμ(y)| ≤ 2T*_k1(p) + 4c_0/δ_1.

*Proof.* Put ρ = r_vδ_1/2 and ρ′ = r_{v′}δ_1/2, and let 𝒜 = {y ∈ E : ρ′ < |p − y| ≤ ρ}. By F2, 𝒜 ⊂ E_v and
E_v∖E_{v′} ⊂ {|p − y| > ρ′}. Hence the symmetric difference of E_v∖E_{v′} and 𝒜 is contained in
(E_v ∩ {|p − y| > ρ}) ∪ (E_{v′} ∩ {|p − y| > ρ′}). The integral of |k| over these two sets is
≤ r_v·c_0/ρ + r_{v′}·c_0/ρ′ = 4c_0/δ_1. Finally ∫_𝒜 k(p − y) dμ = T_{k,ρ′}1(p) − T_{k,ρ}1(p). ∎

## 2. L1 — the CM criterion with rotations and reflections [proved]

### 2.1 Which steps of CM's proof of Theorem 2.3 use the absence of rotations

CM work with S_i = τ_{q_i}∘δ_{r_i} and real kernels K_Ω = Ω(x^{−1}y)/d(x,y)^s, with Ω continuous and 0-homogeneous. Their
proof (TeX lines 293–439) has the following steps.

| CM step | rotation-free used? | change for IFS with O(2) parts, kernel K, w ∈ W_0 |
|---|---|---|
| (a) "WLOG ∫_{C∖C_w}K_Ω(x,y)dμ = η > 0" | uses Ω real | work with the modulus \|Φ(w)\| > 0 instead |
| (b) identity (homome): Ω(S_v(x)^{−1}·S_v(y)) = Ω(x^{−1}·y) **for all words v** | **yes** | false in general; correct form is K(S_va − S_vb) = r_v^{−1}ε_vK(a − b), ε_v an isometry (F4) |
| (c) every annulus C_{w^k}∖C_{w^{k+1}} carries the same integral η (uses (b) for v = w^k only) | only for v = w^k | still true for w ∈ W_0, since ε_{w^k} = id; this is where W_0 enters |
| (d) sum mη > M; continuity gives m′ > m with (mest) on C_{w^{m′}} | no | same, with modulus |
| (e) splitting: for every cylinder C_{k,i} = S_{k,i}(C) of a generation, ∫_{C_{k,i}∖C^1_{k,i}}K(p,y) = ∫_{C∖C^1}K(S_{k,i}^{−1}p, y) > M (uses (b) for **arbitrary** v) | **yes** | the equality becomes "= ε_v(…)": the value is rotated or conjugated, so only the **modulus** is preserved |
| (f) cylindrical maximal operator T_C^*(1)(p) = sup \|∫_{C_w∖C_v} K(p,y) dμ\| > M on C² ∪ ⋃C²_{k,i} | no; it is defined with moduli | unchanged, which is why "only moduli are needed" |
| (g) measure count (1 − λ)^n | no | unchanged, since μ(S_vA) = r_vμ(A) for any similarity |
| (h) separation constant α_C (disj) | no | unchanged (F2) |
| (i) Lemma `compop`: T_C^*1 ≤ 2T*1 + A_C | no; uses only \|K\| ≤ c/d^s and AD-regularity | unchanged; F9 is a simpler variant |
| (j) conclusion ‖T*1‖_∞ = ∞ and T* unbounded on L² (from ∫(T_C^*1)² > M²μ(C)/2) | no | unchanged |

A further point: even for kernels CM allow, such as Im(e^{iβ}K), their theorem cannot be applied to an IFS with rotations
by treating real and imaginary parts separately. The twist ε_v mixes Re K and Im K, so (e) fails for each real part
separately. This is why the proof must be redone with the modulus of the complex (or vector) quantity.

### 2.2 The modified statement and its proof

**L1′ (vector form).** Let V be ℂ^d with the Euclidean norm. Let k: ℂ∖{0} → V be C¹ with k(tζ) = t^{−1}k(ζ) for t > 0,
|k(ζ)| ≤ c_0/|ζ| and |∇k(ζ)| ≤ c_0/|ζ|² (the gradient bound is used only for Cotlar's inequality). Suppose there are
ℝ-linear isometries ε_j of V with k(L_jζ) = ε_j k(ζ). Put
ε_u := ε_{u_1}⋯ε_{u_n}, so that k(S_ua − S_ub) = r_u^{−1}ε_uk(a − b), and W_k := {w : ε_w = id}. If w ∈ W_k and
Φ_k(w) := ∫_{E∖E_w} k(x_w − y) dμ(y) ≠ 0, then T*_k1 = ∞ μ-a.e. In particular ‖T*_k1‖_{L²(μ)} = ∞, and by F6 and F7 the
truncations T_{k,ε} are not uniformly bounded on L²(μ′) for any AD-regular μ′ with supp μ′ = E.

**L1** is the case V = ℂ, k = K, ε_j = ε_{L_j}, W_k = W_0.

*Proof.* Write Ψ^k_u for the cylinder integrals of k. Then (KF) holds verbatim:
Ψ^k_{uv}(p) = Ψ^k_u(p) + ε_uΨ^k_v(S_u^{−1}p) for p ∈ E_{uv}.

1. *Annuli; this is CM (c).* Since ε_w = id and S_w^{−1}x_w = x_w, (KF) gives by induction Ψ^k_{w^m}(x_w) = mΦ_k(w).
2. *Choice of scales; CM (d).* Fix M > 0 and choose m with m|Φ_k(w)| > M + 1. The function Ψ^k_{w^m} is continuous on
   N_{w^m} ∋ x_w (as in F5), and diam E_{w^{m′}} → 0. So there is m′ ≥ m with |Ψ^k_{w^m}(p)| > M for all p ∈ E_{w^{m′}}.
3. *Transport; CM (e), the changed step.* Let v be any word and p ∈ E_{vw^{m′}}. By (KF) with the pair (v, w^m):
   ∫_{E_v∖E_{vw^m}} k(p − y) dμ = Ψ^k_{vw^m}(p) − Ψ^k_v(p) = ε_vΨ^k_{w^m}(S_v^{−1}p). Its norm equals
   |Ψ^k_{w^m}(S_v^{−1}p)| > M, because ε_v is an isometry and S_v^{−1}p ∈ E_{w^{m′}}.
4. *Cylinders to balls; CM (f), (i).* By F9 with the cylinders E_v ⊃ E_{vw^m} ∋ p,
   T*_k1(p) > (M − 4c_0/δ_1)/2 on 𝒢_{m′} := ⋃_v E_{vw^{m′}}.
5. *Measure; CM (g).* 𝒢_{m′} = π{sequences containing the block w^{m′}}. Cut sequences into disjoint consecutive blocks of
   length m′|w|. These blocks are i.i.d. under P, and each equals w^{m′} with probability r_w^{m′} > 0. Hence μ(𝒢_{m′}) = 1.
6. Since M is arbitrary, T*_k1 = ∞ a.e. If sup_ε‖T_{k,ε}‖ < ∞, then F6 would give T*_k1 ∈ L²(μ), a contradiction. F7
   handles μ′. ∎

The argument is uniform in v because only |ε_v(·)| = |·| is used. This is the precise sense of "only moduli are needed in
the cylindrical maximal operator".

## 3. L2 — cone fields [proved]

Standing hypothesis for §§3–8: **(H)** G is finite and Φ(w) = 0 for every w ∈ W_0. J and J′ are positive-homothety words,
S_J(z) = v_J + r_J(z − v_J), likewise for J′, with v_J ≠ v_{J′}. Note J, J′ ∈ W_00 ⊂ W_0. Of (H), only words of the forms
uJ^n, aJ′^n (u, a ∈ W_0), J and J′ are used.

**Lemma D (density).** If G is finite then for every p ∈ E the set {S_ap : a ∈ W_00} is dense in E.
*Proof.* Given x ∈ E and n, put b = x|n. Then L_b has finite order N in G, so a := b^N ∈ W_00, S_ap ∈ E_b ∋ x, and
diam E_b ≤ r_max^nD. ∎

**Uniform convergence and continuity.** Let δ_J := r_Jδ_1, so that Ψ_J = F_J is real-analytic on
N_J = {dist(·, E_J) < δ_J/2} with |∇F_J| ≤ L_J := 24A/δ_J (F5). For q ∈ E and l ≥ 1, the points S_J^lq and v_J both lie in
E_{J^l}, at distance ≤ r_J^lD. If r_J^lD < δ_J/2, the segment joining them lies in B(v_J, r_J^lD) ⊂ N_J, so
|F_J(S_J^lq) − Φ(J)| ≤ L_J D r_J^l. For the finitely many remaining l, |F_J(S_J^lq) − Φ(J)| ≤ 4/δ_J (F5). By the Weierstrass
M-test, G_J(q) = Σ_{l≥1}[F_J(S_J^lq) − Φ(J)] converges uniformly on E. Each term is continuous on E, since q ↦ S_J^lq maps E
into E_J ⊂ N_J. Hence G_J is continuous on E. Note also G_J(v_J) = 0.

**(a)** Let u ∈ W_0 and n ≥ 1. Then w_n := uJ^n ∈ W_0. Put q_n := x_{w_n}, so that S_u^{−1}q_n = S_J^nq_n ∈ E_{J^n}. By
(KF), then (KF′) with χ_J = 1 and ε_u = id:

 Φ(w_n) = Ψ_u(q_n) + Ψ_{J^n}(S_J^nq_n) = Ψ_u(q_n) + Σ_{l=0}^{n−1} F_J(S_J^{n−l}q_n) = Ψ_u(q_n) + Σ_{i=1}^n F_J(S_J^iq_n).

By (H), Φ(w_n) = 0 = Φ(J), so 0 = Ψ_u(q_n) + Σ_{i=1}^n [F_J(S_J^iq_n) − Φ(J)]. Let q := S_uv_J. Then
|q_n − q| = r_u|S_J^nq_n − v_J| ≤ r_ur_J^nD → 0. Ψ_u is continuous at q ∈ E_u (F5). For n large, S_J^iq_n and S_J^iq lie in
E_J at distance r_J^i|q_n − q| < δ_J/2, so

 |Σ_{i≤n}[F_J(S_J^iq_n) − F_J(S_J^iq)]| ≤ L_J|q_n − q| Σ_i r_J^i → 0,

and the tail Σ_{i>n} of G_J(q) tends to 0. Hence G_J(S_uv_J) = −Ψ_u(S_uv_J) = −∫_{E∖E_u} K(S_uv_J − y) dμ(y).

**(b)** Let a ∈ W_0 and n ≥ 1, and apply (a) with u = aJ′^n ∈ W_0. Put s_n := S_{J′}^nv_J ∈ E_{J′^n}, so S_uv_J = S_as_n.
By (KF), (KF′) for J′ and (H):

 Ψ_{aJ′^n}(S_as_n) = Ψ_a(S_as_n) + Σ_{l<n} F_{J′}(S_{J′}^{n−l}v_J) = Ψ_a(S_as_n) + Σ_{i=1}^n [F_{J′}(S_{J′}^iv_J) − Φ(J′)].

Hence G_J(S_as_n) = −Ψ_a(S_as_n) − Σ_{i=1}^n[F_{J′}(S_{J′}^iv_J) − Φ(J′)]. As n → ∞, S_as_n → S_av_{J′}. By continuity of
G_J and Ψ_a, G_J(S_av_{J′}) = −Ψ_a(S_av_{J′}) − G_{J′}(v_J). By (a) for J′ (with u = a),
G_{J′}(S_av_{J′}) = −Ψ_a(S_av_{J′}). Therefore

 (G_J − G_{J′})(S_av_{J′}) = −G_{J′}(v_J) for all a ∈ W_0.

By Lemma D and continuity, G_J − G_{J′} ≡ −G_{J′}(v_J) on E. ∎

## 4. L3 — cone measure and bianalytic extension [proved]

Let J be any word whose linear part is a rotation: S_J(z) = v_J + a_J(z − v_J) with a_J = r_Jω_J and χ_J = ω_J^{−3}.
Positive homotheties are the case ω_J = 1. Put μ_0 = μ|_{E∖E_J}, P_m := S_J^m(E∖E_J) for m ∈ ℤ, and
δ_0 := dist(v_J, E∖E_J) ≥ r_Jδ_1.

(i) *Pieces.* P_m is compact (E∖E_J is relatively clopen), and r_J^mδ_0 ≤ |y − v_J| ≤ r_J^mD on P_m, because S_J^m is a
similarity of ratio r_J^m fixing v_J. The P_m are pairwise disjoint: if m < m′ and z ∈ P_m ∩ P_{m′}, then
S_J^{−m}z ∈ (E∖E_J) ∩ E_{J^{m′−m}} = ∅. Also ν_J|_{P_m} = r_J^m(S_J^m)_*μ_0, of mass ≤ r_J^m.

(ii) *Restriction to E.* E = {v_J} ⊔ ⨆_{m≥0} P_m, since E∖E_{J^n} = ⨆_{m<n} P_m and ⋂ E_{J^n} = {v_J}. By (CV),
r_J^m(S_J^m)_*μ_0 = μ|_{P_m} for m ≥ 0, so ν_J|_E = μ (μ has no atoms). Moreover
C_J = ⋃_n S_J^{−n}E = {v_J} ⊔ ⨆_{m∈ℤ} P_m. Each P_m with m < 0 is disjoint from E: z ∈ E ∩ P_{−k} would give
S_J^kz ∈ (E∖E_J) ∩ E_{J^k} = ∅. So C_J^ext = C_J∖E = ⨆_{m<0} P_m, ν_J is carried by E ⊔ C_J^ext, and
supp ν_J = C_J, because supp μ_0 = E∖E_J and v_J is a limit of the P_m.

(iii) *Linear growth at v_J.* ν_J(B(v_J, R)) ≤ Σ_{m: r_J^mδ_0≤R} r_J^m ≤ R/(δ_0(1 − r_J)) for every R > 0. Summing over the
pieces that reach |y − v_J| ≥ R (r_J^mD ≥ R, i.e. r_J^{−m} ≤ D/R):

 ∫_{|y−v_J|≥R} |y − v_J|^{−2} dν_J ≤ Σ_{m: r_J^{−m} ≤ D/R} r_J^m(r_J^mδ_0)^{−2} ≤ c_J/R, with c_J := D/(δ_0²(1 − r_J)).

(iv) *Closedness and distance.* Only finitely many P_m meet a bounded set, since r_J^mδ_0 → ∞ as m → −∞. So C_J and C_J^ext
are closed, being locally finite unions of compact sets. E is compact and disjoint from the closed set C_J^ext, hence
η_J := dist(E, C_J^ext) > 0.

(v) *Convergence of G̃_J.* Let z ∉ C_J^ext. For |y − v_J| ≥ 2|z − v_J|, every point ζ on the segment from z − y to v_J − y
has |ζ| ≥ |y − v_J|/2, so |K(z − y) − K(v_J − y)| ≤ 12|z − v_J|/|y − v_J|². By (iii) this part contributes ≤ 6c_J. The
remaining y lie in a ball of finite ν_J-mass, where |K(z − y)| ≤ dist(z, C_J^ext)^{−1} and |K(v_J − y)| ≤ η_J^{−1}. So the
integral converges absolutely, and locally uniformly on ℂ∖C_J^ext.

(vi) *Values on E.* For q ∈ E, K(S_J^{−k}a − S_J^{−k}b) = K(a_J^{−k}(a − b)) = r_J^k χ_J^{−k} K(a − b). By the definition
ν_J|_{P_{−k}} = r_J^{−k}(S_J^{−k})_*μ_0, and summing piece by piece (allowed by the absolute convergence in (v)):

 G̃_J(q) = Σ_{k≥1} r_J^{−k}∫_{E∖E_J}[K(q − S_J^{−k}y) − K(v_J − S_J^{−k}y)] dμ(y) = Σ_{k≥1} χ_J^{−k}[F_J(S_J^kq) − Φ(J)].

For a positive homothety (χ_J = 1) this is G_J(q). (Checked to 10⁻¹⁰ in `twist_cone_check.py`, including χ_J = −1 and an
irrational χ_J.)

(vii) *Bianalyticity.* We have
K(z − y) − K(v_J − y) = z̄(z − y)^{−2} + [ȳ((v_J − y)^{−2} − (z − y)^{−2}) − v̄_J(v_J − y)^{−2}]. Put

 B(z) := ∫_{C_J^ext}(z − y)^{−2} dν_J(y),  A(z) := ∫_{C_J^ext}[ȳ((v_J − y)^{−2} − (z − y)^{−2}) − v̄_J(v_J − y)^{−2}] dν_J(y).

Both integrands are holomorphic in z ∈ ℂ∖C_J^ext. For z in a compact Q ⊂ ℂ∖C_J^ext they are dominated: on the far part
|y − v_J| ≥ 2 sup_Q|z − v_J| + 2|v_J|, the bound is C_Q|y − v_J|^{−2}, using
|(v_J − y)^{−2} − (z − y)^{−2}| ≤ 10|z − v_J|/|y − v_J|³ and |ȳ| ≤ 2|y − v_J| there; this is integrable by (iii). On the
near part, the integrands are bounded and the mass is finite. So A and B are holomorphic (differentiation under the
integral sign), and G̃_J = A + z̄B on ℂ∖C_J^ext.

(viii) *L¹_loc.* Fix R and B_R = B(v_J, R). For |y − v_J| ≥ 2R the integrand is ≤ 12R|y − v_J|^{−2}. For |y − v_J| < 2R we
use ν_J(B(v_J, 2R)) < ∞, ∫_{B_R}|K(z − y)| dm_2(z) ≤ ∫_{B(y,3R)} |ζ|^{−1} dm_2 = 6πR, and |K(v_J − y)| ≤ η_J^{−1}. Hence
∫_{B_R}∫_{C_J^ext}|K(z − y) − K(v_J − y)| dν_J(y) dm_2(z) < ∞. By Tonelli, G̃_J ∈ L¹_loc(ℂ), and it agrees a.e. with the
bianalytic function, since m_2(C_J^ext) = 0: C_J^ext is a countable union of similar copies of subsets of E, and F8(c)
applies. ∎

## 5. L4 — rigidity [proved]

**(1)** Let f be real-analytic (ℂ-valued) on an open U ⊃ E with f = 0 on E. Fix x ∈ E. Near x,
f(x + h) = Σ_k P_k(h) with P_k homogeneous of degree k and |P_k(h)| ≤ M(|h|/ρ)^k (Taylor expansion of a real-analytic
function). Suppose some P_k ≠ 0, and let k_0 be the least such k. Write u_n := x|n and x_n := σ^nx, so that x = S_{u_n}x_n
and S_{u_n}y − x = r_{u_n}L_{u_n}(y − x_n) for y ∈ E. Then f∘S_{u_n} = 0 on E gives

 P_{k_0}(L_{u_n}(y − x_n)) = O(r_{u_n}), uniformly in y ∈ E.

Choose a subsequence with L_{u_n} → L ∈ O(2) and x_n → x_* ∈ E. Then P_{k_0}(L(y − x_*)) = 0 for all y ∈ E. The zero set of
the non-zero binary form h ↦ P_{k_0}(Lh) is {0} or a union of at most k_0 lines through 0: on the unit circle it is a
non-zero trigonometric polynomial of degree ≤ k_0. So E lies in finitely many lines, contradicting F8(a). Hence every
P_k = 0, and f vanishes on a ball around x. Consequently f vanishes on an open set containing E. On each connected
component of U meeting E, the set where all derivatives of f vanish is non-empty, open and closed, so f ≡ 0 there.

**(2)** Put X := C_J^ext ∪ C_{J′}^ext (positive-homothety or rotation words alike). X is closed (§4(iv)) and is the
countable union of the compact sets P_m, P′_m (m < 0). Each of these is similar to a closed subset of E, hence
0-dimensional (F8(b)). By the sum theorem (HW, Theorem II 2: a separable metric space that is a countable union of closed
0-dimensional subsets is 0-dimensional), dim X = 0. By HW Ch. IV (ℝⁿ cannot be disconnected by a subset of dimension
≤ n − 2; here n = 2), U := ℂ∖X is connected. U is open and contains E (§4(ii)), and m_2(X) = 0.

*Alternative to the HW citation [sketch].* E is purely unrectifiable (§12.2). By the Besicovitch–Federer projection
theorem, for a.e. direction θ the projection of X on θ^⊥ has length 0. So given z_0, z_1 ∈ U, one can move from z_0 inside
a small disc in U to a line ℓ_0 ⊂ U with direction θ_0, and from z_1 to a line ℓ_1 ⊂ U with direction θ_1 ≠ θ_0, and then
pass through ℓ_0 ∩ ℓ_1.

## 6. L5 — recovering the measure [proved]; Lemma R and L5′

**∂²_z̄K = −π∂_zδ_0.** z̄/z is bounded and its classical derivative −z̄/z² = −K is L¹_loc. The Stokes boundary term on
|z| = ε is O(ε), so K = −∂_z(z̄/z) in D′. By the product rule with the smooth factor z̄ and ∂_z̄(1/z) = πδ_0 (1/(πz) is the
fundamental solution of ∂_z̄): ∂_z̄(z̄/z) = 1/z + πz̄δ_0 = 1/z. Hence ∂_z̄K = −∂_z(1/z) and ∂²_z̄K = −∂_z∂_z̄(1/z) = −π∂_zδ_0.
This, together with ∂_z²∂_z̄²K = −π∂_z³δ, ∂_z²∂_z̄²K̄ = −π∂_z̄³δ, ∂_z²∂_z̄²C = π∂_z²∂_z̄δ and ∂_z²∂_z̄²C̄ = π∂_z∂_z̄²δ, is
verified exactly in `code_blind_B2/l5_distribution_identities.py`.

**Distributional identity for the cone field.** Let φ ∈ C_c^∞(ℂ). By §4(viii) the double integral below converges
absolutely, so Fubini applies:

 ⟨G̃_J, ∂²_z̄φ⟩ = ∫_{C_J^ext} (∫_ℂ [K(z − y) − K(v_J − y)] ∂²_z̄φ(z) dm_2(z)) dν_J(y).

For fixed y, the inner integral splits, because both pieces are absolutely integrable in z. The second piece vanishes,
since ∫∂²_z̄φ dm_2 = 0. The first piece equals ⟨∂²_z̄K, φ(· + y)⟩ = π∂_zφ(y). Hence ⟨G̃_J, ∂²_z̄φ⟩ = π∫∂_zφ dν_J^ext, i.e.

 ∂²_z̄G̃_J = −π∂_zν_J^ext, where ν_J^ext := ν_J|_{C_J^ext}.

Note that one cannot split ∫∫K(z − y)… and ∫∫K(v_J − y)… before integrating in z: each diverges, since ν_J has infinite
mass and linear growth. The renormalisation by K(v_J − y) is essential and costs nothing, because constants are killed by
∂_z̄.

**Consequence.** Suppose G̃_J − G̃_{J′} = c a.e. Then 0 = ∂²_z̄c = −π∂_zλ with λ := ν_J^ext − ν_{J′}^ext. Since
ν_J|_E = ν_{J′}|_E = μ and both measures are carried by E ⊔ C^ext (§4(ii)), λ = ν_J − ν_{J′}. Now λ is a locally finite
signed measure with ∂_zλ = 0, so Δλ = 4∂_z̄∂_zλ = 0, and by Weyl's lemma λ = g·m_2 with g smooth (indeed antiholomorphic).
But |λ| is concentrated on X = C_J^ext ∪ C_{J′}^ext, a closed set with m_2(X) = 0. So g = 0 on the dense open set ℂ∖X,
hence g ≡ 0 and ν_J = ν_{J′}. ∎

**Lemma R (support rigidity).** Let X ⊂ ℝ² be closed with empty interior and containing no line. Let Q ≠ 0 be a
homogeneous polynomial in two variables with complex coefficients, and let u ∈ D′(ℝ²) with supp u ⊂ X and Q(∂)u = 0.
Then u = 0.

*Proof.* Induct on deg Q; degree 0 is trivial. A binary form splits over ℂ: Q = ℓ·Q′ with ℓ(ξ) = αξ_1 + βξ_2. Put
w := Q′(∂)u. Then ℓ(∂)w = 0 and supp w ⊂ supp u ⊂ X.
- If (α, β) is proportional to a real vector θ, then ∂_θw = 0, so w is invariant under translations by ℝθ (the pairing
  t ↦ ⟨w, φ(· + tθ)⟩ has derivative −⟨∂_θw, φ(· + tθ)⟩ = 0). If w ≠ 0, supp w would contain a line; hence w = 0.
- Otherwise ℓ(ξ) ≠ 0 for real ξ ≠ 0. After a real linear change of coordinates, ℓ(∂) is a non-zero multiple of ∂_ζ or
  ∂_ζ̄, so w is smooth (Weyl). It vanishes on the dense set ℝ²∖X, hence w = 0.

So Q′(∂)u = 0, and the induction hypothesis gives u = 0. ∎

**L5′ (any kernel in the span).** Let k = aK + bC + cK̄ + dC̄ ≠ 0, and let J, J′ be words with L_J = L_{J′} = id. Define
G̃^k_J(z) := ∫_{C_J^ext}[k(z − y) − k(v_J − y)] dν_J(y). The proofs of §4(v),(vii),(viii) apply to each of the four terms:
the C̄ and K̄ terms are complex conjugates of C- and K-type terms, since ν_J is real. So G̃^k_J is real-analytic off
C_J^ext and lies in L¹_loc. With P := ∂_z²∂_z̄² we have Pk = Q_k(∂)δ_0, where

 Q_k(∂) = π(−a∂_z³ + b∂_z²∂_z̄ − c∂_z̄³ + d∂_z∂_z̄²) ≠ 0.

The Fubini computation above (P has order 4 and no constant term) gives PG̃^k_J = Q_k(∂)ν_J^ext. Hence
"G̃^k_J − G̃^k_{J′} constant a.e." implies Q_k(∂)λ = 0, and Lemma R gives λ = 0. Lemma R applies because X has empty
interior (m_2(X) = 0) and contains no line: by Baire's theorem a segment in the countable union of compact
totally disconnected pieces P_m, P′_m would have a subsegment inside one piece. So ν_J = ν_{J′}.

For a real k, Q_k is never elliptic. Its symbol is a non-zero multiple of |ξ|³ Re(b e^{−iφ} − a e^{−3iφ}) (ξ = |ξ|e^{iφ}),
which is odd under φ ↦ φ + π and therefore vanishes on some lines. So the Weyl-lemma route alone does not suffice there;
Lemma R is needed.

## 7. L6 — the cones differ [proved]

Let J, J′ be words with rotation linear parts, multipliers a_J and a_{J′} (|a| < 1), and fixed points v_J ≠ v_{J′}.
Positive homotheties are a special case. Suppose ν_J = ν_{J′}. Then C := C_J = supp ν_J = C_{J′} (§4(ii)). Note that
S_J(C_J) = C_J, because S_J(S_J^{−n}E) = S_J^{−n+1}E and S_J(E) ⊂ E; likewise S_{J′}(C_{J′}) = C_{J′}. So C is invariant
under the bijections S_J^{±1} and S_{J′}^{±1}, hence under T := S_JS_{J′}S_J^{−1}S_{J′}^{−1}. A direct computation
(checked in `twist_cone_check.py`) shows that T is the translation by

 τ = (1 − a_J)(1 − a_{J′})(v_J − v_{J′}) ≠ 0,

and S_J^nTS_J^{−n} is the translation by a_J^nτ for n ∈ ℤ. So C + Γ = C, where Γ is the closed subgroup generated by
{a_J^nτ}. Γ contains non-zero elements a_J^nτ → 0. Taking a subsequence with a_J^nτ/|a_J^nτ| → e, we get
⌊t/|a_J^nτ|⌋a_J^nτ → te ∈ Γ for every t ∈ ℝ, so Γ ⊃ ℝe and v_J + ℝe ⊂ C. But C ∩ B(v_J, η_J) = E ∩ B(v_J, η_J) by §4(iv),
so E would contain a segment, contradicting F8(b). Hence ν_J ≠ ν_{J′}. ∎

## 8. Theorem B and Corollary B′ [proved]

**Theorem B.** Let G be finite. Then T_K is unbounded on L²(μ′) for every AD-regular μ′ with supp μ′ = E.

*Proof.* By F7 it suffices to treat μ. Suppose the truncations are uniformly bounded. By L1, Φ(w) = 0 for all w ∈ W_0,
i.e. (H) holds. With N = |G|, J := 1^N and J′ := 2^N are positive-homothety words, with v_J = x_1 ∈ E_1 and
v_{J′} = x_2 ∈ E_2, which are distinct. By L2(b) and L3(vi), G̃_J − G̃_{J′} ≡ c on E. By L3(vii) this difference is
real-analytic on U = ℂ∖(C_J^ext ∪ C_{J′}^ext) ⊃ E. By L4, U is connected, so G̃_J − G̃_{J′} ≡ c on U. Since m_2(ℂ∖U) = 0,
the difference is a.e. constant. L5 gives ν_J = ν_{J′}, contradicting L6. ∎

**Corollary B′.** Let G be finite and k ∈ span_ℂ{K, K̄, C, C̄}∖{0}. This includes every real kernel Re(aK + bC) ≠ 0 and
every k_t = ¼Re K + (¾ + t)Re C. Then T_k is unbounded on L²(μ′) for every AD-regular μ′ with supp μ′ = E.

*Proof.* We may take μ′ = μ (F7). Suppose T_k is bounded.
1. *Every rotated kernel is bounded.* For g ∈ G pick a word u with L_u = g; it exists because G is finite, so the
   semigroup generated by the L_j is G. Restricting T_{k,ε} to functions supported on E_u and evaluating on E_u, then
   changing variables by S_u (F1), gives ‖T_{k∘L_u, ε/r_u}‖_{L²(μ)} ≤ sup_{ε′}‖T_{k,ε′}‖ for every ε. So every T_{k∘g}
   has uniformly bounded truncations.
2. *Vector kernel.* Put 𝐤 := (k∘g)_{g∈G} ∈ ℂ^G. Then 𝐤(L_jζ)_g = k(gL_jζ) = 𝐤(ζ)_{gL_j}, so ε_j is a coordinate
   permutation (an isometry), and ε_u = id iff L_u = id. Thus W_𝐤 = W_00. By step 1 and F6, T*_𝐤1 ≤ Σ_g T*_{k∘g}1 ∈ L²(μ).
   L1′ then forces Φ_𝐤(w) = 0 for w ∈ W_00, and in particular its g = id component: Φ_k(w) = 0 for all w ∈ W_00.
3. *L2 for k.* For u ∈ W_00, k(S_ua − S_ub) = r_u^{−1}k(a − b) for any kernel homogeneous of degree −1. So the proofs of
   §3 hold verbatim for k, with W_0 replaced by W_00 (Lemma D already uses W_00).
4. *Conclusion.* With J = 1^N and J′ = 2^N as before, G̃^k_J − G̃^k_{J′} is constant on E, real-analytic on U, hence
   a.e. constant (L4). L5′ gives ν_J = ν_{J′}, contradicting L6. ∎

The two repairs relative to the hints in the statements file (step 2, and L5′ via Lemma R) are explained in §0.

## 9. M1 [proved]

The recursion: apply (KF) with the one-letter word u = x_1 and v = x_2⋯x_n = (σx)|n−1, using S_{x_1}^{−1}x = σx:
T^{(n)}1(x) = Ψ_{x|n}(x) = Ψ_{x_1}(x) + ε_{x_1}Ψ_{(σx)|n−1}(σx) = F(x) + (UT^{(n−1)}1)(x), with T^{(0)}1 = 0. Hence
T^{(n)}1 = Σ_{k<n}U^kF, where (U^kg)(x) = ε_{x|k}g(σ^kx). (Numerical check: `bookkeeping_identities.py` (ii).)

**Bound.** Suppose T_K is bounded on L²(μ). By F6, Θ := ‖T*1‖_{L²(μ)} < ∞. Fix x and n, put u = x|n and
A_0 := |T^{(n)}1(x)|. For x′ ∈ E_u, |Ψ_u(x′)| ≥ A_0 − C_osc (F5). For any word v and p = S_vx′, (KF) gives
∫_{E_v∖E_{vu}} K(p − y) dμ = ε_vΨ_u(x′), whose modulus is |Ψ_u(x′)|. By F9 (with c_0 = 1),
T*1(p) ≥ (A_0 − C_osc − 4/δ_1)/2 on ⋃_v E_{vu}, a set of full measure (block argument of L1′, step 5). Hence
A_0 ≤ 2Θ + C_osc + 4/δ_1, and B := sup_{x,n}|T^{(n)}1(x)| ≤ 2Θ + 52AD/δ_1 + 4/δ_1 < ∞. ∎

## 10. M2 — Livšic step for an isometric twist [proved]

Assume B < ∞. Here G is arbitrary; only the facts that each ε_j is an ℝ-linear isometry of ℂ and that F is Lipschitz on
each E_j are used.

**F is Lipschitz on each E_j.** For y, y′ ∈ E_j, F(y) − F(y′) = ∫_{E∖E_j}[K(y − z) − K(y′ − z)] dμ(z). If
|y − y′| ≤ δ_1/2, the segment [y, y′] stays at distance ≥ δ_1/2 from E∖E_j, so |F(y) − F(y′)| ≤ 12|y − y′|/δ_1².
Otherwise |F(y) − F(y′)| ≤ 2/δ_1 ≤ 4|y − y′|/δ_1². Put L_F := 12/δ_1².

**Bounded measurable solution.** Let h_N := N^{−1}Σ_{n=1}^N T^{(n)}1; then |h_N| ≤ B. From M1,

 h_N − F − Uh_N = N^{−1}Σ_{n=1}^N (UT^{(n−1)}1 − UT^{(n)}1) = −N^{−1}UT^{(N)}1,

whose sup-norm is ≤ B/N. Under the real pairing ⟨g, f⟩ = ∫ Re(g f̄) dμ, U is the adjoint of the L¹-bounded operator
U^*f(x′) = Σ_j r_j ε_j^T f(S_jx′) (change of variables (CV) on each E_j; ‖U^*f‖_1 ≤ ‖f‖_1). So U is weak-* continuous on
L^∞(μ; ℂ). L¹ is separable, so a subsequence h_{N_i} converges weak-* to some h with |h| ≤ B, and h = F + Uh μ-a.e.

**Good points.** Fix a representative h and let N_0 be the null set where h(y) ≠ F(y) + ε_{y_1}h(σy). Since
μ(S_v^{−1}N_0 ∩ E) = μ(N_0 ∩ E_v)/r_v = 0, the set E_2 := {x : S_wx ∉ N_0 for all words w} has full measure. For x ∈ E_2
and any word v, iterating the equation along y = S_vx, whose first letter is v_1 and σ(S_vx) = S_{σv}x, gives the
**backward-orbit formula**

 h(S_vx) = Σ_{k=0}^{|v|−1} ε_{v|k} F(S_{σ^kv}x) + ε_v h(x), where σ^kv = v_{k+1}⋯v_{|v|}.

Hence, for x, x′ ∈ E_2, using that the ε's are isometries,

 |h(x) − h(x′)| ≤ |h(S_vx) − h(S_vx′)| + Σ_{k<|v|} |F(S_{σ^kv}x) − F(S_{σ^kv}x′)| ≤ |h(S_vx) − h(S_vx′)| + L_F·r_max/(1 − r_max)·|x − x′|.

The last step holds because S_{σ^kv}x and S_{σ^kv}x′ both lie in E_{v_{k+1}}, at distance r_{σ^kv}|x − x′| ≤ r_max^{|v|−k}|x − x′|.

**Lusin and the natural extension.** By Lusin's theorem (μ is a finite Borel measure on a compact metric space) there is a
compact Λ ⊂ E with μ(Λ) > 1/2 such that h|_Λ is uniformly continuous. On Ω := Σ × E with P × μ, let τ(j, x) := (σj, S_{j_1}x).
Then τ^n(j, x) = (σ^nj, S_{v_n}x) with v_n := j_n⋯j_1.
- τ preserves P × μ, because μ = Σ_i r_i(S_i)_*μ and j_1 is independent of σj.
- Via π, (j, x = π(ξ)) ↦ (…, j_2, j_1 | ξ_1, ξ_2, …) identifies (Ω, P × μ, τ) with the inverse of the two-sided Bernoulli
  shift on ({1, …, m}^ℤ, (r_j)^ℤ), which is ergodic (indeed mixing).

By Birkhoff's theorem, for P × μ-a.e. (j, x) the frequency of n with S_{v_n}x ∈ Λ equals μ(Λ) > 1/2. By Fubini there is a
full-measure set E_1 such that for x ∈ E_1 this holds for P-a.e. j. For x, x′ ∈ E_3 := E_1 ∩ E_2, choose j good for both.
The two sets of n then each have density > 1/2, so infinitely many n satisfy S_{v_n}x, S_{v_n}x′ ∈ Λ. Along those n,
|S_{v_n}x − S_{v_n}x′| ≤ r_max^nD → 0, so |h(S_{v_n}x) − h(S_{v_n}x′)| → 0. Therefore

 |h(x) − h(x′)| ≤ L_F r_max(1 − r_max)^{−1}|x − x′| for all x, x′ ∈ E_3.

E_3 has full measure, hence is dense (supp μ = E), so h|_{E_3} extends to a Lipschitz h̃ on E with h̃ = h a.e. Both h̃ and
F + Uh̃ are continuous on E: F is Lipschitz on each clopen E_j, and σ = S_j^{−1} on E_j. They agree a.e., because σ is
non-singular: μ(σ^{−1}N) = Σ_j μ(S_jN) = μ(N). Hence **h̃ = F + Uh̃ everywhere on E**. ∎

## 11. M3 — spiral cones; Theorem B∞ [proved]

From h̃ = F + Uh̃ and M1, by induction T^{(n)}1(x) = h̃(x) − ε_{x|n}h̃(σ^nx) for all x ∈ E and n ≥ 0.

Let J have linear part a rotation (multiplier a_J = r_Jω_J, χ_J = ω_J^{−3}) and let z ∈ E. Apply this with x = S_J^lz and
n = l|J|, and use (KF′) (checked in `bookkeeping_identities.py` (iii)):

 Σ_{m<l} χ_J^m F_J(S_J^{l−m}z) = Ψ_{J^l}(S_J^lz) = h̃(S_J^lz) − χ_J^l h̃(z).

Multiply by χ_J^{−l}, subtract the same identity at z = v_J, and let l → ∞. Here h̃ is continuous, S_J^lz → v_J and
|χ_J| = 1; the series converges absolutely as in §3. This gives

 Σ_{l≥1} χ_J^{−l}[F_J(S_J^lz) − Φ(J)] = h̃(v_J) − h̃(z) on E.

By §4(vi) (L3 for rotation words, with the same positive ν_J), G̃_J = h̃(v_J) − h̃ on E.

**Theorem B∞.** For an arbitrary IFS as above (any L_j ∈ O(2), SSC, Σ r_j = 1), T_K is unbounded on L²(μ′) for every
AD-regular μ′ with supp μ′ = E.

*Proof.* Suppose T_K is bounded. M1 and M2 give h̃. Take J = 1², J′ = 2². Their linear parts L_1² and L_2² are rotations
(the identity if L_j is a reflection), and v_J = x_1 ≠ x_2 = v_{J′}. Then G̃_J − G̃_{J′} = h̃(v_J) − h̃(v_{J′}) is constant
on E; L2 is not needed here. By §4(vii) and §5, the difference is constant on the connected open set U, hence a.e. By §6,
ν_J = ν_{J′}, contradicting §7. ∎

This route does not use CM at all, so it reproves Theorem B for finite G.

## 12. M4 — every kernel in the span [proved]; S3, S4

**12.1 Averaging.** Let G be infinite and suppose T_k is bounded, k = aK + bC + cK̄ + dC̄.
1. *An irrational rotation is realised by a word.* If some L_j is an irrational rotation, take it. Otherwise every
   L_j^{−1} lies in the semigroup generated by the L_j (reflections are involutions, and rational rotations have finite
   order), so that semigroup is G. G ∩ SO(2) has index ≤ 2 in the finitely generated group G, so it is finitely
   generated, abelian and infinite. A finitely generated torsion abelian group is finite, so G ∩ SO(2) contains a
   rotation R of infinite order, and R = L_v for some word v.
2. *All rotations of the kernel are bounded.* As in §8 step 1, ‖T_{k∘L_u,ε}‖ ≤ sup_{ε′}‖T_{k,ε′}‖ for every word u and
   ε > 0. The powers L_{v^n} are dense in SO(2). For fixed ε, θ ↦ T_{k∘R_θ,ε} is continuous in Hilbert–Schmidt norm, since
   |k(R_θζ) − k(R_{θ′}ζ)| ≤ C|θ − θ′|/ε for |ζ| > ε. So the same bound holds for every R_θ.
3. *Separate the frequencies.* Since k(R_θζ) = ae^{−3iθ}K + be^{−iθ}C + ce^{3iθ}K̄ + de^{iθ}C̄, we have
   T_{aK,ε} = (2π)^{−1}∫_0^{2π} e^{3iθ}T_{k∘R_θ,ε} dθ, and similarly for the other three terms. Each component therefore
   has uniformly bounded truncations.
4. *Conclude.* If b ≠ 0 or d ≠ 0, the Cauchy integral is bounded on L²(μ) (note T_{C̄}f = conj(T_C f̄)). By MMV, E is
   then uniformly rectifiable, in particular rectifiable, which contradicts §12.2. If a ≠ 0 or c ≠ 0, then T_K is bounded
   (T_{K̄}f = conj(T_K f̄)), contradicting Theorem B∞. Hence k = 0. ∎

**12.2 Pure unrectifiability.** Let F ⊂ E with μ(F) > 0 be rectifiable. For μ-a.e. x ∈ F:
- μ(F ∩ E_{x|n})/μ(E_{x|n}) → 1, by martingale convergence for the cylinder filtration;
- μ|_F has an approximate tangent line ℓ at x (Mattila's book, Thm 15.19): for every η > 0,
  r^{−1}μ(F ∩ B(x,r)∖X(x, ℓ, η)) → 0, where X(x, ℓ, η) := {y : dist(y − x, ℓ) < η|y − x|}.

Combining the two, μ(E_{x|n}∖X(x, ℓ, η)) = o(r_{x|n}). Pull back by S_{x|n}, which maps σ^nx to x and cones to cones:
μ(E∖X(σ^nx, L_{x|n}^{−1}ℓ, η)) → 0 for every η. Pass to a subsequence with σ^nx → x_* and L_{x|n}^{−1}ℓ → ℓ_*. For any
s > 0 and n large, X(σ^nx, L_{x|n}^{−1}ℓ, η)∖B(x_*, s) ⊂ X(x_*, ℓ_*, 2η) (η ≤ 1): the apex and the axis move by o(1).
Hence μ(E∖(X(x_*, ℓ_*, 2η) ∪ B(x_*, s))) = 0. Letting s → 0 (μ has no atoms), μ(E∖X(x_*, ℓ_*, 2η)) = 0 for every η.
Since supp μ = E, E ⊂ x_* + ℓ_*, contradicting F8(a). (This is Mattila's 1982 rigidity theorem in the present setting.)

**12.3 Status of S2–S4 of `blind_statements_B.md`.**
- S2 is Theorem B.
- S3 is Theorem B∞.
- S4 follows from Corollary B′ for finite G and from §12.1 for infinite G, in both cases for every non-zero k in
  span_ℂ{K, K̄, C, C̄}. In particular every k_t = ¼Re K + (¾ + t)Re C (the coefficient ¼ ≠ 0) is unbounded on every SSC
  self-similar set with Σ r_j = 1. This is consistent with S5: Huovinen's AD-regular example with bounded k_{−1} is not
  of this type (`blind_reconstruction_B.md` §7).

## 13. Remarks for the audit

- **Where finiteness of G is used** (Theorem B and B′ only):
  - existence of positive-homothety words J, J′;
  - Lemma D (density of {S_av : a ∈ W_00});
  - B′ step 1 (every g ∈ G is some L_u).

  The M-route (§§9–11) needs none of these.
- **Hypothesis (H) is used only on words with L = id or in W_0.** Words with L_w = R_{±2π/3} belong to W_0 and are
  admissible in L1. The dihedral test IFS gives Φ(uJ³) ≈ −0.100 + 0.176i for u = (0) with L_u = R_{2π/3}, so L1 applies
  directly to that example. This is a numerical illustration only (`bookkeeping_identities.py`).
- **Connectivity in L4 is indispensable.** Without it, G̃_J − G̃_{J′} could take other values on a bounded component of
  ℂ∖X, and L5 would only give ∂_zλ = 0 on part of the plane.
- **Constants in L1/M1 are uniform in the transport word v.** This is exactly the isometry of ε_v. For a real kernel and
  L_v ≠ id this fails, hence the vector kernel in B′.
- **Statements that could be sharpened.**
  - L3 holds for every word with a rotation linear part (§4); M3 uses this.
  - L5 extends to the whole span (L5′), but only via Lemma R.
  - In L6 it suffices that E contains no segment; H¹(E ∩ ℓ) = 0 is not needed.
- **Not checked:** agreement with the constructor's written proofs, which I was not allowed to read.

## 14. Files (code_blind_B2/)

All runs took under 10 s at `nice -n 10` on one core.
- `l5_distribution_identities.py`: exact symbolic check (sympy) of ∂_z̄C = πδ, ∂²_z̄K = −π∂_zδ, and the four identities
  P k = Q(∂)δ (P = ∂_z²∂_z̄²) on the test functions z^a z̄^b e^{−|z|²}, 0 ≤ a, b ≤ 5. All pass, and each identity has
  test functions with non-zero value.
- `ifs_common.py`: helpers and two test IFS (finite dihedral group of order 24; irrational rotation), both SSC.
- `twist_cone_check.py`: twist identity for 200 random words, including reflections (error 2·10⁻¹³); spiral-cone identity
  of §4(vi) for χ_J ∈ {1, −1, e^{−6i}} (error ≤ 4·10⁻¹⁰); commutator and conjugate translations (error 10⁻¹⁵).
- `bookkeeping_identities.py`: the L2 decomposition of Φ(uJⁿ) with u ∈ W_0, L_u ≠ id; the M1 recursion; and the M3
  telescoping identity (KF′). Adaptive barycentric quadrature of μ. Because the subdivision rule is scale-invariant, both
  sides are discretised identically, and they agree to 10⁻¹⁰–10⁻¹⁶.

These numerics test conventions (signs, twist factors, word order) only. They are not part of any proof.
