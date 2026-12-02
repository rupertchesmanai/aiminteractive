#!/usr/bin/env python3
"""Build a workbook module page from tools/src/module-N.body.html (+ META below).
usage: build_page.py N [N ...]      Macros in the body:
  [[pg N]] block page chip · [[pgi N]] inline page chip · [[ta key rows|aria label]] answer box
  [[sel key|aria|a;b;c]] dropdown answer · [[yn key]] Yes / No buttons (PDF words kept)
  [[chips key|aria|val=Label;val=Label]] interactive-only chips
  [[x Label]] … [[/x]] interactive block · [[card key|cls|tag|title|desc]] activity launch card"""
import sys,re,os,html,json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
TITLES={1:'Understanding Agentic AI',2:'Understanding Agentic AI Risks',3:'Safe Deployment of AI',4:'Determining Tasks & Decisions',5:'Mapping End-to-End Workflows',6:'Intervention for Accountability',7:'Governance',8:'From Pilots to Workflows'}
BUILT={1,2,3,4,5,6,7,8}
META={
 2:dict(day='Day one · 11.05 – 12.05',pages='17–22',fields=9,acts=2,inter=2,vid='4 min 27 sec',
   rail=[('intro','Agentic AI risk'),('cascade','Cascade and contagion risk'),('categories','Three risk categories'),('aircanada','Moffatt v Air Canada'),('bias','Automation bias'),('golive','Before it goes live'),('takeaways','Key takeaways')],
   extras=[('m2-x-confidence-con','Extra · Calibration game','The Confidence Con','Eight agent outputs, all equally fluent. Stake your points, sign off or send back, then meet your automation bias.'),('m2-x-headline-hunter','Extra · Case deck','Headline Hunter','Eight real AI incidents from the news. Diagnose the risk category, pick the missing control, then see what it cost.')],
   sheets=[('the-three-faces-of-agentic-risk','The Three Faces of Agentic Risk'),('cascade-risk-vs-contagion-risk','Cascade Risk vs Contagion Risk'),('before-it-goes-live','Before It Goes Live')]),
 3:dict(day='Day one · 12.05 – 13.05',pages='23–29',fields=23,acts=4,inter=2,vid='4 min 52 sec',
   rail=[('what','What is a decision boundary?'),('modes','Three modes of delegation'),('types','Five decision types'),('criteria','Six delegation criteria'),('tiers','Deployment tiers'),('nondelegable','Non-delegable decisions'),('drawline','Draw the line'),('takeaways','Key takeaways')],
   extras=[('m3-x-hold-the-line','Extra · Pressure test','Hold the Line','Sign the agent’s boundary, then survive one working week of very reasonable exceptions. The drift meter is watching.'),('m3-x-who-decides','Extra · Case compare','Who Decides?','Six industries, six decisions: classify the type, set the AI’s authority, and find the one that can’t be delegated at all.')],
   sheets=[('the-decision-boundary-map','The Decision Boundary Map'),('the-five-decision-types','The Five Decision Types'),('the-six-delegation-questions','The Six Delegation Questions'),('supervised-constrained-or-autonomous','Supervised, Constrained or Autonomous?')]),
 4:dict(day='Day one · 13.50 – 14.50',pages='30–36',fields=16,acts=4,inter=2,vid='4 min 41 sec',
   rail=[('tasks','Tasks versus decisions'),('four','Four categories'),('fivep','The 5P delegation framework'),('graduated','Graduated autonomy'),('conditional','Conditional autonomy'),('apply','Apply the frameworks'),('takeaways','Key takeaways')],
   extras=[('m4-x-task-teardown','Extra · Builder','Task Teardown','Split one messy job into steps, tag each honestly, and watch a delegation heat map appear. PDF to take away.'),('m4-x-delegation-poker','Extra · Poker','Delegation Poker','Commit an autonomy level before the panel shows its hand, then survive the round where the conditions change.')],
   sheets=[('tasks-are-not-decisions','Tasks Are Not Decisions'),('the-four-categories-of-ai-delegation','The Four Categories of AI Delegation'),('the-5p-delegation-test','The 5P Delegation Test'),('the-graduated-autonomy-ladder','The Graduated Autonomy Ladder')]),
 5:dict(day='Day one 15.05 – 17.00 · Day two 9.00 – 10.30',pages='37–45',fields=108,acts=5,inter=2,vid='5 min 18 sec',
   rail=[('roadmap','Workflow redesign roadmap'),('blocks','Three building blocks'),('current','Current state'),('future','Future state design'),('daybreak','End of day one'),('governance','Governance layer'),('complete','Complete your workflow map'),('takeaways','Key takeaways')],
   extras=[('m5-x-handover-hunt','Extra · Inspection','Handover Hunt','A finished-looking workflow map hides five undocumented handovers. Find them before the clock does.'),('m5-x-the-bottleneck','Extra · Simulation','The Bottleneck','Humans everywhere and the queue explodes; nowhere and errors sail through. Find the design that survives both.')],
   sheets=[('the-three-building-blocks-of-a-workflow','The Three Building Blocks of a Workflow'),('current-state-workflow-mapper','Current State Workflow Mapper'),('the-ai-and-human-swim-lane-map','The AI and Human Swim-Lane Map'),('designing-for-failure-and-observability','Designing for Failure and Observability')]),
 6:dict(day='Day two · 10.45 – 12.00',pages='46–50',fields=10,acts=2,inter=2,vid='4 min 2 sec',
   rail=[('exceptions','Five exception types'),('responses','Four intervention responses'),('handoff','The effective handoff'),('design','Design your intervention mechanism'),('takeaways','Key takeaways')],
   extras=[('m6-x-9pm-call','Extra · Role-play','The 9pm Phone Call','This time you’re not designing the escalation, you’re receiving it. Run the incident end to end; the log remembers.'),('m6-x-checkpoint-architect','Extra · Puzzle','Checkpoint Architect','Three checkpoints, one override, one stop, against six failures. Catch five, and learn why five is the number.')],
   sheets=[('the-five-exception-types','The Five Exception Types'),('escalate-checkpoint-override-or-stop','Escalate, Check, Override or Stop?'),('the-effective-ai-to-human-handoff','The Effective AI-to-Human Handoff'),('the-intervention-design-card','The Intervention Design Card'),('the-automation-bias-warning-card','The Automation Bias Warning Card')]),
 7:dict(day='Day two · 13.00 – 14.00',pages='51–55',fields=14,acts=2,inter=2,vid='4 min 7 sec',
   rail=[('living','Living governance system'),('guardrails','Six types of guardrails'),('accountability','Accountability'),('selfassess','Governance self-assessment'),('takeaways','Key takeaways')],
   extras=[('m7-x-the-audit','Extra · Detective','The Audit','A month of agent records that read beautifully. Four governance gaps are hiding in plain sight. Find and file them.'),('m7-x-guardrail-budget','Extra · Strategy','Guardrail Budget','100 points, six guardrail types, a year of incidents. Something stays thin, and the year decides if you chose wisely.')],
   sheets=[('governance-is-a-living-system','Governance Is a Living System'),('the-six-guardrails-of-agentic-ai','The Six Guardrails of Agentic AI'),('who-owns-ai-at-scale','Who Owns AI at Scale?'),('the-ai-governance-health-check','The AI Governance Health Check')]),
 8:dict(day='Day two · 14.15 – 17.00',pages='56–64',fields=39,acts=1,inter=2,vid='4 min 50 sec',
   rail=[('journey','Five-stage journey'),('signals','Five readiness signals'),('kill','Kill criteria'),('production','Designing for production'),('indicators','Leading/lagging indicators'),('plan','Pilot-to-workflow plan'),('takeaways','Key takeaways'),('thirty','The next 30 days')],
   extras=[('m8-x-kill-or-scale','Extra · Judgement call','Kill or Scale?','Six pilot files, five readiness signals, one steering-committee seat. Scale, fix first, or kill, and when you kill, name the kill type.'),('m8-x-the-rollout','Extra · Simulation','The Rollout','Four production design decisions, then eight deterministic weeks: a data surprise, an impatient CFO, and one integration that quietly starts lying.')],
   sheets=[('the-pilot-to-production-roadmap','The Pilot-to-Production Roadmap'),('the-five-readiness-signals','The Five Readiness Signals'),('know-when-to-stop-ai-pilot-kill-criteria','Know When to Stop: AI Pilot Kill Criteria'),('leading-vs-lagging-ai-indicators','Leading vs Lagging AI Indicators')]),
}
E=html.escape
SAVED='<span class="saved" data-x>Saved</span>'
def card(m):
    key,cls,tag,title,desc=[x.strip() for x in m.group(1).split('|')]
    return '<a class="lcard %s" href="#" data-launch="%s"><div class="tag">%s</div><h4>%s</h4><p>%s</p><div class="go">Launch →</div></a>'%(cls,key,tag,title,desc)
def ta(m):
    key,rows=m.group(1).split(); return '<div class="field"><textarea rows="%s" data-capture="%s" aria-label="%s"></textarea>%s</div>'%(rows,key,E(m.group(2).strip(),True),SAVED)
def sel(m):
    key,aria,opts=[x.strip() for x in m.group(1).split('|')]
    return '<select data-capture="%s" aria-label="%s"><option value="">Choose…</option>%s</select>'%(key,E(aria,True),''.join('<option>%s</option>'%E(o) for o in opts.split(';')))
def chips(m):
    key,aria,opts=[x.strip() for x in m.group(1).split('|')]
    return '<div class="choice" data-x data-capture="%s" role="group" aria-label="%s">%s</div>'%(key,E(aria,True),''.join('<button data-val="%s">%s</button>'%tuple(o.split('=')) for o in opts.split(';')))
def pick(m):
    key,aria,opts=[x.strip() for x in m.group(1).split('|')]
    return '<span class="choice inline wrap" data-capture="%s" role="group" aria-label="%s">%s</span>'%(key,E(aria,True),' | '.join('<button data-val="%s">%s</button>'%(E(o,True),E(o)) for o in opts.split(';')))
def recall(m):
    title,src,href,rows=[x.strip() for x in m.group(1).split('|')]
    data=[r.split('=',1) for r in rows.split(';') if r.strip()]
    return ('<div data-x><div class="recall" data-rows="%s"><div class="xtag">Your earlier answers · %s</div><h4>%s</h4>'
            '<div class="rbody"></div><a class="rlink" href="%s">Go to %s →</a></div></div>')%(E(json.dumps(data,ensure_ascii=False),True),E(src),E(title),href,E(src))
def macros(b):
    held=[]
    def hold(m): held.append(recall(m)); return '\x00R%d\x00'%(len(held)-1)
    b=re.sub(r'\[\[recall ([^\]]+)\]\]',hold,b)
    b=re.sub(r'\[\[pick ([^\]]+)\]\]',pick,b)
    b=re.sub(r'\[\[pg (\d+)\]\]',r'<span class="pg" data-pg="\1">Workbook p. \1</span>',b)
    b=re.sub(r'\[\[pgi (\d+)\]\]',r'<span class="pg inl" data-pg="\1">p. \1</span>',b)
    b=re.sub(r'\[\[ta ([^|\]]+)\|([^\]]*)\]\]',ta,b)
    b=re.sub(r'\[\[sel ([^\]]+)\]\]',sel,b)
    b=re.sub(r'\[\[chips ([^\]]+)\]\]',chips,b)
    b=re.sub(r'\[\[yn ([^\]]+)\]\]',r'<span class="choice inline" data-capture="\1" role="group" aria-label="Sign off?"><button data-val="yes">Yes</button> / <button data-val="no">No</button></span>',b)
    b=re.sub(r'\[\[x ([^\]]+)\]\]',r'<div data-x><div class="xtag">\1</div><div class="launch">',b).replace('[[/x]]','</div></div>')
    b=re.sub(r'\[\[card ([^\]]+)\]\]',card,b)
    assert '[[' not in b, b[b.find('[['):b.find('[[')+60]
    return re.sub(r'\x00R(\d+)\x00',lambda m: held[int(m.group(1))],b)
def build(n):
    m=META[n]; t=E(TITLES[n]); body=macros(open(os.path.join(HERE,'src','module-%d.body.html'%n),encoding='utf-8').read())
    rail=''.join('<a href="#%s">%s</a>'%(i,E(l)) for i,l in m['rail'])
    extras=''.join('<a class="lcard extra" href="#" data-launch="%s"><div class="tag">%s</div><h4>%s</h4><p>%s</p><div class="go">Launch →</div></a>'%e for e in m['extras'])
    sheets=''.join('<button data-sheet="../cheatsheets/%s.jpg"><img loading="lazy" src="../cheatsheets/%s.jpg" alt=""><span>%s</span></button>'%(s,s,E(l)) for s,l in m['sheets'])
    prev='<a class="btn dark" href="module-%d.html">← Module %d: %s</a>'%(n-1,n-1,E(TITLES[n-1])) if n>1 else '<a class="btn dark" href="../index.html">← Course hub</a>'
    if n<8: nxt='<a class="btn dark" href="%s">Module %d: %s →</a>'%(('module-%d.html'%(n+1)) if (n+1) in BUILT else '../index.html',n+1,E(TITLES[n+1]))
    else: nxt='<a class="btn dark" href="my-workbook.html">My Workbook →</a>'
    bridge=('It recaps the key ideas and leads into Module %d.'%(n+1)) if n<8 else 'It recaps the key ideas and closes the course.'
    return f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<script>(function(){{var k="aim_access_agentic-ai";try{{if(sessionStorage.getItem(k)==="granted")return;}}catch(e){{}}location.replace("../../../index.html?course=agentic-ai");}})();</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Module {n}: {t} · Workbook · Designing Workflows for Agentic AI</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/workbook.css">
</head>
<body data-page="module-{n}">

<div class="bar">
  <a href="../index.html" aria-label="Back to the course hub"><img src="../assets/img/aim-logo-white.png" alt="AIM"></a>
  <div class="ttl"><b>Interactive workbook</b><span>Designing Workflows for Agentic AI</span></div>
  <div class="sp"></div>
  <div class="savestate" id="savestate" aria-live="polite"><i></i><span>Answers save automatically</span></div>
  <button class="btn hide-s" data-act="download" title="Download a backup file of every answer">Download my workbook</button>
  <button class="btn hide-s" data-act="load" title="Load a backup file you downloaded earlier">Load</button>
  <a class="btn hide-s" href="my-workbook.html">My Workbook</a>
  <a class="btn solid" href="../index.html">Course hub</a>
</div>
<div class="warnbar" id="warnbar">This browser is not saving your answers (private window or storage blocked). Use “Download my workbook” before you close this page, or reopen in a normal window.</div>

<header class="mhero" style="background-image:linear-gradient(90deg,rgba(0,0,0,.94) 0%,rgba(0,0,0,.72) 50%,rgba(0,0,0,.3) 100%),url('../assets/img/m{n}-hero.jpg')">
  <div class="in">
    <div class="num">{n}</div>
    <div>
      <div class="day">Module {n} · {m['day']}</div>
      <h1>{t}</h1>
      <div class="meta"><span>Workbook pages {m['pages']}</span><span>{m['acts']} workbook activities</span><span>{m['inter']} interactive activities · {len(m['extras'])} extras</span><span>5-minute explainer video</span></div>
    </div>
  </div>
</header>

<div class="layout">
  <aside class="rail">
    <div class="prog" id="prog"><span>Answers completed: <b>0 of {m['fields']}</b></span><div class="track"><div class="fill"></div></div></div>
    <nav aria-label="In this module">
      <h4>In this module</h4>
      {rail}
      <a href="#extras">Extras and cheat sheets</a>
      <a class="vid" href="#video">▶ Explainer video</a>
    </nav>
  </aside>

  <main class="wb" id="workbook">
{body}
  <div data-x>
    <section class="xband" id="extras">
      <div class="xtag">Extras · optional, self-paced</div>
      <h2>Games for Module {n}</h2>
      <div class="launch">{extras}</div>
      <h2 style="margin-top:8px">Cheat sheets for Module {n}</h2>
      <div class="sheets">{sheets}</div>
    </section>

    <section class="video" id="video">
      <div class="xtag" style="color:#53DFCB">Explainer video · {m['vid']}</div>
      <h2>Module {n} recap: {t}</h2>
      <p>Watch this once you have finished the module. {bridge}</p>
      <video controls preload="none" playsinline poster="../videos/module-{n}-poster.jpg">
        <source src="../videos/module-{n}-explainer.mp4" type="video/mp4">
        <track kind="captions" src="../videos/module-{n}-explainer.vtt" srclang="en" label="English">
        Your browser cannot play this video.
      </video>
    </section>

    <section class="backup">
      <div class="xtag">Keep your work safe</div>
      <h2>Your answers are saved in this browser</h2>
      <p>They will still be here tomorrow if you come back on the same device and browser. If you might use a different device, or your browser clears its data, download a backup now and load it on day two.</p>
      <div class="row"><button class="btn dark" data-act="download">Download my workbook</button><button class="btn dark" data-act="load">Load a saved workbook</button></div>
    </section>

    <div class="pager">{prev}{nxt}</div>
  </div>

  </main>
</div>

<script src="../assets/js/manifest.js"></script>
<script src="../assets/js/workbook.js"></script>
<script src="../assets/js/glossary.js"></script>
<script src="../assets/js/glossary-ui.js"></script>
</body>
</html>
'''
for a in sys.argv[1:]:
    n=int(a); out=build(n); open(os.path.join(ROOT,'pages','module-%d.html'%n),'w',encoding='utf-8').write(out); print('built module',n)
