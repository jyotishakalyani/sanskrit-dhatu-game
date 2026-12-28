// node build.js  : puts data.json into template.html, writes index.html, and tests every question
const fs=require('fs');const d=fs.readFileSync('data.json','utf8'),t=fs.readFileSync('template.html','utf8');
fs.writeFileSync('index.html',t.replace('/*DATA*/',()=>'const D='+d+';'));
const code=t.split('/*game*/')[1].split('/*endgame*/')[0];
const G=new Function('const D='+d+';'+code+';return{D,cell,uses,opts,krs,kopts,dvs,dopts,PX,AN,LV,vpool,ends,cut,kind,eng,deva,KR,PB,PS,PC,LE}')();
let n=0;const bad=[],say=(...a)=>bad.push(a.join(' '));
const chk=(id,o,ok)=>{n++;if(o.length!==4||new Set(o).size!==4)say('options',id,o);if(o.filter(f=>ok.includes(f)).length!==1)say('answers',id,o,ok)};
for(const r of G.D){for(const m in r.f)for(let l=0;l<10;l++)for(let j=0;j<9;j++){const c=G.cell(r,m,l,j);
  if(!(r.n==='as'&&l<4))for(const f of c)if(!f.includes('āmbabhūv')&&!/^āh|^āttha/.test(f)&&!G.cut(m,G.kind(r),l,j,f)[1])say('ending',r.n,m,l,j,f,G.ends(m,G.kind(r),l,j));
  if(/[a-zāīūṛṃḥñṅṇṭḍśṣ]/.test(G.deva(c[0])))say('deva',c[0]);if(/undefined/.test(G.eng(r,m,l,j)))say('english',r.n);
  if(G.uses(r,l)&&(m!=='K'||l<5))for(let k=0;k<12;k++)chk([r.n,m,l,j],G.opts(r,m,l,j),c)}
 for(const k of G.krs(r))for(let i=0;i<8;i++)chk([r.n,k[0]],G.kopts(r,k[0]),r.k[k[0]].split('/'));
 for(const k of G.dvs(r))for(let i=0;i<8;i++)chk([r.n,k],G.dopts(r,k),r.d[k].split('/'))}
for(const x of G.PX)chk(x[3],x.slice(3,7),[x[3]]);
for(const a of G.AN)if(!a[3].includes(a[6]))say('line',a[3]);
const all=new Set(G.D.flatMap(r=>['P','A'].filter(m=>r.f[m]).map(m=>G.cell(r,m,0,0)[0])));
for(const x of G.PB){const r=G.D.find(r=>r.n===x[0]);if(G.cell(r,'P',0,0)[0]!==x[5]||G.cell(r,'A',0,0)[0]!==x[6]||!x[1].includes(x[5])||!x[3].includes(x[6]))say('pair',x[0])}
for(const x of G.PS)if(!all.has(x[0].split(' ').pop()))say('sentence',x[0]);
for(const x of G.PC)if(!G.PX.some(p=>p[3]===x[2]))say('prefix',x[2]);
G.LE.forEach((x,l)=>{const f=G.cell(G.D.find(r=>r.n===x[4]),'P',l,0)[0];if(!x[2].split(' ').includes(f))say('lakara line',x[2],f)});if(G.LE.length!==10)say('ten lakaras');
for(const m of'PAK')for(const k of'ao')for(let l=0;l<10;l++)for(let j=0;j<9;j++)for(const e of G.ends(m,k,l,j))if(!/^[\u0900-\u097f]+$/.test(G.deva(e)))say('ending script',e);
let c=0;for(const pd of['','P','A'])for(const kd of['','a','o'])G.LV.forEach((L,i)=>{if(typeof L[2]!=='string')for(const l of L[2]){c++;const k=new Set(G.vpool({pd,kd},i,l).map(p=>p[0].n)).size;if(k<4)say('few verbs',pd,kd,L[0],l,k)}});
console.log(G.D.length,'verbs;',n,'option sets;',c,'start choices; problems:',bad.length);console.log([...new Set(bad)].slice(0,40).join('\n'));
