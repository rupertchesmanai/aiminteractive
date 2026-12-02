/* My Workbook: collects every saved answer under its workbook heading. */
(function(){
  'use strict';
  function esc(s){ return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];}); }
  function render(){
    var data=(window.DWA&&DWA.load())||{}, mods=window.DWA_MODULES||[], out=document.getElementById('mwout'); if(!out) return;
    var html='', tot=0, done=0;
    mods.forEach(function(m){
      var core=m.items.filter(function(i){return /^p\d/.test(i.k);});
      var n=core.filter(function(i){var v=data[i.k];return v&&String(v).trim();}).length; tot+=core.length; done+=n;
      html+='<section class="mwmod"><div class="mwhead"><h2>Module '+m.n+': '+esc(m.title)+'</h2><span>'+n+' of '+core.length+' answered<span class="noprint"> · <a href="module-'+m.n+'.html">Open module</a></span></span></div>';
      var g=null;
      m.items.forEach(function(i){
        var v=data[i.k]; var has=!!(v&&String(v).trim());
        if(!has && !/^p\d/.test(i.k)) return;                       // interactive-only choices show only when used
        if(i.opts&&has) v=i.opts[v]||v;
        if(i.g!==g){ if(g!==null) html+='</div>'; html+='<div class="mwgroup"><h3>'+esc(i.g||'')+'</h3>'; g=i.g; }
        var pg=/^p(\d\d)/.exec(i.k);
        html+='<div class="mwitem'+(has?'':' empty')+'"><div class="mwq">'+esc(i.label)+(pg?' <small>p. '+parseInt(pg[1],10)+'</small>':'')+'</div><div class="mwa">'+(has?esc(v):'Not answered yet')+'</div></div>';
      });
      if(g!==null) html+='</div>';
      html+='</section>';
    });
    out.innerHTML=html;
    var t=document.getElementById('mwtotal'); if(t) t.textContent=done+' of '+tot+' workbook answers completed';
    var nm=document.getElementById('mwname'), ph=document.getElementById('mwprinthead');
    if(!ph){ ph=document.createElement('div'); ph.id='mwprinthead'; out.parentNode.insertBefore(ph,out); }
    var d=new Date(); ph.innerHTML='<b>Designing Workflows for Agentic AI</b> · My Workbook'+(nm&&nm.value.trim()?' · '+esc(nm.value.trim()):'')+' · '+d.getDate()+'/'+(d.getMonth()+1)+'/'+d.getFullYear();
  }
  document.addEventListener('DOMContentLoaded',function(){
    render();
    var h=document.getElementById('mwhide'); if(h) h.addEventListener('change',function(){ document.body.classList.toggle('hide-empty',h.checked); });
    var p=document.getElementById('mwprint'); if(p) p.addEventListener('click',function(){ render(); window.print(); });
    var nm=document.getElementById('mwname'); if(nm) nm.addEventListener('input',render);
    window.addEventListener('storage',render);
  });
})();
