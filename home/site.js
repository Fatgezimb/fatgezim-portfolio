{
const $=i=>document.getElementById(i),root=document.documentElement,mq=matchMedia('(prefers-color-scheme:dark)');
const dark=()=>root.dataset.theme?root.dataset.theme==='dark':mq.matches;
const label=()=>{$('theme').textContent=dark()?'Light':'Dark';$('theme').setAttribute('aria-label',dark()?'Switch to light mode':'Switch to dark mode')};
try{const t=localStorage.getItem('zim-theme');if(t)root.dataset.theme=t}catch(e){}
label();mq.addEventListener('change',label);new MutationObserver(label).observe(root,{attributes:true,attributeFilter:['data-theme']});
$('theme').addEventListener('click',()=>{root.dataset.theme=dark()?'light':'dark';try{localStorage.setItem('zim-theme',root.dataset.theme)}catch(e){}});
const menu=o=>{$('nav').classList.toggle('open',o);$('menu').setAttribute('aria-expanded',o);$('menu').textContent=o?'Close':'Menu'};
$('menu').addEventListener('click',()=>menu(!$('nav').classList.contains('open')));
$('nav').addEventListener('click',e=>{if(e.target.closest('a'))menu(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&$('nav').classList.contains('open')){menu(false);$('menu').focus()}});
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const seen=new IntersectionObserver(es=>es.forEach(({target:v,isIntersecting:i})=>{if(!i)v.pause();else if(!calm&&!v.dataset.off)v.play().catch(()=>{})}),{threshold:.35});
document.querySelectorAll('video').forEach(v=>{const b=document.createElement('button');b.type='button';b.className='pp';
const s=()=>{b.textContent=v.paused?'Play':'Pause';b.setAttribute('aria-label',b.textContent+' recording')};
b.addEventListener('click',()=>{if(v.paused){delete v.dataset.off;v.play().catch(()=>{})}else{v.dataset.off=1;v.pause()}});
v.addEventListener('play',s);v.addEventListener('pause',s);b.classList.add(v.className);s();v.closest('figure').querySelector('figcaption').append(b);seen.observe(v)});
$('print')?.addEventListener('click',()=>print());
$('copy')?.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('fatgezimbela1@gmail.com');$('said').textContent='Email address copied.'}catch(e){$('said').textContent='Copying didn’t work here. The address is shown above.'}});
}
