/* Glossary pop-ups. Marks the first mention of each glossary term in every section of the
   workbook text and shows the workbook's own definition when the term is tapped.
   Purely presentational: the page text itself is not changed. */
(function(){
  'use strict';
  var G=window.DWA_GLOSSARY||[]; if(!G.length) return;
  var SKIP='[data-x],h1,h2,h3,h4,th,td.rh,button,a,textarea,select,option,label,figure,.pg,.gl,.recall,script,style';
  function esc(s){ return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'); }
  function norm(s){ return s.replace(/\s+/g,' ').trim().toLowerCase(); }
  var byAlias={}, aliases=[];
  G.forEach(function(g,i){ g.a.forEach(function(a){ byAlias[a.toLowerCase()]=i; aliases.push(a); }); });
  aliases.sort(function(a,b){ return b.length-a.length; });
  var re=new RegExp('(^|[^A-Za-z0-9-])('+aliases.map(esc).join('|')+')(?![A-Za-z0-9-])','gi');
  var pop=null, openFor=null;
  function close(){ if(pop){ pop.remove(); pop=null; } if(openFor){ openFor.setAttribute('aria-expanded','false'); openFor=null; } }
  function open(el){
    var was=openFor; close(); if(was===el) return;
    var g=G[+el.getAttribute('data-g')]; if(!g) return;
    pop=document.createElement('div'); pop.className='glpop'; pop.setAttribute('role','dialog'); pop.setAttribute('aria-label','Definition: '+g.t);
    var here=document.body.getAttribute('data-page')==='module-'+g.m;
    pop.innerHTML='<button class="glx" aria-label="Close">&times;</button><div class="glt"></div><div class="gld"></div><div class="glf">From the workbook, p. '+g.p+' · '+(here?'this module':'<a href="module-'+g.m+'.html">Module '+g.m+'</a>')+' · <a href="glossary.html">All terms</a></div>';
    pop.querySelector('.glt').textContent=g.t; pop.querySelector('.gld').textContent='“'+g.d+'”';
    document.body.appendChild(pop);
    var r=el.getBoundingClientRect(), w=pop.offsetWidth, vw=document.documentElement.clientWidth;
    var left=Math.max(10,Math.min(r.left+window.scrollX, window.scrollX+vw-w-10));
    var top=r.bottom+window.scrollY+8;
    if(r.bottom+pop.offsetHeight+16>window.innerHeight && r.top-pop.offsetHeight-8>70) top=r.top+window.scrollY-pop.offsetHeight-8;
    pop.style.left=left+'px'; pop.style.top=top+'px';
    openFor=el; el.setAttribute('aria-expanded','true');
    pop.querySelector('.glx').addEventListener('click',function(){ close(); el.focus(); });
  }
  function mark(){
    var main=document.getElementById('workbook'); if(!main) return 0;
    var walker=document.createTreeWalker(main,NodeFilter.SHOW_TEXT,null), nodes=[], n;
    while((n=walker.nextNode())){ if(n.nodeValue.trim().length>3 && !n.parentElement.closest(SKIP)) nodes.push(n); }
    var used=new Map(), count=0, pageSeen={};
    nodes.forEach(function(node){
      var sec=node.parentElement.closest('section')||main; if(!used.has(sec)) used.set(sec,{});
      var seen=used.get(sec), block=node.parentElement.closest('p,li,td,div')||node.parentElement, blockText=norm(block.textContent);
      var cur=node, m; re.lastIndex=0;
      while(cur && (m=re.exec(cur.nodeValue))){
        var idx=byAlias[m[2].toLowerCase()];
        if(seen[idx] || (G[idx].once&&pageSeen[idx]) || blockText.indexOf(norm(G[idx].d))!==-1){ continue; }   // already marked here, or this is the defining passage
        var start=m.index+m[1].length, mid=cur.splitText(start), rest=mid.splitText(m[2].length);
        var s=document.createElement('span'); s.className='gl'; s.setAttribute('data-g',idx); s.setAttribute('tabindex','0'); s.setAttribute('role','button'); s.setAttribute('aria-expanded','false'); s.title='Show the workbook definition';
        mid.parentNode.insertBefore(s,mid); s.appendChild(mid);
        seen[idx]=1; pageSeen[idx]=1; count++; cur=rest; re.lastIndex=0;
      }
    });
    return count;
  }
  document.addEventListener('DOMContentLoaded',function(){
    window.DWA_GLOSSARY_MARKED=mark();
    document.addEventListener('click',function(e){
      var t=e.target.closest&&e.target.closest('.gl'); if(t){ e.preventDefault(); open(t); return; }
      if(pop && !e.target.closest('.glpop')) close();
    });
    document.addEventListener('keydown',function(e){
      if(e.key==='Escape'&&pop){ var el=openFor; close(); if(el) el.focus(); }
      if((e.key==='Enter'||e.key===' ')&&document.activeElement&&document.activeElement.classList.contains('gl')){ e.preventDefault(); open(document.activeElement); }
    });
    window.addEventListener('resize',close);
  });
})();
