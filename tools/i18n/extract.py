import re,sys,json
from html.parser import HTMLParser
CYR=re.compile('[А-Яа-яЁё]')
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=False); s.out=[]; s.stack=[]
    def handle_starttag(s,t,a):
        s.stack.append(t)
        for k,v in a:
            if v and k in('alt','aria-label','content','title','placeholder','data-title') and CYR.search(v): s.out.append(v)
    def handle_endtag(s,t):
        if s.stack and s.stack[-1]==t: s.stack.pop()
    def handle_data(s,d):
        if not CYR.search(d): return
        if s.stack and s.stack[-1] in('script','style'):
            for m in re.finditer(r"(['\"`])((?:(?!\1).)*?[А-Яа-яЁё](?:(?!\1).)*?)\1",d): s.out.append(m.group(2))
        else: s.out.append(d.strip())
s=open(sys.argv[1],encoding='utf-8').read()
p=P();p.feed(s)
u=[];seen=set()
for x in p.out:
    x=x.strip()
    if x and x not in seen: seen.add(x);u.append(x)
json.dump(u,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(u), sum(len(x) for x in u))
