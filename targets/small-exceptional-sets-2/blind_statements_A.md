Curated by Paata Ivanisvili

# N234 (second attack), power rate for small exceptional sets in Turán's lemma: Setting and Claims (for a blind reconstruction)

## Setting
I = [0,1]; |·| is Lebesgue measure on the line. For n ≥ 1 an *n-term sum* is a function f(t) = Σ_{k≤n} c_k e^{iω_k t} with arbitrary real frequencies ω_k (no condition on their size or on their gaps) and complex coefficients c_k. G always is a measurable subset of I. For 0 < x < 1 let B_∞(x) be the upper limit, as n → ∞, of
 (1/n) log sup{ sup_I|f| / sup_{I∖G}|f| : f an n-term sum, f ≢ 0, |G| ≤ x }.

*Quoted theorems that may be used.*
**(N)** (F. Nazarov 1993, Theorem 1.5) There is an absolute constant A ≥ 2 such that for every m-term sum p, every interval J and every measurable E ⊂ J with |E| > 0: sup_J|p| ≤ (A|J|/|E|)^{m−1} sup_E|p|.
**(H)** (G. Halász 1983, Theorem 1) For f(x) = Σ_{j≤n} b_j e^{λ_j x} with Re λ_j ≥ 0 and 0 < a ≤ 1: |f(0)| ≤ 30 n² e^{6n√a} max_{[a,a+1]}|f|.
**(B)** (local inequality of problem N133) There is an absolute constant C such that for every m-term sum p, every bounded interval J, the concentric interval J' of length |J|/5, and every measurable S ⊂ J with |S| ≤ v|J|, 0 < v ≤ 1/100: sup_{J'}|p| ≤ exp{C(mv+1) log^{17}(em)} sup_{J∖S}|p|.
**(R)** (linear Remez lemma of problem N133) There is an absolute constant C with the following property. Let p be an m-term sum, J a bounded interval, 0 < κ ≤ 1/4, 0 < w ≤ κ|J|/8, V ⊂ J, J∖V a non-empty finite union of closed intervals of length ≥ w, |p| ≤ 1 on J∖V, |V+[−w,w]| ≤ v|J|, Y = log(|J|/w). Then log|p(t)| ≤ C(1 + mvY/κ)Y + C log(em) for all t ∈ J with dist(t,∂J) ≥ κ|J|.

## Claims
**Theorem P.** There are absolute constants c > 0 and C ≥ 1 such that for all β ∈ (0,1/2], all n ≥ Cβ^{−8}, all n-term sums f and all measurable G ⊂ I with |G| ≤ c β^{21} log^{−14}(e/β):
 sup_I|f| ≤ e^{5βn} sup_{I∖G}|f|.

**Corollary P.** There is an absolute constant C with B_∞(x) ≤ C x^{1/21} log^{2/3}(e/x) for 0 < x ≤ 1/2.

*Remark.* The powers 8, 21, 14 are not claimed to be optimal. A reconstruction with any other absolute powers (that is, B_∞(x) ≤ C x^c with some absolute c > 0) is a confirmation of the main point. For comparison: B_∞(x) ≥ 2√x is known, and the best upper bound before was C(log log(1/x))²/log(1/x).
