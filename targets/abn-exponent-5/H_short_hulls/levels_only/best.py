# Curated by Paata Ivanisvili. For every H the largest M (grid .01 or .005) for which verify_center proves the claim, with the best table available (lambda_table <= M/H).
import subprocess,glob,sys
tabs=sorted((float(open(f).readline().split()[1]),f) for f in glob.glob('tab_*.txt') if len(open(f).readlines())>50)
def center(M,H,h='.02'):
    t=[f for l,f in tabs if l<=M/H]
    if not t: return None
    o=subprocess.run(['./verify_center','%.4f'%M,'%.4f'%H,t[-1],h,'.5'],capture_output=True,text=True).stdout
    return ('PROVED' in o),t[-1],o
if __name__=='__main__':
    for a in sys.argv[1:]:
        H,M=map(float,a.split(',')); 
        for _ in range(12):
            r=center(M,H)
            if r is None: print('H=%.3f M=%.3f: no table'%(H,M)); break
            if r[0]: print('H=%.3f M=%.3f PROVED with %s |'%(H,M,r[1]),r[2].strip().split('\n')[-2].strip(),flush=True); break
            M-=.01
