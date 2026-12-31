Curated by Paata Ivanisvili

# Hostile audit of n131_QF_audit_version/BLOCKS_FINAL_A.md (Theorem Q, Corollaries 1-3, Section 2)

Started 2026-12-30 15:46 PST. Audited file: md5 440c733a9325fce2aaea88f63d8755b0. Black boxes: Theorem Rw and (1.2)-(1.5) of weighted_reflection.md ([W], md5 0d273661...); POINT_REFLECTION_FINAL_A.md ([P], md5 f6517e61...; my audit: n131_PR_audit_hostile.md). limit_theorem.md ([L]) is not in the folder. No blind report was opened.

## Verdict (kept up to date)

| statement | verdict |
|---|---|
| **Theorem Q (a)** | **VALID** (with B4) |
| **Theorem Q (b)** | **VALID WITH FIXES** (B1, one line; B4) |
| Corollary 1 | VALID |
| Corollary 2 | VALID (B6, wording) |
| Corollary 3 | VALID |
| Section 2, (2.1) | VALID WITH FIXES (B2: the class in the hypothesis) |
| Section 2, last paragraph | correct leading-order algebra under B3; a guide, not a theorem, and not used as one (B5) |

All points of attack hold. No counterexample. Everything is relative to Theorem Rw and (1.2)–(1.5) of [W].

## First pass (saved early)

Every step of Section 1 derived again, no wrong step. Points to settle:
 - B1. (b) claims a bound on all of ℝ∖S, but (1.1) is written only for y ∈ ℝ∖S_s: the points of S_s∖S are missing.
 - B2. (2.1): the hypothesis on g is stated for the class "F ∈ PW_{tT′} with |F| ⪯ 0 off T"; the proof needs it for the larger class 𝓕_ℓ(t;T_0,T′).
 - B3. The guide: the product criterion needs zC′ < 1, z′C < 1.
 - B4. Left and right mirrors with one s(t): as I1 in the audit of [P].

## Table: step – what I checked – result

| step | what I checked (derived again) | result |
|---|---|---|
| (1.1) for all v′ ∈ ℂ^N | Theorem Rw is stated for every v; finitely many steps; the set of y | right; the points of S_s∖S are missing: B1 |
| y with abs(y) ≥ R_1 | p_{s,y}(v′) ≤ Σ_j abs(v′_j)p_{s,y}(e_j) ≤ t^C abs(v′); lower bound at x_1 from (1.3) | right |
| (b) | 𝓕_ℓ(t) is the unit ball of ‖·‖_0 and lies in that of ‖·‖_s; then (1.1); then (1.5) from s to 0 at the one point x_1; then the hypothesis | right |
| determinant over J | D1 below | right |
| spectrum of D | product of n = #J factors, one from each PW_{tΣ_j}, j ∈ J; each Σ_j is ONE interval, so the sum set is an interval of length t·abs(Σ_J); D is bounded on ℝ | right |
| quotient by v | v ∈ V_J because J = supp v; det 𝒦_J = p(v)²·det 𝒦̄_J with fixed bases; for n = 1 the quotient is trivial | right |
| passage S_s → S | p_{s,y}(v) ≤ t^Ce^{C√s_0·t}p_{0,y}(v) for y ∈ ℝ∖S_s, abs(y) ≤ R_1, and p_{0,y}(v) = sup over 𝓕_ℓ(t); this is where the hypothesis (a statement for S) enters | right |
| limit s_0 → 0 | g_s → g a.e., u_{S_s} → u_S, x_1 interior | right |
| Corollary 1 | abs(F) ⪯ ℓ off S is (1.2) of [W] with s = 0; max{ℓ,g} is again an upper semicontinuous step function | right |
| Corollary 2 | D2 below | right |
| Corollary 3 | S = [c−h,c+h], m = ½(x+x′) ≥ c: for z > m in S, 2m−z ≥ 2c−(c+h) = c−h and < m; so m is right-admissible; every x_1 is reached, since y ≥ c+h, x_1 > c−h give m > c | right |
| (2.1) | [P], 3.4: x_1 is reached for (T_0,ℓ_{x_1}); Corollary 1 | the class in the hypothesis is wrong: B2 |
| guide | algebra below (B3) | right to leading order under two extra conditions; not used as a theorem (B5) |

## The points that decide the validity (own derivation)

**D1 (only the columns of J).** Let H be PW_{tΣ} with ‖·‖_s, H_0 = {F ∈ H : F_j(x_1) = 0, j ∈ J}. H/H_0 has dimension n = #J (the values F_j(x_1), j ∈ J, are arbitrary). For an orthonormal basis F^{(1..n)} of H ⊖ H_0 and A(z) = (F_j^{(i)}(z))_{j∈J,i≤n}: 𝒦_J(x_1) = A A^* exactly, 𝒦_J(y) ≥ A(y)A(y)^* for every y. So |det A(x_1)|² = det 𝒦_J(x_1) and |det A(y)|² ≤ det 𝒦_J(y). The components outside J enter only through the norm. (1.1), restricted to v′ ∈ V_J, orders the forms p_{s,y}² and p_{s,x_1}² on V_J, hence their quotients modulo ℂv. In det 𝒦_J(y) = p_{s,y}(v)²det 𝒦̄_J(y) the second factor is ≤ e^{o(t)}det 𝒦̄_J(x_1), the first is controlled by the hypothesis on F_v alone. The Phragmén–Lindelöf principle for D = det A, type πt|Σ_J|, gives (a), since det 𝒦̄_J(x_1) (between c and e^{Ct}) cancels. *With all N columns one would get |Σ| instead of |Σ_J|; with J ≠ supp v the vector v would not lie in V_J. Both choices in the text are the right ones.*

**D2 (Corollary 2, the smallest Y).** 𝒴 = {Y ≥ 0 : |F_R| ⪯ Y at x_1}. It is not empty (|F_R| ≤ e^{Ct}), and it is closed, because ⪯ contains an arbitrary ε. Let Y = min 𝒴. By (b) |F_R| ⪯ Y on ℝ∖S, so g = Y·1_{Z̄∖S} is allowed in (a) (|F_R| ⪯ 0 elsewhere), and (a) gives |Σ_R|u_S(x_1)+P·Y ∈ 𝒴. So Y ≤ |Σ_R|u_S(x_1)+PY, and Y < ∞, P < 1 give the claim. No circularity: finiteness of Y is known before.

## Numerical tests (code_n131_PR_hostile/, tq.py, tq2.py; high precision, no part of a proof)

H_J(x) := fitted exponent of sup{|F_J(x)|² : ∫_{ℝ∖S}|F|² ≤ 1} (ℓ = 0), |Σ| = 1.
 Q1. S = [−½,½], Σ with 3 or 4 components (gaps .02, .1, .6), seven symmetric blocks J (outer two, inner two, middle, all), x at five points up to 0.01 from the end, g := the true H_J outside: H_J(x)/(|Σ_J|u_S(x)+E_xg) ≤ 0.95; for two outer components ≤ 0.80. *No hull and no inner gap enters.* Outside S H_J is nonincreasing (up to 0.002), as Corollary 3 says.
 Q2. S = K∪N for three near parts N (one or two sides, gaps .01–.05, reach up to .33), x_1 = 0, ±1/6: (a) quotient ≤ 0.65; (b) the largest H_J outside S and on N is ≤ H_J(x_1) in all 12 cases, once almost with equality (0.229 against 0.232).

## Issues, with the exact text of the fixes

**B1 (to be fixed; one line). (1.1) and (b).** (b) claims the bound on ℝ∖S, but (1.1) is written for y ∈ ℝ∖S_s only. *Replace in (1.1) "all y ∈ ℝ∖S_s, |y| ≤ R_1" by* "all y ∈ ℝ∖S, |y| ≤ R_1 (all these points are carried to x_1, and Theorem Rw holds for every real point)". In (a) only y ∈ ℝ∖S_s is used.

**B2 (to be fixed). (2.1): the class in the hypothesis.** The sentence before (2.1) asks for |F_{R′}| ⪯ g only "for the functions F ∈ PW_{tT′} with |F| ⪯ 0 off T". The proof needs it for all F ∈ 𝓕_ℓ(t;T_0,T′), which also may be large at the ghost positions where ℓ_{x_1} > 0 and no component of T lies. The bracket after (2.1) says so, but then (2.1) as displayed is not what is proved. *Write:* "Let ℓ = ℓ_{x_1} be formed with β_i+ε in the place of β_i. If |F_{R′}| ⪯ g on ℝ∖T_0 for all F ∈ 𝓕_ℓ(t;T_0,T′), then (2.1) holds up to an error O(ε). (Every F ∈ PW_{tT′} with ∫_{ℝ∖T}|F|² ≤ 1 lies in C·𝓕_ℓ(t;T_0,T′).) The hypothesis is satisfied by every bound g that is derived from |F| ⪯ ℓ off T_0 alone."

**B3 (to be stated in the guide).** "Both fail only if (cC−1)(c′C′−1) > (1−zC′)(1−z′C)" is correct if zC′ < 1 and z′C < 1: the failures say (cC−1)f > (1−zC′)f′ and (c′C′−1)f′ > (1−z′C)f; one may multiply only if the right-hand factors are positive. If zC′ ≥ 1, the first condition can fail for every c. *Add* "(if zC′ < 1, z′C < 1)". With c = c′ = 1, z = z′ = .2 the threshold is C = C′ = 5/3, so "≤ 1.6" is right. The guide treats x_1 only; the points of (1/6,½] need part (c) of Theorem J⁺ in addition.

**B4 (to be fixed in [P]).** Theorem Q uses left- and right-admissible mirrors with one s(t): the remark I1 of n131_PR_audit_hostile.md applies here, too.

**B5 (question of the order: is the last paragraph of Section 2 used as a theorem?).** No. In BLOCKS_FINAL_A.md nothing refers to it; Apart from its own MAIN_READY file, nothing among the N131 reports n131_*.md and the files of the folders n131_*_version (exchange folder, 30 December, 16:00 PST; blind files excluded) mentions BLOCKS at all; in particular FAR_CONTENTS_FINAL_D.md does not. The repository was not searched. It is marked "a guide, to leading order" and must not be quoted as a result.

**B6 (cosmetic).** Corollary 2: "max{ℓ,0}" is ℓ; P(X_τ ∈ Z) is meant for Z∖S. "Ghost zone", "level" are used in Section 2 without a definition; take: ghost zone = {g > 0}, level = the smallest Y at x_1.

## Closing paragraphs

**What it gives.** Removal of any union of components of the second set at a reached point, at the price of its boundary values only. It is a tool; (2.1) with J⁺ is the intended use. Open: points that are not reached, and bounds g for the class 𝓕_ℓ that do not come from |F| ⪯ ℓ alone.

**Novelty and credit.** No new search. The proof is that of Theorem P with a sub-determinant; this step is new relative to [P], [W].

**Not checked.** Theorem Rw, (1.2)–(1.5) of [W] and [L].
