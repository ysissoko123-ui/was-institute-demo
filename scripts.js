
document.addEventListener('DOMContentLoaded',function(){
  var b=document.querySelector('.burger'),m=document.querySelector('.mobile'),bd=document.querySelector('.backdrop');
  function tog(){document.body.classList.toggle('menu-open');if(m)m.classList.toggle('open');}
  if(b)b.addEventListener('click',tog);if(bd)bd.addEventListener('click',tog);
  document.querySelectorAll('.mobile a').forEach(function(a){a.addEventListener('click',function(){document.body.classList.remove('menu-open');if(m)m.classList.remove('open');});});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.14});
  document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});
  var co=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var el=e.target,t=parseInt(el.dataset.to,10),s=0,st=t/60;
    (function r(){s+=st;if(s<t){el.textContent=Math.floor(s);requestAnimationFrame(r);}else{el.textContent=t;}})();co.unobserve(el);});},{threshold:.5});
  document.querySelectorAll('.num[data-to]').forEach(function(el){co.observe(el);});
  var lb=document.querySelector('.lightbox');
  if(lb){document.querySelectorAll('.gallery a').forEach(function(a){a.addEventListener('click',function(ev){ev.preventDefault();lb.querySelector('img').src=a.getAttribute('href');lb.classList.add('open');});});
   lb.addEventListener('click',function(ev){if(ev.target!==lb.querySelector('img'))lb.classList.remove('open');});
   document.addEventListener('keydown',function(e){if(e.key==='Escape')lb.classList.remove('open');});}
});
document.addEventListener('DOMContentLoaded',function(){
  var box=document.getElementById('calc-app');if(!box)return;
  var EN=document.documentElement.lang==='en';
  var LOCALE=EN?'en-GB':'fr-FR';
  var WA_NUMBER='233266589034';
  var HOUSING={none:0,gh:85000,wk:100000,ho2:65000,r3:55000};
  var prog='general',house='gh',addon=false;
  function fmt(n){return n.toLocaleString(LOCALE)+' CFA';}
  function set(id,t){var el=document.getElementById(id);if(el)el.textContent=t;}
  function labelOf(id,val){var s=document.getElementById(id);var b=s?s.querySelector('button[data-val="'+val+'"]'):null;return b?b.textContent:val;}
  function bindSeg(id,cb){var s=document.getElementById(id);if(!s)return;
    s.addEventListener('click',function(e){var b=e.target.closest('button[data-val]');if(!b)return;var v=b.getAttribute('data-val');
      Array.prototype.forEach.call(s.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x.getAttribute('data-val')===v?'true':'false');});cb(v);});}
  function syncAddon(){var f=document.getElementById('field-addon'),c=document.getElementById('s-addon');if(!f||!c)return;
    var only=prog==='individual';f.hidden=only;if(only&&c.checked){c.checked=false;addon=false;}}
  function monthsVal(){var m=document.getElementById('months');return m?(parseInt(m.value,10)||1):1;}
  function updateWa(total,months){var a=document.getElementById('calc-wa');if(!a)return;
    var houseTxt=house==='none'?(EN?'no housing':'sans logement'):labelOf('seg-house',house);
    var lines=EN
      ?['Hello WAS Institute,','I would like information. Here is my estimate:','Course: '+labelOf('seg-prog',prog),
        addon?'Computer course as an add-on: yes':null,'Length: '+months+' month(s)','Accommodation: '+houseTxt,
        'Housing total: '+fmt(total),'Tuition: on request (please confirm)','Could you confirm the course and housing details?']
      :['Bonjour WAS Institute,','Je souhaite des informations. Voici mon estimation :','Cours : '+labelOf('seg-prog',prog),
        addon?"Cours d\u2019informatique en plus : oui":null,'Dur\u00e9e : '+months+' mois','Logement : '+houseTxt,
        'Total logement : '+fmt(total),'Formation : sur demande (\u00e0 valider)','Pouvez-vous me confirmer les cours et le logement ?'];
    lines=lines.filter(function(x){return x;});
    a.href='https://wa.me/'+WA_NUMBER+'?text='+encodeURIComponent(lines.join('\n'));}
  function calc(){var months=monthsVal();var h=HOUSING[house]*months;
    set('r-prog',labelOf('seg-prog',prog));set('r-months',months+(EN?' month(s)':' mois'));
    set('r-form',EN?'On request (to confirm)':'Sur demande (\u00e0 valider)');
    set('r-addon',EN?'On request (to confirm)':'Sur demande (\u00e0 valider)');
    var rowAdd=document.getElementById('row-addon');if(rowAdd)rowAdd.hidden=!(addon&&prog!=='individual');
    set('r-house',h?fmt(h):(EN?'none':'sans logement'));set('r-total',fmt(h));updateWa(h,months);}
  bindSeg('seg-prog',function(v){prog=v;syncAddon();calc();});
  bindSeg('seg-house',function(v){house=v;calc();});
  var m=document.getElementById('months');if(m)m.addEventListener('change',calc);
  var c=document.getElementById('s-addon');if(c)c.addEventListener('change',function(){addon=c.checked;calc();});
  syncAddon();calc();
});
