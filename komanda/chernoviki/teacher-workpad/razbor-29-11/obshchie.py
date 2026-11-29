# obshchie: общие слова — имя · где · сколько копий и вариантов тела (слова берёт tools/slovar-iz-koda.py)
import sys,re,collections,importlib.util
spec=importlib.util.spec_from_file_location('s',sys.argv[1]); s=importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
koren,papki=sys.argv[2],sys.argv[3:]
slova=s.vse_slova(koren,papki)
po=collections.defaultdict(list)
for w in slova: po[w['imya']].append(w)
norm=lambda t:re.sub(r'\s+','',re.sub(r'//[^\n]*','',t))
red=[(len({w['papka'] for w in v}),k,v) for k,v in po.items() if len({w['fajl'] for w in v})>1]
red.sort(key=lambda x:(-x[0],-len(x[2]),x[1]))
print('всего слов',len(slova),'| имён',len(po),'| имён в 2+ файлах',len(red),'| из них в 2+ уроках',sum(1 for r in red if r[0]>1))
print('\n| слово | уроков | копий | вариантов тела | где (папка/файл) |\n|---|---|---|---|---|')
for n,k,v in red:
  print('| `%s` | %d | %d | %d | %s |'%(k,n,len(v),len({norm(w['telo']) for w in v}),', '.join(w['fajl'] for w in v)))
