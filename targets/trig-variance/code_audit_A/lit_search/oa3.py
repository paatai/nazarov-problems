import urllib.request, urllib.parse, json, time, re, os
def get(url):
    for a in range(5):
        try:
            return json.loads(urllib.request.urlopen(url,timeout=60).read().decode())
        except Exception as e:
            print('ERR',e); time.sleep(8*(a+1))
    return None
seeds={'NS16':'W2964120864','BMM25':'W4407379190','Roz':'W2342017978','NS09':'W2082444183','BMR20':'W2900881716'}
allw={}
for k,wid in seeds.items():
    cursor='*'; n=0
    while cursor:
        d=get('https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':'cites:'+wid,'per-page':100,'cursor':cursor,'select':'id,display_name,publication_year,doi','mailto':'audit@example.org'}))
        if d is None: print('FAILED',k); break
        for w in d['results']:
            allw.setdefault(w['id'],[w['display_name'],w.get('publication_year'),w.get('doi'),set()])[3].add(k); n+=1
        cursor=d['meta'].get('next_cursor')
        if not d['results']: break
        time.sleep(2)
    print(k,'citing works:',n)
    time.sleep(3)
pat=re.compile(r'varian|fluctuat|concentrat|torus|tori\b|trigonometric|periodic|central limit|CLT|second moment|number of (nodal|connected)|components|Betti',re.I)
sel=[(v[1],v[0],v[2],sorted(v[3])) for k,v in allw.items() if pat.search(v[0] or '')]
sel.sort(key=lambda x:(x[0] or 0))
print('total distinct citing',len(allw),'keyword-selected',len(sel))
for s in sel: print(s[0],'|',s[1],'|',s[2],'|',','.join(s[3]))
json.dump({k:[v[0],v[1],v[2],sorted(v[3])] for k,v in allw.items()},open('oa_citing.json','w'))
