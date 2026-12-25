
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
