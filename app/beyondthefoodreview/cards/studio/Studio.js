'use client';

import { useEffect, useRef, useState } from 'react';
import { CATEGORIES, bandFor } from '../../../../lib/btf-shared';
import s from '../../btf.module.css';
import styles from './studio.module.css';

const TYPES = [
  ['review','Full review'], ['teaser','Teaser — no score'], ['reveal','Score reveal'],
  ['versus','Reviewer disagreement'], ['spotlight','Category spotlight'],
  ['board','Leaderboard update'], ['retest','Restaurant re-test'],
  ['insight','Data insight'], ['explainer','Category explainer'], ['original','Original / introduction']
];
const TAGLINE = 'Because no one ever reviews the salt shaker.';
const day = c => c.visited_on || String(c.created_at || '').slice(0,10);
const avg = ns => ns.length ? Math.round(ns.reduce((a,b)=>a+b,0)/ns.length) : null;
const who = c => c.is_host ? 'Rob' : c.scout_name;
function visitData(groups,key,date) {
  const g=groups.find(g=>g.key===key); if(!g) return null;
  const cards=g.cards.filter(c=>day(c)===date);
  if(!cards.length) return null;
  const cats=CATEGORIES.map(c=>({ ...c, score:avg(cards.map(r=>r[c.key])), values:cards.map(r=>({name:who(r),score:r[c.key]})) }));
  const ordered=[...cats].sort((a,b)=>b.score-a.score);
  const gaps=[...cats].sort((a,b)=>spread(b)-spread(a));
  const dates=[...new Set(g.cards.map(day))].sort();
  const prior=dates.filter(d=>d<date).pop();
  return {name:g.restaurant,city:g.city,date,cards,cats,best:ordered[0],worst:ordered.at(-1),gap:gaps[0],score:avg(cards.map(c=>c.total)),standing:g.average,rank:groups.indexOf(g)+1,prior:prior?{date:prior,score:avg(g.cards.filter(c=>day(c)===prior).map(c=>c.total))}:null};
}
const spread=c=>Math.max(...c.values.map(v=>v.score))-Math.min(...c.values.map(v=>v.score));
function draftText(type,d,cat,groups) {
  const end=' '+TAGLINE;
  if(type==='original') return 'Hi, I’m Dr. Rob Furman. Everyone reviews the food. I review everything else. Ten categories, one hundred possible points, and no detail too small. Welcome to Beyond the Food Review.'+end;
  if(type==='explainer') return 'Why do we score '+cat.label.toLowerCase()+'? '+cat.blurb+' We give this category ten points. What would you look for?'+end;
  if(type==='insight') {
    const rows=groups.flatMap(g=>g.cards);
    if(!rows.length) return '';
    const stats=CATEGORIES.map(c=>({name:c.label,score:rows.reduce((sum,r)=>sum+r[c.key],0)/rows.length})).sort((a,b)=>b.score-a.score);
    return 'Across '+groups.length+' restaurants and '+rows.length+' approved scorecards, '+stats[0].name+' averages '+stats[0].score.toFixed(1)+' out of ten. '+stats.at(-1).name+' averages '+stats.at(-1).score.toFixed(1)+'. An early pattern worth watching. What do you notice when you dine out?'+end;
  }
  if(!d) return '';
  const name=d.name, c=d.cats.find(c=>c.key===cat.key)||d.worst;
  if(type==='teaser') return 'We visited '+name+'. Ten categories, one hundred possible points. One detail stood out: '+d.worst.label.toLowerCase()+'. I’m saving the score for the reveal. What do you think they got?'+end;
  if(type==='reveal') return 'The results are in for '+name+'. Our visit score: '+d.score+' out of one hundred. Our verdict? '+bandFor(d.score)+'. '+d.best.label+' was a standout at '+d.best.score+' out of ten.'+end;
  if(type==='versus') return d.cards.length<2 ? '' : 'We didn’t necessarily see '+name+' the same way. '+d.gap.label+': '+d.gap.values.map(v=>v.name+' gave it '+v.score).join(', ')+'. '+(spread(d.gap)?'Who do you agree with?':'Same score. We agree on this one.')+end;
  if(type==='spotlight') return 'Today’s evidence file: '+c.label.toLowerCase()+' at '+name+'. It scored '+c.score+' out of ten. '+cat.blurb+' What score would you give it?'+end;
  if(type==='board') return 'Here’s the current leaderboard. '+name+' is number '+d.rank+' with a standing score of '+d.standing+' out of one hundred. '+bandFor(d.standing)+'. See the full board at drrobfurman.com.'+end;
  if(type==='retest') return d.prior?'We returned to '+name+'. The previous visit scored '+d.prior.score+'. This visit scored '+d.score+'. '+(d.score===d.prior.score?'They held the line.':d.score>d.prior.score?'That’s an improvement.':'That’s a drop.')+' What changed?'+end:'';
  return 'Tonight we’re investigating '+name+'. Not the food — everything else. '+d.best.label+' scored '+d.best.score+' out of ten. '+d.worst.label+' scored '+d.worst.score+'. Our visit total: '+d.score+' out of one hundred. '+bandFor(d.score)+'. Would you agree?'+end;
}
function openDB(){return new Promise((resolve,reject)=>{const q=indexedDB.open('btf-studio-v1',1);q.onupgradeneeded=()=>q.result.createObjectStore('items');q.onsuccess=()=>resolve(q.result);q.onerror=()=>reject(q.error);});}
async function dbOp(key,value,write=false){const db=await openDB();try{return await new Promise((resolve,reject)=>{const tx=db.transaction('items',write?'readwrite':'readonly');const req=write?tx.objectStore('items').put(value,key):tx.objectStore('items').get(key);tx.oncomplete=()=>resolve(req.result);tx.onerror=()=>reject(tx.error);tx.onabort=()=>reject(tx.error);});}finally{db.close();}}
function useURL(blob){const [url,setURL]=useState('');useEffect(()=>{if(!blob){setURL('');return;}const u=URL.createObjectURL(blob);setURL(u);return()=>URL.revokeObjectURL(u);},[blob]);return url;}
function Thumb({blob}){const src=useURL(blob);return <img src={src} alt="Evidence photo"/>;}
async function loadImage(value){const url=typeof value==='string'?value:URL.createObjectURL(value);try{return await new Promise((resolve,reject)=>{const im=new Image();im.onload=()=>resolve(im);im.onerror=()=>reject(new Error('Could not read a photo. Try a JPEG or PNG.'));im.src=url;});}finally{if(typeof value!=='string')URL.revokeObjectURL(url);}}
async function shrink(file){const im=await loadImage(file);const scale=Math.min(1,1600/Math.max(im.width,im.height));const c=document.createElement('canvas');c.width=Math.round(im.width*scale);c.height=Math.round(im.height*scale);c.getContext('2d').drawImage(im,0,0,c.width,c.height);return new Promise((resolve,reject)=>c.toBlob(b=>b?resolve(b):reject(new Error('Photo conversion failed')),'image/jpeg',.87));}
function lines(ctx,text,max){const words=String(text||'').split(/\s+/);let out=[],row='';for(const w of words){if(row&&ctx.measureText(row+' '+w).width>max){out.push(row);row=w;}else row+=(row?' ':'')+w;}if(row)out.push(row);return out;}
function label(ctx,text,x,y,size,color='#fff',weight=700,max=600,limit=4){ctx.font=weight+' '+size+'px system-ui, sans-serif';ctx.fillStyle=color;lines(ctx,text,max).slice(0,limit).forEach((l,i)=>ctx.fillText(l,x,y+i*size*1.2));}
function cover(ctx,im,x,y,w,h,zoom=1){const ratio=Math.max(w/im.width,h/im.height)*zoom;const iw=im.width*ratio,ih=im.height*ratio;ctx.save();ctx.beginPath();ctx.rect(x,y,w,h);ctx.clip();ctx.drawImage(im,x+(w-iw)/2,y+(h-ih)/2,iw,ih);ctx.restore();}
const W=720,H=1280;
function paint(ctx,{t,duration,images,portrait,title,kind,d,category,script,showText}) {
  const navy='#16233d', gold='#ffc83d', white='#fffaf1', end=2.4;
  ctx.fillStyle=navy;ctx.fillRect(0,0,W,H);
  const closing=t>=duration-end;
  const reveal=['review','reveal','retest','board'].includes(kind)&&d;
  const verdict=reveal&&t>=duration-end-3.6;
  if(closing){
    if(portrait)cover(ctx,portrait,0,0,W,810);
    const g=ctx.createLinearGradient(0,650,0,910);g.addColorStop(0,'rgba(22,35,61,0)');g.addColorStop(1,navy);ctx.fillStyle=g;ctx.fillRect(0,650,W,290);
    label(ctx,'DR. ROB FURMAN',48,865,43,gold,800,600);
    label(ctx,'Beyond the Food Review',48,932,36,white,750,610);
    label(ctx,TAGLINE,48,1000,35,white,650,570);
    label(ctx,'drrobfurman.com/beyondthefoodreview',48,1160,23,gold,600,610);
    return;
  }
  const available=Math.max(1,duration-end-(reveal?3.6:0));
  if(images.length&&!verdict){
    const phase=Math.min(images.length-.001,Math.max(0,t/available*images.length));
    const index=Math.floor(phase), f=phase-index;
    cover(ctx,images[index],0,190,W,790,1+f*.07);
    const g=ctx.createLinearGradient(0,680,0,1000);g.addColorStop(0,'rgba(22,35,61,0)');g.addColorStop(1,navy);ctx.fillStyle=g;ctx.fillRect(0,680,W,330);
    label(ctx,'EXHIBIT '+String(index+1).padStart(2,'0'),48,940,25,gold,800);
  }
  label(ctx,'BEYOND THE FOOD REVIEW',48,63,25,gold,800);
  label(ctx,title,48,123,43,white,800,620,2);
  if(verdict){
    const score=kind==='board'?d.standing:d.score;
    label(ctx,kind==='board'?'CURRENT STANDING':'VISIT SCORE',48,360,30,gold,800);
    label(ctx,String(score)+'/100',48,515,126,white,850);
    label(ctx,bandFor(score).toUpperCase(),48,615,52,gold,850);
    label(ctx,kind==='retest'&&d.prior?'Previous visit: '+d.prior.score+'/100':kind==='board'?'Current rank #'+d.rank:'Ten categories. No food score.',48,710,34,white,650);
  }else if(!images.length){
    label(ctx,TYPES.find(x=>x[0]===kind)?.[1]||'Evidence file',48,330,48,gold,800);
    if(d&&kind==='versus'&&d.cards.length>1){d.gap.values.slice(0,5).forEach((v,i)=>label(ctx,v.name+'   '+v.score+'/10',48,485+i*75,44,white,750));}
    else if(d&&kind==='spotlight'){const c=d.cats.find(c=>c.key===category.key);label(ctx,c.label,48,455,44,white);label(ctx,c.score+'/10',48,610,110,gold);}
    else if(kind==='explainer')label(ctx,category.blurb,48,480,42,white,650,600,5);
    else label(ctx,'Ten categories. One hundred possible points.',48,500,44,white,700,600,4);
  }
  if(images.length&&d&&kind==='versus'&&d.cards.length>1){
    ctx.fillStyle=navy;ctx.fillRect(0,740,W,230);
    label(ctx,d.gap.label,48,790,30,gold,800);
    d.gap.values.slice(0,3).forEach((v,i)=>label(ctx,v.name+'   '+v.score+'/10',48,845+i*44,33,white,750,590,1));
  }
  if(images.length&&d&&kind==='spotlight'){
    const c=d.cats.find(c=>c.key===category.key);
    ctx.fillStyle=navy;ctx.fillRect(0,795,W,175);
    label(ctx,c.label,48,850,32,white,750);
    label(ctx,c.score+'/10',48,932,66,gold,850);
  }
  if(showText&&script.trim()&&!verdict){
    const words=script.trim().split(/\s+/), n=Math.ceil(words.length/7), idx=Math.min(n-1,Math.floor(t/Math.max(.1,duration-end)*n));
    ctx.fillStyle=navy;ctx.fillRect(0,970,W,210);
    label(ctx,words.slice(idx*7,(idx+1)*7).join(' '),48,1022,36,white,750,595,3);
  }
  ctx.fillStyle=gold;ctx.fillRect(48,1200,Math.max(0,624*t/duration),5);
  label(ctx,'DR. ROB FURMAN',48,1240,22,gold,700);
}
async function renderVideo(opts,progress,signal){
  if(!window.MediaRecorder||!HTMLCanvasElement.prototype.captureStream)throw new Error('This browser cannot render video. Try current Safari or Chrome on desktop.');
  const canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;
  const ctx=canvas.getContext('2d',{alpha:false});
  const AC=window.AudioContext||window.webkitAudioContext;
  if(!AC)throw new Error('Audio processing is unavailable in this browser.');
  const ac=new AC();let stream,source,rec,frame;
  try{
    await ac.resume();
    const buffer=await ac.decodeAudioData(await opts.audio.arrayBuffer());
    if(buffer.duration<1||buffer.duration>120)throw new Error('Record between 1 and 120 seconds.');
    const duration=buffer.duration+2.4;
    const images=await Promise.all(opts.photos.map(p=>loadImage(p.blob)));
    const portrait=await loadImage(opts.portrait||'/images/headshot-gray.jpg').catch(()=>null);
    if(signal.aborted)throw new Error('Render canceled.');
    const mime=['video/mp4;codecs=avc1.42001f,mp4a.40.2','video/mp4','video/webm;codecs=vp8,opus','video/webm'].find(m=>MediaRecorder.isTypeSupported(m));
    if(!mime)throw new Error('No supported video encoding format found.');
    const draw=t=>paint(ctx,{...opts,t,duration,images,portrait});
    draw(0);
    stream=canvas.captureStream(24);
    const dest=ac.createMediaStreamDestination();
    source=ac.createBufferSource();source.buffer=buffer;
    const compressor=ac.createDynamicsCompressor();source.connect(compressor);compressor.connect(dest);
    dest.stream.getAudioTracks().forEach(track=>stream.addTrack(track));
    rec=new MediaRecorder(stream,{mimeType:mime,videoBitsPerSecond:2800000,audioBitsPerSecond:128000});
    const chunks=[];
    return await new Promise((resolve,reject)=>{
      let done=false;
      const finish=(err)=>{if(done)return;done=true;signal.removeEventListener('abort',abort);document.removeEventListener('visibilitychange',hidden);cancelAnimationFrame(frame);err?reject(err):resolve(new Blob(chunks,{type:rec.mimeType||mime}));};
      const abort=()=>{if(rec.state!=='inactive')rec.stop();finish(new Error('Render canceled.'));};
      const hidden=()=>{if(document.hidden){if(rec.state!=='inactive')rec.stop();finish(new Error('Keep the Studio open and the screen awake during rendering.'));}};
      signal.addEventListener('abort',abort,{once:true});document.addEventListener('visibilitychange',hidden);
      rec.ondataavailable=e=>{if(e.data.size)chunks.push(e.data);};
      rec.onerror=()=>finish(new Error('Video encoder failed.'));
      rec.onstop=()=>chunks.length?finish():finish(new Error('No video was encoded.'));
      try{
        rec.start(1000);const start=ac.currentTime+.08;source.start(start);
        const tick=()=>{const t=Math.max(0,ac.currentTime-start);draw(Math.min(duration,t));progress(Math.min(99,Math.round(t/duration*100)));if(t<duration)frame=requestAnimationFrame(tick);else if(rec.state!=='inactive')rec.stop();};
        frame=requestAnimationFrame(tick);
      }catch(err){finish(err);}
    });
  }finally{cancelAnimationFrame(frame);try{source?.stop();}catch{}stream?.getTracks().forEach(t=>t.stop());await ac.close().catch(()=>{});}
}

export default function Studio({groups}){
  const [restaurant,setRestaurant]=useState(groups[0]?.key||'');
  const [date,setDate]=useState(groups[0]?.cards.map(day).sort().at(-1)||'');
  const [kind,setKind]=useState(groups.length?'review':'original');
  const [catKey,setCatKey]=useState('shaker');
  const [script,setScript]=useState(''),[photos,setPhotos]=useState([]),[portrait,setPortrait]=useState(null),[audio,setAudio]=useState(null),[output,setOutput]=useState(null);
  const [showText,setShowText]=useState(false),[status,setStatus]=useState(''),[loading,setLoading]=useState(true),[recording,setRecording]=useState(false),[busy,setBusy]=useState(false),[progress,setProgress]=useState(0);
  const mic=useRef(null),abort=useRef(null),recEpoch=useRef(0),alive=useRef(true),lock=useRef(false);
  const audioURL=useURL(audio), outputURL=useURL(output), portraitURL=useURL(portrait);
  const g=groups.find(x=>x.key===restaurant), dates=[...new Set((g?.cards||[]).map(day))].sort().reverse();
  const noVisit=['original','insight','explainer'].includes(kind);
  const d=noVisit?null:visitData(groups,restaurant,date), cat=CATEGORIES.find(c=>c.key===catKey)||CATEGORIES[0];
  const mediaKey=noVisit?'general':'visit:'+restaurant+':'+date;
  const draftKey=mediaKey+':'+kind+':'+(['spotlight','explainer'].includes(kind)?catKey:'');
  const title=d?.name||(kind==='explainer'?cat.label:kind==='insight'?'The numbers':'Beyond the Food Review');
  const locked=loading||busy||recording;
  useEffect(()=>{alive.current=true;return()=>{alive.current=false;recEpoch.current++;mic.current?.stream.getTracks().forEach(t=>t.stop());abort.current?.abort();};},[]);
  useEffect(()=>{let valid=true;setLoading(true);setAudio(null);setOutput(null);setPhotos([]);setScript('');setStatus('');
    Promise.all([dbOp('media:'+mediaKey),dbOp('draft:'+draftKey),dbOp('portrait')]).then(([m,p,face])=>{if(!valid)return;setPhotos(m||[]);setScript(p?.script??draftText(kind,d,cat,groups));setAudio(p?.audio||null);setOutput(p?.output||null);setShowText(p?.showText||false);setPortrait(face||null);}).catch(()=>{if(valid){setScript(draftText(kind,d,cat,groups));setStatus('Local storage unavailable. Download your media before leaving.');}}).finally(()=>{if(valid)setLoading(false);});
    return()=>{valid=false;};
  // The stable keys identify the selected visit and format.
  // eslint-disable-next-line react-hooks/exhaustive-deps
  },[mediaKey,draftKey]);
  async function persist(next={}){try{await dbOp('draft:'+draftKey,{script,audio,output,showText,...next},true);}catch{setStatus('Could not save this draft on your device. Download your work before leaving.');}}
  function changeRestaurant(value){const next=groups.find(x=>x.key===value);setRestaurant(value);setDate(next?.cards.map(day).sort().at(-1)||'');}
  async function addPhotos(files){if(!files.length)return;setBusy(true);try{const next=[...photos];for(const file of Array.from(files).slice(0,12-next.length)){next.push({id:crypto.randomUUID(),name:file.name,blob:await shrink(file)});}setPhotos(next);await dbOp('media:'+mediaKey,next,true);setOutput(null);await persist({output:null});setStatus('Photos saved for reuse on this device.');}catch(e){setStatus(e.message||'Could not save photos.');}finally{setBusy(false);}}
  async function changePhotos(next){setPhotos(next);setOutput(null);try{await dbOp('media:'+mediaKey,next,true);await persist({output:null});}catch{setStatus('Could not save photo changes.');}}
  async function savePortrait(file){if(!file)return;setBusy(true);try{const blob=await shrink(file);await dbOp('portrait',blob,true);setPortrait(blob);setOutput(null);await persist({output:null});setStatus('Closing portrait saved for future posts.');}catch(e){setStatus(e.message);}finally{setBusy(false);}}
  async function setNarration(blob){setAudio(blob);setOutput(null);await persist({audio:blob,output:null});}
  async function startRecord(){if(lock.current)return;lock.current=true;const epoch=++recEpoch.current;setStatus('Requesting microphone…');setBusy(true);let stream;
    try{if(!navigator.mediaDevices?.getUserMedia||!window.MediaRecorder)throw new Error('Microphone recording is unavailable. Upload a Voice Memos file instead.');
      stream=await navigator.mediaDevices.getUserMedia({audio:true});if(!alive.current||epoch!==recEpoch.current){stream.getTracks().forEach(t=>t.stop());return;}
      const mime=['audio/mp4','audio/webm;codecs=opus','audio/webm'].find(m=>MediaRecorder.isTypeSupported(m));
      const rec=new MediaRecorder(stream,mime?{mimeType:mime}:undefined);const parts=[];
      rec.ondataavailable=e=>{if(e.data.size)parts.push(e.data);};
      rec.onstop=async()=>{stream.getTracks().forEach(t=>t.stop());mic.current=null;lock.current=false;if(!alive.current||epoch!==recEpoch.current)return;setRecording(false);const blob=new Blob(parts,{type:rec.mimeType||mime||'audio/mp4'});if(blob.size){await setNarration(blob);setStatus('Recording saved. Listen back before rendering.');}else setStatus('No audio captured. Try again.');};
      rec.onerror=()=>{stream.getTracks().forEach(t=>t.stop());mic.current=null;lock.current=false;setRecording(false);setStatus('Recording failed. Try uploading a Voice Memos file.');};
      mic.current={rec,stream};rec.start();setRecording(true);setStatus('Recording… read the script or speak naturally.');
    }catch(e){stream?.getTracks().forEach(t=>t.stop());lock.current=false;setStatus(e.message||'Microphone unavailable.');}finally{setBusy(false);}
  }
  function stopRecord(){if(mic.current?.rec.state==='recording')mic.current.rec.stop();}
  async function copy(text){try{await navigator.clipboard.writeText(text);setStatus('Copied.');}catch{setStatus('Clipboard unavailable. Select and copy the text manually.');}}
  async function render(){if(lock.current||!audio)return;lock.current=true;setBusy(true);setProgress(0);setOutput(null);setStatus('Rendering in real time. Keep this screen open.');const ctl=new AbortController();abort.current=ctl;let wake;
    try{try{wake=await navigator.wakeLock?.request('screen');}catch{}
      const blob=await renderVideo({audio,photos,portrait,title,kind,d,category:cat,script,showText},setProgress,ctl.signal);
      setOutput(blob);setProgress(100);await persist({output:blob});setStatus(blob.type.includes('mp4')?'MP4 ready. Preview before posting.':'WebM ready. Use MP4 on a supported browser if your platform requires it.');
    }catch(e){setStatus(e.message||'Render failed.');}finally{try{await wake?.release();}catch{}abort.current=null;lock.current=false;setBusy(false);}
  }
  const fileName=title.toLowerCase().replace(/[^a-z0-9]+/g,'-').slice(0,65)+'-'+kind+(output?.type.includes('mp4')?'.mp4':'.webm');
  const caption=title+' | '+(TYPES.find(t=>t[0]===kind)?.[1]||'Beyond the Food Review')+'. '+TAGLINE+' #BeyondTheFoodReview #RestaurantReview #Hospitality #SaltShaker';
  const brief=JSON.stringify({brand:'Beyond the Food Review',format:kind,title,visit:d,category:cat,photos:photos.map(p=>p.name),requested:'Write a punchy 15–60 second narration and social caption using only the supplied facts. Do not score the food. No score reveal in a teaser. End with the salt shaker tagline.'},null,2);
  return <div className={styles.studio}>
    <section className={styles.panel}>
      <h2>1. Choose a story</h2>
      <label>Format<select disabled={locked} value={kind} onChange={e=>setKind(e.target.value)}>{TYPES.map(([k,n])=><option key={k} value={k}>{n}</option>)}</select></label>
      {!noVisit&&<><label>Restaurant<select disabled={locked} value={restaurant} onChange={e=>changeRestaurant(e.target.value)}><option value="">Select restaurant</option>{groups.map(x=><option key={x.key} value={x.key}>{x.restaurant} — {x.city}</option>)}</select></label><label>Visit<select disabled={locked} value={date} onChange={e=>setDate(e.target.value)}>{dates.map(v=><option key={v}>{v}</option>)}</select></label></>}
      {['spotlight','explainer'].includes(kind)&&<label>Category<select disabled={locked} value={catKey} onChange={e=>setCatKey(e.target.value)}>{CATEGORIES.map(c=><option key={c.key} value={c.key}>{c.label}</option>)}</select></label>}
      {d&&<div className={styles.facts}><strong>{d.name}</strong><span>Visit {d.score}/100 · {bandFor(d.score)}</span><span>Current board #{d.rank} · {d.standing}/100</span><span>{d.cards.map(c=>who(c)+' '+c.total).join(' · ')}</span><span>Best: {d.best.label} · {d.best.score}/10</span><span>Lowest: {d.worst.label} · {d.worst.score}/10</span>{d.cards.filter(c=>c.notes).map(c=><small key={c.id}>{who(c)}: {c.notes}</small>)}</div>}
      {kind==='versus'&&d&&d.cards.length<2&&<p>Needs two approved cards for this visit.</p>}{kind==='retest'&&d&&!d.prior&&<p>No prior visit yet.</p>}
    </section>
    <section className={styles.panel}>
      <h2>2. Evidence photos</h2><p>Upload once per visit. Change their order if needed. Up to 12 photos; stored on this browser.</p>
      <label className={styles.upload}>Add photos<input disabled={locked||photos.length>=12} type="file" accept="image/*" multiple onChange={e=>{addPhotos(e.target.files);e.target.value='';}}/></label>
      <div className={styles.photos}>{photos.map((p,i)=><div key={p.id}><Thumb blob={p.blob}/><small>Exhibit {i+1}</small><div className={styles.actions}><button disabled={locked||i===0} onClick={()=>{const next=[...photos];[next[i-1],next[i]]=[next[i],next[i-1]];changePhotos(next);}} aria-label="Move photo earlier">↑</button><button disabled={locked} onClick={()=>changePhotos(photos.filter(x=>x.id!==p.id))} aria-label="Remove photo">×</button></div></div>)}</div>
      <h3>Signature closing portrait</h3><div className={styles.portrait}><img src={portraitURL||'/images/headshot-gray.jpg'} alt="Closing portrait"/><label>Replace portrait<input disabled={locked} type="file" accept="image/*" onChange={e=>{savePortrait(e.target.files[0]);e.target.value='';}}/></label></div>
    </section>
    <section className={styles.panel}>
      <h2>3. Script and narration</h2><p>Start with a fact-based draft, or paste a script from Coach. No paid AI call.</p>
      <div className={styles.actions}><button disabled={locked} onClick={()=>{const v=draftText(kind,d,cat,groups);setScript(v);setOutput(null);persist({script:v,output:null});}}>Generate starter script</button><button disabled={locked} onClick={()=>copy(brief)}>Copy brief for Coach</button></div>
      <textarea rows={7} disabled={locked} value={script} onChange={e=>{setScript(e.target.value);setOutput(null);}} onBlur={()=>persist({output:null})} placeholder="Write or paste narration here."/>
      <div className={styles.actions}><button disabled={locked} className={styles.primary} onClick={startRecord}>● Record narration</button><button disabled={!recording} onClick={stopRecord}>■ Stop</button></div>
      <label>Or upload audio (Voice Memos, MP3, WAV)<input disabled={locked} type="file" accept="audio/*,.m4a,.wav,.mp3,.webm" onChange={e=>{if(e.target.files[0])setNarration(e.target.files[0]);e.target.value='';}}/></label>
      {audioURL&&<audio src={audioURL} controls preload="metadata"/>}
      <label className={styles.check}><input type="checkbox" disabled={locked} checked={showText} onChange={e=>{setShowText(e.target.checked);setOutput(null);persist({showText:e.target.checked,output:null});}}/> Show approximate script captions (not speech-synchronized)</label>
      <button disabled={locked} onClick={()=>persist()}>Save draft on this device</button>
    </section>
    <section className={styles.panel}>
      <h2>4. Render and publish</h2><p>Vertical 720 × 1280. Your audio sets the duration. Photos animate automatically, followed by a branded closing card. Keep the browser open until rendering completes.</p>
      <button className={styles.primary} disabled={locked||!audio||(!noVisit&&!d)||(kind==='versus'&&(!d||d.cards.length<2))||(kind==='retest'&&(!d||!d.prior))} onClick={render}>Render post</button>
      {busy&&abort.current&&<><progress max="100" value={progress}/><button onClick={()=>abort.current?.abort()}>Cancel render</button></>}
      {outputURL&&<><video className={styles.preview} src={outputURL} controls playsInline/><div className={styles.actions}><a download={fileName} href={outputURL}>Download {output.type.includes('mp4')?'MP4':'WebM'}</a><button onClick={async()=>{const f=new File([output],fileName,{type:output.type.split(';')[0]});try{if(navigator.canShare?.({files:[f]}))await navigator.share({files:[f]});else setStatus('Use Download, then share the saved file.');}catch(e){if(e.name!=='AbortError')setStatus('Use Download to save the video.');}}}>Share video</button></div></>}
      <textarea readOnly rows={3} value={caption}/><button onClick={()=>copy(caption)}>Copy social caption</button>
    </section>
    <p className={styles.status} role="status" aria-live="polite">{status|| (loading?'Loading local draft…':'Ready.')}</p>
    <p className={s.note}>Drafts, recordings, photos and finished videos are saved locally on this browser, not synced across devices. Download finished work; clearing browser data removes local drafts. Current leaderboard scores are distinct from visit scores. No automatic social posting.</p>
  </div>;
}
