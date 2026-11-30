import re,json,sys,html
src,mp,dst=sys.argv[1:4]
s=open(src,encoding='utf-8').read()
M=json.load(open(mp,encoding='utf-8'))
s=s.replace('&#x27;',"'").replace('V&amp;A','V&A')
import os
spf=mp.replace('_en.json','_special.json')
if os.path.exists(spf):
    for k,v in json.load(open(spf,encoding='utf-8')).items(): s=s.replace(k,v)
for ru in sorted(M,key=len,reverse=True):
    en=M[ru]
    e=re.escape(ru)
    s=re.sub(r'(>\s*)'+e+r'(\s*<)',lambda m:m.group(1)+en+m.group(2),s)
    s=s.replace('="'+ru+'"','="'+en.replace('"','&quot;')+'"')
    s=s.replace('"'+ru+'"','"'+en.replace('"','\\"')+'"')
    s=s.replace("'"+ru+"'","'"+en.replace("'","\\'")+"'")
def _eur(m):
    n=m.group(2); n=n[:-3]+','+n[-3:] if len(n)==4 else n
    return m.group(1)+'€'+n
s=re.sub(r'(~?)(?<![\d€])(\d{2,4}) €',_eur,s).replace('€2300','€2,300')
s=s.replace('<html lang="ru">','<html lang="en">')
s=re.sub(r'(?<![\w/.])assets/','../assets/',s)
B='https://thecrew-trips.github.io/'
for slug in ['cape-town','turkey']:
    s=s.replace(B+slug+'/"',B+slug+'/en/"')
s=s.replace('href="'+B+'"','href="'+B+'en/"').replace('content="'+B+'"','content="'+B+'en/"')
# language switch: RU -> ../ , EN current
s=s.replace('<a href="en/" hreflang="en">EN</a>','<a href="../" hreflang="ru" lang="ru">RU</a>').replace('<a aria-current="page">RU</a>','')
s=s.replace('<span class="lang">','<span class="lang">',1)
s=re.sub(r'(<span class="lang">)(.*?)(</span>)',lambda m:m.group(1)+m.group(2)+'<a aria-current="page">EN</a>'+m.group(3),s,count=1,flags=re.S)
s=s.replace('<link rel="alternate" hreflang="en" href="en/">','')
left=sorted(set(re.findall(r'[^<>"\']{0,40}[А-Яа-яЁё][^<>"\']{0,40}',re.sub(r'<style.*?</style>','',s,flags=re.S))))
open(dst,'w',encoding='utf-8').write(s)
print('cyrillic left:',len(left))
for l in left[:30]: print('  ',l.strip())
