import re, sys, collections as C
p = sys.argv[1]
rows=[]
for i,s in enumerate(open(p,encoding='utf-8'),1):
    s=s.rstrip('\n')
    if not s.startswith('| ') or s.startswith('| когда') or s.startswith('|---'): continue
    k=[c.strip() for c in re.split(r'(?<!\\)\|', s)[1:]]
    if k and k[-1]=='': k=k[:-1]
    n=len(k)
    sign=None
    if n>=5: sign_src=k[4]
    else: sign_src=None
    def first(c):
        m=re.match(r'\**\s*([+!?−=-])', c or '')
        return m.group(1).replace('-','−') if m else None
    if n>=5: sign=first(k[4])
    if not sign and n>=2: sign=first(k[1])
    if not sign and n>=4: sign=first(k[3])
    signs=set(re.findall(r'(?:^|[\s(;/])([+!?])(?=[\s;/)]|$)', k[-1] if n>=5 else ''))
    if n>=5: rtext=k[2]
    elif n==4: rtext=k[2]
    else: rtext=' '.join(k[1:])
    rules=sorted(set(x.replace('ОЧ-','К') for x in re.findall(r'(?:Л|К|ОЧ-)\d+', rtext)))
    d=re.match(r'(\d\d\.\d\d)', k[0]); d=d.group(1) if d else '?'
    mom=(k[1] if n>=4 else k[1][:60])
    rows.append(dict(line=i,n=n,date=d,sign=sign or '0',rules=rules,mom=mom,all=s))
print('строк', len(rows), 'по числу ячеек', C.Counter(r['n'] for r in rows))
print('знаки', C.Counter(r['sign'] for r in rows))
mons=['11','12']
byd=C.defaultdict(C.Counter)
for r in rows: byd[r['date']][r['sign']]+=1
for d in sorted(byd,key=lambda x:(x[3:],x[:2])): print(d, dict(byd[d]))
if len(sys.argv)>2:
    old=set(l.rstrip('\n') for l in open(sys.argv[2],encoding='utf-8'))
    new=[r for r in rows if r['all'] not in old]
    print('\nНОВЫХ', len(new), C.Counter(r['sign'] for r in new), 'ячеек', C.Counter(r['n'] for r in new))
    rc=C.defaultdict(C.Counter)
    for r in new:
        for x in r['rules'] or ['без метки']: rc[x][r['sign']]+=1
    for x,c in sorted(rc.items(), key=lambda t:-sum(t[1].values())): print(f'  {x}: {dict(c)}')
    print('\nвсе новые «!» и «?»:')
    for r in new:
        if r['sign'] in '!?0': print(r['line'], r['date'], r['sign'], ','.join(r['rules']), '|', r['mom'][:110])
    import json; json.dump([{k:v for k,v in r.items()} for r in new], open('/tmp/new.json','w'),ensure_ascii=False)
