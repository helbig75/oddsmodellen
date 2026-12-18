// Fliken Detalj (EXPERIMENT): lagets egna hörnor, kort, fouls, skott och mål.
// Läser window.PROPS (props.js, skrivs av python/props.py). Odds matas in för hand.
(()=>{
"use strict";
let P=window.PROPS||null;
const VALUE=0.05,STRONG=0.10,CHECK=0.25,TOL=0.07;   // högre trösklar än 1X2: modellen är obeprövad
const MVALUE=0.02,MSTRONG=0.04;                     // när Pinnacles pris finns: marknaden är rättvist pris
const ICON={c:"⚑",y:"▮",r:"▮",f:"✋",s:"◎",t:"◉",g:"⚽"};
const UNIT={c:"hörnor",y:"gula kort",r:"röda kort",f:"fouls",s:"skott",t:"skott på mål",g:"mål"};
const store={get(k,d){try{return localStorage.getItem(k)??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const num=(x,d)=>x.toFixed(d).replace(".",",").replace("-","−");
const pct=(x,d=0)=>x==null||!isFinite(x)?"–":num(x*100,d)+" %";
const sgn=(x,d=1)=>(x>0?"+":"")+num(x*100,d)+" %";
const odd=x=>x==null||!isFinite(x)?"–":x>=100?"100+":num(x,2);
const DAYS=["söndag","måndag","tisdag","onsdag","torsdag","fredag","lördag"];
const dObj=d=>new Date(d+"T12:00:00");
const dayLong=d=>{const t=dObj(d);return `${DAYS[t.getDay()]} ${t.getDate()}/${t.getMonth()+1}`};
const dayShort=d=>{const t=dObj(d);return `${DAYS[t.getDay()].slice(0,3)} ${t.getDate()}/${t.getMonth()+1}`};
const kickoff=m=>new Date(`${m.date}T${/^\d\d:\d\d$/.test(m.time||"")?m.time:"23:59"}:00`);
const st={open:new Set(),h2h:new Set(),sum:new Set(),k:store.get("om_dk","c"),league:store.get("om_dl","ALL"),q:"",lv:P&&P.level?P.level.code:"1"};
const LV={"1":"Pinnacles hörnodds för Premier League, en hämtning per match. Hämtningen stannar vid 400 krediter i månaden.",X:"Hörnodds från Pinnacle i alla tio ligor, förnyade varje dag, och 1X2-odds utan ransonering. Kräver 20 000 krediter hos oddstjänsten.","2":"Som Medel, men oddsen hämtas en vecka i förväg och två gånger per dag. Kräver 100 000 krediter hos oddstjänsten."};

// Chansen att utfallet blir över linjen. r=null ger Poisson, annars negativ binomial.
function pOverRaw(lam,r,line){
 let p=r==null?Math.exp(-lam):Math.pow(r/(r+lam),r),s=p;
 for(let k=0;k<Math.floor(line);k++){p*=r==null?lam/(k+1):(k+r)/(k+1)*lam/(r+lam);s+=p}
 return Math.min(1,Math.max(0,1-s));
}
// Hel linje (t.ex. 5,0): exakt 5 ger insatsen tillbaka. Chansen räknas då bland de utfall som avgör spelet,
// så att över + under = 100 % och värde = odds × chans − 1 får rätt tecken. Samma som p_over i props.py.
function pOver(lam,r,line){
 const o=pOverRaw(lam,r,line);if(line%1!==0)return o;
 const u=line>=1?1-pOverRaw(lam,r,line-0.5):0;return o+u>0?o/(o+u):o;
}
const whole=line=>line%1===0;
const stat=()=>P.stats.find(s=>s.k===st.k)||P.stats[0];
const sIdx=k=>P.stats.findIndex(s=>s.k===k);
const mainLine=lam=>Math.floor(lam)+0.5;
const tier=(v,mk)=>v>=(mk?MSTRONG:STRONG)?"S":v>=(mk?MVALUE:VALUE)?"V":v>0?"N":"";
// Väntat antal som ger exakt marknadens chans på marknadens linje (för att räkna övriga linjer).
function lamFit(r,line,p){let lo=0.01,hi=60;for(let i=0;i<50;i++){const mid=(lo+hi)/2;pOver(mid,r,line)<p?lo=mid:hi=mid}return(lo+hi)/2}
const mkMain=mk=>mk&&mk.length?mk.reduce((a,b)=>Math.abs(b[3]-.5)<Math.abs(a[3]-.5)?b:a):null;
const TIER={S:"Starkt värde",V:"Värde",N:"Nära","":"Inget värde"};

// ---- Sparade testspel (bara i den här webbläsaren) ----
const bets=()=>{try{return JSON.parse(store.get("om_dbets","[]"))||[]}catch(e){return[]}};
const saveBets=b=>store.set("om_dbets",JSON.stringify(b));
function settle(b){
 const r=P.results&&P.results[b.id],v=r&&r[b.side==="h"?"H":"A"],act=v?v[sIdx(b.k)]:null;
 if(act==null)return{state:"wait"};
 if(act===b.line)return{state:"push",act,profit:0};   // hel linje, exakt träff: insatsen tillbaka
 const win=b.dir==="o"?act>b.line:act<b.line;
 return{state:win?"win":"loss",act,profit:win?b.odds-1:-1};
}

function xcard(){
 const L=P.live||{matches:0,target:100},n=L.matches,t=L.target||100,done=n>=t;
 return `<section class="xcard" aria-label="Experiment">
  <span class="xpill">Experiment</span>
  <h2>Detaljspel</h2>
  <p>Lagets egna hörnor, kort, fouls, skott och mål. Chansen räknas bara på statistik, och det är inte belagt att den slår bolagens odds. Spela smått eller inte alls tills testet är utvärderat.</p>
  <div class="xmeter"><span>${done?"Dags att utvärdera":"Utvärderas efter "+t+" matcher"}</span><span><b>${Math.min(n,t)}</b> av ${t}</span></div>
  <div class="xbar" role="progressbar" aria-valuemin="0" aria-valuemax="${t}" aria-valuenow="${Math.min(n,t)}"><i style="width:${Math.min(100,n/t*100)}%"></i></div>
  <p class="xfoot">Startade ${esc(L.start||P.start||"")}. Räknaren går upp när matcherna är spelade och statistiken har kommit in.</p>
 </section>`;
}

function levels(){
 const L=P.level;if(!L||!L.all)return"";
 const sel=L.all.some(a=>a.code===st.lv)?st.lv:L.code,a=L.all.find(x=>x.code===sel),act=sel===L.code;
 return `<section class="dlev" aria-label="Nivå"><div class="dlevh"><b>Nivå</b><span class="note">hur mycket odds som hämtas automatiskt</span></div>
  <div class="dseg3" role="group">${L.all.map(x=>`<button data-lv="${x.code}" class="${x.code===sel?"on":""}" aria-pressed="${x.code===sel}"><b>${x.code}</b><span>${esc(x.name)}</span>${x.code===L.code?`<i>Aktiv</i>`:""}</button>`).join("")}</div>
  <p><b>${esc(a.name)} · ${esc(a.price)}.</b> ${LV[sel]||""}</p>
  ${act?`<p class="note">Just nu hämtas hörnodds för: ${esc((L.leagues||[]).join(", "))}.</p>`:`<p class="note">Så byter du: ändra sista raden i filen NIVA.txt till ${esc(sel)} i din egen kopia av projektet och uppgradera hos the-odds-api.com. Betalningen sker hos dem, inte här, och appen kan inte byta nivå åt dig.</p>`}</section>`;
}

const f1=x=>x==null||!isFinite(x)?"–":num(x,Math.abs(x)<1&&x!==0?2:1);
const CHEV=`<svg class="dfchev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
// Lagets form: de senaste matcherna i vald statistik som staplar, och alla slag i en tabell.
function formPanel(T,S,i,line,pid,open){
 const L=Array.isArray(T.last)?T.last:null,vals=L&&L[i]?L[i].filter(v=>v!=null):[];
 const av=T.avg[i],la=T.lam[i],unit=UNIT[S.k]||"";
 let chart;
 if(vals.length){
  const top=Math.max(1,...vals,la||0,av||0)*1.12,y=v=>Math.min(100,v/top*100);
  const hit=vals.filter(v=>v>line).length;
  const bars=vals.map((v,j)=>`<li class="${v>line?"up":""}${j===vals.length-1?" last":""}" style="--h:${y(v).toFixed(1)}%"><b>${v}</b></li>`).join("");
  chart=`<div class="dfhead"><b>${esc(S.name)}</b><span>senaste ${vals.length} matcherna</span></div>
   <figure class="dfchart" role="img" aria-label="${esc(S.name)} i de senaste ${vals.length} matcherna, äldst först: ${vals.join(", ")}. Snitt ${f1(av)}, väntat i matchen ${f1(la)}.">
    <ol>${bars}</ol>
    ${av!=null?`<span class="dfl avg" style="--y:${y(av).toFixed(1)}%${Math.abs(y(av)-y(la))<14?`;--dy:${av<la?16:-16}px`:""}"><em>snitt ${f1(av)}</em></span>`:""}
    <span class="dfl exp" style="--y:${y(la).toFixed(1)}%"><em>väntat ${f1(la)}</em></span>
   </figure>
   <div class="dfaxis" aria-hidden="true"><span>äldst</span><span>senast</span></div>
   <div class="dfkpi">
    <div><b>${hit}<small> av ${vals.length}</small></b><span>över ${num(line,1)}</span></div>
    <div><b>${Math.min(...vals)}–${Math.max(...vals)}</b><span>lägst–högst</span></div>
    <div><b>${f1(av)}</b><span>snitt</span></div>
   </div>`;
 }else chart=`<p class="note dfwait">Matchvärdena match för match visas efter nästa automatiska uppdatering. Snitten nedan gäller redan.</p>`;
 const rows=P.stats.map((s,j)=>{
  const a=T.avg[j],l=T.lam[j],v=L&&L[j]?L[j].filter(x=>x!=null):[],mx=Math.max(1,...v);
  const d=a!=null&&l!=null?l-a:0,rel=a?Math.abs(d)/Math.max(a,.5):0;
  const tr=a==null||rel<.08?`<i class="eq" title="som snittet">=</i>`:d>0?`<i class="hi" title="fler än snittet">▲</i>`:`<i class="lo" title="färre än snittet">▼</i>`;
  const sp=v.length?`<span class="dfspark" aria-hidden="true">${v.map(x=>`<i style="height:${Math.max(6,x/mx*100).toFixed(0)}%"></i>`).join("")}</span>`:`<span class="dfspark"></span>`;
  return `<button data-dk="${s.k}" class="${s.k===S.k?"on":""}" aria-pressed="${s.k===S.k}" aria-label="${esc(s.name)}: snitt ${f1(a)}, väntat ${f1(l)}"><span class="dfn"><i aria-hidden="true"${s.k==="y"?' style="color:#e0b400"':s.k==="r"?' style="color:#d7141a"':""}>${ICON[s.k]||"•"}</i>${esc(s.name)}</span>${sp}<span class="dfv">${f1(a)}</span><span class="dfv x">${f1(l)}${tr}</span></button>`;
 }).join("");
 return `<div class="dform" id="${pid}"${open?"":" hidden"}>
  ${chart}
  <div class="dftab" role="group" aria-label="Alla slag för laget">
   <div class="dfth" aria-hidden="true"><span></span><span>Form</span><span>Snitt</span><span>Väntat</span></div>${rows}
  </div>
  <p class="dffoot">Snittet bygger på lagets ${T.n} senaste matcher, både hemma och borta. Väntat gäller just den här matchen: modellen väger in motståndaren och om laget spelar hemma eller borta. Tryck på ett slag för att byta statistik.</p>
 </div>`;
}

const LGN={E0:"Premier League",E1:"Championship",SP1:"La Liga",I1:"Serie A",D1:"Bundesliga",F1:"Ligue 1",P1:"Primeira Liga",N1:"Eredivisie",B1:"Jupiler Pro League",T1:"Süper Lig"};
const MON=["jan","feb","mar","apr","maj","jun","jul","aug","sep","okt","nov","dec"];
const dFull=d=>{const t=dObj(d);return `${t.getDate()} ${MON[t.getMonth()]} ${t.getFullYear()}`};
// Inbördes möten: de senaste mötena mellan lagen, med all statistik.
function h2hBlock(m,S){
 const H=Array.isArray(m.h2h)?m.h2h:null;if(!H)return"";
 const open=st.h2h.has(m.id),pid="h2-"+m.id.replace(/[^A-Za-z0-9_-]/g,"_"),gi=sIdx("g");
 const btn=`<button class="h2btn" data-h2h="${esc(m.id)}" aria-expanded="${open}" aria-controls="${pid}"><span class="h2ic" aria-hidden="true">⇄</span><span class="h2t"><b>Inbördes möten</b><span>${H.length?`${H.length} senaste · ${esc(dFull(H[H.length-1].d).replace(/^\d+ /,""))}–${esc(String(dObj(H[0].d).getFullYear()))}`:"Inga möten i datan"}</span></span>${CHEV}</button>`;
 if(!H.length)return btn+`<div class="h2p" id="${pid}"${open?"":" hidden"}><p class="note h2none">${esc(m.home)} och ${esc(m.away)} har inte mötts i någon av de tio ligorna i datan sedan säsongen 2015/16. Möten i lägre divisioner, cuper och Europaspel finns inte med.</p></div>`;
 let w=0,dr=0,l=0;
 H.forEach(x=>{const a=x.a[gi],b=x.b[gi];if(a==null||b==null)return;a>b?w++:a<b?l++:dr++});
 const tot=Math.max(1,w+dr+l);
 const rec=`<div class="h2rec"><div class="h2rn"><span><b>${w}</b>${esc(m.home)}</span><span><b>${dr}</b>oavgjort</span><span><b>${l}</b>${esc(m.away)}</span></div>
  <div class="h2bar" aria-hidden="true"><i class="a" style="flex:${w}"></i><i class="d" style="flex:${dr}"></i><i class="b" style="flex:${l}"></i>${w+dr+l?"":`<i class="d" style="flex:1"></i>`}</div></div>`;
 const mean=(side,j)=>{const v=H.map(x=>x[side][j]).filter(v=>v!=null);return v.length?v.reduce((p,q)=>p+q,0)/v.length:null};
 const duel=P.stats.map((s,j)=>{
  const a=mean("a",j),b=mean("b",j),mx=Math.max(a||0,b||0,.0001);
  return `<div class="h2d${s.k===S.k?" on":""}"><span class="v${a!=null&&b!=null&&a>b?" w":""}">${a==null?"–":num(a,1)}</span><span class="bar l"><i style="width:${((a||0)/mx*100).toFixed(1)}%"></i></span><span class="lab"><i aria-hidden="true"${s.k==="y"?' style="color:#e0b400"':s.k==="r"?' style="color:#d7141a"':""}>${ICON[s.k]||"•"}</i>${esc(s.name)}</span><span class="bar r"><i style="width:${((b||0)/mx*100).toFixed(1)}%"></i></span><span class="v${a!=null&&b!=null&&b>a?" w":""}">${b==null?"–":num(b,1)}</span></div>`;
 }).join("");
 const games=H.map(x=>{
  const ga=x.a[gi],gb=x.b[gi],res=ga==null||gb==null?"":ga>gb?"a":ga<gb?"b":"d";
  const venue=x.hv?m.home:m.away;
  const cells=P.stats.map((s,j)=>{const a=x.a[j],b=x.b[j];if(s.k==="g")return"";
   return `<span class="${s.k==="r"&&((a||0)+(b||0))>0?"red":""}${s.k===S.k?" on":""}" title="${esc(s.name)}"><i aria-hidden="true"${s.k==="y"?' style="color:#e0b400"':s.k==="r"?' style="color:#d7141a"':""}>${ICON[s.k]||"•"}</i><b class="${a!=null&&b!=null&&a>b?"w":""}">${a??"–"}</b><em>–</em><b class="${a!=null&&b!=null&&b>a?"w":""}">${b??"–"}</b><small>${esc(s.name)}</small></span>`}).join("");
  return `<li class="h2g ${res}"><div class="h2gh"><span>${esc(dFull(x.d))}${x.lg!==m.league?` <i class="h2lg">${esc(LGN[x.lg]||x.lg)}</i>`:""}</span><span>${esc(venue)} hemma</span></div>
   <div class="h2sc"><span class="${res==="a"?"w":""}">${esc(m.home)}</span><b>${ga??"–"}<em>–</em>${gb??"–"}</b><span class="${res==="b"?"w":""}">${esc(m.away)}</span></div>
   <div class="h2cells">${cells}</div></li>`;
 }).join("");
 return btn+`<div class="h2p" id="${pid}"${open?"":" hidden"}>
  ${rec}
  <div class="h2sec"><div class="h2hd"><b>Snitt per möte</b><span>${H.length} matcher</span></div>
   <div class="h2names" aria-hidden="true"><span>${esc(m.home)}</span><span>${esc(m.away)}</span></div>${duel}</div>
  <div class="h2sec"><div class="h2hd"><b>Match för match</b><span>nyast först</span></div><ol class="h2list">${games}</ol></div>
  <p class="dffoot">Möten i de tio ligorna i datan sedan 2015/16, oavsett vem som spelade hemma. Vänster sida är alltid ${esc(m.home)} och höger ${esc(m.away)}. Fet siffra = laget som hade flest. Cuper och lägre divisioner saknas.</p>
 </div>`;
}

// ---- Sammanfattning: alla slag, alla linjer, båda lagen ----
const cnt=(v,line,dir)=>v.filter(x=>dir==="o"?x>line:x<line).length;
const lastOf=(T,j)=>T&&Array.isArray(T.last)&&T.last[j]?T.last[j].filter(x=>x!=null):[];
const h2hOf=(m,side,j)=>(Array.isArray(m.h2h)?m.h2h:[]).map(x=>x[side==="h"?"a":"b"][j]).filter(x=>x!=null);
const unitLine=(k,l)=>`${num(l,1)} ${UNIT[k]}`;
// Den tydligaste linjen per lag och slag, åt båda hållen (minst 8 av 10 och minst 8 matcher).
function trends(m){
 const out=[];
 for(const side of ["h","a"]){
  const T=m[side];if(!T)continue;
  P.stats.forEach((s,j)=>{
   const v=lastOf(T,j);if(v.length<8)return;
   let bo=null,bu=null;
   for(const l of s.lines){
    const o=cnt(v,l,"o")/v.length,u=cnt(v,l,"u")/v.length;
    if(o>=.8&&(!bo||l>bo.l||(l===bo.l&&o>bo.r)))bo={l,r:o,dir:"o"};
    if(u>=.8&&(!bu||l<bu.l))bu={l,r:u,dir:"u"};
   }
   for(const b of [bo,bu]){if(!b)continue;
    if(s.k==="r"&&b.dir==="u")continue;                // nästan alla lag har 0 röda kort: ingen nyhet
    const pm=pOver(T.lam[j],s.r,b.l),p=b.dir==="o"?pm:1-pm,hh=h2hOf(m,side,j);
    if(p>.75)continue;                                  // självklar linje (händer nästan alltid): ingen trend
    out.push({m,side,team:side==="h"?m.home:m.away,k:s.k,name:s.name,l:b.l,dir:b.dir,hit:Math.round(b.r*v.length),n:v.length,r:b.r,p,hh:hh.length?cnt(hh,b.l,b.dir):null,hn:hh.length});
   }
  });
 }
 return out;
}
// Vardagsspråk: "över 3,5" = minst 4, "under 1,5" = högst 1.
const UNIT1={c:"hörna",y:"gult kort",r:"rött kort",f:"foul",s:"skott",t:"skott på mål",g:"mål"};
const plain=(k,l,dir)=>{const n=dir==="o"?l+.5:l-.5;return `${dir==="o"?"minst":"högst"} ${n} ${n===1?UNIT1[k]:UNIT[k]}`};
const trTxt=t=>plain(t.k,t.l,t.dir);
const bookTxt=t=>`${t.dir==="o"?"över":"under"} ${num(t.l,1)} hos bolagen`;
const pc=(a,b)=>Math.round(a/b*100)+" %";
function trendList(ms){
 const all=ms.flatMap(trends).sort((a,b)=>b.p-a.p||b.r-a.r);   // störst chans i nästa match först
 if(!all.length)return"";
 const row=(t,ix)=>{const opp=t.side==="h"?t.m.away:t.m.home,skep=t.r-t.p>=.35;
  return `<li class="trw${ix>=12?" more":""}">
  <div class="trm"><b class="trq">${esc(t.team)}: ${trTxt(t)}</b><span class="trbk">${bookTxt(t)} · ${esc(t.m.home)} – ${esc(t.m.away)}, ${dayShort(t.m.date)}${t.m.time?" "+esc(t.m.time):""}</span>
   <ul class="trf"><li><b>${t.hit} av ${t.n}</b> senaste matcherna (${pc(t.hit,t.n)})</li><li>${t.hn?`<b>${t.hh} av ${t.hn}</b> senaste mötena mot ${esc(opp)}`:`Inga tidigare möten mot ${esc(opp)} i datan`}</li></ul>
   ${skep?`<p class="trsk">Modellen tror mycket mindre på det än historiken visar.</p>`:""}</div>
  <div class="trp${skep?" skep":""}"><b>${pct(t.p)}</b><span>chans nu</span><i>rättvist odds ${odd(1/t.p)}</i></div></li>`};
 return `<section class="trs" aria-label="Trender från statistiken"><div class="trh"><h2><span class="xpill">Historik</span> Trender från statistiken</h2><span class="note">${all.length} st</span></div>
  <div class="trhow"><p><b>Så läser du en rad</b></p>
   <p><b>Rubriken</b> säger vad som har hänt ofta, till exempel <i>”minst 4 skott på mål”</i>. Det betyder fyra eller fler.</p>
   <p><b>Punkterna</b> säger hur ofta: i lagets 10 senaste matcher och i de senaste mötena mot just den här motståndaren.</p>
   <p><b>Den stora procentsiffran</b> är modellens bedömning av chansen att det händer <i>i den här matchen</i>. Den är oftast lägre än historiken, eftersom motståndaren och hemmaplanen räknas in, och tio matcher kan ha varit tur.</p>
   <p><b>Rättvist odds</b> är det odds som motsvarar chansen. Ger ditt bolag lägre odds än så, betalar spelet för dåligt enligt modellen.</p>
   <p class="note">Med här är bara sådant som hänt i minst 8 av 10 matcher, och som modellen inte ser som självklart (högst 75 % chans). Historik är inte en signal: bolagen ser samma siffror. Modellen för detaljspel är inte testad mot bolagens odds än.</p></div>
  <ol class="trl">${all.map(row).join("")}</ol>
  ${all.length>12?`<button class="btn trmore" data-trall="${all.length}" aria-expanded="false">Visa alla ${all.length}</button>`:""}
  <p class="note trfoot">Hela sammanfattningen för en match, med alla slag och linjer för båda lagen, finns i fliken <b>Detalj</b> under knappen <b>Sammanfattning</b> i matchkortet.</p></section>`;
}
function sumBlock(m){
 if(!m.h||!m.a)return"";
 const open=st.sum.has(m.id),pid="su-"+m.id.replace(/[^A-Za-z0-9_-]/g,"_");
 const tr=trends(m),hn=Array.isArray(m.h2h)?m.h2h.length:0;
 const btn=`<button class="h2btn subtn" data-sum="${esc(m.id)}" aria-expanded="${open}" aria-controls="${pid}"><span class="h2ic su" aria-hidden="true">∑</span><span class="h2t"><b>Sammanfattning</b><span>all statistik · ${tr.length} tydliga trender</span></span>${CHEV}</button>`;
 if(!open)return btn+`<div class="h2p sup" id="${pid}" hidden></div>`;
 const bullets=tr.sort((a,b)=>b.r-a.r).slice(0,8).map(t=>`<li><b>${esc(t.team)}: ${trTxt(t)}.</b> Hände i ${t.hit} av ${t.n} senaste matcherna${t.hn?` och i ${t.hh} av ${t.hn} möten mot ${esc(t.side==="h"?m.away:m.home)}`:""}. Chans i den här matchen enligt modellen: <b>${pct(t.p)}</b> (rättvist odds ${odd(1/t.p)}).</li>`).join("");
 const heat=r=>r==null?"":`style="--r:${r.toFixed(2)}"`;
 const tables=P.stats.map((s,j)=>{
  const vh=lastOf(m.h,j),va=lastOf(m.a,j),hh=h2hOf(m,"h",j),ha=h2hOf(m,"a",j);
  const cell=(v,hv,T,l)=>{const r=v.length?cnt(v,l,"o")/v.length:null,p=pOver(T.lam[j],s.r,l);
   return `<td class="hc" ${heat(r)}><b>${v.length?cnt(v,l,"o"):"–"}<small>/${v.length||"–"}</small></b><span>${hv.length?`${cnt(hv,l,"o")}/${hv.length} inb.`:"&nbsp;"}</span><i>${pct(p)}</i></td>`};
  return `<div class="sut"><div class="suth"><span><i aria-hidden="true"${s.k==="y"?' style="color:#e0b400"':s.k==="r"?' style="color:#d7141a"':""}>${ICON[s.k]||"•"}</i>${esc(s.name)}</span><span>väntat ${f1(m.h.lam[j])} – ${f1(m.a.lam[j])} · snitt ${f1(m.h.avg[j])} – ${f1(m.a.avg[j])}</span></div>
   <table><thead><tr><th>Minst</th><th>${esc(m.home)}</th><th>${esc(m.away)}</th></tr></thead><tbody>${s.lines.map(l=>`<tr><th title="över ${num(l,1)} hos bolagen">${l+.5}</th>${cell(vh,hh,m.h,l)}${cell(va,ha,m.a,l)}</tr>`).join("")}</tbody></table></div>`;
 }).join("");
 return btn+`<div class="h2p sup" id="${pid}">
  <div class="h2sec sub0"><div class="h2hd"><b>Det viktigaste</b><span>${tr.length} trender</span></div>${bullets?`<ul class="sul">${bullets}</ul>`:`<p class="note">Inget slag har gått över eller under någon linje i minst 8 av 10 matcher för något av lagen.</p>`}</div>
  <div class="suhow"><p><b>Så läser du tabellerna.</b> Siffran till vänster är ett antal, till exempel <b>4</b> = minst 4 (över 3,5 hos bolagen). I varje ruta står hur ofta laget nått dit: <b>7/10</b> = i 7 av sina 10 senaste matcher, <b>3/6 inb.</b> = i 3 av 6 möten mot motståndaren, och längst ner <b>62 %</b> = modellens chans att det händer i den här matchen.</p></div><div class="sulg" aria-hidden="true"><span class="sc"><i style="--r:0"></i><i style="--r:.5"></i><i style="--r:1"></i> sällan → ofta</span></div>
  ${tables}
  <p class="dffoot">Allt räknas på lagets egna värden. Senaste = lagets ${m.h.n} och ${m.a.n} senaste matcher, både hemma och borta. Inbördes = de ${hn} senaste mötena mellan lagen. Ett gammalt resultat säger mindre än det ser ut: tio matcher är ett litet urval.</p>
 </div>`;
}

function teamBlock(m,side,S,i){
 const T=m[side];if(!T)return"";
 const mk=S.k==="c"&&T.mk&&T.mk.length?T.mk:null,mm=mkMain(mk);
 const lam=T.lam[i],avg=T.avg[i],main=mm?mm[0]:mainLine(lam),id=m.id+"|"+side;
 const pid="df-"+id.replace(/[^A-Za-z0-9_-]/g,"_"),open=st.open.has(id);
 const lamU=mm?lamFit(S.r,mm[0],mm[3]):lam;
 const lines=[main-1,main,main+1].filter(l=>l>0);
 while(lines.length<3)lines.push(lines[lines.length-1]+1);
 const chips=lines.map(l=>{const q=mk&&mk.find(x=>x[0]===l),p=q?q[3]:pOver(lamU,S.r,l);return `<button data-line="${l}" class="${q?"mk":""}" aria-label="Över ${num(l,1)}: chans ${pct(p)}, rättvist odds ${odd(1/p)}${q?", enligt Pinnacle":""}"><span>Över ${num(l,1)}</span><b>${odd(1/p)}</b><i>${pct(p)}</i></button>`}).join("");
 const pmod=mm?pOver(lam,S.r,mm[0]):0;
 return `<section class="dt" data-id="${esc(id)}" data-lam="${lam}" data-line="${main}" data-dir="o"${mk?` data-mk="${esc(JSON.stringify(mk))}" data-lamu="${lamU}"`:""}>
  <div class="dth"><div><b class="dname">${esc(side==="h"?m.home:m.away)}</b><button class="dfbtn" data-form="1" aria-expanded="${open}" aria-controls="${pid}"><span>${side==="h"?"Hemma":"Borta"}${avg!=null?` · snitt senaste ${T.n}: <b>${num(avg,1)}</b>`:" · lagets form"}</span>${CHEV}</button></div>
   <div class="dexp"><b>${num(lam,lam<1?2:1)}</b><span>väntat</span></div></div>
  ${formPanel(T,S,i,main,pid,open)}
  ${mm?`<p class="dmk"><span class="xsrc">Pinnacle</span> över ${num(mm[0],1)}: <b>${odd(mm[1])}</b> · under: <b>${odd(mm[2])}</b><span class="${Math.abs(pmod-mm[3])>=0.08?"dgap":""}">Marknaden ${pct(mm[3])}, modellen ${pct(pmod)}</span></p>`:""}
  <div class="dch">${chips}</div>
  <div class="dcalc" hidden>
   <div class="drow"><span class="dlab">Linje</span><div class="dstep"><button data-step="-1" aria-label="Lägre linje">−</button><output class="dline"></output><button data-step="1" aria-label="Högre linje">+</button></div>
    <div class="dseg"><button data-dir="o">Över</button><button data-dir="u">Under</button></div></div>
   <label class="drow"><span class="dlab">Bolagets odds</span><input class="dodds" inputmode="decimal" autocomplete="off" placeholder="t.ex. 2,00" aria-label="Bolagets odds"></label>
   <div class="dres" aria-live="polite"></div>
   <button class="btn dsave" data-save="1" disabled>Spara som testspel</button>
  </div>
 </section>`;
}

function list(){
 const S=stat(),i=sIdx(S.k),now=Date.now();
 let ms=(P.matches||[]).filter(m=>kickoff(m).getTime()>now);
 const ls=[{code:"ALL",name:"Alla"}];
 ms.forEach(m=>{if(!ls.some(l=>l.code===m.league))ls.push({code:m.league,name:m.leagueName})});
 if(!ls.some(l=>l.code===st.league))st.league="ALL";
 if(st.league!=="ALL")ms=ms.filter(m=>m.league===st.league);
 const q=st.q.trim().toLowerCase();
 if(q)ms=ms.filter(m=>(m.home+" "+m.away).toLowerCase().includes(q));
 let h=`<div class="dstats" role="group" aria-label="Välj statistik">${P.stats.map(s=>`<button data-dk="${s.k}" class="${s.k===S.k?"on":""}" aria-pressed="${s.k===S.k}"><i aria-hidden="true"${s.k==="y"?' style="color:#e0b400"':s.k==="r"?' style="color:#d7141a"':""}>${ICON[s.k]||"•"}</i>${esc(s.name)}</button>`).join("")}</div>
  <div class="tools"><input id="dq" type="search" placeholder="Sök lag" value="${esc(st.q)}" aria-label="Sök lag"></div>
  <div class="chips">${ls.map(l=>`<button data-dl="${esc(l.code)}" class="${st.league===l.code?"on":""}">${esc(l.name)}</button>`).join("")}</div>
  <p class="note"><b>Så läser du:</b> det stora talet är hur många ${esc(UNIT[S.k])} laget väntas få enligt modellen. Rutorna visar rättvist odds och chans för tre linjer. Ger bolaget högre odds än rutan kan det finnas värde. Tryck på en ruta för att räkna på bolagets odds.${S.k==="c"?" Finns Pinnacles pris utgår rutorna från det i stället för modellen, och Pinnacles egen linje har gul kant.":""}</p>
  ${S.k==="r"?`<div class="card"><p><b>Röda kort går inte att förutse per lag.</b> I testet var ligans snitt lika bra som allt annat, så alla lag i samma liga får nästan samma chans. Se det som en referens, inte som ett spelförslag.</p></div>`:""}`;
 if(!ms.length)return h+`<div class="empty">${(P.matches||[]).length?"Ingen match matchar sökningen.":"Inga kommande matcher just nu."}</div>`;
 let day="";
 for(const m of ms){
  if(m.date!==day){day=m.date;h+=`<div class="day">${esc(dayLong(day))}</div>`}
  h+=`<article class="dm"><div class="sh"><span>${esc(m.leagueName)} · ${dayShort(m.date)}${m.time?" "+esc(m.time):""}</span><span>${esc(S.name)}</span></div>
   <div class="teams">${esc(m.home)} – ${esc(m.away)}</div>${h2hBlock(m,S)}${sumBlock(m)}${teamBlock(m,"h",S,i)}${teamBlock(m,"a",S,i)}</article>`;
 }
 return h;
}

function myBets(){
 const bs=bets();
 let h=`<h2 id="dbets">Mina testspel</h2>`;
 if(!bs.length)return h+`<p class="note">Inga sparade spel. Räkna på ett odds i en match och tryck på Spara som testspel, så rättas spelet automatiskt när matchen är spelad. Spelen sparas bara i den här webbläsaren.</p>`;
 let n=0,w=0,exp=0,profit=0;
 const rows=bs.map((b,ix)=>{
  const r=settle(b);
  if(r.state==="win"||r.state==="loss"){n++;exp+=b.p;profit+=r.profit;if(r.state==="win")w++}
  const tag=r.state==="win"?`<span class="t tWin">Vann · ${r.act}</span>`:r.state==="loss"?`<span class="t tLoss">Förlust · ${r.act}</span>`:r.state==="push"?`<span class="t tWait">Insatsen tillbaka · ${r.act}</span>`:`<span class="t tWait">Väntar</span>`;
  return `<div class="dbet"><div><b>${esc(b.team)}: ${b.dir==="o"?"över":"under"} ${num(b.line,1)} ${esc(UNIT[b.k]||"")}</b><span class="note">${esc(b.home)} – ${esc(b.away)} · ${dayShort(b.date)} · odds ${odd(b.odds)} · chans ${pct(b.p)} (${b.src==="pin"?"Pinnacle":"modellen"})</span></div>${tag}<button data-del="${ix}" aria-label="Ta bort spelet">✕</button></div>`;
 }).reverse().join("");
 h+=`<div class="kpis"><div><b>${n} / ${bs.length}</b><span>rättade spel</span></div><div><b>${n?w:"–"}</b><span>träffar${n?`, väntat ${num(exp,1)}`:""}</span></div><div><b class="${profit>0?"pos":profit<0?"neg":""}">${n?(profit>0?"+":"")+num(profit,2):"–"}</b><span>enheter, 1 per spel</span></div></div>${rows}
  <p class="note" style="margin-top:8px">Resultatet räknas med en enhet per spel. Få spel säger lite: även ett bra spel förlorar ofta.</p>`;
 return h;
}

function track(){
 const L=P.live||{stats:[]},name=k=>(P.stats.find(s=>s.k===k)||{}).name||k;
 const lv=(L.stats||[]).filter(s=>s.n>0);
 let h=`<h2 id="dtrack">Träffbild</h2>`;
 if(lv.length){
  h+=`<p class="note">Skarpt läge sedan ${esc(L.start||"")}: ${L.matches} matcher. Huvudlinjen per lag är linjen närmast det väntade antalet.</p>
  <div class="scroll"><table><thead><tr><th></th><th>Lagmatcher</th><th>Modellen sa</th><th>Blev</th><th>Väntat</th><th>Utfall</th><th>Fel modellen</th><th>Fel lagets snitt</th></tr></thead><tbody>${lv.map(s=>`<tr><td>${esc(name(s.k))}</td><td>${s.n}</td><td>${pct(s.said)}</td><td class="${Math.abs(s.said-s.was)>TOL?"neg":""}">${pct(s.was)}</td><td>${num(s.exp,2)}</td><td>${num(s.act,2)}</td><td class="${s.mae!=null&&s.mae_avg!=null&&s.mae>=s.mae_avg?"neg":""}">${s.mae==null?"–":num(s.mae,2)}</td><td>${s.mae_avg==null?"–":num(s.mae_avg,2)}</td></tr>`).join("")}</tbody></table></div>`;
 }else h+=`<p class="note">Skarpt läge: inga spelade matcher ännu. Tabellen fylls på när statistiken kommer in, oftast dagen efter matchen.</p>`;
 if(L.market&&L.market.n)h+=`<div class="card"><p><b>Hörnor: modellen mot Pinnacle</b> (${L.market.n} lagmatcher)</p><p>Fel för modellen ${num(L.market.model,3)}, för Pinnacle ${num(L.market.pinnacle,3)}. Lägre är bättre, och 0,250 motsvarar att singla slant.</p></div>`;
 if((P.test||[]).length){
  h+=`<details><summary>Historiskt test ${P.split?"från "+esc(P.split):""}</summary>
  <p class="note">Modellen trimmades på äldre matcher och testades på nyare, i alla tio ligor. Avvikelse = största skillnaden mellan vad modellen sa och vad som hände, i grupper om tio procentenheter.</p>
  <div class="scroll"><table><thead><tr><th></th><th>Lagmatcher</th><th>Största avvikelse</th><th>Bättre än lagets snitt</th><th>Skiljer lag åt</th></tr></thead><tbody>${P.test.map(s=>`<tr><td>${esc(s.name)}</td><td>${s.n.toLocaleString("sv-SE")}</td><td>${pct(s.gap,1)}</td><td>${s.model<s.avg10?"Ja":"Nej"}</td><td>${s.model<s.league-0.0005?"Ja":"Nej"}</td></tr>`).join("")}</tbody></table></div>
  <p class="note">Testet saknar odds. Det visar att chanserna stämmer med verkligheten, inte att modellen är bättre än bolagen.</p></details>`;
 }
 h+=`<div class="card"><p><b>Så utvärderas experimentet efter ${L.target||P.target||100} matcher</b></p><ul>
  <li>Träffbilden ska hålla: för varje statistikslag får Modellen sa och Blev skilja högst ${num(TOL*100,0)} procentenheter. Det räcker inte ensamt, eftersom ett snitt kan dölja fel åt båda håll och 200 lagmatcher ger en osäkerhet på omkring 3,5 procentenheter.</li>
  <li>Modellen ska därför också gissa antalet bättre än lagets eget snitt: Fel modellen ska vara lägre än Fel lagets snitt (genomsnittligt fel i antal per lagmatch). Ett slag som inte klarar båda kraven tas bort.</li>
  <li>Dina sparade testspel ska gå plus. Med färre än 100 spel är det en fingervisning, inte ett bevis.</li>
  <li>Modellen ska ligga minst lika nära utfallet som Pinnacle på hörnor. Gör den inte det används bara Pinnacle som rättvist pris.</li>
  <li>Klarar inget slag kraven läggs detaljspelen ner eller görs om.</li></ul></div>`;
 return h;
}

function about(){
 return `<details><summary>Så räknas det och vad du ska se upp med</summary>
  <p><b>Väntat antal</b> = ligans snitt hemma eller borta × lagets egen styrka × hur mycket motståndaren brukar släppa till. Styrkorna uppdateras efter varje match och bygger bara på matcher som redan är spelade.</p>
  <p><b>Pinnacle</b> är marknadens vassaste bolag. Där deras hörnodds finns räknas chansen från dem, med marginalen borttagen, och då räcker ${pct(MVALUE)} för Värde och ${pct(MSTRONG)} för Starkt värde. Skiljer sig modellen mycket från Pinnacle är det oftast modellen som har fel.</p>
  <p><b>Värde</b> = bolagets odds × chansen − 1. Utan Pinnacle krävs ${pct(VALUE)} för Värde och ${pct(STRONG)} för Starkt värde, mer än för 1X2, eftersom bolagens marginal är större och modellen är obeprövad. Över ${pct(CHECK)} är det troligare att linjen eller reglerna inte stämmer än att du har hittat ett fynd.</p>
  <ul><li>Kontrollera att spelet gäller <b>lagets egna</b> antal, inte matchens totala.</li>
  <li>Bolagen räknar olika. Kort: ett andra gult kort kan räknas som rött. Statistiken här kommer från football-data.co.uk och kan skilja något från bolagets källa.</li>
  <li>Skador, avstängningar, domare och vad matchen betyder finns inte med.</li>
  <li>Offside finns inte i vår datakälla och saknas därför.</li>
  <li>Oddsen hämtas inte automatiskt, så appen kan inte flagga spel själv. Det finns heller ingen CLV-uppföljning.</li></ul></details>`;
}

function view(){
 if(!P||!P.stats||!P.stats.length)return `<div class="dx"><div class="empty"><h2>Detaljspel</h2><p>Ingen data ännu. Den kommer med nästa automatiska uppdatering.</p></div></div>`;
 const nb=bets().length;
 return `<div class="dx">${xcard()}<div class="chips" role="group" aria-label="Hoppa till"><button data-jump="dbets">Mina testspel${nb?" ("+nb+")":""} ↓</button><button data-jump="dtrack">Träffbild ↓</button></div>${list()}${myBets()}${track()}${about()}${levels()}</div>`;
}
function draw(){const v=document.getElementById("view");if(v&&v.querySelector(".dx"))v.innerHTML=view()}

// ---- Räknaren ----
function refresh(sec){
 const S=stat(),lam=+sec.dataset.lam,line=+sec.dataset.line,dir=sec.dataset.dir;
 const mk=sec.dataset.mk?JSON.parse(sec.dataset.mk):null,q=mk&&mk.find(x=>x[0]===line);
 const pmod=pOver(lam,S.r,line),po=q?q[3]:mk?pOver(+sec.dataset.lamu,S.r,line):pmod,p=dir==="o"?po:1-po,pm=dir==="o"?pmod:1-pmod;
 sec.querySelector(".dline").textContent=num(line,1);
 sec.querySelectorAll(".dseg button").forEach(b=>b.classList.toggle("on",b.dataset.dir===dir));
 sec.querySelectorAll(".dch button").forEach(b=>b.classList.toggle("on",dir==="o"&&+b.dataset.line===line));
 const o=Number(String(sec.querySelector(".dodds").value).replace(/\s/g,"").replace(",",".")),ok=isFinite(o)&&o>1;
 const v=ok?o*p-1:null,t=ok?tier(v,!!q):"",res=sec.querySelector(".dres");
 res.className="dres"+(t?" "+t:"");
 res.innerHTML=`<div class="g"><div><span>${whole(line)?"Chans om spelet avgörs":"Chans"}</span><b>${pct(p)}</b></div><div><span>Rättvist odds</span><b>${odd(1/p)}</b></div><div><span>Värde</span><b>${ok?sgn(v):"–"}</b></div></div>
  <div class="v">${ok?`<b>${TIER[t]}</b>${v>=CHECK?`<span class="t tW">Kontrollera linje och regler</span>`:""}`:`Skriv in bolagets odds på ${dir==="o"?"över":"under"} ${num(line,1)} för att se värdet.`}</div>
  ${whole(line)?`<div class="dsrc">Hel linje: blir det exakt ${num(line,0)} får du insatsen tillbaka.</div>`:""}
  <div class="dsrc">${q?`Chansen kommer från Pinnacle. Modellen säger ${pct(pm)}.`:mk?`Chansen är räknad från Pinnacles linje ${num(mkMain(mk)[0],1)}, inte från ett eget pris. Modellen säger ${pct(pm)}.`:`Chansen kommer från modellen, som är obeprövad.`}</div>`;
 const btn=sec.querySelector(".dsave");btn.disabled=!ok;btn.textContent="Spara som testspel";
 sec._calc=ok?{line,dir,odds:o,p,src:mk?"pin":"mod"}:null;
}

document.addEventListener("click",e=>{
 const b=e.target.closest("button");if(!b||!b.closest(".dx"))return;
 if(b.dataset.jump){const t=document.getElementById(b.dataset.jump);if(t)t.scrollIntoView({behavior:"smooth",block:"start"});return}
 if(b.dataset.dk){st.k=b.dataset.dk;store.set("om_dk",st.k);draw();return}
 if(b.dataset.lv){st.lv=b.dataset.lv;draw();return}
 if(b.dataset.dl){st.league=b.dataset.dl;store.set("om_dl",st.league);draw();return}
 if(b.dataset.del){const bs=bets();bs.splice(+b.dataset.del,1);saveBets(bs);draw();return}
 if(b.dataset.trall){const sec=b.closest(".trs"),on=!sec.classList.contains("all");sec.classList.toggle("all",on);b.setAttribute("aria-expanded",on);b.textContent=on?"Visa färre":`Visa alla ${b.dataset.trall}`;if(!on)sec.scrollIntoView({block:"start"});return}
 if(b.dataset.sum){const y=b.getBoundingClientRect().top;st.sum.has(b.dataset.sum)?st.sum.delete(b.dataset.sum):st.sum.add(b.dataset.sum);draw();
  const nb=document.querySelector(`[data-sum="${CSS.escape(b.dataset.sum)}"]`);if(nb)scrollBy(0,nb.getBoundingClientRect().top-y);return}
 if(b.dataset.h2h){
  const p=document.getElementById(b.getAttribute("aria-controls")),on=p.hidden;
  p.hidden=!on;b.setAttribute("aria-expanded",on);
  on?st.h2h.add(b.dataset.h2h):st.h2h.delete(b.dataset.h2h);
  return;
 }
 const sec=b.closest(".dt");if(!sec)return;
 if(b.dataset.form){
  const p=sec.querySelector(".dform"),on=p.hidden;
  p.hidden=!on;b.setAttribute("aria-expanded",on);
  on?st.open.add(sec.dataset.id):st.open.delete(sec.dataset.id);
  return;
 }
 const calc=sec.querySelector(".dcalc");
 if(b.dataset.line){
  const same=!calc.hidden&&sec.dataset.dir==="o"&&+sec.dataset.line===+b.dataset.line;
  calc.hidden=same;sec.dataset.line=b.dataset.line;sec.dataset.dir="o";
  refresh(sec);if(!same)sec.querySelector(".dodds").focus({preventScroll:true});
 }else if(b.dataset.step){sec.dataset.line=Math.max(0.5,+sec.dataset.line+ +b.dataset.step);refresh(sec)}
 else if(b.dataset.dir){sec.dataset.dir=b.dataset.dir;refresh(sec)}
 else if(b.dataset.save&&sec._calc){
  const [id,side]=sec.dataset.id.split("|"),m=(P.matches||[]).find(x=>x.id===id);if(!m)return;
  const bs=bets();
  bs.push({id,side,k:st.k,team:side==="h"?m.home:m.away,home:m.home,away:m.away,date:m.date,saved:new Date().toISOString().slice(0,16),...sec._calc});
  saveBets(bs);
  draw();
  const t=document.getElementById("toast");if(t){t.textContent="Spelet är sparat under Mina testspel";t.classList.add("on");setTimeout(()=>t.classList.remove("on"),2200)}
 }
});
document.addEventListener("input",e=>{
 const t=e.target;
 if(t.id==="dq"){st.q=t.value;const pos=t.selectionStart;draw();const s=document.getElementById("dq");if(s){s.focus();try{s.setSelectionRange(pos,pos)}catch(x){}}}
 else if(t.classList&&t.classList.contains("dodds")){const sec=t.closest(".dt");if(sec)refresh(sec)}
});
// Trenderna visas i fliken Spel, under värdespelen.
function spelTrends(){
 if(!P||!P.matches)return"";
 const now=Date.now(),ms=P.matches.filter(m=>kickoff(m).getTime()>now),t=trendList(ms);
 return t?`<div class="dx dxsp">${t}</div>`:"";
}
window.Detalj={view,trends:spelTrends,setData(p){P=p||null}};
})();
