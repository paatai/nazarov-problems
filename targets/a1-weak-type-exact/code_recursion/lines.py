# Curated by Paata Ivanisvili
"""Below the top: at non-contact points (H_t-h > tol) with a<b, is H_t affine in a (a-line), affine in b, or neither?  Also: sign of the mixed differences of h and H_t,
and: is p(a,b) nonincreasing in a and in b (contact sets {H_t=h} for a<b)?   usage: lines.py file.bin k1,k2,..."""
import sys; from rd import *
d = readgrid(sys.argv[1]); z, tk, h, Q, n, K = d['z'], d['tk'], d['h'], d['Q'], d['n'], d['K']; st = z[1]
H = np.memmap(sys.argv[1], float, 'r', offset=8+8+8*n+8*(K+1)+8*n*n, shape=(K+1, n, n)); m = int(2.3*Q/st); I = np.arange(1, m)
def cur(F, ax): return -(np.roll(F, -1, ax)-2*F+np.roll(F, 1, ax))/st**2
mix = lambda F: (F[1:m, 1:m]-F[:m-1, 1:m]-F[1:m, :m-1]+F[:m-1, :m-1])/st**2
M = mix(h); bad = np.argwhere(M < -1e-3)
print("mixed difference of h: min %.3f; below -0.001 in %d of %d cells%s" % (M.min(), len(bad), M.size, ", all with a and b >= %.2f (near the corner a=b=C(Q))" % z[bad.min()] if len(bad) else ""))
A, B = np.meshgrid(z[:m], z[:m], indexing='ij')
for k in [int(x) for x in sys.argv[2].split(',')]:
    F = np.array(H[k]); ca, cb = cur(F, 0)[:m, :m], cur(F, 1)[:m, :m]; nc = (F[:m, :m]-h[:m, :m] > 2e-4) & (B-A > 1.5*st) & (A > st)
    tol = 4e-3; r = dict(nonc=int(nc.sum()), affine_a=int((nc & (ca < tol)).sum()), only_b=int((nc & (ca >= tol) & (cb < tol)).sum()), neither=int((nc & (ca >= tol) & (cb >= tol)).sum()))
    w = np.argwhere(nc & (ca >= tol)); con = (F[:m, :m]-h[:m, :m] <= 2e-5) & (B >= A) & (A > 0)
    # contact set in {a<b}: is it an initial interval in a for every b, and how does its end alpha(b) vary with b
    al = [z[np.max(np.where(con[:j+1, j])[0])] if con[1:j+1, j].any() else 0 for j in range(2, m)]; holes = sum(int((~con[1:int(round(al[j-2]/st))+1, j]).sum()) for j in range(2, m))
    print("t=%.3f p=%.3f" % (tk[k], 1-tk[k]/Q), r, "min mixed %.4f" % mix(F).min(), "holes %d" % holes, "alpha(b) at b=%s: %s" % ([round(z[j], 2) for j in range(20, m, m//9)], [round(float(al[j-2]), 2) for j in range(20, m, m//9)]))
    if len(w): print("     examples (a,b) not affine in a:", [(round(z[i], 2), round(z[j], 2), round(ca[i, j], 4), round(cb[i, j], 4)) for i, j in w[::max(1, len(w)//5)][:5]])
