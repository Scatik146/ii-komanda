import sys, math; sys.path.insert(0, '.')
from puti import *
P = 'АБВГДЕЖЗИКЛМНП'
S = {'А':'БГВ','Б':'ДГЖ','Г':'Ж','В':'ЕЖГ','Д':'З','Ж':'ЗИКЕД',
     'Е':'КИ','З':'Л','И':'ЛНМЗ','К':'МН','Л':'ПН','Н':'МП','М':'П'}
XY = {'А':(0,1),'Б':(1,0),'Г':(1,1),'В':(1,2),'Д':(2,0),'Ж':(2,1),'Е':(2,2),
      'З':(3,0),'И':(3,1),'К':(3,2),'Л':(4,0),'Н':(4,1),'М':(4,2),'П':(5,1)}
DUGI_DUGOJ = set()
D = [(a, b) for a in S for b in S[a]]
print('дуг', len(D), 'макс выход', max(len(v) for v in S.values()))
print('обычный', chisla(D,'А',P), 'перебор', perebor(D,'А','П'))
print('порядок', ''.join(chisla_poryadok(D,'А',P)))
for x in 'БВГДЕЖЗИКЛМН':
    d2 = bez_uzla(D, x); c = zacherknut_mimo(D, x)
    print(x, 'без', chisla(d2,'А',P.replace(x,''))['П'], perebor(d2,'А','П'),
          '| через', chisla(c,'А',P)['П'], perebor(D,'А',x)*perebor(D,x,'П'), 'зачёркнуто дуг', len(D)-len(c))
xy = {u:(50+c*130, 50+r*120) for u,(c,r) in XY.items()}
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 750 340" font-family="sans-serif">',
     '<defs><marker id="s" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="#335"/></marker></defs>']
for a, b in D:
    (x1,y1),(x2,y2) = xy[a], xy[b]; dx,dy = x2-x1,y2-y1; r = math.hypot(dx,dy)
    if (a, b) in DUGI_DUGOJ:  # дуга огибает чужой узел
        cx, cy = (x1+x2)/2, (y1+y2)/2 - 55
        o.append(f'<path d="M{x1+14:.0f},{y1-14:.0f} Q{cx:.0f},{cy:.0f} {x2-15:.0f},{y2-14:.0f}" fill="none" stroke="#335" stroke-width="1.6" marker-end="url(#s)"/>')
        continue
    o.append(f'<line x1="{x1+dx/r*20:.0f}" y1="{y1+dy/r*20:.0f}" x2="{x2-dx/r*21:.0f}" y2="{y2-dy/r*21:.0f}" stroke="#335" stroke-width="1.6" marker-end="url(#s)"/>')
for u,(x,y) in xy.items():
    o.append(f'<circle cx="{x}" cy="{y}" r="19" fill="#fff" stroke="#2e9a6b" stroke-width="2.5"/><text x="{x}" y="{y+6}" text-anchor="middle" font-size="18">{u}</text>')
o.append('</svg>'); open('set1.svg','w').write('\n'.join(o))
