/* Leer-app: sobere studie-app voor zaakvakken (biologie e.d.). Drie tabs: Leren (kern per onderwerp), Oefenen (startscherm: overhoren per onderwerp, fouten komen terug), Proefwerk (oefenproefwerk met cijfer). Leest window.EXAM (type 'leer'). */
(function(){
'use strict';
const D=window.EXAM,M=D.meta,T=D.topics;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* md: **vet**, *schuin* en {a/b} als staande breuk */
const md=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/\*([^*]+?)\*/g,'<i>$1</i>').replace(/\{([^{}\/]+)\/([^{}]+)\}/g,'<span class="fr"><i>$1</i><i>$2</i></span>');
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const view=$('#view');document.title=M.title;$('#brand').textContent=M.brand;$('#sub').textContent=M.sub;
const TOETS=M.toets||'toets',LW=M.lidw||'de',HT=LW+' '+TOETS; /* lidw: 'het' proefwerk, 'de' toets */
let cleanup=()=>{},CUR='oef';

/* ---- voortgang (zelfde vorm als de andere apps, zodat sync.js kan samenvoegen) ---- */
const store={get(){try{return JSON.parse(localStorage.getItem('studie:'+M.id))||{}}catch(e){return{}}},set(v){try{localStorage.setItem('studie:'+M.id,JSON.stringify(v))}catch(e){}if(window.StudieSync)StudieSync.changed()}};
const DEF=()=>({lb:{},best:{},wrong:{},tday:{},exam:null});
let S=Object.assign(DEF(),store.get());
const DAYMS=864e5,today=()=>Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/DAYMS);
function mark(k,ok){const e=S.lb[k];S.lb[k]={b:ok?Math.min(4,(e?e.b:0)+1):0,d:today(),t:Date.now()};if(ok){if(S.wrong[k]>0)S.wrong[k]=-Date.now()}else S.wrong[k]=Date.now()}

/* elk onderwerp: begrippen worden typ-vragen, plus de vragen uit de data (papier-opdrachten tellen niet mee) */
const ITEMS={};T.forEach(t=>{ITEMS[t.id]=[...(t.beg||[]).map(b=>({k:'type',q:'Welk begrip hoort hierbij? '+b[1],a:[b[0]],show:b[0],key:t.id+':b:'+b[0],beg:1})),
  ...t.qs.map((q,i)=>Object.assign({key:t.id+':'+i},q))].map(q=>Object.assign(q,{tid:t.id}))});
const scored=id=>ITEMS[id].filter(q=>q.k!=='paper');
function mastery(id){const it=scored(id),seen=it.filter(q=>S.lb[q.key]).length,ok=it.filter(q=>S.lb[q.key]&&S.lb[q.key].b>=1).length;return{seen,ok,n:it.length,p:ok/it.length}}
function status(id){const m=mastery(id);return !m.seen?'new':m.p<.5?'red':m.p<.85?'amber':'green'}
const SLABEL={new:'nog niet geoefend',red:'nog veel fout',amber:'bijna',green:'zit erin'};
function ready(){const avg=T.reduce((a,t)=>a+mastery(t.id).p,0)/T.length;return Math.round(100*(.65*avg+.35*(S.best.pw||0)))}
const save=()=>{S.pct=ready();const all=T.flatMap(t=>scored(t.id));S.stats={seen:all.filter(q=>S.lb[q.key]).length,total:all.length,unit:'vragen'};S.ts=Date.now();store.set(S);header()};
function header(){$('#lvlName').textContent='Klaar: '+ready()+'%';$('#lvlBar').style.width=ready()+'%'}
const grade=p=>Math.max(1,Math.round((1+9*p)*10)/10).toFixed(1).replace('.',',');
/* NFC: accenten als één teken; alle soorten apostrof tellen als ' */
const nrm=s=>String(s||'').normalize('NFC').trim().toLowerCase().replace(/[’‘ʼ`´′]/g,"'").replace(/'\s+/g,"'").replace(/[.!?,;:]+$/,'').replace(/\s+/g,' ').replace(/[–—]/g,'-').replace(/ ?- ?/g,'-'); /* streepjes: – — - met of zonder spaties tellen gelijk */
const nrmS=s=>nrm(s).replace(/[,.!?;:]/g,'').replace(/\s+/g,' ').trim(); /* streng: alleen leestekens tellen niet */
const deacc=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/œ/g,'oe');
/* breuken: '-1 1/18', '−19/18', '2,75', '7' -> {n,d,simple} of null */
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b]}return a};
function frac(s){s=String(s).trim().replace(/[−–]/g,'-').replace(/\s+/g,' ').replace(/ ?\/ ?/g,'/');let m;
  if((m=s.match(/^(-?)(\d+)$/)))return{n:(m[1]?-1:1)*+m[2],d:1,simple:true};
  if((m=s.match(/^(-?)(\d+)[.,](\d+)$/))){const d=10**m[3].length,n=+m[2]*d+ +m[3];return{n:(m[1]?-1:1)*n,d,simple:true}}
  if((m=s.match(/^(-?)(\d+)\/(\d+)$/))&&+m[3])return{n:(m[1]?-1:1)*+m[2],d:+m[3],simple:gcd(+m[2],+m[3])===1||+m[2]===0};
  if((m=s.match(/^(-?)(\d+) (\d+)\/(\d+)$/))&&+m[4])return{n:(m[1]?-1:1)*(+m[2]*+m[4]+ +m[3]),d:+m[4],simple:gcd(+m[3],+m[4])===1&&+m[3]<+m[4]};
  return null}
const lev=(a,b)=>{const m=a.length,n=b.length;let p=[...Array(n+1).keys()];for(let i=1;i<=m;i++){const c=[i];for(let j=1;j<=n;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));p=c}return p[n]};
const near=(a,list)=>{a=nrm(a).replace(/^(de|het|een) /,'');return list.map(w=>nrm(w).replace(/^(de|het|een) /,'')).some(w=>w===a||(w.length>5&&lev(w,a)<=1))};
const num=s=>parseFloat(String(s).replace(',','.').replace(/[^0-9.\-]/g,''));
$('#strata').innerHTML=['#3BB273','#8BC34A','#F2B01E','#E07B39','#B0418F'].map(c=>`<i style="background:${c}"></i>`).join('');

/* ---- tabs ---- */
const ICON={leer:'<path d="M4 5a2 2 0 0 1 2-2h5v17H6a2 2 0 0 0-2 2zM20 5a2 2 0 0 0-2-2h-5v17h5a2 2 0 0 1 2 2z"/>',
 oef:'<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
 pw:'<path d="M5 3h11l3 3v15H5z"/><path d="M9 11l2 2 4-4"/>'};
const TABS=[['leer','Leren'],['oef','Oefenen'],['pw',TOETS[0].toUpperCase()+TOETS.slice(1)]];
$('#tabs').innerHTML=TABS.map(t=>`<button class="tab" data-tab="${t[0]}"><svg viewBox="0 0 24 24" aria-hidden="true">${ICON[t[0]]}</svg>${t[1]}</button>`).join('');
$$('.tab').forEach(b=>b.addEventListener('click',()=>go(b.dataset.tab)));
const V={};
function go(t,arg){CUR=t;cleanup();cleanup=()=>{};const tab=t==='bron'?'leer':t;$$('.tab').forEach(b=>b.setAttribute('aria-current',b.dataset.tab===tab?'page':'false'));V[t](arg);window.scrollTo(0,0);try{history.replaceState(null,'','#'+t+(arg?':'+arg:''))}catch(e){}}
const on=(sel,fn,root=view)=>$$(sel,root).forEach(e=>e.addEventListener('click',()=>fn(e)));
const act=()=>on('[data-go]',e=>{const [t,x]=e.dataset.go.split(':');go(t,x)});
const GROUPS=[...new Set(T.map(t=>t.group).filter(Boolean))]; /* t.group: extra onderwerpen in een eigen blok (bv. 'Per provincie') */
const tname=t=>t.nav===t.title?t.title:t.nav+' · '+t.title;
const dot=id=>`<i class="lr-dot ${status(id)}" title="${SLABEL[status(id)]}"></i>`;

/* datumregel in de kop: meta.examDate, of meta.dateNote als de datum (nog) niet bekend is */
const DAG=['zondag','maandag','dinsdag','woensdag','donderdag','vrijdag','zaterdag'],MND=['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december'];
function dateLine(){if(!M.examDate)return M.dateNote?`<p class="lr-when">📅 ${esc(M.dateNote)}</p>`:'';
  const d=new Date(M.examDate+'T00:00'),n=Math.floor(Date.parse(M.examDate)/DAYMS)-today();
  return `<p class="lr-when${n>=0&&n<=2?' soon':''}">📅 ${esc(TOETS[0].toUpperCase()+TOETS.slice(1))}: <b>${DAG[d.getDay()]} ${d.getDate()} ${MND[d.getMonth()]}</b> · ${n<0?'geweest':n===0?'vandaag':n===1?'morgen':'nog '+n+' dagen'}</p>`}

/* ---- LEREN ---- */
V.leer=function(id){const t=T.find(x=>x.id===id);
  if(!t){view.innerHTML=`<h2>Leren</h2><p class="small mut">Per onderwerp: wat je moet kunnen, de kern uit de samenvatting van je boek en de belangrijkste afbeeldingen.</p>
    ${[null,...GROUPS].map(g=>`${g?`<h2 class="lr-h">${esc(g)}</h2>`:''}<div class="lr-list${g?' lr-pgrid':''}">${T.filter(t=>(t.group||null)===g).map(t=>`<button class="gm" data-go="leer:${t.id}"><em>${dot(t.id)} ${esc(t.pages)}</em><b>${esc(tname(t))}</b></button>`).join('')}</div>`).join('')}
    <div class="btns"><button class="btn ghost" data-go="bron">${esc(D.bronLabel||"Boekpagina’s en instructie")}</button></div>`;return act()}
  const i=T.indexOf(t),nx=T[i+1];
  view.innerHTML=`<button class="back-link" data-go="leer">← Alle onderwerpen</button>
  <section class="hero"><div class="eyebrow">${esc(t.nav)} · ${esc(t.pages)}</div><h1>${esc(t.title)}</h1></section>
  <section class="card stack"><div class="eyebrow">Dit moet je kunnen</div><ul class="tipl">${t.doelen.map(d=>`<li>${esc(d)}</li>`).join('')}</ul></section>
  <section class="card stack"><div class="eyebrow">De kern</div><ul class="lr-kern">${t.kern.map(p=>`<li>${md(p)}</li>`).join('')}</ul></section>
  ${(t.fig||[]).map(f=>`<figure class="card lr-fig"><a href="${esc(f[0])}" target="_blank" rel="noopener"><img src="${esc(f[0])}" alt="${esc(f[1])}" loading="lazy"></a><figcaption class="small mut">${esc(f[1])}</figcaption></figure>`).join('')}
  ${t.let&&t.let.length?`<section class="card stack lr-let"><div class="eyebrow">Let op</div><ul class="tipl">${t.let.map(p=>`<li>${md(p)}</li>`).join('')}</ul></section>`:''}
  <div class="btns"><button class="btn" data-go="oef:${t.id}">Oefen dit onderwerp</button>${t.bron&&t.bron.length?`<button class="btn ghost" data-go="bron:${t.id}">${esc(t.bronTitle||'Boek '+t.pages)}</button>`:''}</div>
  ${nx?`<button class="back-link" data-go="leer:${nx.id}">Volgende: ${esc(tname(nx))} →</button>`:''}`;
  act()};

/* ---- BRONNEN (via Leren) ---- */
/* bron-items: paginanummer (bronnen/pNN.jpg) of {src, cap}; D.bronnen.files: [{title, href, note}] */
const bitem=p=>typeof p==='number'?{src:'bronnen/p'+p+'.jpg',cap:'Blz. '+p}:p;
V.bron=function(id){const t=T.find(x=>x.id===id),B=D.bronnen||{},pages=(t?t.bron:B.pages||[]).map(bitem);
  view.innerHTML=`<button class="back-link" data-go="leer${t?':'+t.id:''}">← Terug</button><h2>${t?esc(t.bronTitle||'Boek '+t.pages):'Bronnen'}</h2>
  ${t?'':`<section class="card stack"><div class="eyebrow">Instructie van de docent</div><pre class="instr">${esc(D.instructieVerbatim||D.instructie)}</pre></section>`}
  ${!t&&B.files&&B.files.length?`<section class="card stack"><div class="eyebrow">Bestanden</div>${B.files.map(f=>`<div class="lr-row"><span>${esc(f.title)}${f.note?`<br><small class="mut">${esc(f.note)}</small>`:''}</span><a class="btn ghost lr-sm" href="${esc(f.href)}" target="_blank" rel="noopener">Open</a></div>`).join('')}</section>`:''}
  ${pages.map(p=>`<figure class="card lr-fig"><a href="${esc(p.src)}" target="_blank" rel="noopener"><img class="page" loading="lazy" src="${esc(p.src)}" alt="${esc(p.cap)}"></a><figcaption class="small mut">${esc(p.cap)}</figcaption></figure>`).join('')}`;
  act()};

/* vervoegingstabel uit D.tables; de rij die gevraagd werd is gemarkeerd */
const conjTable=(tab,row)=>{const T=D.tables[tab];return `<table class="lr-conj lr-show"><caption>${esc(T.title)}</caption>${T.rows.map((r,i)=>`<tr class="${i===row?'hl':''}"><th>${esc(r[0])}</th><td><b>${esc(shown(r[1]))}</b></td><td class="small mut">${esc(r[2])}</td></tr>`).join('')}</table>`};
const shown=f=>f.split('|')[0].trim(); /* na | : ook goed, maar niet tonen */
const conjForms=r=>[...r[1].split(/\s*[\/|]\s*/),r[1],...(r[1].includes(' et ')?[r[1].replace(/ /g,'-')]:[]),...r[0].split(' / ').map(x=>x.endsWith("'")?x+r[1]:x+' '+r[1])]; /* ook 1990-spelling (vingt-et-un) */
/* accentknoppen bij vreemde-taalvragen: voegen de letter in op de plek van de cursor */
const ACC=`<div class="lr-acc" aria-label="Letters met accent">${(Array.isArray(D.meta.acc)?D.meta.acc:['é','è','ê','ë','à','â','ç','î','ï','ô','û','ù','œ']).map(c=>`<button type="button" class="chip" data-ac="${c}">${c}</button>`).join('')}</div>`;
const useAcc=()=>D.meta.acc!==false; /* meta.acc:false = geen accentknoppen (bv. Engels); een lijst = eigen letters (bv. ü ë voor Nederlands) */
const caps=s=>String(s||'').replace(/[^A-Za-z]/g,'').replace(/[a-z]/g,''); /* p.case: hoofdletters tellen mee */
function accBar(box){let inp=$('.ti',box);$$('.ti',box).forEach(i=>i.addEventListener('focus',()=>inp=i));$$('[data-ac]',box).forEach(b=>{b.addEventListener('mousedown',e=>e.preventDefault());b.addEventListener('click',()=>{if(inp.readOnly)return;
  const a=inp.selectionStart??inp.value.length,z=inp.selectionEnd??a;inp.value=inp.value.slice(0,a)+b.dataset.ac+inp.value.slice(z);inp.focus();inp.setSelectionRange(a+1,a+1)})})}

/* ---- vraagtypes: elk rendert in box en roept done(score 0..1) aan ---- */
/* redekundig ontleden: welke functies horen bij een stap, hoe heet hij, mag het antwoord 'geen' zijn, en de hint bij een fout */
const RKO={pv:{of:['pv'],t:'de persoonsvorm',ab:'pv',h:'Tijdproef of getalproef: zet de zin in een andere tijd of verander enkelvoud/meervoud. Het werkwoord dat verandert, is de persoonsvorm.'},
 ow:{of:['ow'],t:'het onderwerp',ab:'ow',geen:1,h:'Vraag: wie of wat + persoonsvorm? Verander je de pv van enkelvoud naar meervoud, dan verandert het onderwerp mee.'},
 wg:{of:['pv','wg'],t:'alle woorden van het werkwoordelijk gezegde',ab:'wg',h:'Het wg = de persoonsvorm + alle andere werkwoorden. Ook het tweede deel van een scheidbaar werkwoord, zich/me bij een wederkerend werkwoord, te / aan het en een hele werkwoordelijke uitdrukking horen erbij.'},
 lv:{of:['lv'],t:'het lijdend voorwerp',ab:'lv',geen:1,h:'Vraag: wie of wat + werkwoordelijk gezegde + onderwerp? Een lijdend voorwerp begint nooit met een voorzetsel.'},
 mv:{of:['mv'],t:'het meewerkend voorwerp',ab:'mv',geen:1,h:'Vraag: aan of voor wie + gezegde + onderwerp + lijdend voorwerp? Je kunt aan/voor toevoegen of weglaten.'},
 bwb:{of:['bwb'],t:'alle bijwoordelijke bepalingen',ab:'bwb',geen:1,h:'Een bwb geeft extra informatie: waar, wanneer, waarom, hoe, waarmee? Woordjes als niet, soms, altijd, nooit zijn aparte bwb’s.'},
 arg:{of:['ow','lv','mv'],t:'alle argumenten',ab:'argumenten',h:'Argumenten zijn de woordgroepen die het werkwoord nodig heeft. Zonder een argument klopt de zin niet meer.'},
 adj:{of:['bwb'],t:'alle adjuncten',ab:'adjuncten',geen:1,h:'Adjuncten geven extra informatie. Je kunt ze weglaten en dan klopt de zin nog steeds.'},
 split:{ab:'zinsdelen',h:'Alles wat je samen vóór de persoonsvorm kunt zetten, is één zinsdeel.'}};
function part(p,box,done){
  /* gen: een verse som uit window.LEER_GEN (per module in gen.js) */
  if(p.k==='gen'){const g=window.LEER_GEN[p.g]();window.__lastGen=g;return part(Object.assign({bk:p.bk},g,{key:p.key}),box,done)}
  const T0=p.txt&&D.texts&&D.texts[p.txt],head=(T0?`<details class="lr-txt" ${p.txtOpen===false?'':'open'}><summary>Tekst: ${esc(T0.title)}</summary>${T0.src?`<p class="small mut">${esc(T0.src)}</p>`:''}${T0.body.map(x=>/^## /.test(x)?`<h4>${esc(x.slice(3))}</h4>`:`<p>${md(x)}</p>`).join('')}</details>`:'')+(p.ctx?`<div class="quote lr-ctx">${md(p.ctx)}</div>`:'')+(p.img?`<a href="${esc(p.img)}" target="_blank" rel="noopener"><img class="lr-qimg" src="${esc(p.img)}" alt=""></a>`:'');
  const after=()=>(p.x?`<small>${md(p.x)}</small>`:'')+(p.check?`<small class="mut">${esc(D.C)}</small>`:'')+(p.bk?`<small class="mut">${esc(D.bkLabel||'Boek')}: ${esc(p.bk)}</small>`:'');
  const fb=(ok,html)=>box.insertAdjacentHTML('beforeend',`<div class="fb ${ok===true?'good':ok===false?'bad':''}">${html}${after()}</div>`);
  const Q=`${head}<p class="q"><b>${md(p.q)}</b></p>`;
  if(p.k==='mc'){const o=(p.keep?x=>x:shuffle)(p.opts.map((t,i)=>({t,i}))); /* keep: vaste volgorde (le, la, l', les) */box.innerHTML=`${Q}<div class="opts">${o.map((x,j)=>`<button class="opt" data-j="${j}">${md(x.t)}</button>`).join('')}</div>`;
    on('.opt',e=>{const g=o[+e.dataset.j].i===p.a;$$('.opt',box).forEach((b,j)=>{b.disabled=true;if(o[j].i===p.a)b.classList.add('right')});if(!g)e.classList.add('wrong');fb(g,(g?'Goed!':'Het goede antwoord: <b>'+md(p.opts[p.a])+'</b>')+(!g&&p.xw?`<small>${md(p.xw)}</small>`:''));done(g?1:0)},box);return}
  if(p.k==='tf'){box.innerHTML=`${Q}<div class="btns"><button class="btn ghost" data-v="1">Juist</button><button class="btn ghost" data-v="0">Onjuist</button></div>`;
    on('[data-v]',e=>{const g=(e.dataset.v==='1')===p.a;$$('[data-v]',box).forEach(b=>b.disabled=true);fb(g,g?'Goed!':'Niet goed: de zin is '+(p.a?'juist':'onjuist')+'.');done(g?1:0)},box);return}
  if(p.k==='pick'){box.innerHTML=`${Q}<p class="small mut">Kies er ${p.ok.length}.</p><div class="chips">${shuffle(p.opts).map(o=>`<button class="chip" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div><button class="btn" id="pk">Controleer</button>`;
    on('[data-o]',e=>{if($('#pk',box))e.classList.toggle('sel')},box);
    $('#pk',box).onclick=()=>{const sel=$$('[data-o].sel',box).map(b=>b.dataset.o);let good=0;$$('[data-o]',box).forEach(b=>{const ok=p.ok.includes(b.dataset.o),s=b.classList.contains('sel');b.disabled=true;if(ok)b.classList.add('pvok');if(s&&!ok)b.classList.add('pvno');if(ok&&s)good++});
      const sc=Math.max(0,(good-sel.filter(x=>!p.ok.includes(x)).length)/p.ok.length);$('#pk',box).remove();fb(sc===1,sc===1?'Helemaal goed!':'Het goede antwoord: <b>'+p.ok.map(esc).join(', ')+'</b>');done(sc)};return}
  if(p.k==='calc'){box.innerHTML=`${Q}<div class="btns"><input type="text" class="ti" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="bijv. 7/12" style="flex:1 1 160px"><button class="btn" id="tk">Controleer</button></div><p class="small mut">Breuk: 3/4 · gemengd getal: 2 1/3 · negatief: -5</p>`;
    const inp=$('.ti',box),A=frac(p.a),ck=()=>{if(!$('#tk',box)||!inp.value.trim())return;const v=frac(inp.value);
      if(!v){fb(false,'Dat kan ik niet lezen. Schrijf bijvoorbeeld 7/12, 2 1/3 of -5.');inp.focus();setTimeout(()=>$$('.fb',box).forEach(e=>e.remove()),2200);return}
      const eq=v.n*A.d===A.n*v.d,sc=eq?(v.simple?1:.5):0;inp.readOnly=true;$('#tk',box).remove();
      fb(sc===1?true:sc?null:false,(sc===1?'Goed! ':sc?'Goed gerekend, maar vereenvoudig nog: ':'Het goede antwoord: ')+'<b>'+esc(String(p.a).replace(/-/g,'−'))+'</b>');done(sc)};
    $('#tk',box).onclick=ck;inp.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();ck()}});return}
  if(p.k==='conj'){const T=D.tables[p.tab];
    box.innerHTML=`${Q}<table class="lr-conj">${T.rows.map((r,i)=>`<tr><th>${esc(r[0])}</th><td><input type="text" class="ti" data-r="${i}" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="${esc(r[0])}"></td><td class="small mut">${esc(r[2])}</td></tr>`).join('')}</table>${useAcc()?ACC:''}<button class="btn" id="tk">Controleer</button>`;accBar(box);
    const ins=$$('.ti',box),ck=()=>{if(!$('#tk',box))return;let ok=0;
      ins.forEach((inp,i)=>{const r=T.rows[i],g=conjForms(r).some(w=>nrmS(w)===nrmS(inp.value));if(g)ok++;inp.readOnly=true;inp.classList.add(g?'yok':'yno');
        if(!g)inp.insertAdjacentHTML('afterend',`<div class="tfix">${esc(shown(r[1]))}</div>`)});
      $('#tk',box).remove();$$('[data-ac]',box).forEach(b=>b.disabled=true);fb(ok===T.rows.length,ok===T.rows.length?'De hele tabel goed!':ok+' van de '+T.rows.length+' goed. Schrijf de rode rijen nog een keer over.');done(ok/T.rows.length)};
    ins.forEach((inp,i)=>inp.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();ins[i+1]?ins[i+1].focus():ck()}}));$('#tk',box).onclick=ck;return}
  if(p.k==='type'||p.k==='num'){box.innerHTML=`${Q}<div class="btns"><input type="text" class="ti" ${p.k==='num'?'inputmode="decimal"':''} autocomplete="off" autocapitalize="off" spellcheck="false" style="flex:1 1 160px">${p.unit?`<span class="lr-unit">${esc(p.unit)}</span>`:''}<button class="btn" id="tk">Controleer</button></div>${p.strict&&useAcc()?ACC:''}`;
    if(p.strict&&useAcc())accBar(box);
    const inp=$('.ti',box),ck=()=>{if(!$('#tk',box)||!inp.value.trim())return;/* strict: accenten en lidwoord tellen mee (vreemde talen) */
      const g=p.k==='num'?Math.abs(num(inp.value)-p.a)<=(p.tol||0)+1e-9:p.strict?p.a.some(w=>nrmS(w)===nrmS(inp.value)&&(!p.case||caps(w)===caps(inp.value))):near(inp.value,p.a);
      const hint=!g&&p.strict?(p.case&&p.a.some(w=>nrmS(w)===nrmS(inp.value))?'Let op de hoofdletter! ':p.a.some(w=>deacc(nrmS(w))===deacc(nrmS(inp.value)))?'Bijna! Let op de accenten. ':p.a.some(w=>nrmS(w).replace(/^(le |la |l'|les |un |une )/,'')===nrmS(inp.value))?'Vergeet het lidwoord niet. ':''):'';
      inp.readOnly=true;$('#tk',box).remove();
      fb(g,(g?'Goed! ':hint+'Het goede antwoord: ')+'<b>'+esc(p.k==='num'?String(p.a).replace('.',',')+' '+(p.unit||''):(p.show||p.a[0]))+'</b>'+(!g&&p.xw?`<small>${md(p.xw)}</small>`:''));
      if(!g&&p.tab&&D.tables)box.insertAdjacentHTML('beforeend',conjTable(p.tab,p.row));done(g?1:0)};
    $('#tk',box).onclick=ck;inp.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();ck()}});return}
  if(p.k==='open'){box.innerHTML=`${Q}<textarea placeholder="Schrijf je antwoord op (op ${HT} moet je het ook opschrijven)"></textarea><button class="btn" id="sh">Kijk na</button>`;
    $('#sh',box).onclick=()=>{$('#sh',box).remove();$('textarea',box).readOnly=true;box.insertAdjacentHTML('beforeend',`<div class="quote"><b>Vink aan wat er in jouw antwoord stond${p.need<p.pts.length?` (${p.need} is genoeg)`:''}:</b>${p.pts.map((x,i)=>`<label class="chk"><input type="checkbox" data-p="${i}"><span>${esc(x)}</span></label>`).join('')}</div><button class="btn" id="okb">Klaar</button>`);
      $('#okb',box).onclick=()=>{const n=$$('[data-p]:checked',box).length,sc=Math.min(n,p.need)/p.need;$('#okb',box).remove();$$('[data-p]',box).forEach(c=>c.disabled=true);fb(sc===1?true:sc>0?null:false,sc===1?'Helemaal goed!':sc>0?'Gedeeltelijk goed.':'Lees het goede antwoord nog eens.');done(sc)}};return}
  if(p.k==='fill'){box.innerHTML=`${Q}<div class="stack">${p.items.map((it,i)=>`<div class="frow"><span>${md(it[0])}</span><select data-i="${i}"><option value="">kies…</option>${p.opts.map(o=>`<option>${esc(o)}</option>`).join('')}</select><span class="fres" id="fr${i}"></span></div>`).join('')}</div><button class="btn" id="fk">Controleer</button>`;
    $('#fk',box).onclick=()=>{let ok=0;$$('select',box).forEach(s=>{const it=p.items[+s.dataset.i],g=s.value===it[1];if(g)ok++;s.disabled=true;s.classList.add(g?'yok':'yno');$('#fr'+s.dataset.i,box).innerHTML=g?'✓':'✗ '+esc(it[1])});$('#fk',box).remove();fb(ok===p.items.length,ok+' van de '+p.items.length+' goed.');done(ok/p.items.length)};return}
  if(p.k==='sort'){const items=shuffle(p.items);let i=0,ok=0;const miss=[];
    const draw=()=>{if(i>=items.length){box.innerHTML=Q;fb(ok===items.length,ok+' van de '+items.length+' goed.'+(miss.length?'<br>'+miss.map(m=>esc(m[0])+' → <b>'+esc(m[1])+'</b>').join('<br>'):''));return done(ok/items.length)}
      box.innerHTML=`${Q}<div class="prog"><span>${i+1}/${items.length}</span><span class="bar"><i style="width:${i/items.length*100}%"></i></span></div><div class="sortcard">${esc(items[i][0])}</div><div class="opts ${p.cats.length===2?'two':''}">${p.cats.map(c=>`<button class="opt" data-c="${esc(c)}">${esc(c)}</button>`).join('')}</div>`;
      on('[data-c]',e=>{const g=e.dataset.c===items[i][1];if(g)ok++;else miss.push(items[i]);$$('[data-c]',box).forEach(b=>{b.disabled=true;if(b.dataset.c===items[i][1])b.classList.add('right')});if(!g)e.classList.add('wrong');setTimeout(()=>{i++;draw()},g?400:1300)},box)};
    draw();return}
  if(p.k==='order'){const items=p.items;let next=0,mist=0,pool=shuffle(items.map((t,i)=>({t,i})));
    const draw=()=>{box.innerHTML=`${Q}<p class="small mut">Tik ze in de goede volgorde aan.</p><ol class="ordl" style="grid-template-columns:1fr">${items.map((t,i)=>`<li class="${i<next?'ok':i===next?'now':''}">${i<next?md(t):'…'}</li>`).join('')}</ol><div class="opts">${pool.map(x=>`<button class="opt" data-i="${x.i}">${md(x.t)}</button>`).join('')}</div>`;
      on('[data-i]',e=>{if(+e.dataset.i===next){pool=pool.filter(x=>x.i!==next);next++;draw();if(next===items.length){fb(!mist,mist?mist+' keer mis.':'Foutloos!');done(Math.max(0,1-mist*.2))}}else{mist++;e.classList.add('shake','wrong');setTimeout(()=>e.classList.remove('shake','wrong'),500)}},box)};
    draw();return}
  if(p.k==='formula'){const L=p.left,R=p.right,bank=shuffle(L.concat(R)),n=L.length+R.length;
    box.innerHTML=`${Q}<div class="fxb">${L.map((_,i)=>`<span class="slot" data-s="${i}"></span>`).join(' + ')} → ${R.map((_,i)=>`<span class="slot" data-s="${L.length+i}"></span>`).join(' + ')}</div><div class="chips">${bank.map(w=>`<button class="chip" data-w="${esc(w)}">${esc(w)}</button>`).join('')}</div><div class="btns"><button class="btn ghost" id="fr">Opnieuw</button><button class="btn" id="fk">Controleer</button></div>`;
    let pos=0;on('[data-w]',e=>{if(pos>=n||!$('#fk',box))return;$(`.slot[data-s="${pos}"]`,box).textContent=e.dataset.w;e.disabled=true;pos++},box);
    $('#fr',box).onclick=()=>{pos=0;$$('.slot',box).forEach(s=>{s.textContent='';s.className='slot'});$$('[data-w]',box).forEach(b=>b.disabled=false)};
    $('#fk',box).onclick=()=>{const v=$$('.slot',box).map(s=>s.textContent),same=(a,b)=>a.slice().sort().join()===b.slice().sort().join(),g=same(v.slice(0,L.length),L)&&same(v.slice(L.length),R);
      $$('.slot',box).forEach((s,i)=>s.classList.add((i<L.length?L:R).includes(s.textContent)?'yok':'yno'));$('#fk',box).remove();$('#fr',box).remove();fb(g,g?'Goed!':'Het is: <b>'+esc(L.join(' + ')+' → '+R.join(' + '))+'</b>');done(g?1:0)};return}
  /* rko (redekundig ontleden): p.s = zin met ' / ' tussen de zinsdelen, p.l = functie per zinsdeel (pv ow wg lv mv bwb),
     p.steps = stappen na elkaar: 'split' (strepen tussen de zinsdelen zetten) of een functie (woorden aantikken), ook 'arg' en 'adj'.
     p.why = {stap: uitleg} (optioneel). Score = gemiddelde van de stappen. */
  if(p.k==='rko'){const Z=p.s.split(' / ').map(c=>c.trim().split(/\s+/)),W=[],zi=[];Z.forEach((c,i)=>c.forEach(w=>{W.push(w);zi.push(i)}));
    const want=st=>W.map((_,j)=>j).filter(j=>RKO[st].of.includes(p.l[zi[j]])),bare=w=>w.replace(/[.!?,:;]+$/,'');
    const show=(js,st)=>js.length?js.map((j,n)=>{const pr=js[n-1],wg=st==='wg';return (n===0?'':pr===j-1?(zi[pr]===zi[j]||wg?' ':' / '):(wg?' … ':' / '))+bare(W[j])}).join(''):'geen';
    const gaps=W.slice(0,-1).map((_,j)=>j).filter(j=>zi[j]!==zi[j+1]);
    let k=0,tot=0;const got=[];
    const step=()=>{const st=p.steps[k],R=RKO[st],split=st==='split';
      box.innerHTML=`${head}<p class="q"><b>${md(p.q||'Ontleed de zin.')}</b></p>${p.steps.length>1?`<p class="small mut">Stap ${k+1} van ${p.steps.length}</p>`:''}
        ${got.length?`<div class="rk-got small">${got.map(g=>`<span><b>${RKO[g[0]].ab}</b> = ${esc(g[1])}</span>`).join('')}</div>`:''}
        <p><b>${split?'Zet strepen tussen de zinsdelen: tik tussen twee woorden.':'Tik '+R.t+' aan.'}</b></p>
        <div class="rko${split?' split':''}">${W.map((w,j)=>`<button class="rw" data-j="${j}"${split?' disabled':''}>${esc(w)}</button>${j<W.length-1?(split?`<button class="rg" data-g="${j}" aria-label="streep na ${esc(w)}"></button>`:(p.steps.includes('split')&&p.steps.indexOf('split')<k&&gaps.includes(j)?'<span class="rs">/</span>':'')):''}`).join('')}</div>
        <div class="btns"><button class="btn" id="rk">Controleer</button>${R.geen?`<button class="btn ghost" id="rn">Er is geen ${R.ab}</button>`:''}</div>`;
      on('.rw',e=>{if(!$('#rk',box))return;e.classList.toggle('sel')},box);on('.rg',e=>{if(!$('#rk',box))return;e.classList.toggle('sel')},box);
      const check=none=>{if(!$('#rk',box))return;let sc,txt;
        if(split){const sel=$$('.rg.sel',box).map(b=>+b.dataset.g),err=sel.filter(g=>!gaps.includes(g)).length+gaps.filter(g=>!sel.includes(g)).length;
          sc=err===0?1:err===1?.5:0;$$('.rg',box).forEach(b=>{const g=+b.dataset.g,s=b.classList.contains('sel'),ok=gaps.includes(g);b.disabled=true;if(ok)b.classList.add(s?'ok':'miss');else if(s)b.classList.add('no')});
          txt=p.s.replace(/[.!?]+$/,'')}
        else{const sel=none?[]:$$('.rw.sel',box).map(b=>+b.dataset.j),w=want(st),same=sel.length===w.length&&sel.every(j=>w.includes(j));sc=same?1:0;
          $$('.rw',box).forEach(b=>{const j=+b.dataset.j,s=b.classList.contains('sel'),ok=w.includes(j);b.disabled=true;if(ok)b.classList.add(s&&!none?'ok':'miss');else if(s)b.classList.add('no')});
          txt=show(w,st);got.push([st,txt])}
        tot+=sc;$('#rk',box).remove();if($('#rn',box))$('#rn',box).remove();
        box.insertAdjacentHTML('beforeend',`<div class="fb ${sc===1?'good':sc?'':'bad'}">${sc===1?'Goed! ':sc?'Bijna. ':''}${split?'Zo zijn de zinsdelen:':R.ab+' ='} <b>${esc(txt)}</b>${sc<1?`<small>${md((p.why&&p.why[st])||R.h)}</small>`:''}${k===p.steps.length-1?after():''}</div>`);
        if(++k<p.steps.length){box.insertAdjacentHTML('beforeend','<button class="btn" id="rv" style="width:100%">Volgende stap</button>');$('#rv',box).onclick=step;$('#rv',box).focus({preventScroll:true})}
        else done(tot/p.steps.length)};
      $('#rk',box).onclick=()=>check(false);if($('#rn',box))$('#rn',box).onclick=()=>check(true)};
    step();return}
  /* kaartvragen (topografie): D.map={src,w,h,pts:{naam:{t,x,y}}}, p.view=[x0,y0,x1,y1] in kaartpixels.
     map+mode 'name': plek is omcirkeld, kies de naam (p.opts, p.a) · map+mode 'tap': tik op p.a (p.cands = aantikbare plekken)
     maplab: alle plekken p.ids genummerd, kies bij elk nummer de naam */
  if(p.k==='map'||p.k==='maplab'){const MP=D.map,[x0,y0,x1,y1]=p.view,vw=x1-x0,vh=y1-y0,ty=n=>MP.pts[n].t;
    const at=n=>`left:${(MP.pts[n].x-x0)/vw*100}%;top:${(MP.pts[n].y-y0)/vh*100}%`,sz=n=>`width:${(ty(n)==='p'?34:62)/vw*100}%`;
    const ring=(n,c,lab)=>`<span class="mk ${c}" style="${at(n)};${sz(n)}">${lab?`<em>${esc(lab)}</em>`:''}</span>`;
    const mapHtml=marks=>`<div class="lr-map" style="aspect-ratio:${vw}/${vh}"><img src="${esc(MP.src)}" alt="Kaart van Nederland" style="width:${MP.w/vw*100}%;left:${-x0/vw*100}%;top:${-y0/vh*100}%">${marks}</div>`;
    if(p.k==='maplab'){const names=p.ids.slice().sort((a,b)=>a.localeCompare(b,'nl'));
      box.innerHTML=`${Q}${mapHtml(p.ids.map((n,i)=>`<span class="mk num" style="${at(n)}"><b>${i+1}</b></span>`).join(''))}<div class="stack">${p.ids.map((n,i)=>`<div class="frow"><span><b>${i+1}</b></span><select data-i="${i}"><option value="">kies…</option>${names.map(o=>`<option>${esc(o)}</option>`).join('')}</select><span class="fres" id="fr${i}"></span></div>`).join('')}</div><button class="btn" id="fk">Controleer</button>`;
      $('#fk',box).onclick=()=>{let ok=0;$$('select',box).forEach(s=>{const n=p.ids[+s.dataset.i],g=s.value===n;if(g)ok++;s.disabled=true;s.classList.add(g?'yok':'yno');$('#fr'+s.dataset.i,box).innerHTML=g?'✓':'✗ '+esc(n)});
        $$('.mk.num',box).forEach((m,i)=>m.classList.add($$('select',box)[i].value===p.ids[i]?'ok':'no'));$('#fk',box).remove();fb(ok===p.ids.length,ok+' van de '+p.ids.length+' goed.');done(ok/p.ids.length)};return}
    if(p.mode==='name'){const o=shuffle(p.opts.slice());box.innerHTML=`${Q}${mapHtml(ring(p.a,'tgt'))}<div class="opts">${o.map(t=>`<button class="opt" data-n="${esc(t)}">${esc(t)}</button>`).join('')}</div>`;
      on('.opt',e=>{const g=e.dataset.n===p.a;$$('.opt',box).forEach(b=>{b.disabled=true;if(b.dataset.n===p.a)b.classList.add('right')});if(!g){e.classList.add('wrong');$('.lr-map',box).insertAdjacentHTML('beforeend',ring(e.dataset.n,'no',e.dataset.n))}
        fb(g,(g?'Goed!':'Dit is <b>'+esc(p.a)+'</b>.'+(MP.pts[e.dataset.n]&&MP.pts[e.dataset.n].x>=x0&&MP.pts[e.dataset.n].x<=x1&&MP.pts[e.dataset.n].y>=y0&&MP.pts[e.dataset.n].y<=y1?' Het rode rondje is '+esc(e.dataset.n)+'.':''))+(!g&&p.xw?`<small>${md(p.xw)}</small>`:''));done(g?1:0)},box);return}
    /* type: de plek is omcirkeld, typ de naam (p.alts = ook goed; 1 tikfout en accenten tellen niet) */
    if(p.mode==='type'){box.innerHTML=`${Q}${mapHtml(ring(p.a,'tgt'))}<div class="btns"><input type="text" class="ti" autocomplete="off" autocapitalize="words" spellcheck="false" placeholder="naam" style="flex:1 1 160px"><button class="btn" id="tk">Controleer</button></div>`;
      const inp=$('.ti',box),ck=()=>{if(!$('#tk',box)||!inp.value.trim())return;const g=near(deacc(inp.value),[p.a].concat(p.alts||[]).map(deacc));
        inp.readOnly=true;$('#tk',box).remove();fb(g,(g?'Goed! ':'Het goede antwoord: ')+'<b>'+esc(p.a)+'</b>'+(!g&&p.xw?`<small>${md(p.xw)}</small>`:''));done(g?1:0)};
      $('#tk',box).onclick=ck;inp.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();ck()}});return}
    box.innerHTML=`${Q}<p class="small mut">Tik op de goede plek op de kaart.</p>${mapHtml('')}`;const mp=$('.lr-map',box);
    mp.addEventListener('click',e=>{if(mp.dataset.done)return;const r=mp.getBoundingClientRect(),mx=x0+(e.clientX-r.left)/r.width*vw,my=y0+(e.clientY-r.top)/r.height*vh;
      let best=null,bd=1e9;p.cands.forEach(n=>{const P=MP.pts[n],d=Math.hypot(P.x-mx,P.y-my);if(d<bd){bd=d;best=n}});if(bd>vw*.12)return;
      mp.dataset.done=1;const g=best===p.a;mp.insertAdjacentHTML('beforeend',ring(p.a,g?'ok':'tgt',g?'':p.a)+(g?'':ring(best,'no',best)));
      fb(g,g?'Goed!':'Jij tikte op <b>'+esc(best)+'</b>. '+esc(p.a)+' is het gele rondje.');done(g?1:0)});return}
  if(p.k==='paper'){box.innerHTML=`${Q}<p class="small mut">Pak papier en potlood. Klaar? Vink aan wat goed is.</p>${p.steps.map((x,i)=>`<label class="chk"><input type="checkbox" data-p="${i}"><span>${esc(x)}</span></label>`).join('')}<button class="btn" id="okb">Klaar</button>`;
    $('#okb',box).onclick=()=>{const n=$$('[data-p]:checked',box).length,sc=n/p.steps.length;$('#okb',box).remove();$$('[data-p]',box).forEach(c=>c.disabled=true);fb(sc===1?true:null,sc===1?'Netjes volgens de regels!':'Let bij de volgende tekening op de punten zonder vinkje.');done(sc)};return}
}

/* een reeks vragen afspelen; fout beantwoorde vragen komen aan het eind nog één keer terug (behalve in het proefwerk) */
function run(qs,{title,retry,onEnd}){let i=0,tot=0,first=qs.length;const res=[];
  const draw=()=>{if(i>=qs.length)return onEnd(tot/first,res);
    const q=qs[i],again=i>=first;window.__leerQ=q; /* voor de testscripts */
    view.innerHTML=`<button class="back-link" id="bk">← Stoppen</button><div class="prog"><span>${Math.min(i+1,first)}/${first}${again?' · nog een keer':''}</span><span class="bar"><i style="width:${Math.min(i,first)/first*100}%"></i></span></div>
      <div class="card stack"><div class="eyebrow">${esc(title)}${q.tid&&title!==tname(T.find(t=>t.id===q.tid))?' · '+esc(T.find(t=>t.id===q.tid).nav):''}</div><div id="pb" class="stack"></div><div id="nx"></div></div>`;
    $('#bk').onclick=()=>go(CUR==='pw'?'pw':'oef');
    part(q,$('#pb'),sc=>{if(!again){tot+=sc;res.push([q,sc]);if(q.key&&q.k!=='paper')mark(q.key,sc>=.99)}else if(sc>=.99&&q.key)mark(q.key,true);
      if(retry&&!again&&sc<.99&&q.k!=='paper')qs.push(q);save();
      $('#nx').innerHTML=`<button class="btn" id="nb" style="width:100%;margin-top:10px">${i+1<qs.length?'Volgende':'Klaar'}</button>`;$('#nb').onclick=()=>{i++;draw()};$('#nb').focus({preventScroll:true})})};
  draw()}

/* ---- OEFENEN ---- */
const prio=q=>{const e=S.lb[q.key];return !e?1:e.b===0?0:2+e.b+(today()-e.d>1?-1:0)};
function pickSession(items,max){return shuffle(items).sort((a,b)=>prio(a)-prio(b)).slice(0,max)}
V.oef=function(id){
  if(id==='mix'){const pool=T.filter(t=>mastery(t.id).seen).flatMap(t=>scored(t.id));
    if(!pool.length){view.innerHTML=`<div class="card stack"><p><b>Oefen eerst een onderwerp.</b> Daarna kun je hier herhalen.</p><button class="btn" data-go="oef">Naar de onderwerpen</button></div>`;return act()}
    return session('Herhalen',shuffle(pickSession(pool,12)),'mix')}
  const t=T.find(x=>x.id===id);if(t){const it=ITEMS[t.id],b=it.filter(q=>q.beg),r=it.filter(q=>!q.beg);
    /* begrippen en vragen door elkaar, zwakke en nieuwe eerst; papier-opdracht aan het eind */
    const qs=pickSession(b,4).concat(pickSession(r.filter(q=>q.k!=='paper'),t.n||10));const ordered=shuffle(qs).concat(r.filter(q=>q.k==='paper').slice(0,1));
    return session(tname(t),ordered,t.id)}
  /* overzicht = startscherm: per onderwerp oefenen of de kern lezen, plus herhalen en het oefenproefwerk */
  const anySeen=T.some(t=>mastery(t.id).seen);
  view.innerHTML=`<section class="hero"><h1>${esc(M.title)}</h1>${dateLine()}<p>${esc(D.instructie)}</p></section>
  <div class="lr-quick">
   <button class="gm lr-mix" data-go="oef:mix"${anySeen?'':' disabled'}><em>Door elkaar</em><b>Herhalen</b><span>${anySeen?'Je fouten eerst, uit alles wat je al geoefend hebt.':'Kan zodra je een onderwerp hebt geoefend.'}</span></button>
   <button class="gm lr-mix" data-go="pw:go"><em>${PWN} vragen · cijfer</em><b>Oefen${esc(TOETS)}</b><span>Alles door elkaar, zoals op ${LW} echte ${esc(TOETS)}.</span></button>
  </div>
  <h2 class="lr-h">Per onderwerp</h2>
  <div class="lr-list lr-topics">${T.filter(t=>!t.group).map(t=>{const m=mastery(t.id);return `<div class="card lr-topic"><div><div class="lr-th">${dot(t.id)}<b>${esc(tname(t))}</b></div>
    <p class="small mut">${m.seen?m.ok+' van '+m.n+' vragen goed · '+SLABEL[status(t.id)]:SLABEL.new+' · '+m.n+' vragen'}</p></div>
    <div class="btns"><button class="btn" data-go="oef:${t.id}">Oefen</button><button class="btn ghost" data-go="leer:${t.id}">Lees de kern</button></div></div>`}).join('')}</div>
  ${GROUPS.map(g=>`<h2 class="lr-h">${esc(g)}</h2><div class="lr-pgrid">${T.filter(t=>t.group===g).map(t=>{const m=mastery(t.id);return `<div class="card lr-ptile"><div class="lr-th">${dot(t.id)}<b>${esc(tname(t))}</b></div>
    <p class="small mut">${m.seen?m.ok+'/'+m.n+' goed':m.n+' vragen'}</p><div class="btns"><button class="btn lr-sm" data-go="oef:${t.id}">Oefen</button><button class="btn ghost lr-sm" data-go="leer:${t.id}">Kaart</button></div></div>`}).join('')}</div>`).join('')}
  <p class="small mut"><i class="lr-dot green"></i> zit erin · <i class="lr-dot amber"></i> bijna · <i class="lr-dot red"></i> nog veel fout · <i class="lr-dot new"></i> nog niet geoefend</p>
  ${D.extra?`<p class="small mut">${esc(D.extra)}</p>`:''}`;
  act()};
function session(title,qs,tid){run(qs.slice(),{title,retry:true,onEnd:(p,res)=>{S.tday[tid]=today();S.best['o:'+tid]=Math.max(S.best['o:'+tid]||0,p);save();
  const wrong=res.filter(r=>r[1]<.99);
  view.innerHTML=`<div class="card stack" style="text-align:center"><div class="eyebrow">${esc(title)}</div><div class="score">${Math.round(p*100)}%</div><p class="small mut">${p>=.85?'Sterk! Herhaal dit over een paar dagen nog eens.':p>=.5?'Bijna. Lees de kern nog eens en oefen morgen opnieuw.':'Lees eerst de kern nog eens rustig, en oefen dan opnieuw.'}</p></div>
  ${wrong.length?`<div class="card stack"><h3>Dit had je fout</h3><ul class="tipl">${wrong.map(r=>`<li>${esc(r[0].q)}</li>`).join('')}</ul></div>`:''}
  <div class="btns"><button class="btn" data-go="oef:${tid}">Nog een ronde</button>${tid!=='mix'?`<button class="btn ghost" data-go="leer:${tid}">Kern lezen</button>`:''}<button class="btn ghost" data-go="oef">Naar het overzicht</button></div>`;act()}})}

/* ---- PROEFWERK: per onderwerp één begrip en twee vragen van verschillende soort, aangevuld tot 30, door elkaar ---- */
/* meta.pwN: aantal vragen (standaard 30); meta.pwKinds: alleen deze vraagsoorten in het oefenproefwerk */
const PWN=D.meta.pwN||30,inPw=q=>!D.meta.pwKinds||D.meta.pwKinds.includes(q.mode?q.k+':'+q.mode:q.k);
function exam(){const qs=[],TP=T.filter(t=>t.pw!==false);TP.forEach(t=>{const it=scored(t.id).filter(inPw),b=shuffle(it.filter(q=>q.beg)),r=shuffle(it.filter(q=>!q.beg));
    if(b[0])qs.push(b[0]);const kinds=new Set();r.forEach(q=>{if(kinds.size<2&&!kinds.has(q.k)){kinds.add(q.k);qs.push(q)}})});
  const rest=shuffle(TP.flatMap(t=>scored(t.id)).filter(q=>inPw(q)&&!qs.includes(q)));return shuffle(qs.concat(rest.slice(0,Math.max(0,PWN-qs.length)))).slice(0,PWN)}
V.pw=function(arg){
  if(arg==='go')return run(exam(),{title:'Oefen'+TOETS,retry:false,onEnd:(p,res)=>{S.best.pw=Math.max(S.best.pw||0,p);S.tday.pw=today();save();
    const per=T.filter(t=>t.pw!==false).map(t=>{const r=res.filter(x=>x[0].tid===t.id);return{t,p:r.length?r.reduce((a,x)=>a+x[1],0)/r.length:1}}).sort((a,b)=>a.p-b.p);
    view.innerHTML=`<div class="card stack" style="text-align:center"><div class="eyebrow">Oefen${esc(TOETS)}</div><div class="score">${grade(p)}</div><p class="small mut">${String(Math.round(p*res.length*10)/10).replace('.',',')} van de ${res.length} punten. Cijfer ter indicatie.</p></div>
    <div class="card stack"><h3>Per onderwerp</h3>${per.map(x=>`<div class="lr-row"><span>${esc(tname(x.t))}</span><b>${Math.round(x.p*100)}%</b>${x.p<1?`<button class="btn ghost lr-sm" data-go="leer:${x.t.id}">Kern</button>`:''}</div>`).join('')}</div>
    <div class="btns"><button class="btn" data-go="oef:mix">Herhaal je fouten</button><button class="btn ghost" data-go="pw:go">Nieuw oefen${esc(TOETS)}</button></div>`;act()}});
  view.innerHTML=`<h2>Oefen${esc(TOETS)}</h2><div class="card stack"><p>${PWN} vragen over alle onderwerpen door elkaar, zoals op ${LW} echte ${esc(TOETS)}. Neem er de tijd voor (±${PWN} minuten). Schrijf open antwoorden echt op en kijk ze daarna eerlijk na.</p>
  <p class="small mut">${S.best.pw!=null?'Je beste cijfer tot nu toe: <b>'+grade(S.best.pw)+'</b>. ':''}Tip: maak dit als je alle onderwerpen een keer geoefend hebt, en nog een keer vlak vóór ${esc(HT)}. Je fouten oefen je daarna bij Herhalen.</p>
  <button class="btn" data-go="pw:go">Start</button></div>`;act()};

window.__studieReload=ids=>{if(!ids.includes(M.id))return;S=Object.assign(DEF(),store.get());header();if($('.lr-topics'))go('oef')};
header();const [h,a]=(location.hash||'').slice(1).split(':');go(V[h]?h:'oef',h==='pw'?undefined:a);
})();
