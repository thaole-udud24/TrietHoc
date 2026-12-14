(()=>{
const D=window.DATA,Q=Object.fromEntries(D.bank.map(q=>[q.id,q])),app=document.getElementById('app');
const TOP=Object.fromEntries(D.cards.map(c=>[c.c,c.n])),LV={N:'Nhận biết',H:'Thông hiểu',V:'Vận dụng',C:'Vận dụng cao'};
const inExam=new Set(D.exams.flat()),PR=D.bank.filter(q=>!inExam.has(q.id));
const NAMES=['Khái luận triết học','Duy vật biện chứng','Duy vật lịch sử'];
const GROUPS=[['Vận dụng thực tiễn','Tình huống đời sống, học tập, sản xuất, lịch sử, tục ngữ'],['Tác giả và tác phẩm','Nhà kinh điển, tác phẩm, mốc thời gian, luận điểm'],['Nhận diện và phân tích','Đọc mô tả, dữ kiện rồi xác định khái niệm, quy luật'],['Tổng hợp nâng cao','Một câu kết hợp nhiều chủ đề']];
const KEY='mln-v1',MIN=60;let S={st:{},hist:[],exam:null,theme:0,run:{},star:{},read:{},last:null};
try{Object.assign(S,JSON.parse(localStorage.getItem(KEY))||{})}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};
if(S.exam&&S.exam.ids.some(id=>!Q[id])){S.exam=null;save()}
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const shuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const L='ABCD';let timer=0,view=0;
function on(map){app.onclick=e=>{const b=e.target.closest('[data-a]');if(b&&app.contains(b))map[b.dataset.a](b.dataset.v)}}
function record(id,ok){const r=S.st[id]||{n:0,w:0};r.n++;if(!ok)r.w++;r.last=ok?1:0;S.st[id]=r}

const opt=(cls,i,text,attr)=>attr?`<button class="opt ${cls}" ${attr}><b>${L[i]}</b><span>${text}</span></button>`:`<div class="opt ${cls}"><b>${L[i]}</b><span>${text}</span></div>`;
const meter=p=>`<div class="meter"><i style="width:${p}%"></i></div>`;
const kpi=a=>`<div class="surface kpis">${a.map(([v,n])=>`<div><b>${v}</b><span>${n}</span></div>`).join('')}</div>`;
const clock=s=>`${s/60|0}:${String(s%60).padStart(2,'0')}`;
function paintTheme(){const d=S.theme?S.theme==2:matchMedia('(prefers-color-scheme: dark)').matches;document.documentElement.dataset.theme=d?'dark':'light'}
document.getElementById('theme').onclick=()=>{S.theme=document.documentElement.dataset.theme=='dark'?1:2;save();paintTheme()};
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',paintTheme);paintTheme();
let sec=0;
const UNIT=D.theory.flatMap((c,i)=>c.s.map((x,j)=>i+'-'+x.n));
const readCount=i=>D.theory[i].s.filter(x=>S.read[i+'-'+x.n]).length;
function theory(){
 const C=D.theory[view];if(sec>=C.s.length)sec=0;const S_=C.s[sec];
 let cards='';
 if(S_.n=='Từ khóa'){const cs=D.cards.filter(c=>c.c[0]==view+1);cards=`<div class="sec">Ôn nhanh theo chủ đề</div><div class="surface cards">${cs.map(c=>`<details><summary>${esc(c.n)}</summary>
 <div class="tw"><table>${[['Khái niệm',c.core],['Bản chất',c.ess],['Dễ nhầm',c.confuse],['Phương pháp luận',c.method],['Ví dụ',c.ex],['Từ khóa',c.kw]].map(x=>`<tr><th>${x[0]}</th><td>${esc(x[1])}</td></tr>`).join('')}</table></div></details>`).join('')}</div>`}
 app.innerHTML=`<div class="chapters" role="group" aria-label="Chọn chương">${D.theory.map((t,i)=>`<button data-a="t" data-v="${i}" class="${i==view?'on':''}" aria-pressed="${i==view}"><b>Chương ${i+1}</b><span>${esc(t.n)}</span></button>`).join('')}</div>
 <div class="chips" role="group" aria-label="Phần">${C.s.map((x,i)=>`<button data-a="p" data-v="${i}" class="${i==sec?'on':''}" aria-pressed="${i==sec}">${esc(x.n)}${S.read[view+'-'+x.n]?' ✓':''}</button>`).join('')}</div>
 <div class="doc"><aside><details class="toc" ${innerWidth>900?'open':''}><summary>Mục lục</summary><div id="toc"></div></details></aside>
 <div><article class="surface">${S_.h}</article>${cards}<div class="row between readbar"><button class="${S.read[view+'-'+S_.n]?'soft':'pri'}" data-a="read">${S.read[view+'-'+S_.n]?'✓ Đã học':'Đánh dấu đã học'}</button>${sec<C.s.length-1?`<button data-a="p" data-v="${sec+1}">Phần tiếp: ${esc(C.s[sec+1].n)} →</button>`:''}</div></div></div>`;
 const all=[...app.querySelectorAll('article h1,article h2,article h3,article h4')],lv=[...new Set(all.map(h=>h.tagName))].sort().slice(0,3),hs=all.filter(h=>lv.includes(h.tagName));
 document.getElementById('toc').innerHTML=hs.map((h,i)=>`<button data-a="j" data-v="${i}" class="${h.tagName==lv[0]?'':h.tagName==lv[1]?'sub':'sub2'}">${esc(h.textContent)}</button>`).join('');
 if(hs.length<2)app.querySelector('.doc').classList.add('solo');
 S.last={c:view,s:sec,y:S.last&&S.last.c==view&&S.last.s==sec?S.last.y:0};save();
 app.querySelectorAll('article table').forEach(t=>{const h=[...t.rows[0].cells].map(c=>c.textContent.trim());if(h.length<3||t.classList.contains('keys'))return;t.classList.add('stack');[...t.rows].forEach(r=>[...r.cells].forEach((c,i)=>c.dataset.label=h[i]||''))});
 on({read:()=>{const k=view+'-'+S_.n;S.read[k]?delete S.read[k]:S.read[k]=1;save();const y=scrollY;theory();scrollTo(0,y)},t:v=>{view=+v;sec=0;theory();scrollTo(0,0)},p:v=>{sec=+v;theory();scrollTo(0,0)},j:v=>{if(innerWidth<=900)app.querySelector('.toc').open=false;hs[+v].scrollIntoView()}});
}

const bad=id=>S.st[id]&&!S.st[id].last;
const SETS={wrong:{n:'Câu đang sai',ids:()=>D.bank.filter(q=>bad(q.id)).map(q=>q.id),home:'practice'},star:{n:'Câu đã đánh dấu',ids:()=>D.bank.filter(q=>S.star[q.id]).map(q=>q.id),home:'practice'}};
NAMES.forEach((n,i)=>SETS['c'+(i+1)]={n:`Chương ${i+1}. ${n}`,ids:()=>PR.filter(q=>q.t[0]==i+1).map(q=>q.id),home:'practice'});
GROUPS.forEach(([n],i)=>SETS['g'+(i+1)]={n,ids:()=>D.bank.filter(q=>q.g==i+1).map(q=>q.id),home:'topics'});
let P=null;
const stat=ids=>{const done=ids.filter(id=>S.st[id]),good=done.filter(id=>S.st[id].last);return{all:ids.length,done:done.length,good:good.length,bad:done.length-good.length,acc:done.length?Math.round(good.length/done.length*100):0}};
function open_(key,fresh){
 const ids=SETS[key].ids();if(!ids.length)return;
 let r=fresh||key=='wrong'||key=='star'?null:S.run[key];
 if(r){r.ids=r.ids.filter(id=>Q[id]);const has=new Set(r.ids);r.ids.push(...shuf(ids.filter(id=>!has.has(id))));if(r.i>=r.ids.length)r=null}
 if(!r)r={ids:shuf(ids),i:0,ok:0,wrong:[],pick:null,ord:shuf([0,1,2,3])};
 S.run[key]=r;P=key;save();go(key);
}
const go=key=>{const h='#do/'+key;if(location.hash==h)route();else location.hash=h};
function run(key){
 const set=SETS[key],r=set&&S.run[key];if(r)r.at=Date.now();if(!r){location.hash=set?set.home:'practice';return}
 const back=`<a class="back" href="#${set.home}">← ${set.home=='topics'?'Chuyên đề':'Ôn tập chương'}</a>`;
 while(r.i<r.ids.length&&!Q[r.ids[r.i]])r.i++;
 if(r.i>=r.ids.length){
  app.innerHTML=`<div class="narrow">${back}<div class="title"><h1>${esc(set.n)}</h1></div>${kpi([[`${r.ok}/${r.ids.length}`,'Câu đúng'],[`${Math.round(r.ok/r.ids.length*100)}%`,'Tỷ lệ'],[r.wrong.length,'Câu sai']])}<div class="row actions">${r.wrong.length?`<button class="pri" data-a="redo">Làm lại ${r.wrong.length} câu sai</button>`:''}<button data-a="again">Làm lại từ đầu</button></div></div>`;
  on({redo:()=>{S.run[key]={ids:shuf(r.wrong),i:0,ok:0,wrong:[],pick:null,ord:shuf([0,1,2,3])};save();run(key)},again:()=>open_(key,true)});return}
 const q=Q[r.ids[r.i]],done=r.pick!=null,answered=r.i+(done?1:0);
 app.innerHTML=`<div class="narrow"><div class="row between">${back}<span class="mut">${r.i+1} / ${r.ids.length} · đúng ${r.ok}/${answered}${answered?` (${Math.round(r.ok/answered*100)}%)`:''}</span></div><h2 class="set">${esc(set.n)}</h2>${meter(answered/r.ids.length*100)}
 <div class="surface pad" style="margin-top:16px"><div class="row between"><span class="mut">${esc(TOP[q.t])} · ${LV[q.lv]}</span><button class="ghost ${S.star[q.id]?'flagged':''}" data-a="star" aria-pressed="${!!S.star[q.id]}">${S.star[q.id]?'★ Đã đánh dấu':'☆ Cần ghi nhớ'}</button></div><p class="q">${esc(q.q)}</p>
 ${r.ord.map((o,i)=>opt(done?(o==q.a?'ok':o==r.pick?'no':''):'',i,esc(q.o[o]),`data-a="pick" data-v="${o}"`)).join('')}
 ${done?`<div class="explain"><b class="${r.pick==q.a?'okt':'not'}">${r.pick==q.a?'✓ Đúng':'✕ Chưa đúng'}</b><p>${esc(q.e)}</p></div>`:''}
 <div class="row between actions"><button class="ghost" data-a="again">Làm lại từ đầu</button>${done?'<button class="pri" data-a="next">Câu tiếp →</button>':'<button data-a="skip">Bỏ qua</button>'}</div></div></div>`;
 const next=()=>{r.i++;r.pick=null;r.ord=shuf([0,1,2,3]);save();run(key);scrollTo(0,0)};
 on({next,skip:()=>{r.ids.push(r.ids.splice(r.i,1)[0]);r.i--;next()},star:()=>{S.star[q.id]?delete S.star[q.id]:S.star[q.id]=1;save();run(key)},again:()=>{if(confirm('Làm lại bộ câu này từ đầu?'))open_(key,true)},
  pick:v=>{if(r.pick!=null)return;r.pick=+v;const ok=r.pick==q.a;ok?r.ok++:r.wrong.push(q.id);record(q.id,ok);save();run(key)}});
}
function setRow(key,num,sub){
 const set=SETS[key],ids=set.ids(),x=stat(ids),r=S.run[key],going=r&&r.i+(r.pick!=null)>0&&r.i<r.ids.length;
 return `<div><span class="num">${num}</span><div><h3>${esc(set.n)}</h3>${sub?`<p class="mut">${sub}</p>`:''}${meter(x.all?x.done/x.all*100:0)}<span class="mut">${x.all} câu · đã làm ${x.done} · đúng ${x.good}${x.done?` (${x.acc}%)`:''}</span></div><div class="row"><button class="soft" data-a="open" data-v="${key}" ${x.all?'':'disabled'}>${going?`Tiếp tục câu ${r.i+1}`:'Bắt đầu'}</button></div></div>`;
}
function practice(){
 const w=SETS.wrong.ids().length,st=SETS.star.ids().length;
 app.innerHTML=`<div class="title"><h1>Ôn tập theo chương</h1></div><div class="surface list">${[1,2,3].map(c=>setRow('c'+c,c)).join('')}</div>
 <div class="sec">Ôn lại</div><div class="surface list">${[['wrong','✕',w],['star','★',st]].map(([k,ic,n])=>`<div><span class="num">${ic}</span><div><h3>${SETS[k].n}</h3><span class="mut">${n} câu</span></div><div class="row"><button data-a="open" data-v="${k}" ${n?'':'disabled'}>Luyện lại</button></div></div>`).join('')}</div>`;
 on({open:k=>open_(k)});
}
function topics(){
 app.innerHTML=`<div class="title"><h1>Ôn tập chuyên đề</h1></div><div class="surface list">${GROUPS.map((g,i)=>setRow('g'+(i+1),i+1,g[1])).join('')}</div>`;
 on({open:k=>open_(k)});
}

function startExam(k){S.exam={k,ids:shuf(D.exams[k]),ord:{},ans:{},flag:{},i:0,end:Date.now()+MIN*60000};S.exam.ids.forEach(id=>S.exam.ord[id]=shuf([0,1,2,3]));save();exam()}
function submit(){
 const E=S.exam;if(!E)return;const by={};let ok=0;
 E.ids.forEach(id=>{const q=Q[id],c=E.ans[id]==q.a;ok+=c;record(id,c);const b=by[q.t]||(by[q.t]=[0,0]);b[0]+=c;b[1]++});
 S.hist.unshift({k:E.k,at:Date.now(),ok,n:E.ids.length,used:Math.round((MIN*60000-Math.max(0,E.end-Date.now()))/1000),by,ids:E.ids,ans:E.ans,ord:E.ord});
 S.hist=S.hist.slice(0,30);S.exam=null;save();location.hash='result/0';route();
}
function exam(){
 clearInterval(timer);const E=S.exam;
 if(!E){app.innerHTML=`<div class="title"><h1>Đề thi</h1><span class="mut">Đáp án hiện sau khi nộp</span><a href="#stats">Lịch sử thi</a></div><div class="exams">${D.exams.map((x,i)=>{const h=S.hist.filter(r=>r.k==i),best=h.length?Math.max(...h.map(r=>r.ok)):null;return`<button data-a="s" data-v="${i}"><strong>Đề ${i+1}</strong><span class="mut">${x.length} câu · ${MIN} phút</span><span class="mut">${best==null?'Chưa làm':`Cao nhất ${best}/${x.length}`}</span></button>`}).join('')}</div>`;on({s:v=>startExam(+v)});return}
 if(Date.now()>=E.end)return submit();
 const id=E.ids[E.i],q=Q[id],n=Object.keys(E.ans).length;
 const marked=E.ids.filter(x=>E.flag[x]).length;
 app.innerHTML=`<div class="exam">
 <section class="surface pad ex-q"><div class="row between"><span class="mut">Câu ${E.i+1} / 60</span><button class="ghost ${E.flag[id]?'flagged':''}" data-a="flag" aria-pressed="${!!E.flag[id]}">⚑ ${E.flag[id]?'Đã đánh dấu':'Đánh dấu xem lại'}</button></div><p class="q">${esc(q.q)}</p>${E.ord[id].map((o,i)=>opt(E.ans[id]===o?'sel':'',i,esc(q.o[o]),`data-a="pick" data-v="${o}"`)).join('')}
 <div class="row between actions"><button data-a="go" data-v="${Math.max(0,E.i-1)}" ${E.i?'':'disabled'}>← Câu trước</button><button class="pri" data-a="go" data-v="${Math.min(59,E.i+1)}" ${E.i<59?'':'disabled'}>Câu tiếp →</button></div></section>
 <aside class="ex-side">
  <div class="surface ex-top"><div class="ex-name"><b>Đề ${E.k+1}</b><span class="mut">Đã làm ${n}/60${marked?` · đánh dấu ${marked}`:''}</span></div><span class="timer" id="tm" role="timer" aria-label="Thời gian còn lại"></span><button class="pri" data-a="sub">Nộp bài</button>${meter(n/60*100)}</div>
  <div class="surface ex-map"><div class="grid">${E.ids.map((x,i)=>`<button data-a="go" data-v="${i}" aria-label="Câu ${i+1}${E.ans[x]!=null?', đã làm':''}${E.flag[x]?', đánh dấu':''}" class="${E.ans[x]!=null?'done':''} ${E.flag[x]?'flag':''} ${i==E.i?'cur':''}">${i+1}</button>`).join('')}</div><div class="row legend mut"><span><i></i>Đã làm</span><span><i class="f"></i>Đánh dấu</span><span><i class="n"></i>Chưa làm</span></div></div>
 </aside></div>`;
 const tick=()=>{const s=Math.max(0,Math.ceil((E.end-Date.now())/1000)),el=document.getElementById('tm');if(el){el.textContent=clock(s);el.classList.toggle('low',s<=300)}if(!s){clearInterval(timer);submit()}};
 tick();timer=setInterval(tick,500);
 on({pick:v=>{E.ans[id]=+v;save();exam()},go:v=>{E.i=+v;save();exam()},flag:()=>{E.flag[id]=!E.flag[id];save();exam()},
  sub:()=>{const m=60-Object.keys(E.ans).length;if(confirm(m?`Còn ${m} câu chưa làm. Vẫn nộp bài?`:'Nộp bài?'))submit()}});
}
const table=by=>`<div class="surface tw"><table class="score"><tr><th>Chủ đề</th><th>Đúng</th><th colspan="2">Tỷ lệ</th></tr>${Object.entries(by).sort((a,b)=>a[1][0]/a[1][1]-b[1][0]/b[1][1]).map(([t,[c,n]])=>`<tr class="${c/n<.7?'low':''}"><td>${esc(TOP[t])}</td><td>${c}/${n}</td><td style="width:30%">${meter(c/n*100)}</td><td class="${c/n<.7?'not':'okt'}">${Math.round(c/n*100)}%</td></tr>`).join('')}</table></div>`;
function result(k){
 const r=S.hist[k];if(!r)return stats();
 const weak=Object.entries(r.by).filter(([,[c,n]])=>c/n<.7).map(([t])=>TOP[t]),blank=r.ids.filter(id=>r.ans[id]==null).length;
 app.innerHTML=`<div class="narrow"><div class="title"><h1>Kết quả đề ${r.k+1}</h1><a href="#exam">Làm đề khác</a></div>
 ${kpi([[(r.ok/r.n*10).toFixed(2),'Điểm'],[`${r.ok}/${r.n}`,'Câu đúng'],[r.n-r.ok-blank,'Câu sai'],[blank,'Bỏ trống'],[clock(r.used),'Thời gian']])}
 <div class="sec">${weak.length?`${weak.length} chủ đề dưới 70%`:'Mọi chủ đề đạt từ 70%'}</div>${table(r.by)}
 <div class="sec">Xem lại bài làm</div><div class="surface">${r.ids.map((id,i)=>{const q=Q[id];if(!q)return'';const a=r.ans[id],c=a==q.a;return`<details class="review"><summary>Câu ${i+1}<span class="tag ${c?'':'bad'}">${c?'Đúng':a==null?'Bỏ trống':'Sai'}</span></summary><div><p class="q">${esc(q.q)}</p>${r.ord[id].map((o,j)=>opt(o==q.a?'ok':o===a?'no':'',j,esc(q.o[o])+(o===a?' <span class="mut">· bạn chọn</span>':''))).join('')}<div class="explain">${esc(q.e)}</div></div></details>`}).join('')}</div></div>`;
 app.onclick=null;
}
const bar=(label,v,n,href)=>`<a class="bar" ${href?`href="${href}"`:''}><span>${esc(label)}</span><i><b style="width:${n?v/n*100:0}%"></b></i><em>${n?Math.round(v/n*100):0}%</em></a>`;
const bars=a=>`<div class="surface pad bars">${a.join('')}</div>`;
const ring=(p,label)=>`<div class="ring"><div style="--p:${p}"><b>${p}%</b></div><span>${label}</span></div>`;
function topicAcc(){const by={};D.bank.forEach(q=>{const x=S.st[q.id];if(!x)return;const b=by[q.t]||(by[q.t]=[0,0]);b[1]++;if(x.last)b[0]++});return by}
const weakList=()=>Object.entries(topicAcc()).filter(([,[c,n]])=>c/n<.7).sort((a,b)=>a[1][0]/a[1][1]-b[1][0]/b[1][1]);
function examScores(){return `<div class="exams">${D.exams.map((x,i)=>{const h=S.hist.filter(r=>r.k==i),best=h.length?Math.max(...h.map(r=>r.ok)):null;return`<button data-a="exam" data-v="${i}"><strong>Đề ${i+1}</strong><span class="score-big">${best==null?'–':(best/x.length*10).toFixed(1)}</span><span class="mut">${best==null?'Chưa làm':`Cao nhất ${best}/${x.length} · ${h.length} lượt`}</span></button>`}).join('')}</div>`}
function home(){
 const all=D.bank.map(q=>q.id),x=stat(all),learned=UNIT.filter(k=>S.read[k]).length,weak=weakList(),w=SETS.wrong.ids().length,st=SETS.star.ids().length;
 const lastRun=Object.keys(S.run).filter(k=>SETS[k]&&S.run[k].i<S.run[k].ids.length).sort((a,b)=>(S.run[b].at||0)-(S.run[a].at||0))[0];
 const cont=[];
 if(S.exam)cont.push(`<a class="btn pri" href="#exam">Làm tiếp Đề ${S.exam.k+1}</a>`);
 if(lastRun)cont.push(`<a class="btn ${cont.length?'':'pri'}" href="#do/${lastRun}">Luyện tiếp: ${esc(SETS[lastRun].n)} · câu ${S.run[lastRun].i+1}</a>`);
 cont.push(S.last?`<button data-a="resume" class="${cont.length?'':'pri'}">Đọc tiếp: Chương ${S.last.c+1} · ${esc(D.theory[S.last.c].s[S.last.s].n)}</button>`:`<a class="btn ${cont.length?'':'pri'}" href="#theory">Bắt đầu học lý thuyết</a>`);
 app.innerHTML=`<div class="title"><h1>Tổng quan</h1></div><div class="row cont">${cont.join('')}</div>
 <div class="surface rings">${ring(Math.round(learned/UNIT.length*100),`Lý thuyết<br>${learned}/${UNIT.length} phần`)}${ring(Math.round(x.done/x.all*100),`Câu đã làm<br>${x.done}/${x.all}`)}${ring(x.acc,`Trả lời đúng<br>${x.good}/${x.done}`)}</div>
 <div class="cols"><div><div class="sec">Luyện tập theo chương</div>${bars([1,2,3].map(c=>{const y=stat(SETS['c'+c].ids());return bar('Chương '+c,y.done,y.all,'#practice')}))}
 <div class="sec">Cần ôn lại</div>${bars([`<div class="row"><button data-a="open" data-v="wrong" ${w?'':'disabled'}>✕ ${w} câu sai</button><button data-a="open" data-v="star" ${st?'':'disabled'}>★ ${st} câu đánh dấu</button></div>`])}</div>
 <div><div class="sec">Chủ đề còn yếu (đúng dưới 70%)</div>${bars(weak.length?weak.slice(0,6).map(([t,[c,n]])=>bar(TOP[t],c,n,'#stats')):[`<span class="mut">${x.done?'Chưa có chủ đề nào dưới 70%':'Làm vài câu để thấy chủ đề yếu'}</span>`])}</div></div>
 <div class="sec">Điểm 3 đề tổng hợp (thang 10)</div>${examScores()}`;
 on({open:k=>open_(k),exam:()=>location.hash='exam',resume:()=>{view=S.last.c;sec=S.last.s;const y=S.last.y;location.hash='theory';setTimeout(()=>scrollTo(0,y),60)}});
}
function chart(){
 const h=S.hist.slice(0,10).reverse();if(!h.length)return`<div class="surface pad"><span class="mut">Chưa có bài thi</span></div>`;
 return `<div class="surface pad"><div class="cols-chart">${h.map(r=>`<a href="#result/${S.hist.indexOf(r)}" title="Đề ${r.k+1}: ${r.ok}/${r.n}"><b>${(r.ok/r.n*10).toFixed(1)}</b><i style="height:${Math.max(2,r.ok/r.n*120)}px"></i><span>Đề ${r.k+1}</span></a>`).join('')}</div></div>`;
}
function stats(){
 const by=topicAcc();
 app.innerHTML=`<div class="title"><h1>Thống kê học tập</h1></div>
 <div class="sec">Điểm các lần thi gần nhất</div>${chart()}
 <div class="sec">Tỷ lệ đúng theo chương và chuyên đề</div>${bars(['c1','c2','c3','g1','g2','g3','g4'].map(k=>{const y=stat(SETS[k].ids());return bar(SETS[k].n+(y.done?` (${y.good}/${y.done})`:' (chưa làm)'),y.good,y.done)}))}
 <div class="sec">Tỷ lệ đúng theo chủ đề</div>${bars(D.cards.map(c=>{const [a,n]=by[c.c]||[0,0];return bar(c.n+(n?` (${a}/${n})`:' (chưa làm)'),a,n)}))}
 <div class="sec">Lịch sử thi</div><div class="surface list">${S.hist.length?S.hist.map((r,i)=>`<a class="item" href="#result/${i}"><span class="num">${r.k+1}</span><span>Đề ${r.k+1}<br><span class="mut">${new Date(r.at).toLocaleString('vi-VN')} · ${clock(r.used)}</span></span><b>${r.ok}/${r.n}</b></a>`).join(''):'<div><span></span><span class="mut">Chưa có bài thi</span></div>'}</div>
 <p><button class="ghost" data-a="reset">Xóa toàn bộ tiến độ</button></p>`;
 on({reset:()=>{if(confirm('Xóa toàn bộ tiến độ và lịch sử?')){S={st:{},hist:[],exam:null,theme:S.theme,run:{},star:{},read:{},last:null};save();stats()}}});
}
function route(){
 clearInterval(timer);app.onchange=null;const [p,a]=location.hash.slice(1).split('/');
 const tab=p=='result'?'exam':p=='do'?(SETS[a]||{}).home||'practice':p||'home';
 document.querySelectorAll('nav a').forEach(x=>x.classList.toggle('on',x.hash=='#'+tab));
 ({theory,practice,topics,exam,stats,do:()=>run(a),result:()=>result(+a)}[p]||home)();
}
addEventListener('scroll',()=>{if(location.hash=='#theory'&&S.last)S.last.y=scrollY},{passive:true});
addEventListener('pagehide',save);
addEventListener('hashchange',()=>{route();scrollTo(0,0)});
// hết giờ khi đang ở tab khác trong trang vẫn nộp bài
setInterval(()=>{if(S.exam&&Date.now()>=S.exam.end)submit()},1000);
route();
})();
