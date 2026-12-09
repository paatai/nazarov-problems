"""Cross-check of alpha(m) in Theorem F (eps=1/2) by direct mpmath quadrature
of (1/pi) * int_{|sin phi|>=s2, phi in (-pi,pi]} sin((j+1)phi) sin((l+1)phi) dphi."""
import mpmath as mp
mp.mp.dps = 40
phi0 = mp.acos(mp.mpf(1)/3)
s_star = (2*mp.sqrt(2)/3)/mp.mpf('1.5')
s1 = (1+s_star)/2
s2 = (1+s1)/2
p2 = mp.asin(s2)
for m in [2,3,4]:
    M = mp.matrix(m,m)
    for j in range(m):
        for l in range(m):
            f = lambda ph: mp.sin((j+1)*ph)*mp.sin((l+1)*ph)
            val = mp.quad(f,[p2, mp.pi/2, mp.pi-p2]) + mp.quad(f,[-mp.pi+p2, -mp.pi/2, -p2])
            M[j,l] = val/mp.pi
    ev = mp.eigsy(M)[0]
    print(f"m={m}: eigenvalues = {[mp.nstr(e,15) for e in ev]};  alpha = {mp.nstr(min(ev),15)}")
