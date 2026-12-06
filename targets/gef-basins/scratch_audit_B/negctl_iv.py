"""Negative controls for ivcheck.py: each line must print EXPECTED (the check is supposed to FAIL)."""
import io
import contextlib
from mpmath import iv
import ivcheck as K


def expect_fail(name, thunk):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try:
            r = thunk()
        except (ValueError, ZeroDivisionError) as e:
            r = False
    print("%-62s %s" % (name, "EXPECTED (fails)" if not r else "UNEXPECTED PASS"))
    return not r


MDm = K.IVModel(K.gD, 2)
MBm = K.IVModel(K.gB, 2.5)
DX, YS, DY = 0.01, 0.26777, 0.02
ok = True
ok &= expect_fail("D: top side of Q+ with flipped sign (U_y<0)",
                  lambda: K.cover_seg(lambda z: MDm.grad(z)[1] < 0, complex(-DX, YS + DY), complex(DX, YS + DY), maxdepth=10))
ok &= expect_fail("D: Re w<-1 on a box around the zero 1.432",
                  lambda: K.cover_box(lambda z: MDm.fq(z)[4].real < -1, 1.40, 1.46, -0.03, 0.03, maxdepth=6))
ok &= expect_fail("D: Rouche |g|>eps on a circle through the zero sqrt(2.05)",
                  lambda: K.cover_circ(lambda z, e: abs(K.gD(z)[0]) > K.E, complex(1.43, 0), 2.05 ** 0.5 - 1.43, maxdepth=8))
ok &= expect_fail("D: grad != 0 on a cell containing the saddle s_+",
                  lambda: K.cover_box(lambda z: K.nonzero_grad(MDm, z), -0.005, 0.005, 0.262, 0.272, maxdepth=8))
ok &= expect_fail("D: segment L shifted onto the saddle (x=0)",
                  lambda: K.cover_seg(lambda z: MDm.grad(z)[0] < 0, complex(0, -0.28777), complex(0, 0.28777), maxdepth=10))
ok &= expect_fail("D: evaluation outside Cauchy disk (|z|>=2) raises",
                  lambda: K.cover_box(lambda z: MDm.fq(z)[4].real < -1, 1.9, 2.1, -0.1, 0.1, maxdepth=2))
ok &= expect_fail("B: |w|<1 on the saddle box",
                  lambda: K.cover_box(lambda z: abs(MBm.fq(z)[4]) < 1, -0.67, -0.57, -0.05, 0.05, maxdepth=6))
ok &= expect_fail("B: max circle with outward instead of inward gradient",
                  lambda: K.cover_circ(lambda z, e: K.flux(MBm, z, e, +1), complex(1.61803, 0), 0.4, maxdepth=6))
ok &= expect_fail("B: grad != 0 on a cell containing the maximum",
                  lambda: K.cover_box(lambda z: K.nonzero_grad(MBm, z), 1.61, 1.63, -0.01, 0.01, maxdepth=8))
ok &= expect_fail("B: |w|<1 on a box containing the zero 0",
                  lambda: K.cover_box(lambda z: abs(MBm.fq(z)[4]) < 1, -0.05, 0.05, -0.05, 0.05, maxdepth=4))

# enlarged perturbation: eps = 0.05 must break the saddle-box side condition of D somewhere
K.E = iv.mpf('0.05').b
K.I0 = iv.mpc(iv.mpf([-K.E, K.E]), iv.mpf([-K.E, K.E]))
K.I2 = iv.mpc(iv.mpf([-2 * K.E, 2 * K.E]), iv.mpf([-2 * K.E, 2 * K.E]))
ok &= expect_fail("D: Q+ Re w<-1 with eps=0.05",
                  lambda: K.cover_box(lambda z: MDm.fq(z)[4].real < -1, -DX, DX, YS - DY, YS + DY, maxdepth=8))
print("ALL NEGATIVE CONTROLS BEHAVE AS EXPECTED" if ok else "SOME NEGATIVE CONTROL UNEXPECTEDLY PASSED")
