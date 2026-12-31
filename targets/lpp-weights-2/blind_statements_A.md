Curated by Paata Ivanisvili

# Statement to be proved or refuted (N211, laws with atoms and a continuous part)

**Setting** (as in `paper/lpp-weights/main.tex`, version 2). d ≥ 2, i.i.d. real weights (ω_z), z ∈ ℤ^d, with law ν; directed paths (steps e_1, …, e_d); Π_max^{(n)} = the directed paths with n sites from 0 of maximal weight, Π_max^{(x)} = the maximal directed paths from 0 to x ∈ ℤ_+^d; ‖x‖ = Σx_i; C_β = {x : x_i ≤ (1−β)‖x‖ for all i}.
- (T1): there is δ > 0 with P(|Π_max^{(n)}| ≤ 2^{δn}) ≤ e^{−δn} for all large n.
- (T2): for every β > 0 there is δ > 0 with P(|Π_max^{(x)}| ≤ 2^{δ‖x‖}) ≤ e^{−δ‖x‖} for all x ∈ C_β with ‖x‖ large.

**Known, may be used** (that paper; checked): for purely atomic, non-degenerate laws with E|ω_0| < ∞, each of (T1), (T2) holds if and only if E e^{tω_0^+} < ∞ for some t > 0. For ALL non-degenerate laws (atoms or not) with E e^{t_0ω_0^+} < ∞ for some t_0 > 0 and Eω_0^− < ∞:
- (M): for every β > 0 there is κ > 0 such that for x ∈ C_β, ‖x‖ large, except with probability e^{−κ‖x‖} every maximal path from 0 to x has at least κ‖x‖ turns;
- (M′): there is β > 0 such that, except with probability e^{−βn}, every path in Π_max^{(n)} ends in C_β.
Proposition B: if E|ω_0| < ∞ and E e^{tω_0^+} = ∞ for every t > 0, then (T1) fails, and the conclusion of (T2) fails for every β < 1−1/d (any law). The lemmas of Sections 2–6 of the paper may be used, but they are written there for purely atomic laws.

**Claim.** Purely atomic can be replaced by "has at least one atom": let ν be non-degenerate with E|ω_0| < ∞. Then each of (T1), (T2) holds **if and only if ν has an atom and E e^{tω_0^+} < ∞ for some t > 0**. (For example ν = ½δ_0+½Unif[1,2], Question 3 of the paper.)

**Task for the blind reader.** Prove or refute the claim, with complete arguments (level 1: from this page, the paper and the literature). The point is the "if" part when the atoms do not lie at or near the top of the support, and when ν has a continuous part.
