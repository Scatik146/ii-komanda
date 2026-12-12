import re,sys,collections as C
rows=[]
for s in open(sys.argv[1],encoding='utf-8'):
    if not re.match(r'\|\s*\d{2}\.\d{2}',s): continue
    k=[y.strip() for y in re.split(r'(?<!\\)\|', s.strip().strip('|'))]
    m=re.search(r'[+−=?!]',k[4]); sign=m.group(0) if m else '0'
    d=k[0][:5]; dd=int(d[:2]); mm=int(d[3:5])
    rows.append((mm,dd,sign,' '.join(k[1:4]).lower()))
U=r'учител[ья] (спросил|нашёл|нашел|поймал|усомнил|сказал|не смог)|нашёл учитель|нашел учитель|поймал учитель|сказал учитель|учитель: «|учитель спросил|«проверила\?»|после вопроса учителя|«нет стрелок|«ничего не изменилось|не я\b|«не работают в реальности»|«опять сокращаешь|«прочитай текст'
S=r'\bсама\b|нашла сама|заметила|до отправки|до публикации|до коммита|при сверке нашла|тест упал|поймала на воротах|признала|по выводу'
E=r'алиса и glm|нашли алиса|экспертиз[аеуы] (054|до)'
def who(t):
    if re.search(U,t): return 'учитель'
    if re.search(E,t): return 'эксперты'
    if re.search(S,t): return 'сама'
    return 'не указано'
def per(mm,dd):
    if mm==11 and dd<=25: return '1) 23–25.11'
    if mm==11 or (mm==12 and dd<=1): return '2) 26.11–01.12'
    if dd<=7: return '3) 02–07.12'
    return '4) 08–12.12'
T=C.defaultdict(C.Counter); G=C.Counter()
for mm,dd,sg,t in rows:
    p=per(mm,dd)
    if sg=='!': T[p][who(t)]+=1
    if sg=='+' and ('ворот' in t or 'публикац' in t): G[p]+=1
for p in sorted(T): print(p, dict(T[p]), 'всего «!»', sum(T[p].values()), '| «+» на воротах', G[p])
