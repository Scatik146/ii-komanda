# vynut: встроенные <script> страниц урока — во временные .js (html-<страница>.js), отступ снят
import re,sys,textwrap
from pathlib import Path
src,dst=Path(sys.argv[1]),Path(sys.argv[2])
for f in sorted(src.glob('*.html')):
  t=f.read_text(encoding='utf-8')
  b=re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>',t,re.S)
  kod='\n'.join(textwrap.dedent(x) for x in b if x.strip())
  if kod.strip(): (dst/('html-'+f.stem+'.js')).write_text(kod,encoding='utf-8'); print(dst/('html-'+f.stem+'.js'))
