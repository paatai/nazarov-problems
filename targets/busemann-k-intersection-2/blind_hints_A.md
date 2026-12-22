Curated by Paata Ivanisvili

# Hints (level 2) for `busemann-k-intersection-2`: main steps only, no proofs. Read `blind_statements_A.md` first.

1. **Fourier side.** Work with W = (f_[k])^, not with f. W is homogeneous of degree -k, and its superlevel sets {|W| > t} are dilates of one star-shaped set.
2. **A nonlocal quadratic form.** For a star body M consider the kernel v(zeta) = ||zeta||_M^{-(n+beta)} and iint |W(xi)-W(eta)|^2 v(xi-eta). With 2k + beta = n this form is invariant
   under dilations, so it is infinite; use its value "per logarithmic scale", int_S int |W(theta)-W(eta)|^2 v(theta-eta) deta dtheta. By Plancherel this is a constant times
   int_S f^2 psi, psi(x) = int (1-cos(2 pi x.zeta)) v(zeta) dzeta, and psi(x) is a constant times int_M |x.y|^beta dy. (Parseval's formula on the sphere, with degrees -k and -(n-k).)
3. **Rearrangement.** Apply the Riesz inequality to both W and the kernel v (all superlevel sets of v are dilates of M). For homogeneous functions the layer-cake formula for
   |a-b|^2 = 2 int_{s<t} (1_{a>t}1_{b<=s} + 1_{b>t}1_{a<=s}) gives an exact formula per logarithmic scale; no truncation error appears. Burchard's theorem gives the equality case.
4. **Choice of M.** After step 3 you have a lower bound for int_M G_f in terms of |{|W|>1}| and |M|. Optimize over M: take M = {G_f <= 1}.
5. **beta = 2:** let beta -> 2-, or use the local form int |A grad W|^2.
6. **C5:** use Theorem 2 of `paper/busemann-k-intersection` (several bodies) with three bodies and exponents (k,k,1); choose the third body so that the left side becomes a volume.
