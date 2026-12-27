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
  ['Full spread', 'Widened the camera path to keep the crest, antlers and feet in view. Softer highlights reveal detail in the outer eyespots.'],
  ['Woven eyespots', 'Rebuilt each eyespot from paired, tapered strands. The cobalt centre, bronze band and green rim change colour as the feather turns.'],
  ['The alert bird', 'Connected the head turn to a bending neck. The eyelids blink and the crest keeps moving briefly after the head stops. Short tremors travel across the fan.'],
  ['At the shallows', 'The calf lowers its trunk as the adult lifts hers. Ear tips follow the folds above them, and each ribcage moves with its own breath.'],
  ['A grazing doe', 'The doe lifts her muzzle from the grass and turns towards the pond. The stag listens, the ears swivel and white tails flick.'],
  ['The wooded bank', 'Added branching tree crowns, patches of sedge, silt, and rings spreading from the elephants’ trunks. Morning light passes through the lotus petals.'],
  ['At the waterline', 'Brought the cameras down to eye level. A close view of the shivering train follows the opening before the camera returns to the whole pond.'],
  ['Around the eye', 'Reshaped the peacock’s skull and bill. The eye sits on a curved surface under two sliding lids, and the lower mandible moves independently.'],
  ['Flexible quills', 'Added a new pattern to the copper and indigo eyespots. The feather shafts bend under the weight of the train and settle after the lift.'],
  ['Folds and freckles', 'Rounded the bridge of the elephant’s nose. Folds change direction around the knees and forehead. The mottled ear bends along its rim.'],
  ['A summer coat', 'Fitted the chital’s eye into a tapered face. Fine hairs line the ears, pale fur runs beneath the jaw and cream spots wrap around the ribs.'],
  ['A change of footing', 'The calf takes a short step and the adult lifts her chin as her trunk rolls up. The doe shifts her weight, raises her head and pauses mid-chew.'],
  ['A closer look', 'The elephant’s eyelids meet in a crease below the pupil. The camera follows the calf’s step and the doe’s rising head, then holds on the peacock as the train opens.'],
  ['Under the coat', 'Joined the neck and chest into one surface. As the doe lifts her head, the muscle above the foreleg rolls beneath the spots.'],
  ['Taking weight', 'The calf’s shoulder advances as the foot lifts. A fold settles behind the elbow just after contact. The adult’s skin now wraps around the bridge of the trunk.'],
  ['Finer barbs', 'Replaced angular strands with slender, curved fibres. Look for split tips in the bronze fringe and patches of sky between the green barbs.'],
  ['After the lift', 'Long quills take longer to settle. Beside each eyespot, the fine barbs twist in short bursts that travel across the train. Watch at quarter speed.'],
  ['A living gaze', 'Reflections follow the curved eyes as the heads turn. A damp line follows each lower lid, the doe swallows and the peacock’s crest sways after a quick glance.'],
  ['A watchful morning', 'Moved closer for the first blink, followed the doe from a lower angle and held the lens steady over two eyespots. Light catches the back of the ears and the moving grass.'],
  ['A mouthful of grass', 'Follow the pale hairs under the doe’s lip. The chin lowers, moves sideways and draws back. As the jaw closes, the cheek just below the eye fills out.'],
  ['Steadier eyespots', 'The blue centres stay together as the outer strands flex. The finer tips still catch the light when the peacock rattles the train.'],
  ['A ripple at dawn', 'A lotus nods above the surface. Look for the yellow seed cup and the pale veins in the petals. Two new shots follow the flower and the calf’s trunk.'],
  ['From grazing to alert', 'Watch the pale coat below the doe’s jaw. It bends with her neck as she lifts her head. Each ear turns its cupped lining towards the sound.'],
  ['A glint of sky', 'A sliver of sky moves across the eye as the peacock turns. Mist drifts over the water. The stag stands just clear of the opening fan.'],
  ['Under the lashes', 'The elephant’s lashes follow her upper lid as she blinks. A thin line of moisture remains in the light along the lower lid.'],
  ['Threads of bronze', 'Look around the dark centres of the eyespots. Each has a slightly different outline. Fine hooks catch the sun between the blue and bronze bands.'],
  ['Falling water', 'Water clings to the calf’s trunk, then falls from the rim. A small crown rises where each drop meets the pond and sends a ring outwards.'],
  ['A brief landing', 'A red dragonfly hovers over a lotus and settles on the seed cup. Its feet move with the flower as the stem bends. Watch the head turn just before it leaves.']
];
const frames=[['blink','First blink'],['lotus','Lotus'],['elephants','Elephants'],['water','Water'],['chital','Chital'],['crown','Peacock'],['feathers','Feathers'],['lake','Full lake']];
const media={6:'media/',12:'media/ii/',18:'media/iii/',24:'media/iv/',30:'media/v/',33:'media/vi/',35:'media/vii/',39:'media/viii/'};
const video=$('#film video'), film=$('#film'), viewer=$('#viewer'), bench=$('.bench'), stage=$('.stage');
const before=$('#before'), after=$('#after'), divider=$('#divider'), left=$('#left'), right=$('#right'), angle=$('#angle');
const latest=revisions.length;
let detail='wide';
let shot='lake', compare=false, zoom=1, x=0, y=0, split=50, change=0;
const fmt=i=>i<10?'0'+i:String(i);
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const icon=name=>'<svg aria-hidden="true"><use href="#'+name+'"/></svg>';
function pressed(list, active){
  all(list).forEach(b=>b.setAttribute('aria-pressed',String(active(b))));
}
for(const [i,[name,note]] of revisions.entries()){
  for(const s of [left,right])s.add(new Option(fmt(i+1)+'  ·  '+name,i+1));
  const btn=document.createElement('button');
  btn.innerHTML='<small>'+fmt(i+1)+'</small><img loading="lazy" alt="" src="media/thumbs/'+fmt(i+1)+'.webp"><strong>'+name+'</strong><span>'+note+'</span>'+icon('split');
  const start=i===0?1:i===11?6:i===17?12:i===23?18:i===29?24:i===32?30:i, end=i===0?2:i+1;
  btn.title='Compare '+fmt(start)+' with '+fmt(end);
  btn.onclick=()=>{
    left.value=start;
    right.value=end;
    detail=({7:'peacock',9:'elephants',13:'feathers',14:'peacock',15:'elephants',16:'chital',19:'peacock-face',20:'feathers',21:'elephants-face',22:'chital-face',23:'elephants',25:'chital-shoulder',26:'elephants-shoulder',27:'feathers',28:'feathers',29:'peacock-face',30:'chital-shoulder',31:'jaw',32:'feathers',33:'lotus',34:'chital-face',35:'peacock-eye',36:'elephants-eye',37:'feathers',38:'drops',39:'visitor'})[end]||'wide';
    openView('compare');
  };
  $(i<6?'#earlier':i<12?'#second':i<18?'#third':i<24?'#fourth':i<30?'#fifth':i<33?'#sixth':i<35?'#seventh':'#versions').prepend(btn);
}
left.value=35;right.value=latest;
const narrowSelect=matchMedia('(max-width:400px)');
function optionNames(){
  $('#cut option[value="30"]').textContent=narrowSelect.matches?'30 · Morning':'30 · A watchful morning';
  $('#cut option[value="39"]').textContent=narrowSelect.matches?'39 · Landing':'39 · A brief landing';
  $('#cut option[value="35"]').textContent=narrowSelect.matches?'35 · Sky':'35 · A glint of sky';
  $('#cut option[value="33"]').textContent=narrowSelect.matches?'33 · Dawn':'33 · A ripple at dawn';
  for(const menu of [left,right])for(const option of menu.options){
    const n=Number(option.value);
    const title=revisions[n-1][0];
    const compact=['Fan','Barbs','Herd','Lotus','Canopy','First Light','Crest','Feathers','Coat','Forest','Lift','Display',
                   'Eyespots','Alert','Shallows','Grazing','Bank','Waterline','Iris','Quills','Folds','Fur','Footing','Close-up',
                   'Shoulder','Step','Barbs','Return','Gaze','Morning','Jaw','Eyespots','Dawn','Alert','Sky','Blink','Threads','Drops','Landing'];
    option.textContent=fmt(n)+' · '+(narrowSelect.matches?compact[n-1]:title);
  }
}
narrowSelect.addEventListener('change',optionNames);
optionNames();
for(const [i,[name,label]] of frames.entries()){
  const b=document.createElement('button');
  b.innerHTML='<div><img loading="lazy" alt="" src="media/viii/'+name+'.webp"></div><span><small>'+fmt(i+1)+'</small>'+label+'</span>';
  b.onclick=()=>{shot=name;openView('view')};
  $('#roll').append(b);
  const c=document.createElement('button');
  c.textContent=label;c.dataset.shot=name;c.onclick=()=>{shot=name;resetView();show()};
  $('.choices').append(c);
}
function edition(n){
  if(Number(n)===12)return 'media/ii/cover.webp';
  if(+n>=18&&media[n])return media[n]+'cover.webp';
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
    if(media[n]&&!el.src.endsWith('8k.jpg')){
      const url=media[n]+'first-light-8k.jpg';
      loadInto(el,url,seq).catch(()=>{});
    }
  }
}
let highTimer;
// The close-up plates use the same camera across studies 06–39.
const observations={
  peacock:[
    [6,'The first crest has smooth oval tips. A gold ring surrounds the eye, above a small ivory cheek patch.'],
    [7,'Fine blue strands replace the crest tips. A stripe crosses the brow, and pale cheek feathers follow the dark eye mask.'],
    [8,'The smaller eyespots sit among separate green barbs. Look between them for the pale shafts.'],
    [11,'Halfway through the lift, the quills bunch behind the head. The bird turns as the train opens.'],
    [12,'A narrow crest and dark eye stand out against the open train. Fine blue feathers overlap down the neck.'],
    [13,'Individual strands replace the smooth eyespots behind the bird. The pupil of each feather sits low in a ring of turquoise.'],
    [14,'The crest tips move after the head turns. Look for the thin rim around the eyelids and smaller vanes along the throat.'],
    [18,'A lower camera in the film follows the bird’s quick gaze. In this matched view, the nape meets the moving neck behind the eye mask.']
  ],
  feathers:[
    [12,'The colour bands sit on a single curved oval. The same smooth rim surrounds every eyespot.'],
    [13,'Pairs of curved barbs form the pattern. Look for little gaps at the tips, particularly around the bronze band.'],
    [14,'The filaments move with the shaft. During the display the quills twist at slightly different times.'],
    [17,'Cooler light from the sky reaches the narrow spaces between the outer barbs.'],
    [18,'The camera moves close to these barbs during the shiver. Use the motion comparison to see their timing.']
  ],
  elephants:[
    [6,'The smooth hide catches a band of sunlight across the back. Both trunks form a single, rounded curve.'],
    [9,'Folds wrap around the knees and the trunk. Watch the finer creases where the ear joins the head.'],
    [10,'Tree crowns behind the herd soften the outline of the distant hills. The calf’s feet meet rings in the shallows.'],
    [12,'Raking light picks up the wrinkles along the flank. A smaller catchlight sits under the brow.'],
    [15,'Mottled patches of mud follow the skin folds. Look for the calf’s bristles and the separate curls at the tips of the trunks.'],
    [17,'Low grasses now frame the feet and moving rings spread when a trunk leaves the surface.'],
    [18,'The calf and adult lift their trunks at different times. The tip of each ear folds a moment after its base turns.']
  ],
  chital:[
    [6,'Bright spots sit in relief on the coats. The foreground deer has a smooth chest and a broad white throat.'],
    [9,'The spots follow the shoulders and flanks. Fine hairs break the outline of the back, and the legs taper at the joints.'],
    [10,'Darker trees trace the line of the stag’s neck. Lower grasses leave the feet visible at the edge of the bank.'],
    [12,'Look for the small white markings on the muzzle and throat, the uneven rows of spots and the forked antlers.'],
    [16,'Each ear can swivel. The doe’s neck turns at the shoulder as she raises her head and continues chewing.'],
    [17,'Sedges break up the level bank beneath the animals. Backlit twigs show through the antlers.'],
    [18,'The forelegs stay planted as the doe lifts her head. The stag turns earlier in the shot.']
  ]
};
const portraitNotes={
  peacock:[[18,'The bill and lower jaw move together. The white cheek and brow have a sharp outline.'],
           [19,'The upper and lower eyelids move across a curved eye. Look for the thin dark gap above the lower bill.'],
           [20,'Fine patches of blue follow the direction of the feathers down the neck.']],
  chital:[[18,'A plain brown muzzle meets a white lower jaw. The inner ear has a sharp cream border.'],
          [22,'A dark tear mark runs below the eye. The muzzle narrows towards the nostril, with whiskers above the moving jaw.'],
          [23,'Watch the ear against the trees. The hairs change direction with the ear, which turns independently of the head.']],
  elephants:[[18,'A fine ridge runs around the ear and evenly spaced lines cross the trunk.'],
             [21,'Freckles follow the folded ear, with fine wrinkles spreading out from the eye across the cheek.'],
             [23,'The shoulders now follow the neck. Watch the blink and the ear fold together in motion.']]
};
observations.peacock.push([19,revisions[18][1]],[20,'The small blue feathers on the neck each carry a separate patch of colour.']);
observations.feathers.push([20,revisions[19][1]]);
observations.elephants.push([21,revisions[20][1]],[23,'The calf takes a step, then holds the new stance. Compare the positions of its forefeet.']);
observations.chital.push([22,revisions[21][1]],[23,'The doe plants her near hoof before she looks up. Look at her shoulder and front legs.']);
observations.chital.push([25,revisions[24][1]],[30,'The stag stands farther up the bank. The backlight separates the doe from the trees behind her.']);
observations.elephants.push([26,revisions[25][1]]);
observations.feathers.push([27,revisions[26][1]],[28,revisions[27][1]]);
observations.peacock.push([29,'The crest responds to head turns. The feathers along the throat pick up different colours as the bird turns.']);
portraitNotes.elephants.push([26,'The skin creases continue towards the bridge of the trunk. The folds point up around the brow.'],[29,'Look for a narrow glint of moisture under the eye and the fine lashes on the upper lid.']);
portraitNotes.chital.push([25,'The hairs beneath the jaw follow the arch of the neck down to the chest.'],[29,'A damp rim curves under the eye. The inner ear is darker near its base and lined with fine hairs.']);
portraitNotes.peacock.push([29,'A reflection travels over the eye. The upper cheek carries a layer of shorter down, and the throat shifts from blue to teal.']);
observations['chital-shoulder']=[
  [24,'The tube of the neck crosses into the chest. Look for the line cutting across the coat, just above the foreleg.'],
  [25,'The coat continues from the neck over the shoulder blade. The outline and the pattern of the hair bend together as the doe rises.']
];
observations['elephants-shoulder']=[
  [24,'The foreleg bends below the still shoulder. Follow the creases from behind the elbow to the lower edge of the ear.'],
  [26,'The shoulder blade advances above the raised forefoot. The skin behind the elbow follows a fraction later.']
];
observations['chital-shoulder'].push([31,'The shorter hairs lie along the darker neck. Follow them past the fold below the cheek.']);
observations['elephants-shoulder'].push([33,'Long seed heads bend behind the calf. The wet bank catches the light below the foreleg.']);
observations.jaw=[
  [30,'As the chin drops, a sliver of the bank shows between the muzzle and the lower lip.'],
  [31,'Follow the dark crease below the nose. Short hairs follow the lip into the turn of the cheek.']
];
observations.lotus=[
  [30,'Pointed petals close over a ring of round tips. The floating leaves have a single set of radial ribs.'],
  [33,'Light passes through the ribbed petals. Fine yellow stamens curl around the seed cup, beside a smaller bud.']
];
observations.water=[
  [30,'The calf raises its trunk over a patch of even ripples. Flat pads overlap in the foreground.'],
  [33,'Watch the reflection under the trunk. A wave spreads across it as the tip lifts. The leaves tilt in the current.']
];
observations.feathers.push([32,revisions[31][1]]);
observations.chital.push([31,'The head and chin share one skin, with a fringe of short hairs underneath.']);
portraitNotes.chital.push([31,'Look below the nostril. A dark crease closes as the jaw moves back towards the muzzle.']);
portraitNotes.elephants.push([31,'The iris catches a narrow reflection of the sky inside the lower lid.']);
portraitNotes.peacock.push([31,'Look for the brighter iris under the reflective surface of the eye.']);
observations.elephants.push([33,'The bank darkens at the waterline. Ripe seed heads bend behind the calf.']);
observations.chital.push([34,revisions[33][1]],[35,'The stag has moved along the bank and his face is visible beside the edge of the fan.']);
observations['chital-shoulder'].push([34,'A joint at the top of the neck turns the cheek as the shoulder takes the load. The near ear swivels towards the camera.']);
observations.jaw.push([34,'The pelt continues behind the jaw. Fine, pale hairs cover the throat.']);
portraitNotes.chital.push([34,revisions[33][1]],[35,'The doe has a horizontal pupil. Follow the reflected sky above the lower lid.']);
portraitNotes.peacock.push([35,'Fine blue down overlaps the back of the neck. The iris turns under a narrow reflection of the trees.']);
portraitNotes.elephants.push([35,'A warm iris surrounds the pupil. The light of the sky is caught in the eye under the lashes.']);
observations.peacock.push([35,'Look for the short overlapping down under the blue cheek. The morning light reaches the crest and bill.']);
observations.elephants.push([35,'Cooler shadows separate the calf from the sunlit mist along the bank.']);
observations.feathers.push([35,'A longer shutter softens the sweep of the fastest tips as the eyespots turn in the morning light.']);
observations.water.push([35,'Look for the warmer sun on the crests and the mist just above the water.']);
observations.lotus.push([35,'A lower, warmer light shines through the petals and reflects off the wet leaves.']);
observations['chital-eye']=[[33,'The face texture extends below the lower lid, leaving a second dark arc.'],[35,'The long pupil turns within the lids. The pale hair below the eye now meets a single wet rim.']];
observations['elephants-eye']=[[33,'The reflected light is part of the iris texture.'],[35,'Amber fibres radiate from the pupil. The highlights come from the sky and light through the trees.']];
observations['peacock-eye']=[[33,'A patch of blue sky is painted into the iris.'],[35,'Look for the small reflection beside the pupil. It moves across the brown iris as the head turns.']];
observations['elephants-eye'].push([36,revisions[35][1]]);
observations['peacock-eye'].push([36,'Look for the wet edge of the lower lid and the fine crease where it meets the white cheek.'],[37,'Short blue feathers lie against the back of the crown.']);
observations['chital-eye'].push([36,'The curved lid carries the lashes over the pupil. A thin highlight follows the inside of the lower lid.']);
portraitNotes.chital.push([36,'Watch the skin above the eye. The upper lid and its lashes follow the curve of the eye when the doe blinks.']);
portraitNotes.elephants.push([36,'The moving lashes meet the lower lid. Look for the soft folds around the outer corner.']);
portraitNotes.peacock.push([37,'Short blue feathers overlap the crown behind the white eye patch.']);
observations.feathers.push([37,revisions[36][1]]);
observations.peacock.push([37,'The rear edge of the crown breaks into short layers of blue. Compare the outlines of the eyespots behind the head.']);
observations.elephants.push([38,'The two trunk tips have raised, wet rims. Look for small droplets just above the water.']);
observations.water.push([38,revisions[37][1]]);
observations.lotus.push([39,revisions[38][1]]);
observations.visitor=[[35,'The seed cup is bare. Rounded yellow stamens surround it.'],[39,'Follow the veins out to the dark spots near the wingtips. Individual grains of pollen cling to the stamens.']];
observations.drops=[[35,'The raised tip is smooth and flat across the top. The pond reflects the light below it.'],[38,'Two nostrils sit inside a damp rim. Look beneath the tip for the falling beads and the splash at the surface.']];
const macros=['visitor','drops'];
const inserts=['jaw','lotus','water',...macros];
const animal=()=>detail.replace(/-(face|shoulder|eye)$/,'');
function annotation(n){
  if(detail==='wide')return revisions[n-1][1];
  const notes=detail.endsWith('-face')?portraitNotes[animal()]:observations[detail];
  return notes.findLast(([from])=>n>=from)[1];
}
function show(){
  const first=Math.min(+left.value,+right.value);
  const last=Math.max(+left.value,+right.value);
  const canInspect=compare&&first>=6;
  for(const name of inserts)$('[data-detail='+name+']').hidden=first<(macros.includes(name)?35:30);
  if((first<30&&inserts.includes(detail))||(first<35&&macros.includes(detail)))detail='wide';
  if(!['wide','chital','elephants','peacock','feathers',...inserts].includes(animal())||detail==='peacock-shoulder')detail='wide';
  const face=canInspect&&first>=18&&['peacock','elephants','chital'].includes(animal());
  const shoulder=face&&first>=24&&['chital','elephants'].includes(animal());
  const eye=face&&first>=33;
  if(detail.endsWith('-eye')&&!eye)detail=face?animal()+'-face':animal();
  $('#eye').hidden=!eye;
  $('#eye').setAttribute('aria-pressed',String(detail.endsWith('-eye')));
  const clip=motionFor(detail,last);
  const exact=reel[last]?.from===first&&reel[last].subjects[clip];
  const near=first>=30&&detail.endsWith('-shoulder')?30:
    first>=35&&detail!=='jaw'?39:first>=33?35:33;
  const latestClip=first>=30&&reel[near].subjects[motionFor(detail,near)];
  $('#playpair').hidden=!compare||!(exact||latestClip);
  $('#playpair').dataset.reel=exact?last:near;
  $('#playpair span').textContent=exact?'See movement':'Motion · '+reel[near].from+' & '+near;
  const plumes=canInspect&&first>=12;
  $('[data-detail=feathers]').hidden=!plumes;
  if(!face||(!shoulder&&detail.endsWith('-shoulder')))detail=animal();
  $('#shoulder').hidden=!shoulder;
  $('#shoulder').setAttribute('aria-pressed',String(detail.endsWith('-shoulder')));
  if(!canInspect||(detail==='feathers'&&!plumes))detail='wide';
  $('#portrait').hidden=!face;
  $('#portrait').setAttribute('aria-pressed',String(detail.endsWith('-face')));
  $('.lenses').hidden=!canInspect;
  pressed('[data-detail]',b=>b.dataset.detail===animal());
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
    const url=lake&&!a?edition(latest):'media/viii/views/'+(lake?a:shot)+'.webp';
    loads.push(loadInto(after,url,seq));
    after.alt=frames.find(([k])=>k===shot)[1];
    pressed('[data-shot]',b=>b.dataset.shot===shot);
    $('#original').href=lake&&!a?'media/viii/first-light-8k.jpg':url;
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
  stopPair();fanStop();
  if(!viewer.open)viewer.showModal();
  resetView();
  show();
}
all('[data-mode]').forEach(b=>b.onclick=()=>{
  if(!viewer.open){shot='lake';detail='wide';left.value=35;right.value=latest}
  openView(b.dataset.mode)
});
all('[data-detail]').forEach(b=>b.onclick=()=>{
  const keep=detail.endsWith('-face')&&['peacock','chital','elephants'].includes(b.dataset.detail);
  const joint=detail.endsWith('-shoulder')&&['chital','elephants'].includes(b.dataset.detail);
  const macro=detail.endsWith('-eye')&&['peacock','chital','elephants'].includes(b.dataset.detail);
  detail=b.dataset.detail+(macro?'-eye':keep?'-face':joint?'-shoulder':'');
  resetView();show();
});
$('#eye').onclick=()=>{
  detail=detail.endsWith('-eye')?animal():animal()+'-eye';
  resetView();show();
};
$('#shoulder').onclick=()=>{
  detail=detail.endsWith('-shoulder')?animal():animal()+'-shoulder';
  resetView();show();
};
$('#portrait').onclick=()=>{
  detail=detail.endsWith('-face')?animal():animal()+'-face';
  resetView();show();
};
all('[data-portrait]').forEach(b=>b.onclick=()=>{
  left.value=35;right.value=latest;detail=inserts.includes(b.dataset.portrait)||b.dataset.portrait==='feathers'||b.dataset.portrait.endsWith('-eye')?b.dataset.portrait:b.dataset.portrait+'-face';
  openView('compare');
});
angle.oninput=show;
let prefetched=false;
function warm(){
  if(prefetched||navigator.connection?.saveData)return;
  prefetched=true;
  for(let k=1;k<=9;k++)for(const d of [-1,1]){
    const im=new Image();im.fetchPriority='low';im.src='media/viii/views/'+k*d+'.webp';
  }
}
angle.onpointerdown=warm;
function pair(s,t){
  if(s.value===t.value)t.value=+s.value===latest?35:latest;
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
  12:[[0,'Lotus'],[4,'Elephants'],[9,'Chital'],[13,'Peacock'],[16,'Opening'],[25,'Full fan']],
  18:[[0,'Lotus'],[4,'Elephants'],[9,'Chital'],[13,'Peacock'],[16,'Opening'],[25.5,'Feathers'],[28.5,'Full lake']],
  24:[[0,'First blink'],[4,'Elephants'],[9,'Chital'],[13,'Peacock'],[16,'Opening'],[25.5,'Feathers'],[28.5,'Full lake']]
};
chapters[30]=chapters[24];
chapters[33]=[[0,'First blink'],[2,'Lotus'],[4,'Elephants'],[7.5,'Ripples'],[9,'Chital'],
              [13,'Peacock'],[16,'Opening'],[25.5,'Feathers'],[28.5,'Full lake']];
chapters[35]=chapters[33];
chapters[39]=chapters[35].map(([time,name])=>[time,({Lotus:'Landing',Ripples:'Drops'})[name]||name]);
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
  const halfSecond=Math.floor(t*2)/2;
  setRoute('film='+cut.value+(halfSecond?','+halfSecond:''));
}
function seek(t){
  if(video.readyState>=1){
    cue=null;
    video.currentTime=t;
  }else cue=t;
}
let loadingMix=null, restored=null;
function cancelMix(){
  loadingMix?.abort();
  loadingMix=null;
  if(restored)URL.revokeObjectURL(restored);
  restored=null;
}
async function loadCut(version,time,resume){
  cancelMix();
  cut.value=version;
  const prefix=media[version];
  $('[data-score="first-light"]').textContent=version>=18?'Field mix':'Ripples';
  $('[data-score="dawn"]').textContent=version>=18?'Pond only':'Still water';
  let source=prefix+score+'.mp4';
  $('.notice').textContent='';
  $('.chapters').replaceChildren();
  for(const [t,name] of chapters[version]){
    const jump=document.createElement('button');
    jump.innerHTML='<small>00:'+fmt(t)+'</small>'+name;
    jump.onclick=()=>{
      if(loadingMix){cue=t;resume=true}
      else{seek(t);playFilm()}
      filmRoute(t);
    };
    $('.chapters').append(jump);
  }
  if(version<=35&&score==='dawn'){
    const task=loadingMix=new AbortController();
    video.pause();
    video.removeAttribute('src');
    video.load();
    cue=time;
    $('.notice').textContent='Loading the alternate soundtrack…';
    try{
      const blob=await alternateMix(prefix,task.signal);
      if(task.signal.aborted)return;
      restored=source=URL.createObjectURL(blob);
      time=cue??time;
    }catch(e){
      if(task.signal.aborted)return;
      loadingMix=null;
      score='first-light';
      pressed('[data-score]',el=>el.dataset.score===score);
      loadCut(version,cue??time,resume);
      $('.notice').textContent='Alternate soundtrack unavailable. Playing the main mix.';
      return;
    }
    loadingMix=null;
    $('.notice').textContent='';
  }
  video.preload='auto';
  if(!time)video.poster=prefix+'cover.webp';
  else video.removeAttribute('poster');
  cue=null;
  if(video.getAttribute('src')!==source||video.error){
    video.src=source;
  }else if(!time){
    video.load();
  }
  // Seeking to zero would hide the poster behind the black frame of the fade-in.
  if(time)seek(time);
  highlightShot();
  if(resume)playFilm();
  else video.pause();
}
function openFilm(version=latest,time=0,autoplay=true){
  stopPair();fanStop();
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
$('#in-film').onclick=()=>openFilm(latest,16);
cut.onchange=()=>switchCut(+cut.value);
film.onclose=()=>{video.pause();cancelMix();cue=null;setRoute('')};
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
  const pairLink=location.hash.match(/^#movement=(blink|elephants|chital|peacock|feathers|step|shoulder|jaw|lotus|water|gaze|dawn|visitor|drops)(?:,(12-18|18-24|27-28|24-30|30-33|33-35|35-39))?(?:,([1-9][0-9]{0,2}))?$/);
  if(pairLink){
    $('#pairset').value=pairLink[2]?pairLink[2].split('-')[1]:reel[latest].subjects[pairLink[1]]?String(latest):reel[35].subjects[pairLink[1]]?'35':reel[33].subjects[pairLink[1]]?'33':'30';
    setPair(pairLink[1],Number(pairLink[3]||1)-1);
    focusPair();
    return;
  }
  const f=location.hash.match(/^#film(?:=(6|12|18|24|30|33|35|39)(?:,((?:[0-9]|[12][0-9]|3[01])(?:\.5)?))?)?$/);
  const c=location.hash.match(/^#compare(?:=([1-9]|[12][0-9]|3[0-9])-([1-9]|[12][0-9]|3[0-9])(?:,((?:peacock|elephants|chital)(?:-face|-shoulder|-eye)?|feathers|jaw|lotus|water|visitor|drops))?)?$/);
  const v=location.hash.match(/^#view=([a-z]+)(?:,(-?[0-9]))?$/);
  if(c){
    left.value=c[1]||35;right.value=c[2]||latest;
    detail=c[3]||'wide';openView('compare');
  }else if(v&&frames.some(([name])=>name===v[1])){
    shot=v[1];openView('view');angle.value=v[2]||0;show();
  }else if(f){
    openFilm(+(f[1]||latest),+(f[2]||0),false);
  }
}
viewer.onclose=()=>{
  if(!location.hash.startsWith('#movement='))setRoute('');
};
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
    image.src='media/viii/fan/'+fmt(index)+'.webp';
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
  stopPair();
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
// The two halves are encoded in one stream. A seek always lands on the same
// Blender frame in both versions, even when a connection has to buffer.
const duet=$('#duet'), sequence=$('#sequence'), both=$('#both');
const archiveClips={
  elephants:[120,'The calf lowers its trunk while the adult curls hers up. Watch the lower edge of the adult’s ear fold back.'],
  chital:[96,'The doe grazes for a moment before raising her head. The stag has already turned towards the water.'],
  peacock:[72,'Watch the eye, then the crest. The blink comes just before the head turns and the crest follows a fraction later.'],
  feathers:[72,'A brief shiver travels from shaft to shaft. Look for the blue centres turning as the outer strands move.']
};
const fourthClips={
  blink:[96,'Watch the elephant’s upper lid at one second, then follow the fold along the top of her ear.'],
  elephants:[120,'The calf lifts its near forefoot and sets it down in the shallows. The adult raises her chin as the tip of her trunk curls back.'],
  chital:[96,'Watch the front hoof before the doe lifts her head. The ears turn at different times and her jaw pauses as she listens.'],
  peacock:[72,'The eyes move first. Look for the blink, the small movement of the bill and the way the crest follows the turn.'],
  feathers:[72,'Look at the copper rims. The quills twist at slightly different rates as the shiver crosses the train.']
};
const clips={
  ...fourthClips,
  shoulder:[72,'Look above the doe’s front leg as she lifts her head. In 24, the neck cuts into the spots. In 30, the skin stretches across the moving shoulder blade.'],
  step:[72,'Follow the fold behind the calf’s elbow. The shoulder swings forward, the foot meets the ground and the weight settles through the leg.'],
  blink:[96,'Watch the upper lid roll down. The damp lower rim catches the light, and the creases continue across the bridge of the trunk.'],
  peacock:[72,'Watch the eye as the bird turns. The head comes to rest before the ends of the crest.'],
  feathers:[72,'At quarter speed, follow one eyespot and the green fibres around it. A little twist runs out towards the tips before the quills settle.']
};
const quillClips={
  feathers:[72,'Follow the blue centre of one eyespot. In 27 the fibres move together. In 28 the edges twist and relax after the shaft changes direction.']
};
const closeClips={
  jaw:[42,'Start under the nose. The doe holds still, lowers her chin, then draws it sideways as she chews. In 33 the edge of the lip follows the jaw.'],
  lotus:[48,'Look between the petals for the seed cup, then follow the bud on the left as the two stems sway.'],
  water:[48,'Follow the reflection of the calf’s trunk as it lifts out of the water. Crests spread across the reflected sunlight.'],
  blink:[48,'The eyelid closes over the iris. Compare the catchlight just before and after the blink.'],
  peacock:[72,'Watch the bright point on the eye as the peacock glances sideways. The crest settles a moment later.'],
  feathers:[72,'Watch at quarter speed. The outer fibres ripple, while the blue centres hold their colour with fewer flashes of light.']
};
const dawnClips={
  jaw:[42,'Compare the cheek just behind the moving jaw. Short hairs continue from the jaw down the side of the throat.'],
  lotus:[48,'Look at the sunlit edges of the petals as the flower leans. The cooler shadow on the water makes the warm light stand out.'],
  water:[48,'Follow the wave fronts under the calf’s trunk as they pass through the reflections of the sky.'],
  gaze:[42,'Watch the small glance before the doe blinks. The pupil moves under the upper lid and the light stays on the curved eye.'],
  chital:[58,'Start at the throat. As the doe lifts her head, the cheek and the short coat below it turn together.'],
  blink:[48,'The elephant closes her eye at frame 31. Follow the light on the cornea as the iris slips behind the lid.'],
  peacock:[72,'The iris shifts before the peacock turns. Look for the pinpoint of light in the upper half of the eye.'],
  feathers:[72,'Compare the outer tips during the quick shiver. The longer exposure in 35 softens their fastest movement.'],
  dawn:[72,'Follow the right edge of the fan. The stag stands farther along the bank in 35. Mist moves behind the calf.']
};
const landingClips={
  visitor:[41,'Watch the legs reach forward as the dragonfly settles. At quarter speed, follow the head turning while all six feet stay on the swaying seed cup.'],
  drops:[36,'Follow one bright bead from the wet rim of the trunk to the pond. A small splash catches the light before the ring spreads.'],
  gaze:[42,'Follow the line of lashes as the doe blinks. The skin above them unfolds and the lower lid rises to meet them.'],
  lotus:[48,'The dragonfly flares its wings over the flower. Keep an eye on the seed cup as it nods under the insect’s feet.'],
  water:[48,'Watch for the smaller rings from the falling drops inside the wider wake of the trunk.'],
  blink:[48,'Watch the ends of the lashes as the lid comes down. In study 39 they follow the curve of the eye.'],
  peacock:[72,'Follow the white skin around the eye through the blink. Look for the blue fringe behind the crown.'],
  feathers:[72,'Follow the rim of one eyespot through the shiver. The loose edges move farther than the centre, flashing green and bronze.'],
  dawn:[72,'Look below the fan as it opens. The bank breaks into ledges and small stones, with grass growing between them.']
};
function motionFor(field,end){
  if(end>=33&&field.endsWith('-shoulder'))return field;
  if(end===39&&field.startsWith('chital'))return 'gaze';
  if(end===35||end===39){
    if(field==='wide')return 'dawn';
    if(field==='chital-eye')return 'gaze';
    if(field.startsWith('chital'))return 'chital';
    if(field.startsWith('elephants'))return 'blink';
    if(field.startsWith('peacock'))return 'peacock';
    return field;
  }
  if(end===33){
    if(field==='wide'||field==='chital'||field==='chital-face')return 'jaw';
    if(field==='peacock-face')return 'peacock';
    if(field==='elephants'||field==='elephants-face')return 'blink';
    return field;
  }
  const topics={'elephants-shoulder':'step','chital-shoulder':'shoulder','elephants-face':'blink'};
  return topics[field]||(field==='wide'?end===30?'shoulder':'elephants':animal());
}
const reel={
  18:{from:12,subjects:archiveClips},
  24:{from:18,subjects:fourthClips},
  28:{from:27,subjects:quillClips,folder:media[30]+'movement/27-28/'},
  30:{from:24,subjects:clips},
  33:{from:30,subjects:closeClips},
  35:{from:33,subjects:dawnClips},
  39:{from:35,subjects:landingClips}
};
// Each stop is a one-based frame in the paired clip, like the share URL.
const moments={
  visitor:[[8,'Hover'],[15,'Touchdown'],[36,'Takeoff']],
  lotus:[[11,'Approach'],[28,'Perch'],[43,'Lift']],
  drops:[[17,'Release'],[20,'Fall'],[22,'Splash']],
  water:[[17,'Lift'],[34,'Splash'],[46,'Ripples']],
  blink:[[29,'Closing'],[31,'Blink'],[33,'Opening']],
  gaze:[[21,'Closing'],[23,'Blink'],[25,'Opening']],
  peacock:[[12,'Closing'],[14,'Blink'],[16,'Opening']],
  feathers:[[18,'Shiver'],[31,'Tremor'],[68,'Rest']],
  dawn:[[2,'Rising'],[34,'Spreading'],[60,'Full fan']]
};
function showMoments(stops){
  const row=$('#moments');
  row.replaceChildren();
  row.hidden=!stops;
  for(const [n,title] of stops||[]){
    const button=document.createElement('button');
    button.innerHTML='<small>'+fmt(n)+'</small>'+title;
    button.setAttribute('aria-label',title+', pause on frame '+n);
    button.onclick=()=>{
      sequence.value=n-1;
      sequence.oninput();
      pairRoute(n-1);
    };
    button.dataset.frame=n;
    row.append(button);
  }
}
const pairset=$('#pairset');
const stillFrame=$('#still-frame');
function focusPair(){
  // On a phone, bring the stacked frames and the controls into view together.
  $(narrow.matches?'.subjects':'#movement').scrollIntoView();
}
function pairRoute(frame=0){
  setRoute('movement='+subject+','+reel[pairset.value].from+'-'+pairset.value+(frame?','+(frame+1):''));
}
function pausedFrame(){
  const n=+sequence.value;
  pressed('#moments button',b=>duet.paused&&+b.dataset.frame===n+1);
  stillFrame.hidden=!duet.paused||!n;
  stillFrame.textContent=sequence.title;
}
const narrow=matchMedia('(max-width:660px)');
let subject='visitor',tick,seekWhenReady=0;
function pairTime(frame){
  const n=clamp(frame,0,Number(sequence.max));
  sequence.value=n;
  sequence.style.setProperty('--fill',100*n/sequence.max+'%');
  sequence.title='Frame '+(n+1)+' of '+(+sequence.max+1);
  const seconds=Math.floor(n/24);
  $('#elapsed').textContent='00:'+fmt(seconds);
  sequence.setAttribute('aria-valuetext',sequence.title);
  if(duet.paused)pausedFrame();
}
function stopPair(){
  duet.pause();
  cancelAnimationFrame(tick);
  both.innerHTML=icon('play');
  both.setAttribute('aria-label','Play both versions');
  pausedFrame();
}
function trackPair(){
  if(duet.paused)return;
  pairTime(Math.floor(duet.currentTime*24));
  tick=requestAnimationFrame(trackPair);
}
function setPair(name,at=0){
  stopPair();
  subject=name;
  const last=+pairset.value;
  $('.subjects').dataset.version=last;
  const {from,subjects:available,folder:directory=media[last]+'movement/'}=reel[last];
  all('[data-behaviour]').forEach(b=>b.hidden=!available[b.dataset.behaviour]);
  if(!available[subject]){
    const related=last>=33?motionFor(subject,last):({shoulder:'chital',jaw:'chital'})[subject];
    subject=available[related]?related:last===28?'feathers':last===39?'visitor':last===35?'gaze':last===33?'jaw':'elephants';
  }
  $('.tag-old').textContent=from;
  $('.tag-new').textContent=last;
  const [frames,caption]=available[subject];
  at=clamp(at,0,frames-1);
  pressed('[data-behaviour]',b=>b.dataset.behaviour===subject);
  $('#cue').textContent=caption;
  showMoments(last===39?moments[subject]:null);
  $('.duetstatus').textContent='';
  $('#total').textContent='00:'+fmt(+(frames/24).toFixed(2));
  duet.setAttribute('aria-label','Version '+from+' and version '+last+', '+subject);
  duet.poster=directory+subject+(narrow.matches?'-mobile':'')+'.jpg';
  duet.preload=at?'auto':'none';
  duet.src=directory+subject+(narrow.matches?'-v':'-h')+'.mp4';
  sequence.max=frames-1;
  seekWhenReady=at/24;
  if(at)duet.removeAttribute('poster');
  pairTime(at);
}
function playPair(){
  fanStop();
  if(duet.ended||+sequence.value===+sequence.max){
    seekWhenReady=0;
    duet.currentTime=0;
  }
  duet.play().catch(e=>{
    if(e.name!=='AbortError')$('.duetstatus').textContent='Could not play this comparison. Try reloading.';
  });
}
const speed=$('#speed');
speed.onclick=()=>{
  const rate=duet.defaultPlaybackRate===.25?1:duet.defaultPlaybackRate/2;
  duet.defaultPlaybackRate=duet.playbackRate=rate;
  speed.textContent=({1:'1',.5:'½',.25:'¼'})[rate]+'×';
  speed.setAttribute('aria-label','Playback speed, '+rate+'×');
};
duet.onplay=()=>{
  pressed('#moments button',()=>false);
  stillFrame.hidden=true;
  pairRoute();
  both.setAttribute('aria-label','Pause both versions');
  both.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path stroke-width="4" d="M8 5v14M16 5v14"/></svg>';
  cancelAnimationFrame(tick);
  trackPair();
};
duet.onloadedmetadata=()=>{
  if(seekWhenReady)duet.currentTime=seekWhenReady;
  seekWhenReady=0;
};
duet.onended=()=>{stopPair();pairTime(+sequence.max);pairRoute(+sequence.max)};
both.onclick=duet.onclick=()=>{
  if(duet.paused)return playPair();
  stopPair();
  pairTime(Math.floor(duet.currentTime*24));
  pairRoute(+sequence.value);
};
sequence.onchange=()=>pairRoute(+sequence.value);
sequence.oninput=()=>{
  stopPair();
  duet.removeAttribute('poster');
  const n=+sequence.value;
  pairTime(n);
  if(duet.readyState){
    duet.currentTime=n/24;
  }else{
    seekWhenReady=n/24;
    duet.preload='auto';
  }
};
$('#restart').onclick=()=>{sequence.value=0;sequence.oninput();pairRoute()};
$('#playpair').onclick=()=>{
  viewer.close();
  pairset.value=$('#playpair').dataset.reel;
  setPair(motionFor(detail,+pairset.value));
  pairRoute();
  focusPair();
  both.focus({preventScroll:true});
};
$('#inspect').onclick=()=>{
  left.value=reel[pairset.value].from;right.value=pairset.value;
  const stills={blink:'elephants-face',step:'elephants-shoulder',shoulder:'chital-shoulder'};
  if(+pairset.value>=35)Object.assign(stills,{dawn:'wide',blink:'elephants-eye',peacock:'peacock-eye',gaze:'chital-eye',chital:'chital-face'});
  detail=stills[subject]||subject;
  openView('compare');
};
all('[data-behaviour]').forEach(b=>b.onclick=()=>{
  if(subject===b.dataset.behaviour)return;
  const resume=!duet.paused;
  setPair(b.dataset.behaviour);
  pairRoute();
  if(resume)playPair();
});
pairset.onchange=()=>{
  const resume=!duet.paused;
  setPair(subject);
  pairRoute();
  if(resume)playPair();
};
narrow.addEventListener('change',()=>{
  const resume=!duet.paused;
  setPair(subject,+sequence.value);
  if(resume)playPair();
});
new IntersectionObserver(([e])=>{if(!e.isIntersecting)stopPair()}).observe(duet);
setPair(subject);

followLink();
