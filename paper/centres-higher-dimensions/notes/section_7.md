Curated by Paata Ivanisvili

# Notes on Section 7 of the paper: renamings with respect to the source, small corrections, checks

Source: `targets/centres-table-complete/HIGHER_2.md`, md5 e144cb0bacad8f89b16e67189dcc2f27, Sections 3–12. All steps, constants and cases of Sections 3–11 are in the text; from Section 12 everything except the table of running times and the output lines.

## 1. Renamings (source → section)
- c(K) → g(K) (notation of the paper). In Section 5 of the source g was already used for the centroid.
- the function g(s), g_0 of (8.4), (9.3) → ψ(s), ψ_0, because g is the centroid. (Program 3 calls it g; this is said in the text.)
- σ := max(ν,x_1) → ν_*, because σ is the measure on the sphere. (Program 4 calls it sigma.)
- the function r(s) of Section 7 → δ(s); r is used in Lemma 9.1 and in 10.3 (e).
- the projection F of K in 8.1 → Π, because F is the number (9.5); the nodes r_i there → c_i.
- the function G(χ) in Section 4 → Z(χ), because G = |g|.
- the number y = ¼(1+3t_K) in 5.1 → ℓ, because y is the random point of Lemma 1.2.
- q(a,c) in 10.2 → 𝒬(a,c), its nodes i/32 are called b_i, because q and x_1, x_2 belong to the contact points.
- the planar set F in "a constraint on the perimeter" is not needed any more (see 3 e).
- the corner patterns (g,g), (1,g), (g,1) in 10.3 (h) → (k,k), (1,k), (k,1), because g is the centroid; the lower end of the sum of the distances on a box is called ℓ_Z.
- t⁰, τ⁰, G° → t^∘, τ^∘, G^∘. The letters b and s are numbers in this section, not centres (this is said in the text).

## 2. Labels
Sections s:H2-3 … s:H2-12, s:H2-4.1, …; lemmas l:H2-4.1, 4.2, 5.1, 5.2, 5.3, 7.1, 9.1; formulas e:H2-x with the numbers of the source. Additional: e:H2-3.0 (∫|⟨p,u⟩|dσ = |p|/2, ∫⟨p,u⟩⁺dσ = |p|/4), e:H2-3.1 (the assumption M ≤ 2G), e:H2-Phi, and some with a letter (e:H2-5.4a, …).
Statements from programs: l:H2-12.1 (Program 1), l:H2-12.2a, l:H2-12.2b (Program 2, Parts 1 and 2), l:H2-12.3 = statement (B) (Program 3), l:H2-12.4 (Program 4). Statement (C) is Proposition l:H2-C; it is deduced from l:H2-12.4.

## 3. Doubtful places and corrections (no constant and no theorem is changed)
a) **Statement of Program 4 (source 10.3, box "Use of Program 4").** The source says that the right side of (10.3) is > −0.02 for some choice of r, X′, Γ′. The program uses an upper bound of √(1−X′²) in Λ. The right side of (10.3) is not decreasing in Λ if X′ < r, so this literal statement is not what the program proves. What it proves is the inequality for F minus the cost itself, because (10.3) stays true with every larger Λ (the source says this in 10.3 (e)). So Lemma l:H2-12.4 is stated for F minus the cost, for all s_1, s_2, and the remark on larger numbers stands after (10.3). Nothing changes in the program or in the numbers.
b) **The root in Λ (10.3 (d), (10.2)).** The source allows Λ = q̃η "if γ_R = γ_min". The program may use γ_R = 0.6 at a corner although γ_min(S) = 0.7 (the bound for |S| depends on r). The estimate needs only κ ≤ 1+γ_R; so the condition is now "γ_R ∈ {0.6, 0.7} and r ≥ 0.6". Same numbers 0.279 and 0.263.
c) **Corners (10.3 (a), (h)).** Because of b) the text says: F minus the cost is concave, so a lower bound at finitely many points holds on their convex hull. The hull of the four points contains [γ_min(S),1]².
d) **Library functions in Program 4.** The source assumes errors below 10^{−15}. The values are moved by 10^{−15}, but some sums that follow are rounded to the nearest number. So the text assumes 5·10^{−16} (true for the usual libraries, whose errors are below one unit in the last place, about 2·10^{−16}).
e) **Perimeter (source Section 6).** The mean width of the triangle conv{p_1,p_2,p_3} is computed directly; the general formula w̄ = perimeter/4 for planar sets is not needed.
f) Smallest margin of Program 2: 1.35·10^{−4} (the source rounds to 0.00014).
g) Plan: the thin cones themselves have a = 1 in Section 6 and no axis e; the sentence on the corner |S| = 1, G = ½ is only an orientation.
h) Added short reasons: angle at e in Step 4 of Section 4; N_1 lies in the cone between the two rays; explicit formula for the weights ω_i; formula for A_1′.

## 5. Checks (30 December 2026)
- All steps of Sections 3–11 were derived again while writing.
- The four programs were run unchanged (md5 2c6dab4e… radius, f33a7dca… small, 69b5f87d… main, acc9a877… ends): all four end with the lines quoted in the source (6000 pieces; 32 intervals; 5091 boxes; 218082 boxes; 0 failures, 0 undefined values).
- Formulas typed from the LaTeX text were tested numerically: Section 4 ((4.4)–(4.7), Z′, max W); Section 5 (inverse functions, (Φ) for ϕ_1, ϕ_2, table (5.9), primitives (5.12), Lipschitz bounds (5.11)); Sections 6–9 on 3150 random polytopes ((6.1)–(6.5), (7.1), (7.2), (8.1)–(8.5), (9.1)–(9.6)); Section 10 ((10.1), the lower bound for 𝒬, (10.3) for all choices on 30000 configurations). No violation.
