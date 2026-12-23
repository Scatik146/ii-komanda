import re, io, random, itertools, time, contextlib
H="import re\ns = open('24.txt').read()\n"
M="print(max(len(x) for x in r))"
AFT="r = re.findall(r'(?<=%s).', s)\nc = max(sorted(set(r)), key=r.count)\nprint(c, r.count(c), sep='')"
CODE={
5:"r = re.findall(r'[BC]+', s)\n"+M,
2:"r = re.findall(r'[ABDE]+', s)\n"+M,
4:"r = re.findall(r'X*Y*Z*', s)\n"+M,
8:"r = re.findall(r'(?:Z[XY])+', s)\nprint(max(len(x) for x in r) // 2)",
7:"r = re.findall(r'(?:[BC][BC]A)+', s)\n"+M,
3:"r = re.findall(r'\\d*[13579](?!\\d)', s)\nprint(min(int(x) for x in r))",
10:"r = re.findall(r'(?<!\\d)[13579]+(?!\\d)', s)\nprint(max(int(x) for x in r))",
1:AFT%'X',9:AFT%'A',
6:"r = re.findall(r'(?=(.)(.).\\2\\1)', s)\nprint(len(r))",
12:"r = re.findall(r'(?=((?:(.)\\2\\2)+))', s)\nprint(max(len(x[0]) for x in r))",
13:"r = re.findall(r'D(?:[ACF]*(?:O[ACF]*){0,2}D)*', s)\n"+M,
11:"r = re.sub(r'(.)(?=\\1)', r'\\1\\n', s).split('\\n')\n"+M,
14:"r = re.sub(r'(?<=X)I(?=X)', 'I I', s).split()\n"+M,
}
def run(n,s):
    o=io.StringIO()
    with contextlib.redirect_stdout(o): exec(H+CODE[n],{'open':lambda *_:io.StringIO(s)})
    return o.getvalue().strip()
def subs(s): return (s[i:j] for i in range(len(s)) for j in range(i+1,len(s)+1))
def mx(ok,d=1): return lambda s: str(max((len(t) for t in subs(s) if ok(t)),default=-d)//d) 
def after(ch):
    def f(s):
        c={}
        for a,b in zip(s,s[1:]):
            if a==ch:c[b]=c.get(b,0)+1
        if not c:return None
        k=min(c,key=lambda x:(-c[x],x)); return k+str(c[k])
    return f
def nums(s): return ''.join(x if x.isdigit() else ' ' for x in s).split()
def pick(f,cond): 
    def g(s):
        v=[int(x) for x in nums(s) if cond(x)]
        return str(f(v)) if v else None
    return g
def d13(t):
    if t[0]!='D' or t[-1]!='D':return False
    return all(p.count('O')<=2 for p in t.split('D'))
BR={5:('ABC',mx(lambda t:'A' not in t)),2:('ABCDEF',mx(lambda t:not set(t)&set('CF'))),
4:('XYZ',mx(lambda t:list(t)==sorted(t))),
8:('XYZ',mx(lambda t:len(t)%2==0 and all(t[i:i+2] in('ZX','ZY') for i in range(0,len(t),2)),2)),
7:('ABC',mx(lambda t:len(t)%3==0 and all((c=='A')==(i%3==2) for i,c in enumerate(t)))),
3:('0123AB',pick(min,lambda x:int(x)%2)),10:('0123AB',pick(max,lambda x:set(x)<=set('13579'))),
1:('XBD',after('X')),9:('ABD',after('A')),
6:('ABC',lambda s:str(sum(s[i:i+5]==s[i:i+5][::-1] for i in range(len(s)-4)))),
12:('AB',mx(lambda t:len(t)%3==0 and all(len(set(t[i:i+3]))==1 for i in range(0,len(t),3)))),
13:('ACDO',mx(d13)),11:('AB',mx(lambda t:all(a!=b for a,b in zip(t,t[1:])))),14:('IVX',mx(lambda t:'XIX' not in t))}
if __name__=='__main__':
    random.seed(24)
    for n in sorted(CODE):
        al,f=BR[n];k=0
        while k<4000:
            s=''.join(random.choice(al) for _ in range(random.randint(1,16)));w=f(s)
            if w is None or w in('-1',):continue
            g=run(n,s) ; assert g==w,(n,s,g,w); k+=1
        big=''.join(random.choices(al,k=10**6));t=time.time();run(n,big)
        print(n,'совпало',k,'из 4000; 10^6 символов:',round(time.time()-t,2),'с')
