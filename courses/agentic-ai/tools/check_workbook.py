#!/usr/bin/env python3
"""Word-for-word audit of an interactive workbook page against the AIM PDF workbook.
usage: check_workbook.py <workbook.pdf> <module.html> <first_page> <last_page> [expected_fields]
Conventions in the HTML: <span class="pg" data-pg="N"> marks the start of PDF page N;
anything inside an element carrying data-x is an interactive extra and is ignored."""
import sys,re,subprocess,collections,difflib
from html.parser import HTMLParser
pdf,page,first,last=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
expected=int(sys.argv[5]) if len(sys.argv)>5 else None
# approved differences: words in the PDF deliberately not carried (per page)
ALLOW_MISSING={5:"Module 1: Agentic AI",17:"Module 2: Agentic AI risk",23:"Module 3: Decision boundaries",30:"Module 4: Tasks and decisions",37:"Module 5: Mapping workflows",46:"Module 6: Interventions",51:"Module 7: Governance",56:"Module 8: Pilots to workflows"}   # module heading follows the video/hub title (Rupert, 2 Dec 2026)
VOID={'br','img','input','source','track','meta','link','hr'}
def norm(t):
    t=t.replace('ﬁ','fi').replace('ﬂ','fl').replace(' ',' ').replace('•',' ')
    return t
def words(t):
    # split after an in-word hyphen so a line-break hyphen in the PDF compares equal to the same word unbroken
    return [w for tok in re.findall(r"\S+",norm(t)) for w in re.split(r'(?<=[A-Za-z]-)(?=[A-Za-z])',tok)]
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.stack=[]; s.inmain=0; s.skip=0; s.pg=None; s.out=collections.defaultdict(list); s.fields=[]
    def handle_starttag(s,tag,attrs):
        a=dict(attrs)
        if tag=='main': s.inmain=1
        if s.inmain and 'data-capture' in a and not s.skip and 'data-x' not in a and re.match(r'p\d\d\.f',a['data-capture']): s.fields.append(a['data-capture'])
        if tag in VOID: return
        x = s.skip or ('data-x' in a) or tag in('script','style','select')
        ispg = (tag=='span' and 'data-pg' in a)
        if ispg and not s.skip: s.pg=int(a['data-pg'])
        s.stack.append((tag,s.skip)); s.skip = 1 if (x or ispg) else 0
    def handle_endtag(s,tag):
        if tag in VOID: return
        if tag=='main': s.inmain=0
        while s.stack:
            t,prev=s.stack.pop(); s.skip=prev
            if t==tag: break
    def handle_data(s,d):
        if s.inmain and not s.skip and s.pg is not None: s.out[s.pg]+=words(d)
p=P(); p.feed(open(page,encoding='utf-8').read())
ok=True; tot=0
for n in range(first,last+1):
    raw=subprocess.run(['pdftotext','-f',str(n),'-l',str(n),pdf,'-'],capture_output=True,text=True).stdout
    raw=re.sub(r'\n\s*%d \| Designing workflows for agentic AI workbook\s*'%n,'\n',raw)
    lay=subprocess.run(['pdftotext','-layout','-f',str(n),'-l',str(n),pdf,'-'],capture_output=True,text=True).stdout
    lay=re.sub(r'\n\s*%d \| Designing workflows for agentic AI workbook\s*'%n,'\n',lay)
    pw=words(lay); hw=p.out.get(n,[])   # word count check uses layout text (keeps line-break hyphens)
    allow=collections.Counter(words(ALLOW_MISSING.get(n,'')))
    cp,ch=collections.Counter(pw),collections.Counter(hw)
    missing=(cp-ch)-allow; added=ch-cp
    sim=difflib.SequenceMatcher(None,words(raw),hw,autojunk=False).ratio()
    tot+=len(pw)
    status='OK ' if not missing and not added else 'DIFF'
    if status!='OK ': ok=False
    print(f"p{n:>2}  {status}  pdf words {len(pw):>4}  html words {len(hw):>4}  order match {sim:.3f}"+(f"  (approved omission: {ALLOW_MISSING[n]!r})" if n in ALLOW_MISSING else ''))
    if missing: print('      missing from HTML:',dict(missing))
    if added:   print('      added in HTML:    ',dict(added))
print(f"total PDF words checked: {tot}")
fc=collections.Counter(int(k[1:3]) for k in p.fields if re.match(r'p\d\d\.f',k))
dup=[k for k,c in collections.Counter(p.fields).items() if c>1]
print('answer fields:',len(p.fields),'by page',dict(sorted(fc.items())),'duplicates',dup)
if expected is not None and (len(p.fields)!=expected or dup): ok=False; print('FIELD COUNT MISMATCH, expected',expected)
print('RESULT:', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
