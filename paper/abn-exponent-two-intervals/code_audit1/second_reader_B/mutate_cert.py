# Curated by Paata Ivanisvili
# Controls for cert_FI.py: mutated copies must fail (or show how much room there is).
import re,sys,io,contextlib
src=open('cert_FI.py').read()
def run(name,*subs):
    s=src
    for a,b in subs:
        assert s.count(a)>=1,(a,s.count(a)); s=s.replace(a,b)
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        try: exec(compile(s,name,'exec'),{'__name__':'__main__'})
        except Exception as e: print('EXC',repr(e))
    out=buf.getvalue().strip().splitlines()
    print(name,'->',out[-1],'|',' ; '.join(o for o in out[:-1] if 'part' in o or 'fail' in o)[:330])
run('original')
for f in ('1.02','1.05','1.1','1.2'):
    run('n1 (part A) times '+f,('N=(1+2*K1)*(1+T1).sqrt()/(4*(1+K1))','N=arb("%s")*(1+2*K1)*(1+T1).sqrt()/(4*(1+K1))'%f))
for f in ('1.005','1.01','1.02','1.05'):
    run('n (part B) times '+f,('return mn(n1,best)','return arb("%s")*mn(n1,best)'%f))
for f in ('0.995','0.99','0.98','0.95'):
    run('H (part B) times '+f,('h=pi/4*beta_lo(q0,q1)','h=arb("%s")*pi/4*beta_lo(q0,q1)'%f))
run('beta=1-q/2 replaced by 1 in part 0',('(1-Q(q0)/2)*quo','quo'))
run('beta=1-q/3 in part 0',('(1-Q(q0)/2)*quo','(1-Q(q0)/3)*quo'))
run('D=0.03 -> 0.01 on (30,1000)',("(30.,1000.,'0.03')","(30.,1000.,'0.01')"))
run('D=0.03 -> 0.1 on (30,1000)',("(30.,1000.,'0.03')","(30.,1000.,'0.1')"))
run('range to tau=4000 with 0.03',("(30.,1000.,'0.03')","(30.,4000.,'0.03')"))
run('n2 not used',('return mn(n1,best)','return n1'))
