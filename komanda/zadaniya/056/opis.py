import re,sys,os,collections
KORNI=["logika","komanda/chernoviki/logika"]
RAS=(".md",".py",".html",".cjs",".pl",".fs",".json",".txt")
PAT=re.compile(r"(?<![\w.])(А\.[0-9]+|[БВГДЕП]\.[0-9]+|п\. ?[0-9]+(?:[–-][0-9]+)?|пункт[а-я]* [0-9]+|шаг[а-я]* [А-ЯЁ](?![\w]))")
LINK=re.compile(r"\[([^\]]*)\]\(([^)]*)\)")
def chast(put,stroka,tok,pos):
    for m in LINK.finditer(stroka):
        if m.start()<=pos<m.end():
            t=m.group(2)
            if "chast-2" in t: return "ч2"
            if t and not t.startswith("#"): return "ч1"
    if "chast-2-trit" in put: return "ч2"
    if re.search(r"ч\. ?1|част[иьею] 1|ч1",stroka): return "ч1?"
    if re.search(r"ч\. ?2|част[иьею] 2|ч2",stroka): return "ч2?"
    if "chast-1-bit" in put: return "ч1"
    return "?"
def vid(put):
    if "/stranicy/" in put: return "страница (сборка)"
    if "chast-1-bit" in put or "chast-2-trit" in put or put.endswith("dejstvuyushchie-lica.md") or put.endswith("zaklyuchenie.md"): return "книга"
    if "/proverka" in put or put.endswith(".py"): return "код/проверка"
    if "chernoviki" in put: return "черновик/история"
    return "прочее logika/"
rows=[]
for k in KORNI:
    for d,_,fs in os.walk(k):
        for f in sorted(fs):
            if not f.endswith(RAS): continue
            p=os.path.join(d,f)
            for i,s in enumerate(open(p,encoding="utf-8",errors="replace"),1):
                for m in PAT.finditer(s):
                    rows.append((p,i,m.group(1),chast(p,s,m.group(1),m.start()),vid(p)))
w=sys.stdout
w.write("| файл | строка | старый номер | часть | вид |\n|---|---|---|---|---|\n")
for r in rows: w.write("| %s | %d | %s | %s | %s |\n"%r)
c=collections.Counter((r[4],r[3],re.sub(r"[0-9].*","N",r[2])) for r in rows)
sys.stderr.write("всего %d\n"%len(rows))
for k,v in sorted(c.items()): sys.stderr.write("%s %d\n"%(k,v))
