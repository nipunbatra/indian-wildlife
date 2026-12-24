'use strict';
const $ = q => document.querySelector(q);
const all = q => [...document.querySelectorAll(q)];
const revisions = [
  ['First fan', 'Built the lapis breast, a 17-stem crest and seven tiers of plumage. The large, glossy eyespots nearly touch.'],
  ['Fine barbs', 'Reduced the eyespots and opened up the space behind the crest. Curved strands now catch the light between quills.'],
  ['The herd', 'Added the elephant and calf on the left and two chital on the right. The fan still hides the calf’s trunk.'],
  ['Lotus pond', 'Moved both groups back, straightened the deer’s stance and set the scene on water below six wooded ridges.'],
  ['Canopy', 'Framed the sunrise with overhanging branches, yellow blossoms and drifting pollen. The elephants sit deep in shadow.'],
  ['First Light', 'Lit the elephants from behind and above, separated the sun from the leaves and added fine veins to the lotus petals.']
];
const frames = [['lotus','Lotus'],['elephants','Elephants'],['chital','Chital'],['crown','Peacock'],['lake','Full lake']];
const video=$('video'), film=$('#film'), viewer=$('#viewer'), bench=$('.bench'), stage=$('.stage');
const before=$('#before'), after=$('#after'), divider=$('#divider'), left=$('#left'), right=$('#right'), angle=$('#angle');
let shot='lake', compare=false, zoom=1, x=0, y=0, split=50, change=0;
const fmt=i=>String(i).padStart(2,'0');
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const icon=name=>'<svg aria-hidden="true"><use href="#'+name+'"/></svg>';
function pressed(list, active){
  all(list).forEach(b=>b.setAttribute('aria-pressed',String(active(b))));
}
for(const [i,[name,note]] of revisions.entries()){
  for(const s of [left,right])s.add(new Option(fmt(i+1)+'  ·  '+name,i+1));
  const btn=document.createElement('button');
  btn.innerHTML='<small>'+fmt(i+1)+'</small><img loading="lazy" alt="" src="'+edition(i+1)+'"><strong>'+name+'</strong><span>'+note+'</span>'+icon('split');
  btn.title='Compare '+name+' with '+(i===5?'Canopy':'First Light');
  btn.onclick=()=>{left.value=i===5?5:i+1;right.value=6;openView('compare')};
  $('#versions').append(btn);
}
left.value=1;right.value=6;
for(const [i,[name,label]] of frames.entries()){
  const b=document.createElement('button');
  b.innerHTML='<div><img loading="lazy" alt="" src="media/'+name+'.webp"></div><span><small>'+fmt(i+1)+'</small>'+label+'</span>';
  b.onclick=()=>{shot=name;openView('view')};
  $('#roll').append(b);
  const c=document.createElement('button');
  c.textContent=label;c.dataset.shot=name;c.onclick=()=>{shot=name;resetView();show()};
  $('.choices').append(c);
}
function edition(n){
  return Number(n)===6?'media/cover.webp':'media/editions/'+fmt(n)+'.webp';
}
function loadInto(el,url,seq){
  const pic=new Image();
  pic.src=url;
  return pic.decode().then(()=>{if(seq===change)el.src=url});
}
function highRes(seq){
  if(zoom<=1.4||(!compare&&(shot!=='lake'||+angle.value)))return;
  const items=compare?[[before,left.value],[after,right.value]]:[[after,6]];
  for(const [el,n] of items){
    if(+n===6&&!el.src.endsWith('8k.jpg'))loadInto(el,'media/first-light-8k.jpg',seq).catch(()=>{});
  }
}
let highTimer;
function show(){
  updateLink();
  const seq=++change;
  const loads=[];
  $('#loading').textContent='';
  setTimeout(()=>{if(seq===change&&stage.hasAttribute('aria-busy'))$('#loading').textContent='Loading artwork…'},280);
  stage.setAttribute('aria-busy','true');
  if(compare){
    for(const [s,el,info] of [[left,before,'#leftNote'],[right,after,'#rightNote']]){
      loads.push(loadInto(el,edition(s.value),seq));
      const [label,desc]=revisions[+s.value-1];
      el.alt=label;$(info).textContent=desc;
    }
  }else{
    const lake=shot==='lake', a=Number(angle.value);
    angle.disabled=!lake;
    $('#deg').textContent=lake?(a>0?'+':'')+a+'°':'—';
    const url=lake&&!a?edition(6):'media/views/'+(lake?a:shot)+'.webp';
    loads.push(loadInto(after,url,seq));
    after.alt=frames.find(([k])=>k===shot)[1];
    pressed('[data-shot]',b=>b.dataset.shot===shot);
    $('#original').href=lake&&!a?'media/first-light-8k.jpg':url;
    $('#original span').textContent=lake?a?'HD':'8K':'4K';
  }
  Promise.all(loads).then(()=>{
    if(seq!==change)return;
    stage.removeAttribute('aria-busy');$('#loading').textContent='';highRes(seq);
  }).catch(()=>{if(seq===change){stage.removeAttribute('aria-busy');$('#loading').textContent='Image unavailable. Choose another view or reload.'}});
}
function openView(mode){
  compare=mode==='compare';
  bench.dataset.compare=String(compare);
  pressed('.tabs button',b=>b.dataset.mode===mode);
  if(!viewer.open)viewer.showModal();
  resetView();
  show();
}
all('[data-mode]').forEach(b=>b.onclick=()=>{
  if(!viewer.open){shot='lake';left.value=1;right.value=6}
  openView(b.dataset.mode)
});
angle.oninput=show;
let prefetched=false;
function warm(){
  if(prefetched||navigator.connection?.saveData)return;
  prefetched=true;
  for(let k=1;k<=9;k++)for(const d of [-1,1]){
    const im=new Image();im.fetchPriority='low';im.src='media/views/'+k*d+'.webp';
  }
}
angle.onpointerdown=warm;
function pair(s,t){
  if(s.value===t.value)t.value=+s.value===6?1:6;
  show();
}
left.onchange=()=>pair(left,right);
right.onchange=()=>pair(right,left);
$('#swap').onclick=()=>{[left.value,right.value]=[right.value,left.value];show()};
function transform(){
  stage.classList.toggle('zoomin',zoom>1);
  const w=stage.clientWidth,h=stage.clientHeight;
  const boundX=Math.max(0,(zoom*Math.min(w,h*16/9)-w)/2);
  const boundY=Math.max(0,(zoom*Math.min(h,w*9/16)-h)/2);
  x=clamp(x,-boundX,boundX);y=clamp(y,-boundY,boundY);
  stage.style.setProperty('--px',x+'px');stage.style.setProperty('--py',y+'px');
  stage.style.setProperty('--zoom',zoom);
  $('#reset').textContent=Math.round(zoom*100)+'%';
  $('#minus').disabled=zoom<=1;$('#plus').disabled=zoom>=6;
}
function magnify(f,cx,cy){
  const r=stage.getBoundingClientRect(), next=clamp(zoom*f,1,6);
  const px=cx===undefined?0:cx-r.left-r.width/2,py=cy===undefined?0:cy-r.top-r.height/2;
  x=px-(px-x)*next/zoom;y=py-(py-y)*next/zoom;
  zoom=next;transform();
  clearTimeout(highTimer);highTimer=setTimeout(()=>highRes(change),170);
}
function divide(n){
  split=clamp(n,0,100);stage.style.setProperty('--split',split+'%');
  divider.setAttribute('aria-valuenow',Math.round(split));
}
function resetView(){zoom=1;x=0;y=0;angle.value=0;divide(50);transform()}
$('#reset').onclick=()=>{resetView();show()};
$('#plus').onclick=()=>magnify(1.5);$('#minus').onclick=()=>magnify(1/1.5);
viewer.addEventListener('keydown',e=>{
  if(['SELECT','INPUT'].includes(e.target.tagName))return;
  if(['=','+','-','0'].includes(e.key)){
    e.preventDefault();if(e.key==='0')$('#reset').click();else magnify(e.key==='-'?1/1.5:1.5);return;
  }
  if(!e.key.startsWith('Arrow'))return;
  e.preventDefault();
  const d=['ArrowLeft','ArrowUp'].includes(e.key)?-1:1;
  if(compare&&(e.target===divider||zoom===1))divide(split+3*d);
  else if(zoom>1){if(e.key==='ArrowLeft'||e.key==='ArrowRight')x-=40*d;else y-=40*d;transform()}
  else if(shot==='lake'){angle.value=Number(angle.value)+d;show()}
});
const fingers=new Map();
let drag='', dist=0;
const distance=()=>{const [a,b]=[...fingers.values()];return Math.hypot(a.x-b.x,a.y-b.y)};
stage.onpointerdown=e=>{
  if(e.button!==0)return;
  stage.setPointerCapture(e.pointerId);fingers.set(e.pointerId,{x:e.clientX,y:e.clientY});
  if(fingers.size===2){dist=distance();drag='pinch';return}
  drag=compare&&(zoom===1||divider.contains(e.target))?'split':'pan';
  if(drag==='split')moveSplit(e);
};
function moveSplit(e){const r=stage.getBoundingClientRect();divide((e.clientX-r.left)/r.width*100)}
stage.onpointermove=e=>{
  const prev=fingers.get(e.pointerId);if(!prev)return;
  fingers.set(e.pointerId,{x:e.clientX,y:e.clientY});
  if(fingers.size===2){
    const d=distance();
    if(dist>2)magnify(d/dist);dist=d;
  }else if(drag==='split')moveSplit(e);
  else if(drag==='pan'){x+=e.clientX-prev.x;y+=e.clientY-prev.y;transform()}
};
stage.onpointerup=stage.onpointercancel=stage.onlostpointercapture=e=>fingers.delete(e.pointerId);
stage.onwheel=e=>{e.preventDefault();magnify(Math.exp(clamp(-e.deltaY*.002,-.4,.4)),e.clientX,e.clientY)};
stage.ondblclick=e=>{if(!divider.contains(e.target))magnify(zoom>1?1/zoom:2,e.clientX,e.clientY)};
new ResizeObserver(transform).observe(stage);
all('.close').forEach(btn=>btn.onclick=()=>btn.closest('dialog').close());
function playFilm(){
  $('.notice').textContent='';
  video.play().catch(e=>{if(e.name!=='AbortError')$('.notice').textContent='Press play to start the film.'});
}
$('#watch').onclick=()=>{film.showModal();video.currentTime=0;playFilm()};
film.onclose=()=>video.pause();
video.onerror=()=>{$('.notice').textContent='Film unavailable. Try reloading or download the 4K file.'};
all('[data-score]').forEach(b=>b.onclick=()=>{
  video.muted=false;
  if(b.getAttribute('aria-pressed')==='true')return;
  const resume=!video.paused, t=video.ended?0:video.currentTime;
  video.onloadedmetadata=()=>{
    video.onloadedmetadata=null;
    if(t>0 && film.open)video.currentTime=t;
  };
  video.preload='auto';
  video.src='media/'+b.dataset.score+'.mp4';
  pressed('[data-score]',el=>el===b);
  if(resume)playFilm();
});
$('#quiet').onclick=()=>{video.muted=!video.muted;if(!video.volume)video.volume=1};
video.onvolumechange=()=>{
  const muted=video.muted||video.volume===0;
  $('#quiet').setAttribute('aria-pressed',String(muted));$('#quiet').textContent=muted?'Unmute':'Mute';
};

function setRoute(route){
  const hash=route?'#'+route:'';
  if(location.hash!==hash)history.replaceState(null,'',location.pathname+location.search+hash);
}
function updateLink(){
  if(!viewer.open)return;
  setRoute(compare?'compare='+left.value+'-'+right.value:'view='+shot+(+angle.value?','+angle.value:''));
}
function followLink(){
  const c=location.hash.match(/^#compare(?:=([1-6])-([1-6]))?$/);
  const v=location.hash.match(/^#view=([a-z]+)(?:,(-?[0-9]))?$/);
  if(c){
    left.value=c[1]||1;right.value=c[2]||6;openView('compare');
  }else if(v&&frames.some(([name])=>name===v[1])){
    shot=v[1];openView('view');angle.value=v[2]||0;show();
  }else if(location.hash==='#film'){
    film.showModal();
  }
}
viewer.onclose=()=>setRoute('');
film.addEventListener('close',()=>setRoute(''));
$('#watch').addEventListener('click',()=>setRoute('film'));
window.addEventListener('hashchange',followLink);
followLink();

const starts=[0,5,11,16,22];
for(const [i,[,name]] of frames.entries()){
  const jump=document.createElement('button');
  jump.innerHTML='<small>00:'+fmt(starts[i])+'</small>'+name;
  jump.onclick=()=>{video.currentTime=starts[i];playFilm()};
  $('.chapters').append(jump);
}
video.ontimeupdate=()=>{
  const index=starts.findLastIndex(t=>video.currentTime>=t);
  all('.chapters button').forEach((b,i)=>b.classList.toggle('playing',i===index));
};
