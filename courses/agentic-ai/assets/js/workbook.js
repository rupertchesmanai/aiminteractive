/* Designing Workflows for Agentic AI — interactive workbook behaviour
   Answers autosave to this browser (localStorage) under one key, and can be
   downloaded / loaded as a file so work survives a change of device or browser. */
(function(){
  'use strict';
  var KEY='dwa.capture', META='dwa.meta', APP='aim-dwa-workbook';
  var storageOK=true;
  function load(){ try{ return JSON.parse(localStorage.getItem(KEY)||'{}')||{}; }catch(e){ return {}; } }
  function store(o){
    try{ localStorage.setItem(KEY,JSON.stringify(o)); localStorage.setItem(META,JSON.stringify({saved:Date.now()})); return true; }
    catch(e){ return false; }
  }
  function testStorage(){
    try{ localStorage.setItem('dwa.test','1'); var ok=localStorage.getItem('dwa.test')==='1'; localStorage.removeItem('dwa.test'); return ok; }catch(e){ return false; }
  }
  function $(s,r){ return (r||document).querySelector(s); }
  function $$(s,r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); }

  /* ---------- save indicator ---------- */
  function fmt(t){ var d=new Date(t); var h=d.getHours(), m=('0'+d.getMinutes()).slice(-2); var ap=h<12?'am':'pm'; h=h%12||12; return h+':'+m+' '+ap; }
  function setState(ok,msg){
    var el=$('#savestate'); if(!el) return;
    el.classList.toggle('warn',!ok);
    el.querySelector('span').textContent=msg;
  }
  function showSaved(){
    var meta={}; try{ meta=JSON.parse(localStorage.getItem(META)||'{}'); }catch(e){}
    if(!storageOK){ setState(false,'Not saving — download a backup'); return; }
    setState(true, meta.saved ? 'Saved on this device · '+fmt(meta.saved) : 'Answers save automatically');
  }

  /* ---------- fields ---------- */
  function paint(el,val){
    if(el.classList.contains('choice')){
      $$('button',el).forEach(function(b){ var on=b.getAttribute('data-val')===val; b.classList.toggle('on',on); b.setAttribute('aria-pressed',on?'true':'false'); });
    } else { el.value=val||''; el.classList.toggle('filled',!!(val&&val.trim())); }
  }
  function write(key,val,el){
    var c=load(); if(val===''||val==null) delete c[key]; else c[key]=val;
    var ok=store(c); storageOK=ok; showSaved(); progress(); renderRecall();
    if(ok&&el){ var tag=el.parentNode&&el.parentNode.querySelector('.saved'); if(tag){ tag.classList.add('show'); clearTimeout(tag._t); tag._t=setTimeout(function(){tag.classList.remove('show');},1300); } }
  }
  function initFields(){
    var data=load();
    $$('[data-capture]').forEach(function(el){
      var key=el.getAttribute('data-capture');
      paint(el,data[key]||'');
      if(el.classList.contains('choice')){
        $$('button',el).forEach(function(b){
          b.type='button';
          b.addEventListener('click',function(){
            var cur=load()[key]||''; var v=b.getAttribute('data-val'); var nv=(cur===v)?'':v;
            paint(el,nv); write(key,nv,el);
          });
        });
      } else {
        if(el.tagName==='TEXTAREA'){ var grow=function(){ el.style.height='auto'; el.style.height=Math.max(el.scrollHeight+2,46)+'px'; }; el.addEventListener('input',grow); setTimeout(grow,0); }
        var onIn=function(){ el.classList.toggle('filled',!!el.value.trim()); write(key,el.value,el); }; el.addEventListener('input',onIn); if(el.tagName==='SELECT') el.addEventListener('change',onIn);
      }
    });
    window.addEventListener('storage',function(e){ if(e.key===KEY){ var d=load(); $$('[data-capture]').forEach(function(el){ if(document.activeElement!==el) paint(el,d[el.getAttribute('data-capture')]||''); }); progress(); showSaved(); renderRecall(); } });
  }
  function progress(){
    var els=$$('[data-capture]').filter(function(e){ return /^p\d/.test(e.getAttribute('data-capture')); }); if(!els.length) return;
    var d=load(), n=els.filter(function(e){ var v=d[e.getAttribute('data-capture')]; return v&&String(v).trim(); }).length;
    var p=$('#prog'); if(!p) return;
    p.querySelector('b').textContent=n+' of '+els.length;
    p.querySelector('.fill').style.width=(100*n/els.length)+'%';
  }

  /* ---------- recall: show answers from earlier activities ---------- */
  var optMap=null;
  function opts(){ if(optMap) return optMap; optMap={}; (window.DWA_MODULES||[]).forEach(function(m){ m.items.forEach(function(i){ if(i.opts) optMap[i.k]=i.opts; }); }); return optMap; }
  function escH(s){ return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];}); }
  function renderRecall(){
    var blocks=$$('.recall[data-rows]'); if(!blocks.length) return;
    var d=load(), om=opts();
    blocks.forEach(function(b){
      var rows; try{ rows=JSON.parse(b.getAttribute('data-rows')); }catch(e){ return; }
      var html='', any=false;
      rows.forEach(function(r){
        var filled=false;
        var txt=r[1].replace(/\{([^}]+)\}/g,function(_,k){ var v=d[k]; if(v&&String(v).trim()){ filled=true; v=(om[k]&&om[k][v])||v; return '\u0001'+String(v).trim()+'\u0002'; } return '\u0001\u2014\u0002'; });
        if(!filled) return; any=true;
        html+='<tr><th>'+escH(r[0])+'</th><td>'+escH(txt).replace(/\u0001/g,'<span>').replace(/\u0002/g,'</span>')+'</td></tr>';
      });
      b.classList.toggle('none',!any);
      b.querySelector('.rbody').innerHTML = any ? '<table>'+html+'</table>' : '<p class="rnone">You have not answered this yet. Your answers will appear here once you have.</p>';
    });
  }

  /* ---------- download / load ---------- */
  function download(){
    var other={}; try{ for(var i=0;i<localStorage.length;i++){ var k=localStorage.key(i); if(k&&k.indexOf('aim_agentic_')===0) other[k]=localStorage.getItem(k); } }catch(e){}
    var payload={app:APP,v:1,course:'Designing Workflows for Agentic AI',exported:new Date().toISOString(),capture:load(),other:other};
    var blob=new Blob([JSON.stringify(payload,null,1)],{type:'application/json'});
    var a=document.createElement('a'); var d=new Date(); var stamp=d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2);
    a.href=URL.createObjectURL(blob); a.download='my-agentic-ai-workbook-'+stamp+'.json';
    document.body.appendChild(a); a.click(); setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); },500);
  }
  function restore(text){
    var p; try{ p=JSON.parse(text); }catch(e){ alert('That file could not be read. Choose the workbook file you downloaded earlier.'); return false; }
    if(!p||p.app!==APP||typeof p.capture!=='object'){ alert('That is not a workbook backup for this course.'); return false; }
    var n=Object.keys(p.capture).length, have=Object.keys(load()).length;
    if(have && !confirm('Load '+n+' saved answers from this file? They will replace the '+have+' answers currently in this browser.')) return false;
    if(!store(p.capture)){ alert('This browser would not save the answers. Try a normal (not private) window.'); return false; }
    try{ Object.keys(p.other||{}).forEach(function(k){ if(k.indexOf('aim_agentic_')===0) localStorage.setItem(k,p.other[k]); }); }catch(e){}
    return true;
  }
  function initBackup(){
    $$('[data-act="download"]').forEach(function(b){ b.addEventListener('click',download); });
    var inp=document.createElement('input'); inp.type='file'; inp.accept='.json,application/json'; inp.style.display='none'; inp.id='dwa-file'; document.body.appendChild(inp);
    inp.addEventListener('change',function(){ var f=inp.files&&inp.files[0]; if(!f) return; var r=new FileReader(); r.onload=function(){ if(restore(String(r.result))) location.reload(); inp.value=''; }; r.readAsText(f); });
    $$('[data-act="load"]').forEach(function(b){ b.addEventListener('click',function(){ inp.click(); }); });
  }
  window.DWA={load:load,restore:restore,download:download};

  /* ---------- activity launcher (same library as the hub) ---------- */
  var frame=null, libLoading=null;
  function lib(cb){
    if(typeof AIM_PAGES!=='undefined'){ cb(); return; }
    if(libLoading){ libLoading.push(cb); return; }
    libLoading=[cb];
    var s=document.createElement('script'); s.src='../assets/js/activities.js';
    s.onload=function(){ var q=libLoading; libLoading=null; q.forEach(function(f){f();}); };
    s.onerror=function(){ libLoading=null; alert('The activity library could not be loaded. Check that the assets folder is alongside this page.'); };
    document.head.appendChild(s);
  }
  function openAct(key,btn){
    if(btn){ btn.classList.add('loading'); }
    lib(function(){
      if(btn) btn.classList.remove('loading');
      if(typeof AIM_PAGES==='undefined'||!AIM_PAGES[key]) return;
      closeAct();
      frame=document.createElement('iframe');
      frame.style.cssText='position:fixed;inset:0;width:100%;height:100%;border:0;z-index:9999;background:#000';
      frame.setAttribute('title',key); frame.srcdoc=AIM_PAGES[key];
      document.body.appendChild(frame); document.body.style.overflow='hidden';
    });
  }
  function closeAct(){ if(frame){ frame.remove(); frame=null; document.body.style.overflow=''; } }
  function initLaunch(){
    $$('[data-launch]').forEach(function(a){ a.addEventListener('click',function(e){ e.preventDefault(); openAct(a.getAttribute('data-launch'),a); }); });
    window.addEventListener('message',function(e){ if(e.data==='aim-hub') closeAct(); });
    document.addEventListener('keydown',function(e){ if(e.key==='Escape'){ closeAct(); var lb=$('#lb'); if(lb) lb.classList.remove('open'); } });
  }

  /* ---------- cheat-sheet lightbox ---------- */
  function initSheets(){
    var sheets=$$('[data-sheet]'); if(!sheets.length) return;
    var lb=document.createElement('div'); lb.id='lb'; lb.className='lightbox'; lb.setAttribute('role','dialog'); lb.setAttribute('aria-label','Cheat sheet');
    lb.innerHTML='<button aria-label="Close">&times;</button><img alt=""><br><a download>Download this cheat sheet</a>';
    document.body.appendChild(lb);
    lb.addEventListener('click',function(e){ if(e.target===lb||e.target.tagName==='BUTTON') lb.classList.remove('open'); });
    sheets.forEach(function(b){ b.addEventListener('click',function(){ var src=b.getAttribute('data-sheet'); lb.querySelector('img').src=src; lb.querySelector('img').alt=b.textContent.trim(); lb.querySelector('a').href=src; lb.classList.add('open'); }); });
  }

  /* ---------- contents rail ---------- */
  function initSpy(){
    var links=$$('.rail nav a[href^="#"]'); if(!links.length||!('IntersectionObserver' in window)) return;
    var map=links.map(function(a){ return {a:a,sec:$(a.getAttribute('href'))}; }).filter(function(x){return x.sec;});
    var obs=new IntersectionObserver(function(ents){ ents.forEach(function(e){ if(e.isIntersecting){ links.forEach(function(l){l.classList.remove('active');}); var hit=map.filter(function(m){return m.sec===e.target;})[0]; if(hit) hit.a.classList.add('active'); } }); },{rootMargin:'-20% 0px -70% 0px'});
    map.forEach(function(m){ obs.observe(m.sec); });
  }

  document.addEventListener('DOMContentLoaded',function(){
    storageOK=testStorage();
    if(!storageOK){ var w=$('#warnbar'); if(w) w.classList.add('show'); }
    try{ if(navigator.storage&&navigator.storage.persist) navigator.storage.persist(); }catch(e){}
    initFields(); initBackup(); initLaunch(); initSheets(); initSpy(); progress(); showSaved(); renderRecall();
    try{ var p=document.body.getAttribute('data-page'); if(p) localStorage.setItem('dwa.last',p); }catch(e){}
  });
})();
