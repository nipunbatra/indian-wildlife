'use strict';
const $ = q => document.querySelector(q);
const all = q => [...document.querySelectorAll(q)];
const revisions = [
  ['First fan', 'Built the lapis breast, a 17-stem crest and seven tiers of plumage. The large, glossy eyespots nearly touch.'],
  ['Fine barbs', 'Reduced the eyespots and opened up the space behind the crest. Curved strands now catch the light between quills.'],
  ['The herd', 'Added the elephant and calf on the left and two chital on the right. The fan still hides the calf’s trunk.'],
  ['Lotus pond', 'Moved both groups back, straightened the deer’s stance and set the scene on water below six wooded ridges.'],
  ['Canopy', 'Framed the sunrise with overhanging branches, yellow blossoms and drifting pollen. The elephants sit deep in shadow.'],
  ['First Light', 'Lit the elephants from behind and above, separated the sun from the leaves and added fine veins to the lotus petals.'],
  ['Crest & mantle', 'Reshaped the neck and beak, set a smaller eye into a dark mask and replaced each rounded crest tip with a spray of fine strands.'],
  ['Feather by feather', 'Built 157 individually pivoted feathers in eight tiers. Narrow barbs let light through the outer edge of the train.'],
  ['Skin & coat', 'Carved wrinkles into the elephants’ skin and gave the trunks a curling tip. The chital’s spots now follow the ribs and shoulders beneath short guard hairs.'],
  ['Forest light', 'Layered tree crowns in morning haze, thinned the grass around the animals and softened the shoreline rocks.'],
  ['Rising train', 'Moved the camera around the bird as it lifts and spreads the train. This view catches it partway through the opening.'],
  ['Full spread', 'Widened the camera path to keep the crest, antlers and feet in view. Softer highlights reveal detail in the outer eyespots.']
];
const frames = [['lotus','Lotus'],['elephants','Elephants'],['chital','Chital'],['crown','Peacock'],['lake','Full lake']];
const video=$('#film video'), film=$('#film'), viewer=$('#viewer'), bench=$('.bench'), stage=$('.stage');
const before=$('#before'), after=$('#after'), divider=$('#divider'), left=$('#left'), right=$('#right'), angle=$('#angle');
const latest=revisions.length;
let detail='wide';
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
  btn.innerHTML='<small>'+fmt(i+1)+'</small><img loading="lazy" alt="" src="media/thumbs/'+fmt(i+1)+'.webp"><strong>'+name+'</strong><span>'+note+'</span>'+icon('split');
  const start=i===0?1:i===11?6:i, end=i===0?2:i+1;
  btn.title='Compare '+fmt(start)+' with '+fmt(end);
  btn.onclick=()=>{
    left.value=start;
    right.value=end;
    detail=({7:'peacock',9:'elephants'})[end]||'wide';
    openView('compare');
  };
  $(i<6?'#earlier':'#versions').prepend(btn);
}
left.value=6;right.value=latest;
for(const [i,[name,label]] of frames.entries()){
  const b=document.createElement('button');
  b.innerHTML='<div><img loading="lazy" alt="" src="media/ii/'+name+'.webp"></div><span><small>'+fmt(i+1)+'</small>'+label+'</span>';
  b.onclick=()=>{shot=name;openView('view')};
  $('#roll').append(b);
  const c=document.createElement('button');
  c.textContent=label;c.dataset.shot=name;c.onclick=()=>{shot=name;resetView();show()};
  $('.choices').append(c);
}
function edition(n){
  if(Number(n)===latest)return 'media/ii/cover.webp';
  return 'media/editions/'+fmt(n)+'.webp';
}
function loadInto(el,url,seq){
  const pic=new Image();
  pic.src=url;
  return pic.decode().then(()=>{
    if(seq!==change)return;
    el.src=url;
    return el.decode();
  });
}
function highRes(seq){
  if((compare&&detail!=='wide')||zoom<=1.4||(!compare&&(shot!=='lake'||+angle.value)))return;
  const items=compare?[[before,left.value],[after,right.value]]:[[after,latest]];
  for(const [el,n] of items){
    if([6,latest].includes(+n)&&!el.src.endsWith('8k.jpg')){
      const url=+n===6?'media/first-light-8k.jpg':'media/ii/first-light-8k.jpg';
      loadInto(el,url,seq).catch(()=>{});
    }
  }
}
let highTimer;
// The close-up plates use the same camera across studies 06–12.
const observations={
  peacock:[
    [6,'The first crest has smooth oval tips. A gold ring surrounds the eye, above a small ivory cheek patch.'],
    [7,'Fine blue strands replace the crest tips. A stripe crosses the brow, and pale cheek feathers follow the dark eye mask.'],
    [8,'The smaller eyespots sit among separate green barbs. Look between them for the pale shafts.'],
    [11,'Halfway through the lift, the quills bunch behind the head. The bird turns as the train opens.'],
    [12,'A narrow crest and dark eye stand out against the open train. Fine blue feathers overlap down the neck.']
  ],
  elephants:[
    [6,'The smooth hide catches a band of sunlight across the back. Both trunks form a single, rounded curve.'],
    [9,'Folds wrap around the knees and the trunk. Watch the finer creases where the ear joins the head.'],
    [10,'Tree crowns behind the herd soften the outline of the distant hills. The calf’s feet meet rings in the shallows.'],
    [12,'Raking light picks up the wrinkles along the flank. A smaller catchlight sits under the brow.']
  ],
  chital:[
    [6,'Bright spots sit in relief on the coats. The foreground deer has a smooth chest and a broad white throat.'],
    [9,'The spots follow the shoulders and flanks. Fine hairs break the outline of the back, and the legs taper at the joints.'],
    [10,'Darker trees trace the line of the stag’s neck. Lower grasses leave the feet visible at the edge of the bank.'],
    [12,'Look for the small white markings on the muzzle and throat, the uneven rows of spots and the forked antlers.']
  ]
};
function annotation(n){
  if(detail==='wide')return revisions[n-1][1];
  return observations[detail].findLast(([from])=>n>=from)[1];
}
function show(){
  const canInspect=compare&&Math.min(+left.value,+right.value)>=6;
  if(!canInspect)detail='wide';
  $('.lenses').hidden=!canInspect;
  pressed('[data-detail]',b=>b.dataset.detail===detail);
  updateLink();
  const seq=++change;
  const loads=[];
  $('#loading').textContent='';
  setTimeout(()=>{if(seq===change&&stage.hasAttribute('aria-busy'))$('#loading').textContent='Loading artwork…'},280);
  stage.setAttribute('aria-busy','true');
  if(compare){
    for(const [s,el,info] of [[left,before,'#leftNote'],[right,after,'#rightNote']]){
      const url=detail==='wide'?edition(s.value):'media/details/'+fmt(s.value)+'-'+detail+'.webp';
      loads.push(loadInto(el,url,seq));
      const label=revisions[+s.value-1][0];
      el.alt=detail==='wide'?label:label+' · '+detail;
      $(info).textContent=annotation(+s.value);
    }
  }else{
    const lake=shot==='lake', a=Number(angle.value);
    angle.disabled=!lake;
    angle.style.setProperty("--fill",((a+9)/18*100)+"%");
    $('#deg').textContent=lake?(a>0?'+':'')+a+'°':'—';
    const url=lake&&!a?edition(latest):'media/ii/views/'+(lake?a:shot)+'.webp';
    loads.push(loadInto(after,url,seq));
    after.alt=frames.find(([k])=>k===shot)[1];
    pressed('[data-shot]',b=>b.dataset.shot===shot);
    $('#original').href=lake&&!a?'media/ii/first-light-8k.jpg':url;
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
  fanStop();
  if(!viewer.open)viewer.showModal();
  resetView();
  show();
}
all('[data-mode]').forEach(b=>b.onclick=()=>{
  if(!viewer.open){shot='lake';detail='wide';left.value=6;right.value=latest}
  openView(b.dataset.mode)
});
all('[data-detail]').forEach(b=>b.onclick=()=>{detail=b.dataset.detail;resetView();show()});
angle.oninput=show;
let prefetched=false;
function warm(){
  if(prefetched||navigator.connection?.saveData)return;
  prefetched=true;
  for(let k=1;k<=9;k++)for(const d of [-1,1]){
    const im=new Image();im.fetchPriority='low';im.src='media/ii/views/'+k*d+'.webp';
  }
}
angle.onpointerdown=warm;
function pair(s,t){
  if(s.value===t.value)t.value=+s.value===latest?6:latest;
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
const cut=$('#cut');
const chapters={
  6:[[0,'Lotus'],[5,'Elephants'],[11,'Chital'],[16,'Peacock'],[22,'Full lake']],
  12:[[0,'Lotus'],[4,'Elephants'],[9,'Chital'],[13,'Peacock'],[16,'Opening'],[25,'Full fan']]
};
let score='first-light', cue=null;
function playFilm(){
  $('.notice').textContent='';
  video.play().catch(e=>{
    if(e.name==='NotAllowedError')$('.notice').textContent='Press play to start the film.';
  });
}
function highlightShot(){
  const index=chapters[cut.value].findLastIndex(([t])=>video.currentTime>=t);
  all('.chapters button').forEach((b,i)=>{
    b.classList.toggle('playing',i===index);
    if(i===index)b.setAttribute('aria-current','true');
    else b.removeAttribute('aria-current');
  });
}
function filmRoute(t){
  setRoute('film'+(t||cut.value==='6'?'='+cut.value+(t?','+Math.floor(t):''):''));
}
function seek(t){
  if(video.readyState>=1){
    cue=null;
    video.currentTime=t;
  }else cue=t;
}
function loadCut(version,time,resume){
  cut.value=version;
  const prefix=version===12?'media/ii/':'media/';
  const source=prefix+score+'.mp4';
  $('.notice').textContent='';
  $('.chapters').replaceChildren();
  for(const [t,name] of chapters[version]){
    const jump=document.createElement('button');
    jump.innerHTML='<small>00:'+fmt(t)+'</small>'+name;
    jump.onclick=()=>{seek(t);filmRoute(t);playFilm()};
    $('.chapters').append(jump);
  }
  video.preload='auto';
  if(!time)video.poster=prefix+'cover.webp';
  else video.removeAttribute('poster');
  if(video.getAttribute('src')!==source||video.error){
    video.src=source;
  }
  seek(time);
  highlightShot();
  if(resume)playFilm();
  else video.pause();
}
function openFilm(version=12,time=0,autoplay=true){
  fanStop();
  if(!film.open)film.showModal();
  loadCut(version,time,autoplay);
  filmRoute(time);
}
function switchCut(version){
  const t=cue??(video.ended?0:video.currentTime);
  loadCut(version,t,!video.paused);
  filmRoute(t);
}
video.onloadedmetadata=()=>{
  if(cue!==null&&film.open)seek(cue);
};
video.ontimeupdate=highlightShot;
video.onplaying=()=>$('.notice').textContent='';
video.onerror=()=>$('.notice').textContent='Film unavailable. Try reloading or download the 4K file.';
$('#watch').onclick=()=>openFilm();
$('#in-film').onclick=()=>openFilm(12,16);
cut.onchange=()=>switchCut(+cut.value);
film.onclose=()=>{video.pause();cue=null;setRoute('')};
all('[data-score]').forEach(b=>b.onclick=()=>{
  if(score===b.dataset.score)return;
  score=b.dataset.score;
  pressed('[data-score]',el=>el===b);
  switchCut(+cut.value);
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
  setRoute(compare?'compare='+left.value+'-'+right.value+(detail==='wide'?'':','+detail):'view='+shot+(+angle.value?','+angle.value:''));
}
function followLink(){
  const f=location.hash.match(/^#film(?:=(6|12)(?:,([0-9]|[12][0-9]|3[01]))?)?$/);
  const c=location.hash.match(/^#compare(?:=([1-9]|1[0-2])-([1-9]|1[0-2])(?:,(peacock|elephants|chital))?)?$/);
  const v=location.hash.match(/^#view=([a-z]+)(?:,(-?[0-9]))?$/);
  if(c){
    left.value=c[1]||6;right.value=c[2]||latest;
    detail=c[3]||'wide';openView('compare');
  }else if(v&&frames.some(([name])=>name===v[1])){
    shot=v[1];openView('view');angle.value=v[2]||0;show();
  }else if(f){
    openFilm(+(f[1]||12),+(f[2]||0),false);
  }
}
viewer.onclose=()=>setRoute('');
window.addEventListener('hashchange',followLink);

/* Fixed-camera study. Load the requested position first, then nearby ones.
   The displayed image stays in place until the replacement has decoded. */
const plumage=$('#plumage'), scrub=$('#spread'), toggle=$('#fanplay');
const fanCache=new Map();
let playing=false, ticker, edit=0, dragging=false;
function fanFrame(index){
  // Retain a small window of decoded poses on phones.
  if(fanCache.size>13){
    for(const key of fanCache.keys())if(Math.abs(key-index)>7)fanCache.delete(key);
  }
  if(!fanCache.has(index)){
    const image=new Image();
    image.src='media/ii/fan/'+fmt(index)+'.webp';
    fanCache.set(index,image.decode().then(()=>image).catch(err=>{
      fanCache.delete(index);
      throw err;
    }));
  }
  return fanCache.get(index);
}
function anticipate(n){
  if(navigator.connection?.saveData)return;
  for(const delta of [1,2,-1,3,-2,4,-3]){
    const i=n+delta;
    if(i>=0&&i<=48)fanFrame(i).catch(()=>{});
  }
}
const motion=$('#motion'), statusLine=$('#buffering');
let liveTick;
function fanStop(){
  playing=false;
  clearTimeout(ticker);
  cancelAnimationFrame(liveTick);
  motion.pause();
  statusLine.textContent='';
  toggle.innerHTML=icon('play');
  toggle.setAttribute('aria-label',+scrub.value===48?'Replay the opening':'Open the train');
}
function position(n){
  const step=Math.round(n);
  scrub.value=step;
  scrub.style.setProperty('--fill',n/48*100+'%');
  const desc=step===0?'Folded':step<=13?'Rising':step<43?'Spreading':'Full display';
  scrub.setAttribute('aria-valuetext',desc+', step '+(step+1)+' of 49');
  plumage.alt='Peacock train, '+desc.toLowerCase();
}
async function pose(n){
  const request=++edit;
  position(n);
  const wait=setTimeout(()=>{if(request===edit)statusLine.textContent='Loading the next pose…'},400);
  try{
    const image=await fanFrame(n);
    if(edit!==request)return;
    statusLine.textContent='';
    plumage.src=image.src;
    motion.classList.remove('visible');
    anticipate(n);
    if(playing){
      if(n===48)fanStop();
      else ticker=setTimeout(()=>pose(n+1),9000/48);
    }else toggle.setAttribute('aria-label',n===48?'Replay the opening':'Open the train');
  }catch{
    if(request===edit){
      fanStop();
      statusLine.textContent='Pose unavailable. Move the slider to try again.';
    }
  }finally{clearTimeout(wait)}
}
// Playback uses all 217 frames. Scrubbing uses smaller individual renders
// so dragging on a phone does not require a new video seek at every step.
function trackMotion(){
  if(!playing)return;
  position(Math.min(motion.currentTime/9,1)*48);
  liveTick=requestAnimationFrame(trackMotion);
}
motion.onended=()=>{position(48);fanStop()};
motion.onerror=()=>{cancelAnimationFrame(liveTick);if(playing)pose(+scrub.value)};
toggle.onclick=async()=>{
  if(playing){fanStop();return}
  playing=true;
  toggle.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path stroke-width="4" d="M8 5v14M16 5v14"/></svg>';
  toggle.setAttribute('aria-label','Pause the opening');
  const n=+scrub.value===48?0:+scrub.value;
  if(motion.error||!motion.canPlayType('video/mp4'))return pose(n);
  const request=++edit;
  position(n);
  const wait=setTimeout(()=>{if(request===edit&&playing)statusLine.textContent='Loading the opening…'},550);
  try{
    motion.currentTime=n*9/48;
    await motion.play();
    if(request!==edit||!playing)return;
    statusLine.textContent='';
    motion.classList.add('visible');
    trackMotion();
  }catch{
    if(request===edit&&playing)pose(n);
  }finally{clearTimeout(wait)}
};
$('#rewind').onclick=()=>{fanStop();pose(0)};
scrub.oninput=()=>{fanStop();pose(+scrub.value)};
const panel=$('.fanframe');
function trace(e){
  const r=panel.getBoundingClientRect();
  const n=clamp(Math.round(48*(e.clientX-r.left)/r.width),0,48);
  if(n!==+scrub.value)pose(n);
}
panel.onpointerdown=e=>{
  if(e.button!==0)return;
  dragging=true;
  panel.setPointerCapture(e.pointerId);
  fanStop();trace(e);
};
panel.onpointermove=e=>{if(dragging)trace(e)};
panel.onlostpointercapture=panel.onpointercancel=()=>{dragging=false};
new IntersectionObserver(changes=>{
  if(changes[0].isIntersecting)anticipate(+scrub.value);
  else fanStop();
}).observe(panel);
$('.trainlink').addEventListener('click',()=>{fanStop();pose(0)});
followLink();
