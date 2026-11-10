const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
const mode=process.argv[2]||'preview';
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1920,height:1080}});
pg.on('console',m=>console.log('PAGE',m.text()));pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8765/reel.html');await pg.evaluate(()=>window.ready);
const grab=async t=>Buffer.from((await pg.evaluate(t=>{renderAt(t);return document.getElementById('c').toDataURL('image/jpeg',.94)},t)).split(',')[1],'base64');
if(mode==='preview'){const ts=process.argv.slice(3).map(Number);fs.mkdirSync('prev',{recursive:true});
  for(const t of ts){fs.writeFileSync(`prev/${t.toFixed(2)}.jpg`,await grab(t));}}
else{const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','video.mp4'],{stdio:['pipe','ignore','inherit']});
  for(let f=0;f<1350;f++){const buf=await grab(f/30);if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(f%100==0)console.log('frame',f);}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));}
await b.close();})();
