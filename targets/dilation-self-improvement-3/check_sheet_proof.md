Curated by Paata Ivanisvili

# Check of the printed proof of Theorem 1 (Section 3, pages 3 to 6)

Started 2026-12-30 12:02 PST, finished 12:15 PST. Read: Section 3 and Section 1. I also saw the front page, Section 2 (same PDF page as the start of Section 3) and a few lines of Section 4 in a search listing; the check does not use them. No other report was opened.

**Verdict: CORRECT WITH FIXES.** The fixes are wording only: one degenerate case is cited outside its stated range (both sides are 0 there), and two short reasons are missing. I found no gap, no false inequality and no circular step.

## Step by step

| Step | What I checked | Result |
|---|---|---|
| (1) | Same set as in Section 1: split the segment at x. | OK |
| 1 | K_tau is a convex body of volume omega_m V(tau). Share outside A at most (tau-z)/(tau-eta) = delta_0; only "{t <= eta} is in the core" is used. m log(1+ct/m) = ct + O(m^(-1/2)) uniformly on [0,1]; dominated convergence. Both sides of (3) carry e^(cz)/c. Component of {log S < l}: one delta_0 is enough, as S is continuous. | OK |
| 2 | (1-t)/u = t/v = 1/(u+v). The sets in (5) are convex bodies for min < s < max. Sections: (4) in dimension n-1 >= 1; for n = 2 this is Step 1 with n = 1. | OK |
| 3 (6), (a) | Both derivatives, X <= M <= Y, layer-cake argument. | OK |
| 3 (b) | The first point y exists; z <= e'; the three inequalities between psi and theta, also for e' = c, e' = b and plateaus; tilde-theta; both integrals; concavity on [c,y]; monotonicity in Y'. | OK |
| 3 (c) | End point on the side of e is in C (also for e = 0, 1). X_1/X <= 1-X_2 means X_2(1-X) >= 0. Homogeneity, countable sum, e in C, C touching 0 or 1. | OK, issue 1 |
| 4 | A minus A_delta is analytic, so measurable. C, F, q: inner regularity, continuity of Phi. Sign change in half a turn for all n >= 2. All K_j have positive volume. If dim I >= 2, some coordinate projection of I has interior points. | OK, issue 2 |
| 5 | I is not a point. Tent comparison and b_j-a_j >= 1 give psi_j <= n, so no mass is lost at the ends. Local compactness of bounded concave functions. Weak convergence; limsup nu_j(C) <= nu(C) for closed C. The limit satisfies all hypotheses of the Lemma. | OK, issue 3 |

**Is another inequality used silently?** No. Step 1 uses (1.1) for caps, Fubini and continuity of the volume; (4) and (5) come from it; Steps 3 to 5 use only (5), (6) and elementary facts. The concavity of nu({g <= s})^(1/n) is the limit of (5), not a quoted result. (1.3) enters only through its negation.

## Issues, with exact replacement text

1. **Step 3, the case b = c (small, should be fixed).** (b) is stated for c < b, but (c) uses it for b in [c,d]. If 0 is in C and J_0 = (0,d), then X_1 = 0 and b = c = 0 is the only choice, since nu([0,s]) >= s^n; likewise b = d = 1 if 1 is in C. Both sides of (7) are then 0.
   - Replace `$c<b\le1$` by `$c\le b\le1$`.
   - Replace `Let $e'$ be a maximum point of $\psi$ on $[c,b]$; so` by `For $b=c$ both sides are $0$. Let $b>c$, and let $e'$ be a maximum point of $\psi$ on $[c,b]$; so`.
2. **Step 4, why K_{j+1} is a convex body.** Replace `Let $K_{j+1}$ be this part.` by `Let $K_{j+1}$ be this part; it has interior points, because $H_j$ contains an interior point of $K_j$.`
3. **Step 5, the word "so".** The limits of a_j and b_j follow from K_j decreasing to I, not from [a_j,b_j] containing [0,1]. Replace `$[a_j,b_j]=g(K_j)\supset[0,1]$; so $a_j\to0$ and $b_j\to1$.` by `$[a_j,b_j]=g(K_j)\supset[0,1]$. The compact sets $K_j$ decrease to $I$, so $a_j\to0$ and $b_j\to1$.`
4. **Step 2, after (5) (optional).** The Lemma needs the closed interval. Replace `are concave for $\min_Lg<s<\max_Lg$.` by `are concave for $\min_Lg<s<\max_Lg$, the first two by continuity also at the end points.`

## Remarks on the proof

- *Where (1.1) is used:* true. The core of {g <= z} is {g <= b-(b-z)/delta} with b = max g: a cap or empty.
- *Where the exponent comes from:* true.
- *What is known:* the introduction of the survey of Cordero-Erausquin and Klartag (which I take to be [CEK]) says what is claimed. The other attributions agree with what I know; I did not open those papers. "New, as far as we know" cannot be checked by a reader.
- *A weaker hypothesis suffices:* true, derived independently. Take k factors U_t, a ball of dimension Rk and radius 1+bt/R, and t from s to tau; N/k stays bounded, so c_N^(1/k) -> 1. With k -> infinity, R -> infinity, s -> eta and f = log S this gives, for every real b, max over [eta,z] of f+bt >= delta' (f+bt)(eta) + (1-delta') max over [eta,tau] of f+bt. If f is not concave, some b and some interval contradict this. (For delta' < delta_0 cones violate the hypothesis; the remark is then empty, not false.)

## Numerical tests (support only; the verdict rests on the reading)

- Lemma, as linear programs: 49,974 random cases in full generality (n up to 40) and 45,770 with prescribed C (touching 0 or 1, X_1 = 0, X_2 = 0, e in C). No violation. The test is sharp: with n-0.05 for n in the bound, 3,040 of the 45,770 fail.
- Claim (b), sentence by sentence, on 361,371 discretized densities: no failure within the discretization error.
- Step 1, one example with m up to 10^12: error 0.5 m^(-1/2) as claimed, (3) holds. Core of a cap: 6,067 points, no mismatch.
