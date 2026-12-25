'use strict';

// The old cuts have identical H.264 packets in both MP4 files. Restore
// the second soundtrack and its original MP4 tables only on demand.
async function alternateMix(prefix,signal){
  async function read(path){
    const response=await fetch(prefix+path,{signal});
    if(!response.ok)throw Error('Could not load '+path);
    return response.arrayBuffer();
  }
  const [film,patch]=await Promise.all([read('first-light.mp4'),read('dawn.bin')]);
  const meta=new DataView(patch);
  const count=meta.getUint32(0,true);
  const bytes=meta.getUint32(4,true);
  if(count!==768||bytes>film.byteLength+patch.byteLength)throw Error('Invalid soundtrack');
  const file=new Uint8Array(bytes);
  let header=8,literal=8+count*12,out=0;
  for(let i=0;i<count;i++){
    const gap=meta.getUint32(header,true);
    const offset=meta.getUint32(header+4,true);
    const size=meta.getUint32(header+8,true);
    file.set(new Uint8Array(patch,literal,gap),out);
    file.set(new Uint8Array(film,offset,size),out+gap);
    literal+=gap;
    out+=gap+size;
    header+=12;
  }
  if(out+patch.byteLength-literal!==bytes)throw Error('Incomplete soundtrack');
  file.set(new Uint8Array(patch,literal),out);
  return new Blob([file],{type:'video/mp4'});
}
