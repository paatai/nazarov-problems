Curated by Paata Ivanisvili

# Hostile audit of SHORT_CLUSTERS_FINAL_D.md (line D): contents of the short clusters when there are several long ones

Started 2026-12-31 01:13 PST. Audited file: n131_smalldefect_audit_version/SHORT_CLUSTERS_FINAL_D.md, md5 2faa2841425baa170d36f117399aeaa3. Rules: briefs/CHECK_BRIEF.md, briefs/OWN_VM_RULES.md. No blind report and no other report on this file was opened. Disclosure: I audited [E1] = LOCAL_NOISE_E.md on 30 December (n131_LN_audit_hostile.md).

## Verdict (kept up to date)

| statement | verdict |
|---|---|
| Section 2, "The cut" (steps of [E1] with levels up to l) | VALID (S4: fixes of [E1] inherited) |
| **Theorem 1 (a), (c)** | **VALID** |
| **Theorem 1 (b)** | **VALID WITH FIXES** (S1: passage to Σ+[−η,η] for cg = l) |
| **Corollary 2 (dust between blocks)** | **VALID WITH FIXES** (S1; S2: the condition cg ≤ M should be dropped) |
| **Corollary 3 (minimal pairs), example** | **VALID** |
| Remarks (1)–(4) | right (S3 cosmetic) |
| "What is new" | incomplete (S5: compare with NOISE_FINAL_D.md, Theorem 1) |
| **FINITE_CASE.md, rows C1–C21** | C1, C2, C4–C6, C11–C14, C16–C18, C20, C21 right (C6, C11: add a reference, definitions); C3, C9, C10, C15, C19 to be completed (R1, R4, R5); **C8: a hypothesis is missing (R3); C7: "closed by (E1)" does not follow from the quoted text (R2), but C7 is contained in C12 for minimal pairs** |
| FINITE_CASE.md, list of open cases | COMPLETE as a logical division; the conditions in (O1), (O3) and the range of (F3) must be stated correctly (R6) |

No gap, no counterexample. The numbers of long and of short clusters do not enter.

## First pass (saved early)

The proof is that of [E1] with a partition of [0,l] instead of [0,M]. Every step derived again; no wrong step. Points to settle:
 - S1. Passage Σ → Σ+[−η,η] in (b) when cg = l: then c_ηg_η ≤ l+2η may fail. This is exactly the case of Corollary 2.
 - S2. Corollary 2 assumes cg ≤ M; with one block (M = longest dust) this usually fails.
 - Note on the order: "(H)", an induction hypothesis with that name, and a decoupling step do not occur in this file; induction enters only through "minimal pair" in Corollary 3.

## Table: step – what I checked – result

[E1] = LOCAL_NOISE_E.md (md5 ce055ef0…, the version that I audited: VALID WITH FIXES I1–I6).

| step | what I checked (derived again) | result |
|---|---|---|
| clusters longer than l | they are in every A_k; σ_i ≤ M = σ_2 for all i ≥ 2, also for blocks | right |
| (3.2), (3.3) | (3.2) speaks only about σ_i ≤ τ_{k−1} ≤ l; (3.3) on ℝ∖U_k: i ∈ A_k∪{1} by definition of U_k, the others have σ_i ≤ τ_{k−1}, as the partition contains all lengths ≤ l | right |
| α^k = w^k off S | β_1 ≤ max_{i≥2}β_i; an i ∉ A_k has σ_i < τ_k ≤ l, so σ_i ≤ τ_{k−1} and (3.2) applies; k = 1: every i ≥ 2 is in A_1 | right |
| (3.5), (3.6) with M = σ_2 | (σ_i−τ_{k−1}) ≤ M−τ_{k−1}, M−τ_{k−1} ≥ 0 because τ_{k−1} ≤ l ≤ M; Δ = h−M | right |
| Lemma E2, (5.1) | only (3.1)–(3.5) and I(x) ⊂ A_k∪{1} are used; no use of τ_L = M | right |
| (2.1) | Σ(τ_k−τ_{k−1})·abs(U_k) ≤ l·abs(S)+∫T+lδ, because Σ(τ_k−τ_{k−1}) = l | right: l, not M |
| T(x) ≤ min{σ_j,l} | j(x) ∈ A_{k(x)}, also if K_j is a block; T ≤ τ_L = l | right |
| the loss M in (5.4) | M stays in (5.4) and in Lemma 8, multiplied by r (by μ): this is the gain | right |
| (a) | rs = l+rM; r(s(s+h−M))^{1/2} = ((l+rM)(l+rh))^{1/2} | right; r = 0 cannot occur (σ_2 > 0) |
| (b), (c), general weights | T ≤ Σm_k(τ_{k−1}+d_j′)+ϑ from (2.2) at T = T(x); d_j′−γ̂ ≤ 0 if γ ≥ d_j, else ≤ min{e,M+G}; Σ_{k≤k(x)}m_k ≤ N; Lemma 8 with s = M+G gives E_G−G−M | right |
| (b), weight | d_j ≥ g: cg+(T−cg)^+ ≥ T; d_j < g: cd_j ≥ min{σ_j,l} ≥ T; sum = NE | right |
| (c), weight | σ_j ≥ T > τ gives D(τ) ≤ d_j′; D ≥ min{G,min d_j} > 0; identity | right |
| number of clusters | P enters only in constants C (factors e^{o(t)}), for a fixed pair (S,Σ); not in β | right |
| "decoupling", "(H)" | do not occur in this file; the balance is (5.4) + Lemma 8 | – |
| Cor. 2 | (b) with l = cg | right, see S1, S2 |
| Cor. 3 | β is universal, so it holds for the partner T; contents are not added (maximum over W); K_1 ⊂ S∖W, so S∖W ≠ ∅ and has fewer components; both sides of abs(W) < 2β scale like a length of S | right for every normalization of S |
| Example | g = d, σ_j = cd ≤ c·min{d_j,d}, cd ≤ M | right |

*Numerical test (short.py).* For S = interval the content of K_j is max_{K_j}u_Σ·abs(S), so β ≥ max u_Σ is necessary. 26 058 random sets (3–9 clusters, 1–3 long ones, clusters with inner gaps, every l = σ_j) and 12 hill climbings (about 58 000 further sets) for the smallest β/max u_Σ: random ≥ 1.034, after climbing ≥ 1.00002 for (a), (b), (c); the values near 1 occur only if all distances are large, where the bound is sharp (β → l/2). (In a first run gaps up to 10^{12} occurred and gave .9998 by rounding; repeated with gaps ≤ 30.)

## The point that decides the validity (own derivation)

The levels τ are only used to build W_L, which bounds β_i for σ_i ≤ τ_L. Stopping at τ_L = l gives sup W_L ≤ ½∫_0^l|U(τ)|dτ. The balance at the level τ is ∫_{Z(τ)∖S}(τ+γ̂) ≤ (M−τ)|S| with the FULL length M, since the longest cluster in w is a block. So |Z(τ)| may be large (about M/γ), but it is multiplied only by dτ on [0,l]. At a point x the relevant distance is that of a cluster K_j which is maximal at x and has σ_j ≥ T(x); either it is a block at a distance ≥ g, or a piece of dust with σ_j ≤ cd_j; in both cases γ(x) ≥ T(x)/c (up to the correction e(x) of K_1). So T ≤ cγ̂, and one multiplication of the balance at τ = 0 by c gives ∫T ≤ cM|S|+(correction): the length M enters only as cM. This is why blocks may be long and many. ∎

## Issues, with the exact text of the fixes

**S1 (to be fixed; three lines). Section 2, first paragraph: continuity of (b) under Σ → Σ+[−η,η] if cg = l.** "l is replaced by l+2η; r, c, g change by O(η)" does not say how the condition c_ηg_η ≤ l+2η is kept; for cg = l (this is Corollary 2) it is not automatic. *Add:* "In (b) let m_0 = min{g, d_j : j ≥ 2, d_j < g}, θ = 2η/m_0, c_η = (c+θ)/(1−θ) (c_η = c = 0, if all d_j ≥ g), g_η = min{g(1−θ), (l+2η)/c_η}. If d_j ≥ g, then d_j−2η ≥ g_η. Otherwise c_η·min{d_j−2η,g_η} ≥ min{(c+θ)d_j,(c+θ)g,l+2η} ≥ min{σ_j,l}+2η, because θd_j, θg ≥ 2η. Moreover c_ηg_η ≤ l+2η, and g_η → g, c_η → c, since cg ≤ l." [This is I3 of my audit of [E1] with l in the place of M.]

**S2 (to be fixed; one sentence). Corollary 2: the condition cg ≤ M is not needed, and with it the main case "one block" is mostly excluded.** With one block M is the longest piece of dust, so M ≤ cg, and cg ≤ M holds only with equality. *Replace "cg ≤ M" by nothing and add to the proof:* "If cg > M, replace g by g′ = M/c < g: blocks have d_j ≥ g ≥ g′, and for dust σ_j ≤ cd_j and σ_j ≤ M = cg′. The bound becomes smaller." Corollary 3 then holds in the same generality.

**S3 (cosmetic).** (a): "r ≥ 0 (let r ↓ 0 …)": r > 0 always, because P ≥ 2 and l > 0. Remark (1): add "for b outside of the longest cluster K_1 of the grouping".

**S4 (inherited).** The fixes I1, I2, I4, I6 of the audit of [E1] (n131_LN_audit_hostile.md) are needed here, too, because Sections 2–5 of [E1] are used.

**S5 (to be fixed; credit and comparison, two sentences). `NOISE_FINAL_D.md`, Theorem 1.** There a universal bound ½V(τ+ρM), V = ((X+h)/(X+M))^{1/2}, for all pieces of length ≤ τ is already stated, with the main term τ, with M only multiplied by a relative density ρ ≥ τ/X, and for any number of long clusters (X = the smallest distance of any cluster from K_1). So the main term l alone is not new. *Neither bound contains the other:* (A) h = 10 at distance 100, a block M = 1, dust .01 at distance .1 from the block: NOISE .057, Theorem 1(a) .167; (B) the block at distance 1 from K_1, dust .01 at distance .1 and one piece 10^{−4} at distance 10^{−3} from K_1: NOISE 15.8, Theorem 1(a) .167. *Write in "What is new":* "NOISE_FINAL_D.md, Theorem 1, has a bound of this kind that contains τ/X; here a cluster near K_1 counts only with σ_j/d_j. If K_1 is far from all other clusters, NOISE is better; one may use the minimum of the two bounds in Corollaries 2, 3."

# Second part: the list C1–C21 of FINITE_CASE.md (version 3, 23:37 PT)

I compared each row with the statement in the text that it quotes (statements only; the proofs were not read again, except C12, C13, C19, which I audited). |S| = |T| = 1 throughout, as fixed in Step 0.

| row | comparison | result |
|---|---|---|
| C1, C2, C5, C16, C17, C18, C20, C21 | hypotheses, tables and conclusions agree with the texts (C2: α = β gives ⅓, β = 0 gives ½) | right |
| C3 | Corollary 2 of LEVELS_ONLY needs c for ALL partners T to conclude "S good" | **R1** |
| C4 | A(S,T) ≤ ½κM_T+β; B⁺ with κ = h_1−h_2 is Corollary 2 of BOUND | right |
| C6 | text: S_0 good. For (E1)-pairs only the partners P+[−γ/2,γ/2], with ≤ #T components, occur (last sentence of SHARP_THICKENING, Section 3); C is an interval, so its content is universal | right, add this reference |
| C7 | text: S_0 AND G good, |hull G| ≤ h_0 = |hull S_0|, 10^{−5}h_0 ≤ |G| ≤ 8|S_0|. The content of G is taken from A*_+(G), i.e. from ALL partners; (E1) does not give this | **R2** |
| C8 | text has the additional hypothesis dist(·,K) ≤ 10⁶|K| on the C_i | **R3** (as written: not proved) |
| C9 | text assumes (H_{#S+#T}) | **R4** |
| C10 | text (J⁺⁺, Corollary 1; J\*, Corollary 3) also needs β_i ≤ ½ on the far part | **R4** |
| C11 | C must lie in intervals disjoint from S_0; H = |hull S|; heights ≥ contents for this T | right, add the definitions |
| C12, C13 | agree; audited by me: VALID (C12 with fix F1, n131_mass_contents_audit_hostile.md) | right |
| C14 | agrees; but Case 4 quotes it as "one hull ≤ 1.065" without the condition on the other set | **R5** |
| C15 | Theorem B needs 0 ≤ c < ½; D(.05,0) = .0321, the row has .032 (rounded in the wrong direction) | **R5** |
| C19 | agrees, but 0 < l ≤ M and j ≥ 2 are missing (no bound for K_1) | **R5** |
| Step 0, (E1)–(E4), (F1), (F2) | (E2) from removal; (F1) = (S3); (F2) from (S1): 1−|J|M_T = M_T(gap+mass outside J−η) | right |
| (F3) | tables only for λ ≥ .4286 and mass outside J ≤ .7 (LEVELS_ONLY, Section 6) | **R6** |

**R1. C3, hypothesis.** *Write:* "… c < 1 a bound for 2·content of S∖S_0 that holds for all partners T. (If it is known only for the given T, the pair (S,T) is closed.)"

**R2 (the only row whose conclusion does not follow from the quoted text). C7.** "Closed by (E1)" is not proved by FAR_UNION: (E1) says A(G,T′) ≤ ½|G||T′| only for #T′ ≤ #T, but Theorem B uses that G is good for all partners. (Remark (2) there uses another induction, "all SETS with fewer components are good".) "Masses comparable" is not a hypothesis. *Write:* "S = S_0∪G, |hull G| ≤ h_0 = |hull S_0|, 10^{−5}h_0 ≤ |G| ≤ 8|S_0|, distance ≥ 10h_0 | S good, if S_0 and G are good. For (E1)-pairs contained in C12." *Proof of the last sentence:* the lighter side has density ϑ ≥ 10^{−5} (if it is G) or ≥ 10^{−5}/8 (if it is S_0), and 4+½log(1/(100ϑ)) ≤ 7.46, resp. 8.50 < 10. So nothing is lost; Case 5 should quote C12 instead of C7.

**R3. C8.** *Add:* "dist(C_i,C_j) ≥ 30|K|, all C_i within 10⁶|K| of K."

**R4. C9, C10.** C9: *replace* "pair closed" *by* "closed by (E1)". C10: *add* "and all contents of the far part are ≤ ½".

**R5. C14/Case 4, C15, C19.** Case 4: "One hull ≤ 1.065 **and the other set V within .9k_V of a component of length k_V** …". C15: *add* "0 ≤ c < ½ (c := 0, if the number is negative)" *and write* "D(.05,0) = .0321". C19: *add* "0 < l ≤ M; the longest cluster K_1 is not included".

**R6. (F3).** *Add:* "proved for M_T/H_T ≥ .4286 and mass outside J ≤ .7 (range of the tables)". In 6A hulls up to about 3 occur, that is M_T/H_T ≈ .3; there new tables are needed.

**Is the list of open cases complete? Yes, as a logical division.** Case 0 leaves only min{d(S),d(T)} > d_*. If k_S, k_T ≥ .6, the pair is in 6A or 6B (complementary conditions); otherwise a set U with k_U < .6 is in 6C or 6D (complementary conditions). Nothing is lost. Three remarks on the text of the open cases:
 - (O1) says "open for both defects > d_1(ρ) of C17", but C17 ends at ρ = .9, and 6A goes up to distance k_U. *Write:* "open for both defects > d_1(ρ), if all distances are ≤ ρk_U, ρ ≤ .9; and > d_* for distances between .9k_U and k_U."
 - (O3): "so 6C is 6A, 6B with a filled block" is justified only for e(J) ≪ d_*. For d_* ≲ e(J) ≤ .02 no reduction is proved; (O3) is a separate open case.
 - 5.4: (G_m) depends on #T through (K5) in the present text of MINIMAL_PAIR_REDUCTION; the correction F3 of my audit (n131_mass_contents_audit_hostile.md) is not yet made (md5 unchanged).
The sentence "the finite case is NOT proved" is correct, and no row hides an open case.
