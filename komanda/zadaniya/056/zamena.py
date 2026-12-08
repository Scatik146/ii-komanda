# zamena.py — перенумерация по описи 056, вариант 1: каждая замена ровно один раз в своей строке, иначе стоп
import sys
K="logika/kniga/"
A=K+"chast-1-bit/A-osnova.md"; P=K+"chast-1-bit/P-dlya-lyubopytnyh.md"; L=K+"dejstvuyushchie-lica.md"
MESTO="<!-- 0.7–0.9: место для п. 6–8 плана (komanda/chernoviki/logika/start-A-novyj-shag.md); пока не написаны -->\n\n"
OPIS=[(A,1,"Шаг А. Основа","Шаг 0 и шаг А. Основа"),
 (A,5,"## 0. Логика","## 0.0. Логика"),(A,101,"## А.0. ","## 0.1. "),
 (A,129,"## 1. ","## 0.2. "),(A,155,"## 2. ","## 0.3. "),(A,190,"## 3. ","## 0.4. "),
 (A,206,"## 4. ","## 0.5. "),(A,264,"## 5. ","## 0.6. "),(A,518,"## А.1. ",MESTO+"## 0.10. "),
 (A,63,"в п. 5,","в п. 0.6,"),(A,145,"в А.0.","в 0.1."),(A,159,"в п. 4.","в п. 0.5."),
 (A,217,"из п. 2.","из п. 0.3."),(A,248,"из п. 2.","из п. 0.3."),(A,293,"в п. 8.","в п. 0.9."),
 (A,412,"помните п. 0?","помните п. 0.0?"),(A,434,"из п. 2.","из п. 0.3."),(A,444,"в п. 2.","в п. 0.3."),
 (A,512,"в п. 8.","в п. 0.9."),
 (P,11,"| А.0 |","| 0.1 |"),(P,17,"| А.0 |","| 0.1 |"),
 (P,102,"[А.0](A-osnova.html)","[0.1](A-osnova.html)"),(P,164,"[А.0](A-osnova.html)","[0.1](A-osnova.html)"),
 (P,294,"[А.0](A-osnova.html)","[0.1](A-osnova.html)"),
 (L,20,"| А.0, часть 2 |","| 0.1, часть 2 |"),(L,25,"| А.0, Д.1 |","| 0.1, Д.1 |"),
 (L,37,"| А.0, Е.3 |","| 0.1, Е.3 |"),(L,466,"в А.0 и Е.3","в 0.1 и Е.3"),
 ("logika/istoriya-binarnosti.md",27,"(А.0)","(0.1)"),
 (K+"proverka_primerov.py",8,"(А.1)","(0.10)"),(K+"proverka-drakon.md",74,"ступеням А.1","ступеням 0.10"),
 (K+"proverka_P.py",11,'"Г": "G-matematika.md"','"0": "A-osnova.md", "Г": "G-matematika.md"'),
 (K+"proverka_P.py",101,r'\[([А-Е]\.\d)\]',r'\[([0А-Е]\.\d+)\]')]
fajly={}
for f,n,old,new in OPIS:
    s=fajly.setdefault(f,open(f,encoding="utf-8").read().split("\n"))
    if s[n-1].count(old)!=1: sys.exit("СТОП: %s:%d — «%s» встречается %d раз"%(f,n,old,s[n-1].count(old)))
    s[n-1]=s[n-1].replace(old,new)
for f,s in fajly.items(): open(f,"w",encoding="utf-8").write("\n".join(s))
print("замен",len(OPIS),"файлов",len(fajly))
