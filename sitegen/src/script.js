(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement;
// intro (home, once per session)
const intro=$('.intro');
function ready(){document.body.classList.add('ready')}
if(intro){
  let seen=false;try{seen=sessionStorage.getItem('mcintro')==='1'}catch(e){}
  if(RM||seen){intro.remove();ready()}
  else{
    try{sessionStorage.setItem('mcintro','1')}catch(e){}
    document.body.style.overflow='hidden';
    const done=()=>{if(!intro.isConnected)return;intro.classList.add('go');document.body.style.overflow='';ready();setTimeout(()=>intro.remove(),1150)};
    const t=setTimeout(done,2500);
    intro.querySelector('button').addEventListener('click',()=>{clearTimeout(t);done()});
    addEventListener('keydown',e=>{if(e.key==='Escape'){clearTimeout(t);done()}});
  }
}else ready();
// scroll progress + parallax var + nav state + mobile bar
const nav=$('.nav'),mbar=$('.mbar'),prog=$('.prog');
const darkTop=$('.hero,.phero');
function onScroll(){
  const h=root.scrollHeight-innerHeight,y=scrollY;
  prog&&prog.style.setProperty('--sp',h>0?(y/h).toFixed(4):0);
  if(nav&&darkTop){nav.classList.toggle('onDark',y<darkTop.offsetHeight-80)}
  mbar&&mbar.classList.toggle('show',y>innerHeight*.6);
  if(!RM)$$('.giant').forEach(g=>{const r=g.parentElement.getBoundingClientRect();const p=Math.max(-1,Math.min(1,(innerHeight/2-(r.top+r.height/2))/innerHeight));g.style.setProperty('--p',p.toFixed(3))});
  $$('.tl').forEach(tl=>{const r=tl.getBoundingClientRect();const p=Math.max(0,Math.min(1,(innerHeight*.7-r.top)/r.height));tl.style.setProperty('--tp',p.toFixed(3));$$('.st',tl).forEach(s=>{if(s.getBoundingClientRect().top<innerHeight*.7)s.classList.add('lit')})});
}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll();
// mobile menu
const bg=$('.burger'),mn=$('#mnav');
if(bg&&mn){
  const set=o=>{bg.setAttribute('aria-expanded',o);mn.classList.toggle('open',o);document.body.style.overflow=o?'hidden':'';if(o)$('a',mn).focus()};
  bg.addEventListener('click',()=>set(bg.getAttribute('aria-expanded')!=='true'));
  addEventListener('keydown',e=>{if(e.key==='Escape'&&mn.classList.contains('open')){set(false);bg.focus()}});
  $$('a',mn).forEach(a=>a.addEventListener('click',()=>set(false)));
}
// demo pill
const dm=$('.demo');if(dm){$('button',dm).addEventListener('click',()=>dm.remove())}
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -5% 0px'});
$$('[data-r],.dial,[data-odo],.shine').forEach(el=>RM?el.classList.add('in'):io.observe(el));
// odometer
function buildOdo(el){
  const v=el.dataset.odo;el.setAttribute('aria-hidden','true');el.innerHTML='';
  [...v].forEach(ch=>{
    if(/\d/.test(ch)){const c=document.createElement('span');c.className='col';for(let i=0;i<=9;i++){const s=document.createElement('span');s.textContent=i;c.appendChild(s)}c.dataset.d=ch;el.appendChild(c)}
    else{const s=document.createElement('span');s.className=ch==='+'||ch==='★'?'st':'';s.textContent=ch;el.appendChild(s)}
  });
}
$$('[data-odo]').forEach(el=>{
  if(RM)return; buildOdo(el);
  const go=()=>$$('.col',el).forEach((c,i)=>{c.style.transitionDelay=(i*.12)+'s';c.style.transform=`translateY(-${c.dataset.d}em)`});
  const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){go();o.disconnect()}},{threshold:.3});o.observe(el);
});
// tilt + magnetic
if(!RM&&matchMedia('(hover:hover)').matches){
  $$('[data-tilt]').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateY(${x*7}deg) rotateX(${-y*7}deg) translateY(-4px)`});c.addEventListener('pointerleave',()=>c.style.transform='')});
  $$('.mag').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')});
}
// dental arch selector
$$('.dent').forEach(d=>{
  const ts=$$('.tooth',d),cat=$('.say .cat',d),h=$('.say h3',d),p=$('.say p',d),a=$('.say a',d);let i=0,timer=null,vis=false,user=false;
  const show=k=>{i=k;ts.forEach((t,j)=>{t.classList.toggle('on',j===k);t.setAttribute('aria-pressed',j===k)});const t=ts[k];cat.textContent=t.dataset.cat;h.textContent=t.dataset.n;p.textContent=t.dataset.d;a.href=t.dataset.h;a.textContent='More on '+t.dataset.n.toLowerCase()+' →'};
  ts.forEach((t,k)=>{t.addEventListener('mouseenter',()=>{user=true;show(k)});t.addEventListener('focus',()=>{user=true;show(k)});t.addEventListener('click',()=>{user=true;show(k)});
    t.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const n=(k+(e.key==='ArrowRight'?1:-1)+ts.length)%ts.length;ts[n].focus()}})});
  d.addEventListener('mouseleave',()=>{user=false});
  show(0);
  if(!RM){timer=setInterval(()=>{if(vis&&!user&&!document.hidden)show((i+1)%ts.length)},2300);new IntersectionObserver(es=>{vis=es[0].isIntersecting}).observe(d)}
});
// breathing orb
$$('.orb').forEach(o=>{
  const btn=(o.closest('.breathe')||document).querySelector('[data-breathe]'),l=$('.lbl',o);let run=false,tm=null;
  const steps=[['inhale','Breathe in',4000],['hold','Hold',4000],['exhale','Breathe out',6000]];
  const step=k=>{if(!run)return;const [c,t,ms]=steps[k];o.classList.remove('inhale','hold','exhale');o.classList.add(c);l.innerHTML=t+'<small>'+(ms/1000)+' seconds</small>';tm=setTimeout(()=>step((k+1)%3),ms)};
  btn&&btn.addEventListener('click',()=>{run=!run;btn.setAttribute('aria-pressed',run);btn.querySelector('span').textContent=run?'Pause':'Start a 14-second breath';clearTimeout(tm);if(run)step(0);else{o.classList.remove('inhale','hold','exhale');l.innerHTML='Ready?<small>tap start</small>'}});
});
// reviews carousel
$$('.rv').forEach(rv=>{
  const tk=$('.tk',rv),sl=$$('.sl',rv),dots=$('.dots',rv);let i=0,tm=null,paused=false;
  sl.forEach((s,k)=>{const b=document.createElement('button');b.setAttribute('aria-label','Review '+(k+1));b.addEventListener('click',()=>go(k));dots.appendChild(b)});
  const go=k=>{i=(k+sl.length)%sl.length;tk.style.transform=`translateX(-${i*100}%)`;$$('button',dots).forEach((b,j)=>b.setAttribute('aria-current',j===i));sl.forEach((s,j)=>s.setAttribute('aria-hidden',j!==i))};
  $('.prev',rv).addEventListener('click',()=>go(i-1));$('.next',rv).addEventListener('click',()=>go(i+1));
  rv.addEventListener('mouseenter',()=>paused=true);rv.addEventListener('mouseleave',()=>paused=false);rv.addEventListener('focusin',()=>paused=true);rv.addEventListener('focusout',()=>paused=false);
  let sx=null;tk.addEventListener('pointerdown',e=>sx=e.clientX);tk.addEventListener('pointerup',e=>{if(sx!==null&&Math.abs(e.clientX-sx)>40)go(i+(e.clientX<sx?1:-1));sx=null});
  go(0);if(!RM)tm=setInterval(()=>{if(!paused&&!document.hidden)go(i+1)},6500);
});
// compare slider
$$('.cmp').forEach(c=>{const r=$('input',c);const set=v=>c.style.setProperty('--c',v+'%');r.addEventListener('input',()=>set(r.value));set(r.value);
  if(!RM){const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){o.disconnect();let t=0;const a=()=>{t+=1/60;const v=50+Math.sin(t*3)*16*Math.max(0,1-t/1.6);set(v);if(t<1.6)requestAnimationFrame(a);else set(r.value)};requestAnimationFrame(a)}},{threshold:.5});o.observe(c)}});
// hotspot labels fit
function fitHs(){$$('.pin').forEach(p=>{p.classList.remove('rev');const l=$('.pl',p);if(!l)return;const r=l.getBoundingClientRect();if(r.right>innerWidth-8)p.classList.add('rev')})}
addEventListener('load',fitHs);addEventListener('resize',fitHs);fitHs();
// appointment form -> prefilled email
const f=$('#apptForm');
if(f){f.addEventListener('submit',e=>{e.preventDefault();if(!f.reportValidity())return;const d=new FormData(f);
  const days=d.getAll('days').join(', ')||'Any day',times=d.getAll('time').join(', ')||'Any time';
  const body=`Name: ${d.get('name')}\nPhone: ${d.get('phone')}\nEmail: ${d.get('email')}\nCurrent patient: ${d.get('current')||'-'}\nReferred by: ${d.get('ref')||'-'}\nPreferred days: ${days}\nPreferred time: ${times}\n\n${d.get('msg')||''}`;
  location.href='mailto:mcalpindental@gmail.com?subject='+encodeURIComponent('Appointment request — '+d.get('name'))+'&body='+encodeURIComponent(body)})}
// footer year
$$('[data-year]').forEach(y=>y.textContent=new Date().getFullYear());
})();
