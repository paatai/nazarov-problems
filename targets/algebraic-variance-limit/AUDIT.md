Curated by Paata Ivanisvili

# Audit record — target `algebraic-variance-limit` (N094, eleventh pass, rank 2)

## Constructor A (bc-15d967da; eleventh pass, rank 2; final 2026-12-21 10:07 PT)
`constructor_A.md` (md5 d34579c4…, 566 lines). No numerics; `code_A/` is empty.
STATUS: PROVED (constructor's claim) for all four parts of Theorem V_X; no missing lemma.

**Setting:** as in N094 item (5): a real projective manifold X of dimension m ≥ 2 with ℝX ≠ ∅, a positive real Hermitian line
bundle (L, h), g the metric of (i/2)R^L on ℝX; N_d the number of components of Z(s_d) ∩ ℝX for the standard Gaussian real section.

**Claims:**
- C1, Theorem C (part (c), the fallback): Kostlan on ℝP^m, m ≥ 2, along all n: n^{−m/2} Var N'_n → ½|𝕊^m|σ²_BF(m). C2: the
  self-antipodal count has variance o(n^{m/2}), exactly the condition in N094's "What remains"; C3: n^{−m/2}|Var N(f_n) − 4 Var N'_n|
  → 0; C4: the same limit for the nodal domains of ℝP^m. C5–C6: the BV identity, the signed two-point formula and localisation for
  N' and N_self.
- C7–C12: Theorem P of the verified `algebraic-variance` rewritten as an integral over base points with a frame-free jump weight
  (handles a non-trivial ℝL^d); d^{−m/2} Var N_d = ∫ I_d dV_g with sup_{p,d}|I_d| < ∞ (off-diagonal decay [MM15, Thm 0.1]);
  localisation on ℝX with factor 1 (the good event uses only B(p, R); uniqueness of the unbounded component is a statement about the
  Bargmann–Fock field only); Palm regularity; Palm convergence at a fixed base point from the near-diagonal expansion
  [DLM06, Thm 4.18′] through explicit chart transitions; dominated convergence in p instead of uniform Palm convergence.
- C13, Theorem V_X(a): lim d^{−m/2} Var N_d = vol_g(ℝX)σ²_BF(m). C14, V_X(b): the same for nodal domains ([AV] Cor. D).
  C15, V_X(d): the double cover, Var Ñ_d ~ 4 vol_g(ℝX)σ²_BF d^{m/2}, and Var N^conn_d = o(d^{m/2}); for X = ℂP^m this recovers item
  (6) and C2.
- Literature (§11): NEW AS FAR AS WE CAN TELL (m = 1 known: Letendre–Puchol, Ancona–Letendre, Dalmao); two items seen only through
  metadata (a 2026 monograph of Armentano–Azaïs–Dalmao–De Castro–Delmas–León; a 2025 lecture-notes chapter of Estrade–Fournier).

**Not claimed:** a central limit theorem; Palm convergence uniform in p; effective constants.

**Other notes:** the method is that of N094 items (5) and (6); McAuley (McA26 §2.5) anticipated manifold limit theorems. The proposed
sheet text is §13 (item (N), optional edits to the top summary, item (6) and the remark after (5), a proof-sketch bullet, a novelty
bullet, a "What remains" replacement, bibitems LP19 and AL21); the attack list is §12.

**Launched 10:13 PT:**
- hostile audit A: bc-a58f5bea;
- blind reconstruction A (level 1, brief `blind_statements_A.md`, claims P1–P6): bc-a7fa2ee4.

## Hostile audit A (bc-a58f5bea; final 2026-12-21 10:48 PT)
`audit_hostile_A.md` (md5 292a4b9a…, 410 lines); code in `code_audit_A/` (`torus_mc.py`, `analyze.py`, `hires_check.py`, `run_all.sh`,
`run_hires.sh`). `constructor_A.md` unchanged during the audit (md5 d34579c4… at start and end).

**Verdict: VALID WITH FIXES** (F1–F4, all minor; no proof changes). All fifteen claims C1–C15 hold as stated: Theorem C and Cor.
C.1–C.3 (Kostlan on ℝP^m, every m ≥ 2, every n, even n included for m ≥ 3) and Theorem V_X(a), (b), (d), along all d. Every import
from [KVL], [AV] and [KV] was checked, and every external input in its source with version numbering (Let19 v5, DLM06 arXiv v2, MM15,
McA26 v2, BMM24 v2, BMM25 v2, Sev23 v2, LP19 v2, AL21 v3; MM07 only through Letendre's proof of his Thm 3.5).

**Required fixes:**
- F1: the summary bullet (b) (line 16) states |Ω_d − N_d| ≤ b_1(ℝX; ℤ/2), which is false (the quadric with ℝX = 𝕊^m: Ω = N + 1,
  b_1 = 0). Replace it by [AV] Cor. D, Ω_d − N_d ∈ [b_0(ℝX) − β, b_0(ℝX)] with β = b_1(ℝX; ℤ/2); §10.1 already uses this form.
- F2: the reduction to connected X (Setting, line 50) is false as justified when c_X exchanges two components; replace it by the
  decomposition into c_X-invariant parts (an exchanged pair has no real points and contributes 0). The conclusion is unaffected.
- F3: checked bibliographic data for [LP19], [AL21], [Dal15]; delete the §11 sentence "Theorem numbers are as reported by our search,
  not re-read here" (the theorem numbers are correct).
- F4: the sheet text of constructor §13 is replaced by audit §6 (new item (N) after (6); edits to the top summary, the remark after
  (5), item (6), the (6) novelty sentence and "What remains"; a proof-in-brief bullet; a novelty and credit bullet, which also cites
  [NS16] for the known limit of d^{−m/2} E N_d; the audit-record line; checked bibitems). Sheet line numbers and quoted texts were
  checked against `problem.tex`.
Optional remarks R1–R5 (normalisation of ε in (I4), how [MM07] and [DLM06] were checked, the reason for ρ_g(p, exp_p z) = |z|, the
torus analogue N^conn ≡ 0 for odd d, two sharper literature statements).

**Literature (audit §4): NEW AS FAR AS WE CAN TELL**, for m ≥ 2. No variance limit for component counts, nodal domains or Betti
numbers was found on a real projective manifold (none on any compact manifold), nor the even-degree Kostlan case for m ≥ 3, the
double-cover count, or the bounds for N_self and N^conn. Checked: the 2026 monograph of Armentano–Azaïs–Dalmao–De Castro–Delmas–León–
Mordecki (Ch. 8 preview and its 70-item reference list; the body of §8.7 is paywalled and was not read); Estrade–Fournier (LNM 2365,
2025; preprint read in full; component counts set aside as non-local); Ancona's habilitation (Feb. 2025; even the limit of E b_i is
posed as open, Q7); Gayet's notes (2024) and Lerario's survey (volumes and root counts only); about 1,000 arXiv entries, the
citation graphs of BMM24, BMM25, McA26, LP19, NS20, AL21 and Let19, and web searches. Credit: the method is N094's (items (5) and
(6), the N096 identity, the [KVL] localisation with the transfer of Severo's theorem); McAuley [McA26, §2.5] anticipated manifold
limit theorems without proof; the m = 1 analogues are Dalmao 2015, Letendre–Puchol Thms 1.6 and 1.8, Ancona–Letendre Thm 1.9.

**Numerics (evidence only):** ℂP^1 × ℂP^1 with O(1,1) and O(1,2), d = 40–161, 3000 samples each: Var N/d = 0.139–0.151 (prediction
π²σ²_BF ∈ [0.143, 0.158]) and 0.204–0.214 (prediction √2π²σ²_BF ∈ [0.202, 0.223]); ratio 1.43 ± 0.05 against √2 (1 and 2 rejected);
Var Ñ/Var N = 3.93–4.00 against 4; Var N^conn = O(1) for even d and exactly 0 for odd d. Negative controls: the naive "area × σ²"
rule on the four-fold cover is off by a factor of about 4; doubling the grid on the same seeds changes Var N by less than 1%. Not run:
an 𝕊^3 Kostlan test of Cor. C.1.

## Blind reconstruction A (bc-a7fa2ee4; level 1; final 2026-12-21 11:05 PT)
`blind_reconstruction_A.md` (md5 e0b2f275…, 608 lines); code in `code_blind_A/` (`torus_p3.py`, `kostlan_s3_self.py`, `p6_search.py`
with two output files). Reading record checked: only the brief, `ROLES.md`, the N094 sheet and the verified targets
`kostlan-variance-limit`, `algebraic-variance` and `kostlan-variance` were opened.

**Verdicts:** P1–P5 VALID (own proofs); P6 VALID as far as its searches show.

**Route:** one statement, Theorem G: for X connected (the general case by independence over the c_X-invariant parts, as in audit fix F2),
lim d^(−m/2) Var F = a_F² vol_g(ℝX) σ²_BF(m) for F = N_d, Ñ_d, N_conn with weights a_F = 1, 2, 0, the number of lifts to X̃ of the
one Morse surgery at a regular crossing of the discriminant. Ingredients: the pivotal identity of [AV] for every bounded F locally
constant off the discriminant (its three steps re-checked); jump bounds 1, 2, 4 (the lifted Morse ball; Ñ = 2N − N_conn);
localisation with one ball on ℝX and two ι-swapped balls on X̃, where the jump of N_conn vanishes because the canonical Ehresmann
identifications commute with the deck involution (the one new deterministic step); the signed two-point formula with the [AV]
majorant; Palm regularity (Bulinskaya); local Palm convergence by a chart-transition lemma (normal charts at p and q = E_p(u) with
transported frames, in place of the rotation of [KVL]); Skorokhod, [KVL] Lemma 4.6 and Prop. 7.4; the constant through [KVL] §9.3.
P1 is X = ℂP^m (vol_g(ℝP^m) = ½|𝕊^m|; every n); P2 is F = N_conn = N_self for ℂP^m, then N = 2N′ − N_self and Cauchy–Schwarz, and
0 ≤ Ω′ − N′ ≤ 1; P4 from b_0(ℝX) − b_1(ℝX; 𝔽₂) ≤ Ω_d − N_d ≤ b_0(ℝX) (the corrected form of audit fix F1); P5 from F = Ñ_d, N_conn.
For ℂP^m the case F = Ñ_d reproduces item (6) (4·½|𝕊^m| = 2|𝕊^m|).

**Literature (P6):** 40 arXiv API and 4 OpenAlex queries; no limit of d^(−m/2) Var N_d, or of the variance of any Betti number, for
m ≥ 2 on a real projective manifold, Kostlan included; m = 1 known (Letendre–Puchol Thms 1.6 and 1.8, Ancona, Dalmao,
Ancona–Letendre); the closest m ≥ 2 result is the polynomial lower bound of Nazarov–Sodin 2020 on 𝕊². Agrees with the audit.

**Numerics (evidence only):** ℝP¹ × ℝP¹ with O(1,1), O(1,2), d ≤ 324: Var N/d = 0.142–0.147 and 0.211–0.223 for d ≥ 100 (predicted
0.148–0.159 and 0.209–0.225); Var Ω matches Var N to about 1%; Ω − N ∈ [−1, 1] in every sample; mean ratio 1.397 against √2; a grid
check. Kostlan on 𝕊³ (n = 4, 8, 12): N_self concentrates at 1 and Var N/(4 Var N′) = 1.23, 1.015, 1.005.

**Points for the record (blind §12):** the ι-equivariance step of its Lemma 4.1, the lifted Morse ball, the scope of the [AV] identity
for general F, and the chart-transition lemmas. The hostile audit checked the constructor's versions of the same steps (C5–C12,
C15) and found them valid; the blind's versions are its own. Nothing in either check contradicts the other.

## Coordinator verdict (11:10 PT): VERIFIED
Hostile audit A: VALID WITH FIXES (F1–F4, wording and sheet text only). Blind A (level 1): P1–P5 VALID with independent proofs, P6
consistent. Theorem V_X (a), (b), (d) and Theorem C with Corollaries C.1–C.3 are verified. Recorded on the N094 sheet as item (8) from
audit §6, with two placement changes: the item, its proof-in-brief bullet and its credit bullet follow item (7), so that the items stay
in numerical order. Fixes F1–F3 concern the constructor's file and do not affect the sheet text; they are recorded here and the
constructor file is left unchanged. N094 stays half.
TARGET CLOSED.
