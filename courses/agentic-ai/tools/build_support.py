#!/usr/bin/env python3
"""Build the supporting pages (welcome, references, my-workbook) and assets/js/manifest.js
(the list of every answer field, read from the eight module pages). Run after build_page.py."""
import os,re,json,html
from html.parser import HTMLParser
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); E=html.escape
TITLES={1:'Understanding Agentic AI',2:'Understanding Agentic AI Risks',3:'Safe Deployment of AI',4:'Determining Tasks & Decisions',5:'Mapping End-to-End Workflows',6:'Intervention for Accountability',7:'Governance',8:'From Pilots to Workflows'}
DAYS={1:'Day one · 9.20 – 10.50',2:'Day one · 11.05 – 12.05',3:'Day one · 12.05 – 13.05',4:'Day one · 13.50 – 14.50',5:'Day one 15.05 – 17.00 · Day two 9.00 – 10.30',6:'Day two · 10.45 – 12.00',7:'Day two · 13.00 – 14.00',8:'Day two · 14.15 – 17.00'}
def shell(page,title,eyebrow,h1,sub,hero,body,scripts=''):
    return f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<script>(function(){{var k="aim_access_agentic-ai";try{{if(sessionStorage.getItem(k)==="granted")return;}}catch(e){{}}location.replace("../../../index.html?course=agentic-ai");}})();</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)} · Designing Workflows for Agentic AI</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/workbook.css">
</head>
<body data-page="{page}" class="support">

<div class="bar">
  <a href="../index.html" aria-label="Back to the course hub"><img src="../assets/img/aim-logo-white.png" alt="AIM"></a>
  <div class="ttl"><b>Interactive workbook</b><span>Designing Workflows for Agentic AI</span></div>
  <div class="sp"></div>
  <div class="savestate" id="savestate" aria-live="polite"><i></i><span>Answers save automatically</span></div>
  <button class="btn hide-s" data-act="download" title="Download a backup file of every answer">Download my workbook</button>
  <button class="btn hide-s" data-act="load" title="Load a backup file you downloaded earlier">Load</button>
  {'<a class="btn hide-s" href="my-workbook.html">My Workbook</a>' if page!='my-workbook' else ''}
  <a class="btn solid" href="../index.html">Course hub</a>
</div>
<div class="warnbar" id="warnbar">This browser is not saving your answers (private window or storage blocked). Use “Download my workbook” before you close this page, or reopen in a normal window.</div>

<header class="mhero" style="background-image:linear-gradient(90deg,rgba(0,0,0,.94) 0%,rgba(0,0,0,.72) 50%,rgba(0,0,0,.3) 100%),url('../assets/img/{hero}')">
  <div class="in"><div>
    <div class="day">{eyebrow}</div>
    <h1>{h1}</h1>
    <div class="meta"><span>{sub}</span></div>
  </div></div>
</header>

<div class="layout one">
  <main class="wb" id="workbook">
{body}
  </main>
</div>

<script src="../assets/js/workbook.js"></script>
{scripts}
</body>
</html>
'''
def pg(b): return re.sub(r'\[\[pg (\d+)\]\]',r'<span class="pg" data-pg="\1">Workbook p. \1</span>',b)
mods=''.join(f'<a class="lcard{" alt" if n%2==0 else ""}" href="module-{n}.html"><div class="tag">{DAYS[n]}</div><h4>Module {n}: {E(TITLES[n])}</h4><div class="go">Open →</div></a>' for n in range(1,9))
welcome=pg('''  <section id="intro">
    [[pg 3]]
    <h2>Introduction</h2>
    <p>The Designing Workflows for Agentic AI short course provides you with the foundational knowledge and skills to effectively design structured, visible and controlled workflows for agentic AI. With a focus on practical workflow design, ownership, clear decision points and integrated review mechanisms, you will learn the importance of embedding oversight into workflows to reduce risk and enhance accountability, enabling impactful automation and responsible adoption of AI.</p>
  </section>

  <div data-x>
    <section class="xband">
      <div class="xtag">How this workbook works</div>
      <h2>Everything from the printed workbook is here</h2>
      <ul>
        <li>Each module page carries the full workbook text, with the printed page number shown on the right.</li>
        <li>Type your answers straight into the page. They save automatically in this browser.</li>
        <li>Coming back on a different device or browser? Use <b>Download my workbook</b> at the end of day one and <b>Load</b> on day two.</li>
        <li><b>My Workbook</b> collects every answer on one page that you can print or save as a PDF.</li>
        <li>Tap any underlined term to see its definition from the workbook. The full list is in the <a href="glossary.html">Glossary</a>.</li>
        <li>Each module ends with games, cheat sheets and a five-minute recap video.</li>
      </ul>
      <div class="row" style="display:flex;gap:10px;flex-wrap:wrap;margin-top:12px"><a class="btn dark" href="module-1.html">Start Module 1 →</a><a class="btn dark" href="my-workbook.html">My Workbook</a><button class="btn dark" data-act="load">Load a saved workbook</button></div>
    </section>
  </div>

  <section id="outcomes">
    <h2>Learning Outcomes</h2>
    <h3>Learning outcome 1</h3>
    <ul><li>Define how agentic AI reshapes work by distinguishing how systems plan, act and adapt independently compared with traditional automation and generative AI.</li></ul>
    <h3>Learning outcome 2</h3>
    <ul><li>Identify and assess operational, ethical and governance risks in agentic AI, including accountability gaps, automation bias and unintended downstream impacts across teams, customers and systems.</li></ul>
    <h3>Learning outcome 3</h3>
    <ul><li>Define decision boundaries for AI-enabled workflows by determining which decisions can be delegated, which must remain human-led and where accountability cannot be transferred.</li></ul>
    <h3>Learning outcome 4</h3>
    <ul><li>Determine which tasks and decisions can be assigned to AI agents and apply constraints as risk, complexity, ambiguity and uncertainty change.</li></ul>
    [[pg 4]]
    <h3>Learning outcome 5</h3>
    <ul><li>Design end-to-end agentic workflows that integrate AI actions, decision points and handovers, systematically embedding agentic capabilities within organisational processes.</li></ul>
    <h3>Learning outcome 6</h3>
    <ul><li>Construct escalation paths, checkpoints and intervention mechanisms to manage risk and maintain accountability across interacting AI agents, including when systems encounter exceptions, ambiguity or failure modes.</li></ul>
    <h3>Learning outcome 7</h3>
    <ul><li>Apply governance and risk management approaches to establish guardrails for monitoring, escalation and ongoing oversight of agentic AI in operation.</li></ul>
    <h3>Learning outcome 8</h3>
    <ul><li>Plan how to progress an AI use case from pilot to a governed agentic workflow with clear business outcomes, operating controls and risk management mechanisms.</li></ul>
  </section>

  <div data-x>
    <section class="xband">
      <div class="xtag">The eight modules</div>
      <h2>Two days, eight modules</h2>
      <div class="launch">'''+mods+'''</div>
    </section>
  </div>

  <section id="copyright" class="smallprint">
    [[pg 2]]
    <p>Copyright 2026<br>© Australian Institute of Management Education and Training<br>All rights reserved</p>
    <p>Version: 1.0<br>Date Modified: 01/06/2026</p>
    <p>No part of this publication may be reproduced, stored in a retrieval system or transmitted in any form or by any means, electronic, mechanical, photocopying, recording or otherwise without the prior written permission of Australian Institute of Management Education and Training.</p>
    <p>Disclaimer:</p>
    <p>AIM does not invite reliance upon, nor accept responsibility for, the information it provides. AIM makes every effort to provide a high-quality service. However, neither AIM, nor the providers of data, gives any guarantees, undertakings or warranties concerning the accuracy, completeness or up-to-date nature of the information provided. Users should confirm information from another source if it is of sufficient importance for them to do so.</p>
    <p>www.aim.com.au</p>
  </section>
  <div data-x><div class="pager"><a class="btn dark" href="../index.html">← Course hub</a><a class="btn dark" href="module-1.html">Module 1: Understanding Agentic AI →</a></div></div>''')
REFS=[
(65,"Australian Government (2024). Privacy and Other Legislation Amendment Act 2024.","*Amends the Privacy Act 1988 to introduce mandatory transparency obligations for automated decision-making, a statutory tort for serious invasions of privacy, and strengthened enforcement powers. The automated decision-making disclosure requirements take effect 10 December 2026 and apply to any AI or automated system that significantly affects individuals’ rights or interests."),
(65,"Australian Government Department of Finance (2020). An Overview of the Risk Management Process.","*Free, publicly accessible overview of a risk criteria framework. Based on AS/NZS ISO 31000 Risk Management Guidelines."),
(65,"Australian Government Department of Industry, Science and Resources (2019). Australia's AI Ethics Principles.","*Eight voluntary principles for responsible AI design, development and deployment in the Australian context."),
(65,"Australian Government Department of Industry, Science and Resources (2024). Voluntary AI Safety Standard.","* Provides guardrails for organisations implementing AI systems in Australia."),
(65,"Australian Government Digital Transformation Agency (2025). Policy for the Responsible Use of AI in Government, Version 2.0.",(66,"*Mandatory requirements for AI governance in the Australian public sector.")),
(66,"Australian Prudential Regulation Authority (2019). CPG 234 Information Security. Prudential Practice Guide.","*Provides guidance on information security incident response, notification obligations and control frameworks for APRA-regulated entities including banks, insurers and superannuation funds."),
(66,"Deloitte (2025). State of AI in the Enterprise 2026. Deloitte Insights.","*Surveys 3,235 senior leaders across 24 countries on AI adoption, agentic AI readiness and governance maturity."),
(66,"Deloitte (2026). Agentic AI Strategy. Chapter 2: Tech Trends 2026. Deloitte Insights.","*Covers infrastructure, workflow redesign and the strategic shift from AI pilots to production-ready agentic systems."),
(66,"European Union. (2024, June 13). Artificial Intelligence Act.","* Defends democracy, the rule of law, and the environment against the harmful effects of AI."),
(66,"International Organization for Standardization (2023). ISO/IEC 42001:2023 Information Technology - Artificial Intelligence - Management System.","*The first international standard specifically designed for AI management systems. Provides a structured framework for governing AI throughout its lifecycle including risk assessment, control implementation and continuous improvement."),
(66,"Khoo, S., Foo, J., & Lee, R.K-W. (2025). With Great Capabilities Come Great Responsibilities: Introducing the Agentic Risk & Capability Framework for Governing Agentic AI Systems. arXiv:2512.22211.",(67,"*A technical governance framework for identifying, assessing and mitigating risks specific to agentic AI systems.")),
(67,"Moffatt v Air Canada, 2024 BCCRT 149. British Columbia Civil Resolution Tribunal, 14 February 2024.","*The ruling that established organisational liability for AI chatbot misrepresentation."),
(67,"National Institute of Standards and Technology (2023). Artificial Intelligence Risk Management Framework (AI RMF 1.0). NIST AI 100-1. U.S. Department of Commerce.","* The foundational voluntary framework for governing AI risk across Govern, Map, Measure and Manage functions."),
(67,"OECD (2024). OECD AI Principles. Organisation for Economic Co-operation and Development.","*The OECD AI Principles include transparency, explainability and accountability as core requirements for trustworthy AI. Referenced by Australian and international government AI governance frameworks."),
]
rb='  <section id="refs">\n    [[pg 65]]\n    <h2>Reference library</h2>\n    <p>The following sources informed the content of this course. They are useful starting points for further reading and independent study.</p>\n'
cur=65
for p,cite,note in REFS:
    if p!=cur: rb+=f'    [[pg {p}]]\n'; cur=p
    rb+=f'    <div class="ref"><p class="cite">{E(cite)}</p>'
    if isinstance(note,tuple): rb+=f'[[pg {note[0]}]]'; cur=note[0]; note=note[1]
    rb+=f'<p class="note">{E(note)}</p></div>\n'
rb+='  </section>\n  <div data-x><div class="pager"><a class="btn dark" href="../index.html">← Course hub</a><a class="btn dark" href="my-workbook.html">My Workbook →</a></div></div>'
mw='''  <div data-x>
    <section class="mwtop">
      <div class="xtag">Everything you wrote, in one place</div>
      <p>This page collects every answer from the eight modules. Print it, or choose “Save as PDF” in the print window, to keep a copy.</p>
      <div class="field" style="max-width:420px"><label for="mwname" style="font-size:13px;color:#595959">Your name (optional, shown on the printed copy)</label><input type="text" id="mwname" data-capture="x.name" autocomplete="name"></div>
      <div class="row" style="display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 6px"><button class="btn dark" id="mwprint">Print or save as PDF</button><button class="btn dark" data-act="download">Download my workbook</button><button class="btn dark" data-act="load">Load a saved workbook</button></div>
      <label style="font-size:14px"><input type="checkbox" id="mwhide"> Hide questions I have not answered</label>
      <p id="mwtotal" style="margin-top:10px;font-weight:600"></p>
    </section>
    <div id="mwout"></div>
    <div class="pager"><a class="btn dark" href="../index.html">← Course hub</a><a class="btn dark" href="references.html">Reference library →</a></div>
  </div>'''
open(os.path.join(ROOT,'pages','welcome.html'),'w',encoding='utf-8').write(shell('welcome','Welcome','Designing Workflows for Agentic AI','Welcome','Workbook pages 1–4 · Introduction and learning outcomes','welcome-hero.jpg',welcome))
open(os.path.join(ROOT,'pages','references.html'),'w',encoding='utf-8').write(shell('references','Reference library','Designing Workflows for Agentic AI','Reference library','Workbook pages 65–67','welcome-hero.jpg',pg(rb)))
open(os.path.join(ROOT,'pages','my-workbook.html'),'w',encoding='utf-8').write(shell('my-workbook','My Workbook','Designing Workflows for Agentic AI','My Workbook','Every answer from all eight modules','welcome-hero.jpg',mw,'<script src="../assets/js/manifest.js"></script>\n<script src="../assets/js/my-workbook.js"></script>'))
# ---------- manifest ----------
class M(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.h={2:'',3:'',4:''}; s.cap=None; s.items=[]; s.cur=None; s.btn=None; s.inmain=0; s.xdepth=[]; s.stack=[]
    def handle_starttag(s,tag,attrs):
        a=dict(attrs)
        if tag=='main': s.inmain=1
        if not s.inmain: return
        if tag in('br','img','input','source','track'):
            return
        s.stack.append(tag)
        if 'data-x' in a and 'data-capture' not in a and not s.xdepth: s.xdepth=[len(s.stack)]
        if tag in('h2','h3','h4') and not s.cur and not s.xdepth: s.cap=(int(tag[1]),[])
        if 'data-capture' in a:
            k=a['data-capture']
            if k=='x.name': return
            group=(s.h[3] or s.h[2])+((' · '+s.h[4]) if s.h[4] else '')
            it={'k':k,'label':a.get('aria-label',''),'g':group}
            if 'choice' in a.get('class',''): it['opts']={}; s.cur=(it,len(s.stack))
            s.items.append(it)
        if tag=='button' and s.cur and 'data-val' in a: s.btn=[a['data-val'],a.get('title'),'']
    def handle_endtag(s,tag):
        if tag=='main': s.inmain=0
        if not s.inmain and tag!='main': return
        if tag=='button' and s.btn: s.cur[0]['opts'][s.btn[0]]=(s.btn[1] or s.btn[2]).strip(); s.btn=None
        if tag in('h2','h3','h4') and s.cap and s.cap[0]==int(tag[1]):
            lv,parts=s.cap; t=re.sub(r'\s+',' ',''.join(parts)).strip(); s.cap=None
            s.h[lv]=t
            if lv==2: s.h[3]=''; s.h[4]=''
            if lv==3: s.h[4]=''
        while s.stack:
            t=s.stack.pop()
            if t==tag: break
        if s.cur and len(s.stack)<s.cur[1]: s.cur=None
        if s.xdepth and len(s.stack)<s.xdepth[0]: s.xdepth=[]
    def handle_data(s,d):
        if s.cap: s.cap[1].append(d)
        if s.btn is not None: s.btn[2]+=d
out=[]
for n in range(1,9):
    src=open(os.path.join(ROOT,'pages','module-%d.html'%n),encoding='utf-8').read()
    src=re.sub(r'<span class="pg[^>]*>[^<]*</span>','',src)
    m=M(); m.feed(src)
    out.append({'n':n,'title':TITLES[n],'items':m.items})
    print('module',n,'fields',sum(1 for i in m.items if re.match(r'p\d',i['k'])),'extras',sum(1 for i in m.items if i['k'].startswith('x.')))
open(os.path.join(ROOT,'assets','js','manifest.js'),'w',encoding='utf-8').write('/* generated by tools/build_support.py — do not edit */\nwindow.DWA_MODULES='+json.dumps(out,ensure_ascii=False)+';\n')

# ---------- glossary ----------
G=json.load(open(os.path.join(HERE,'glossary.json'),encoding='utf-8'))
def plain(n):
    t=open(os.path.join(ROOT,'pages','module-%d.html'%n),encoding='utf-8').read()
    t=t[t.find('<main'):t.find('</main>')]
    t=re.sub(r'<span class="pg[^>]*>[^<]*</span>','',t)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); return re.sub(r'\s+',' ',t)
texts={n:plain(n) for n in range(1,9)}
bad=[g['t'] for g in G if re.sub(r'\s+',' ',g['d']) not in texts[g['m']]]
assert not bad, 'glossary definitions not found word-for-word in their module page: %r'%bad
open(os.path.join(ROOT,'assets','js','glossary.js'),'w',encoding='utf-8').write('/* generated by tools/build_support.py from tools/glossary.json — do not edit */\nwindow.DWA_GLOSSARY='+json.dumps(G,ensure_ascii=False)+';\n')
gb='  <div data-x>\n    <section class="mwtop"><div class="xtag">Interactive extra · every definition is quoted from the workbook</div><p>These are the key terms of the course, each with the workbook’s own wording and the page it comes from. On the module pages, tap any underlined term to see its definition.</p></section>\n    <dl class="gloss">\n'
for g in sorted(G,key=lambda g:g['t'].lower()):
    gb+='      <div><dt>%s</dt><dd>“%s”<small>Workbook p. %d · <a href="module-%d.html">Module %d: %s</a></small></dd></div>\n'%(E(g['t']),E(g['d']),g['p'],g['m'],g['m'],E(TITLES[g['m']]))
gb+='    </dl>\n    <div class="pager"><a class="btn dark" href="../index.html">← Course hub</a><a class="btn dark" href="my-workbook.html">My Workbook →</a></div>\n  </div>'
open(os.path.join(ROOT,'pages','glossary.html'),'w',encoding='utf-8').write(shell('glossary','Glossary','Designing Workflows for Agentic AI','Glossary','%d key terms, in the workbook’s own words'%len(G),'welcome-hero.jpg',gb))
print('glossary terms',len(G))
