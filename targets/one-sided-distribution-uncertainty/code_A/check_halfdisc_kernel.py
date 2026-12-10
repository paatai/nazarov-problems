# Check the harmonic measure of the upper half-disc {|w|<U, Im w>0} at w0 = i:
#   diameter density k_U(u) = (U^2-1)(U^2-u^2) / (pi (1+u^2)(U^4+u^2)),
#   arc density (w.r.t. tau, w = U e^{i tau}) = Y sin(tau) / (pi (cos^2 tau + Y^2)), Y = (U - 1/U)/2.
# Test: total mass 1, and reproduction of harmonic functions Re(w^k), Im(w^k), Re(log(w+2i)).
import mpmath as mp
mp.mp.dps = 30
def check(U):
    Y = (U - 1/U)/2
    kd = lambda u: (U**2-1)*(U**2-u**2)/(mp.pi*(1+u**2)*(U**4+u**2))
    ka = lambda t: Y*mp.sin(t)/(mp.pi*(mp.cos(t)**2+Y**2))
    tests = {
        'one': lambda w: mp.mpf(1),
        'Re w^3': lambda w: mp.re(w**3),
        'Im w^2': lambda w: mp.im(w**2),
        'log|w+2i|': lambda w: mp.log(abs(w+2j)),
        'Re 1/(w+3i)': lambda w: mp.re(1/(w+3j)),
    }
    for name, h in tests.items():
        val = mp.quad(lambda u: h(mp.mpc(u,0))*kd(u), [-U, -1, 0, 1, U]) + \
              mp.quad(lambda t: h(U*mp.expj(t))*ka(t), [0, mp.pi/2, mp.pi])
        print(f"U={U}: {name:12s} integral={mp.nstr(val,15)}  exact={mp.nstr(h(mp.mpc(0,1)),15)}")
for U in [2, 7.5]:
    check(mp.mpf(U))
