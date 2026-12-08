"""Re-run Parts B-D with different parameters (robustness of the certificate; not needed for the proof)."""
import cert_tubes as T
T.OUT.clear()
ok = True
ok &= T.cert_maxdisk('m', 2.7868700578102015, 0.03)
ok &= T.cert_maxdisk('v', 5.0551603342778373, 0.03)
ok &= T.cert_maxdisk('u', 8.0928925915121841 + 1.9832333245825802j, 0.02)
ok &= T.cert_saddle('s1', 5.2940194067993511 + 0.65976417117929786j, 0.008, 0.4)
ok &= T.cert_saddle('s3', 6.15809436416703 + 0.78568649622118214j, 0.015, 0.4)
ok &= T.cert_saddle('s5', 6.972121046665877 + 0j, 0.015, 0.4)
for nm, sad, side, dest in (('s1+1', 's1', 1, 'm'), ('s1-1', 's1', -1, 'v'), ('s3+1', 's3', 1, 'u'), ('s3-1', 's3', -1, 'm'), ('s5-1', 's5', -1, 'u')):
    ok &= T.build_and_cert_chain(nm, sad, side, dest, hq=0.001, dmin=0.001, eps=1.2, tq=0.03, nrot=30)
T.log('ROBUSTNESS RUN: %s' % ('PASS' if ok else 'FAIL'))
open('robust_check_output.txt', 'w').write('\n'.join(T.OUT) + '\n')
