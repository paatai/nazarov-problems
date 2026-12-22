# Driver for zmc.c (one process at a time, nice -n 10).  Compile first:  gcc -O3 -march=native -ffast-math -o zmc zmc.c -lm
# Output lines are appended to zmc_runs.txt ; evaluation: python3 zmc_compare.py zmc_runs.txt
import subprocess, math
from constants_check import q_of
out = open('zmc_runs.txt', 'a')
def run(r, m, seed=1, burn=250, meas=400, burnF=800, measF=6000, nodes=5):
    p = m/r**2; mode = 1 if m > r*r else -1
    q = float(q_of(p)); top = max(m, q*r*r) if mode < 0 else m           # outer edge of the forbidden region
    N = int(math.ceil(top + 5*math.sqrt(top) + 10))                      # degree of the truncation
    t0 = math.sqrt(m) if m > 0 else 0.4*r                                # start where the constraint is typical
    ts = [t0 + (r-t0)*(i/nodes)**0.8 for i in range(1, nodes+1)]; ts[-1] = r
    cmd = ['nice', '-n', '10', './zmc', str(m), str(mode), str(N), str(seed), str(burn), str(meas), str(burnF), str(measF)] + ['%.6f' % t for t in ts]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True)
    for line in p.stdout: out.write(line); out.flush()
    p.wait()
if __name__ == '__main__':
    for m in [150, 50, 130, 70, 120, 80, 200, 0]: run(10, m)
    for m in [460, 340, 500, 300]: run(20, m, measF=4000)
    for m in [72, 18, 0, 54]: run(6, m, measF=20000)
    for m in [32, 8, 0]: run(4, m, measF=40000)
    for m in [1050, 750, 990, 810]: run(30, m, burn=150, meas=150, burnF=500, measF=2500)
