Curated by Paata Ivanisvili

# Hints for level 2 (open only if level 1 fails; note the time)

1. Let p = Bh, where B is the monic polynomial with N = n+q of the zeros of p in the disc. Newton's interpolation formula shows that h(w) is the divided difference of p at these N zeros and w. By the Hermite–Genocchi formula it is an average of the N-th derivative of p.
2. Q(D)p = 0 allows one to express h(w) by p(0), p′(0), …, p^{(n−1)}(0). Estimate the coefficients by Cauchy's formula on a circle |ζ| = M in the plane of the frequencies, and the derivatives p^{(k)}(0) by Cauchy's formula on a circle |z| = ρ in the plane of the zeros. The aim is max_{|w|=ρ}|h| ≤ S·max_{|z|=ρ}|h| with S < 1.
3. Centre the frequencies and the zeros at their means. The product Mρ has to be a small constant times n. How must M and ρ be chosen so that Q(ζ)/ζⁿ on |ζ| = M and B(z)/z^N on |z| = ρ are both of size e^{O(r)}?
