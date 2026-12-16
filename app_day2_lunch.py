import streamlit as st

st.set_page_config(page_title="오늘의 게임", page_icon="🎮", layout="wide")
st.title("🎮 룰렛 · 제비뽑기 · 사다리타기")

APP = r"""
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#232944;background:#f6f7ff}
*{box-sizing:border-box}
body{margin:0;padding:18px;background:radial-gradient(ellipse at 10% 0%,#ece9ff 0,transparent 36%),radial-gradient(ellipse at 95% 35%,#e5f6f3 0,transparent 28%),#f6f7ff}
.app{max-width:980px;margin:auto}
.hero{position:relative;display:flex;align-items:center;justify-content:space-between;overflow:hidden;padding:24px 28px;margin-bottom:20px;border-radius:22px;color:white;background:linear-gradient(115deg,#5146d8,#7865ee 58%,#a27af4);box-shadow:0 14px 34px #6255d52b}
.hero:after{content:"";position:absolute;width:220px;height:220px;right:9%;top:-150px;border:1px solid #ffffff40;border-radius:50%;box-shadow:0 0 0 24px #ffffff0d,0 0 0 52px #ffffff0a}
.hero-copy{position:relative;z-index:1}
.hero-label{font-size:.72rem;font-weight:800;letter-spacing:.16em;color:#e2deff}
.hero .hero-copy h2{margin:6px 0;font-size:1.55rem;letter-spacing:-.03em}
.hero p{margin:0;color:#eeebff;font-size:.94rem}
.hero-icon{z-index:1;font-size:3.3rem;filter:drop-shadow(0 6px 10px #32258655);transform:rotate(8deg)}
.tabs,.actions,.items,.lots,.names,.results{display:flex;flex-wrap:wrap;gap:10px}
.tabs{gap:6px;padding:6px;margin-bottom:18px;border:1px solid #e8e8f4;border-radius:16px;background:#ffffffc9;box-shadow:0 4px 16px #30365b08}
button,input,textarea{font:inherit}
button{border:0;border-radius:12px;padding:10px 16px;background:#eef0f8;color:#39415f;font-weight:700;cursor:pointer;transition:transform .18s,background .18s,box-shadow .18s}
button:hover{transform:translateY(-2px);background:#e2e5f2;box-shadow:0 5px 12px #35375b12}
button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid #b8afff;outline-offset:2px}
button:disabled{opacity:.55;cursor:default;transform:none;box-shadow:none}
.tab{border-radius:11px;background:transparent;color:#7b8299;padding:10px 17px}
.tab:hover{background:#f1efff;color:#5d50bf;box-shadow:none}
.tab.active{color:white;background:linear-gradient(120deg,#6354dc,#8a72ed);box-shadow:0 5px 12px #6855e83d}
.panel{display:none}.panel.active{display:block;animation:appear .24s ease-out}
@keyframes appear{from{opacity:.65;transform:translateY(4px)}to{opacity:1;transform:translateY(0)}}
.card{background:#ffffffed;border:1px solid #e9eaf4;border-radius:20px;padding:22px;margin:12px 0;box-shadow:0 12px 34px #36375b0d}
.card h2{font-size:1.35rem;letter-spacing:-.025em;margin:0 0 6px;color:#303653}
h3{font-size:1rem;margin:0 0 12px}
.muted,.status{color:#7b8299;font-size:.94rem}
.muted{margin:0 0 16px}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.row label{display:flex;align-items:center;gap:8px;color:#505873;font-weight:650}
input,textarea,select{border:1px solid #e0e3ef;border-radius:12px;padding:10px 12px;background:#fff;color:#2d3450;transition:border-color .18s,box-shadow .18s}
input:focus,textarea:focus,select:focus{outline:none;border-color:#9283ef;box-shadow:0 0 0 3px #9283ef20}
.row>input[type=text],.row>input:not([type]){flex:1;min-width:180px}
.item{display:flex;align-items:center;gap:4px;background:#f0efff;color:#5543c8;border:1px solid #e5e1ff;border-radius:20px;padding:5px 7px 5px 12px;font-weight:650}
.item button{background:transparent;padding:2px 7px;color:#6255a8;box-shadow:none}
.item button:hover{color:#d24964;background:#ffecef;transform:none}
.primary{background:linear-gradient(120deg,#6354dc,#8370ed);color:white;box-shadow:0 5px 13px #6855e82b}
.primary:hover{background:linear-gradient(120deg,#5748cc,#745fe0)}
.danger{background:#fff0f2;color:#b94f63}
.danger:hover{background:#ffe3e8}
.actions{margin-top:16px}
.wheel-wrap{width:min(82vw,410px);margin:22px auto 14px;padding:12px;border-radius:50%;background:radial-gradient(circle,#fff 58%,#efedff 59%,#f8f7ff 72%);position:relative}
.wheel{width:100%;display:block;filter:drop-shadow(0 8px 12px #25304c20)}
.pointer{position:absolute;z-index:2;left:50%;top:2px;transform:translateX(-50%);width:0;height:0;border-left:15px solid transparent;border-right:15px solid transparent;border-top:32px solid #303653;filter:drop-shadow(0 2px 2px #30365335)}
.wheel svg{width:100%;height:auto;transform-origin:50% 50%;transition:transform 5.2s cubic-bezier(.11,.68,.12,1)}
.wheel-result{min-height:34px;text-align:center;font-size:1.12rem;font-weight:800;color:#5947dc}
.lots{margin-top:16px}
.lot{flex:1 1 95px;min-height:96px;background:linear-gradient(145deg,#f6f7fc,#eef0f8);border:1px solid #e4e8f1;border-radius:16px;font-size:1.05rem}
.lot:hover{background:#e9e6ff;color:#5543c8}
.lot.open{background:#f0edff;color:#5744d4;border-color:#cfc7ff}
.lot.win{background:linear-gradient(145deg,#e9fff2,#d9f6e5);color:#187346;border-color:#bce8cb}
.lot.lose{background:#f4f5f8;color:#7a8497}
.status{padding:10px 13px;margin:14px 0 6px;border-radius:12px;background:#f5f6fb}
.grid{width:100%;overflow-x:auto;border:1px solid #edf0f7;border-radius:16px;background:linear-gradient(180deg,#fff,#fbfbff);padding:10px}
.ladder-svg{display:block;width:100%;min-width:360px;max-height:620px}
.names{margin:14px 0 10px}
.names button,.results .result{flex:1 1 90px}
.names button{background:#f0efff;color:#5543c8;border:1px solid #e4e0ff}
.names button:hover{background:#e7e2ff}
.result{background:#f6f7fc;border:1px solid #e9ebf4;border-radius:13px;padding:12px;text-align:center;color:#505873}
.result b{display:block;color:#5543c8;margin-top:4px}
.all-results{margin-top:12px}
.player-fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px;margin-top:12px}
.player-field{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:10px;border:1px solid #edf0f7;border-radius:14px;background:#fafaff}
.player-field input{width:100%;min-width:0}
.ladder-bottom{display:grid;gap:8px;margin-top:8px}
.ladder-bottom span{min-width:0;text-align:center;font-size:.88rem;font-weight:650;color:#59647c;overflow-wrap:anywhere}
@media(max-width:560px){body{padding:10px}.hero{padding:18px;border-radius:18px}.hero .hero-copy h2{font-size:1.23rem}.hero p{font-size:.85rem}.hero-icon{font-size:2.5rem}.card{padding:15px;border-radius:17px}.tabs{gap:3px;padding:4px}.tab{flex:1;padding:9px 5px;font-size:.88rem}.actions{gap:7px}.actions button{flex:1;padding:10px 9px}.wheel-wrap{width:min(82vw,340px)}.player-field{padding:8px;gap:6px}.row label{font-size:.9rem}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{scroll-behavior:auto!important;animation-duration:.01ms!important;transition-duration:.01ms!important}}
</style>
</head>
<body>
<main class="app">
<header class="hero"><div class="hero-copy"><span class="hero-label">TODAY'S MINI GAMES</span><h2>오늘의 행운을 뽑아봐요!</h2><p>친구들과 함께 즐기는 세 가지 랜덤 게임</p></div><span class="hero-icon" aria-hidden="true">🎲</span></header>
<nav class="tabs" aria-label="게임 선택">
<button class="tab active" data-tab="roulette">🎯 룰렛</button>
<button class="tab" data-tab="draw">🎟️ 제비뽑기</button>
<button class="tab" data-tab="ladder">🪜 사다리타기</button>
</nav>
<section class="panel active" id="roulette">
<div class="card"><h2>룰렛 게임</h2><p class="muted">참가자나 선택 항목을 추가하세요. 모든 칸의 당첨 확률은 같습니다.</p>
<div class="row"><input id="wheel-input" placeholder="이름 또는 항목" maxlength="24"><button id="add-item">항목 추가</button></div>
<div class="items" id="wheel-items"></div>
<div class="wheel-wrap"><div class="pointer"></div><div class="wheel"><svg id="wheel-svg" viewBox="0 0 100 100" role="img" aria-label="룰렛"></svg></div></div>
<div class="wheel-result" id="wheel-result" aria-live="polite"></div>
<div class="actions"><button class="primary" id="spin">룰렛 시작</button><button id="spin-again">다시 하기</button><button class="danger" id="wheel-reset">초기화</button></div>
</div></section>
<section class="panel" id="draw">
<div class="card"><h2>제비뽑기</h2><p class="muted">당첨 제비를 무작위로 섞습니다. 제비를 누르기 전에는 결과를 볼 수 없어요.</p>
<div class="row"><label>참가자 <input id="people-count" type="number" min="1" max="60" value="8" style="width:82px"></label><label>당첨자 <input id="winner-count" type="number" min="0" max="60" value="2" style="width:82px"></label><button class="primary" id="make-lots">제비 만들기</button></div>
<p class="status" id="lot-status" aria-live="polite">참가자와 당첨자 수를 정하고 제비를 만들어 주세요.</p><div class="lots" id="lots"></div>
<div class="actions" style="margin-top:14px"><button id="lot-again">다시 섞기</button><button class="danger" id="lot-reset">초기화</button></div>
</div></section>
<section class="panel" id="ladder">
<div class="card"><h2>사다리타기</h2><p class="muted">참가자 수와 난이도를 정한 뒤 이름과 결과를 입력하세요.</p>
<div class="row"><label>참가 인원 <select id="player-count"><option>2</option><option>3</option><option selected>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option></select></label>
<label>난이도 <select id="ladder-level"><option value="easy">쉬움</option><option value="normal" selected>보통</option><option value="hard">어려움</option></select></label><button id="set-players">인원 설정</button></div>
<div class="player-fields" id="player-fields"></div>
<div class="actions" style="margin-top:12px"><button class="primary" id="make-ladder">사다리 생성</button><button id="ladder-again">다시 하기</button><button class="danger" id="ladder-reset">초기화</button><button id="show-all">전체 결과</button></div>
<p class="status" id="ladder-status" aria-live="polite">사다리를 시작한 뒤 참가자 이름을 눌러 보세요.</p>
<div class="names" id="ladder-names-buttons"></div><div class="grid" id="ladder-grid"></div><div class="ladder-bottom" id="ladder-bottom"></div><div class="results all-results" id="all-results"></div>
</div></section>
</main>
<script>
const $=id=>document.getElementById(id);
const colors=["#7766e8","#39b7a4","#f2aa52","#ed7088","#4b91df","#a477ce","#66ad70","#e47c43","#48a6bb","#d66eae","#8c9b43","#6674b8"];
function randomInt(max){
  if(max<=0)throw new Error("무작위 범위는 1 이상이어야 합니다.");
  const range=0x100000000,limit=Math.floor(range/max)*max,buffer=new Uint32Array(1);
  do{crypto.getRandomValues(buffer)}while(buffer[0]>=limit);
  return buffer[0]%max;
}
function shuffled(values){
  const a=[...values];
  for(let i=a.length-1;i>0;i--){const j=randomInt(i+1);[a[i],a[j]]=[a[j],a[i]]}
  return a;
}
document.querySelectorAll(".tab").forEach(button=>button.addEventListener("click",()=>{
  document.querySelectorAll(".tab,.panel").forEach(el=>el.classList.remove("active"));
  button.classList.add("active");$(button.dataset.tab).classList.add("active");
}));

let wheelItems=["민수","지수","현우","수빈"],wheelBusy=false,wheelRotation=0,wheelRunId=0;
function renderWheel(){
  const chips=$("wheel-items");chips.replaceChildren();
  wheelItems.forEach((name,index)=>{
    const chip=document.createElement("span");chip.className="item";chip.append(document.createTextNode(name));
    const remove=document.createElement("button");remove.textContent="×";remove.setAttribute("aria-label",name+" 삭제");
    remove.addEventListener("click",()=>{if(wheelBusy)return;wheelItems.splice(index,1);$("wheel-result").textContent="";renderWheel()});
    chip.append(remove);chips.append(chip);
  });
  const svg=$("wheel-svg"),slice=360/wheelItems.length;svg.replaceChildren();
  wheelItems.forEach((name,i)=>{
    const start=i*slice-90,end=(i+1)*slice-90,rad=a=>a*Math.PI/180;
    const x1=50+48*Math.cos(rad(start)),y1=50+48*Math.sin(rad(start)),x2=50+48*Math.cos(rad(end)),y2=50+48*Math.sin(rad(end));
    const path=document.createElementNS("http://www.w3.org/2000/svg","path");
    path.setAttribute("d",`M50 50 L${x1} ${y1} A48 48 0 ${slice>180?1:0} 1 ${x2} ${y2} Z`);
    path.setAttribute("fill",colors[i%colors.length]);path.setAttribute("stroke","white");path.setAttribute("stroke-width",".65");svg.append(path);
    const angle=rad((start+end)/2),label=document.createElementNS("http://www.w3.org/2000/svg","text");
    label.setAttribute("x",50+29*Math.cos(angle));label.setAttribute("y",50+29*Math.sin(angle));label.setAttribute("fill","white");
    label.setAttribute("font-size",wheelItems.length>8?"3":"4.2");label.setAttribute("font-weight","700");label.setAttribute("text-anchor","middle");label.setAttribute("dominant-baseline","middle");
    label.textContent=name.length>12?name.slice(0,11)+"…":name;svg.append(label);
  });
}
function spinWheel(){
  if(wheelBusy||wheelItems.length<2){$("wheel-result").textContent=wheelItems.length<2?"항목을 2개 이상 추가해 주세요.":"";return}
  wheelBusy=true;$("spin").disabled=true;$("spin-again").disabled=true;$("wheel-result").textContent="룰렛이 돌아가고 있어요…";const runId=++wheelRunId;
  const selected=randomInt(wheelItems.length),slice=360/wheelItems.length,center=-90+(selected+.5)*slice;
  const target=wheelRotation+360*6+(( -90-center)%360+360)%360;
  const svg=$("wheel-svg");svg.style.transition="none";svg.style.transform=`rotate(${wheelRotation}deg)`;void svg.getBoundingClientRect();
  svg.style.transition="transform 5.2s cubic-bezier(.11,.68,.12,1)";svg.style.transform=`rotate(${target}deg)`;wheelRotation=target%360;
  svg.addEventListener("transitionend",function done(){svg.removeEventListener("transitionend",done);if(runId!==wheelRunId)return;wheelBusy=false;$("spin").disabled=false;$("spin-again").disabled=false;$("wheel-result").textContent=`🎉 결과: ${wheelItems[selected]}`},{once:true});
}
$("add-item").addEventListener("click",()=>{
  const input=$("wheel-input"),name=input.value.trim();
  if(wheelBusy||!name)return;if(wheelItems.length>=12){$("wheel-result").textContent="룰렛에는 최대 12개까지 추가할 수 있어요.";return}
  wheelItems.push(name);input.value="";$("wheel-result").textContent="";renderWheel();
});
$("wheel-input").addEventListener("keydown",event=>{if(event.key==="Enter")$("add-item").click()});
$("spin").addEventListener("click",spinWheel);$("spin-again").addEventListener("click",spinWheel);
$("wheel-reset").addEventListener("click",()=>{
  wheelRunId++;wheelBusy=false;wheelRotation=0;$("wheel-svg").style.transition="none";$("wheel-svg").style.transform="rotate(0deg)";
  $("wheel-result").textContent="";$("spin").disabled=false;$("spin-again").disabled=false;
});
renderWheel();

let lotWinners=[],lotOpened=new Set();
function drawLots(){
  const people=Number($("people-count").value),winners=Number($("winner-count").value);
  if(!Number.isInteger(people)||people<1||people>60||!Number.isInteger(winners)||winners<0||winners>people){
    $("lot-status").textContent="참가자는 1~60명, 당첨자는 0~참가자 수로 입력해 주세요.";return false;
  }
  lotWinners=Array(people).fill(false);shuffled(Array.from({length:people},(_,i)=>i)).slice(0,winners).forEach(i=>lotWinners[i]=true);
  lotOpened=new Set();$("lots").replaceChildren();
  lotWinners.forEach((won,index)=>{
    const button=document.createElement("button");button.className="lot";button.textContent=`제비 ${String(index+1).padStart(2,"0")}`;
    button.addEventListener("click",()=>{
      if(lotOpened.has(index))return;lotOpened.add(index);button.classList.add("open",won?"win":"lose");
      button.textContent=won?"🎉 당첨!":"다음 기회에";button.disabled=true;
      $("lot-status").textContent=`확인한 제비 ${lotOpened.size} / ${lotWinners.length}`;
    });$("lots").append(button);
  });
  $("lot-status").textContent=`제비 ${people}개를 준비했어요. 하나씩 눌러 결과를 확인하세요.`;return true;
}
$("make-lots").addEventListener("click",drawLots);$("lot-again").addEventListener("click",drawLots);
$("lot-reset").addEventListener("click",()=>{lotWinners=[];lotOpened=new Set();$("lots").replaceChildren();$("lot-status").textContent="참가자와 당첨자 수를 정하고 제비를 만들어 주세요."});

let ladderNames=[],ladderOutcomes=[],rungs=[],ladderRows=15,ladderReady=false,ladderBusy=false;
function setupPlayers(){
  if(ladderBusy)return;
  const count=Number($("player-count").value),fields=$("player-fields");
  const currentNames=[...fields.querySelectorAll('[data-name="true"]')].map(input=>input.value);
  const currentOutcomes=[...fields.querySelectorAll('[data-outcome="true"]')].map(input=>input.value);
  const names=currentNames.length?currentNames:ladderNames,outcomes=currentOutcomes.length?currentOutcomes:ladderOutcomes;
  ladderReady=false;ladderBusy=false;$("all-results").replaceChildren();$("ladder-grid").replaceChildren();
  $("ladder-names-buttons").replaceChildren();$("ladder-bottom").replaceChildren();fields.replaceChildren();
  for(let i=0;i<count;i++){
    const row=document.createElement("div");row.className="player-field";
    const name=document.createElement("input");name.maxLength=24;name.placeholder=`참가자 ${i+1}`;name.value=names[i]||`참가자 ${i+1}`;name.dataset.name="true";
    const outcome=document.createElement("input");outcome.maxLength=32;outcome.placeholder=`결과 ${i+1}`;outcome.value=outcomes[i]||`결과 ${i+1}`;outcome.dataset.outcome="true";
    row.append(name,outcome);fields.append(row);
  }
  $("ladder-status").textContent="이름과 결과를 확인하고 사다리를 생성하세요.";
}
function makeLadder(){
  if(ladderBusy)return false;
  ladderNames=[...$("player-fields").querySelectorAll('[data-name="true"]')].map(input=>input.value.trim());
  ladderOutcomes=[...$("player-fields").querySelectorAll('[data-outcome="true"]')].map(input=>input.value.trim());
  if(ladderNames.some((name,i)=>!name||!ladderOutcomes[i])){
    $("ladder-status").textContent="참가자 이름과 결과를 모두 입력해 주세요.";return false;
  }
  ladderRows={easy:8,normal:15,hard:25}[$("ladder-level").value];rungs=[];
  for(let row=0;row<ladderRows;row++){
    const edge=randomInt(ladderNames.length-1);rungs.push({row,edge});
  }
  ladderReady=true;ladderBusy=false;$("all-results").replaceChildren();$("ladder-status").textContent="참가자 이름을 누르면 경로를 따라갑니다.";
  renderLadder();return true;
}
function walk(start){
  let col=start;const points=[],count=ladderNames.length,rows=ladderRows,width=Math.max(560,count*100),height=520,pad=40,step=(width-2*pad)/(count-1),top=24,bottom=height-24,rowH=(bottom-top)/(rows+1);
  const x=i=>pad+i*step;
  points.push([x(col),top]);
  for(let row=0;row<rows;row++){
    const y=top+(row+1)*rowH;points.push([x(col),y]);
    const rung=rungs.find(item=>item.row===row&&(item.edge===col||item.edge+1===col));
    if(rung){col=rung.edge===col?col+1:col-1;points.push([x(col),y])}
  }
  points.push([x(col),bottom]);return {col,points,width,height,pad,step,top,bottom,rows};
}
function renderLadder(){
  const namesBox=$("ladder-names-buttons");namesBox.replaceChildren();
  const width=Math.max(560,ladderNames.length*100),height=520,pad=40,step=(width-2*pad)/(ladderNames.length-1),rows=ladderRows,top=24,bottom=height-24,rowH=(bottom-top)/(rows+1);
  ladderNames.forEach((name,index)=>{const b=document.createElement("button");b.textContent=name;b.addEventListener("click",()=>traceLadder(index));namesBox.append(b)});
  let svg=`<svg class="ladder-svg" viewBox="0 0 ${width} ${height}" role="img" aria-label="사다리 경로">`;
  for(let i=0;i<ladderNames.length;i++){const x=pad+i*step;svg+=`<line x1="${x}" y1="${top}" x2="${x}" y2="${bottom}" stroke="#cbd2e2" stroke-width="3" stroke-linecap="round"/>`}
  rungs.forEach(r=>{const y=top+(r.row+1)*rowH;svg+=`<line x1="${pad+r.edge*step}" y1="${y}" x2="${pad+(r.edge+1)*step}" y2="${y}" stroke="#9ca7bd" stroke-width="4" stroke-linecap="round"/>`});
  svg+="</svg>";$("ladder-grid").innerHTML=svg;
  const bottomLabels=$("ladder-bottom");bottomLabels.replaceChildren();bottomLabels.style.gridTemplateColumns=`repeat(${ladderOutcomes.length},minmax(0,1fr))`;
  ladderOutcomes.forEach(outcome=>{const label=document.createElement("span");label.textContent=outcome;bottomLabels.append(label)});
}
function traceLadder(index){
  if(!ladderReady||ladderBusy)return;ladderBusy=true;$("all-results").replaceChildren();$("ladder-status").textContent=`${ladderNames[index]}의 경로를 따라가는 중…`;
  const route=walk(index),svg=$("ladder-grid").querySelector("svg"),pathData=route.points.map((p,i)=>`${i?"L":"M"}${p[0]} ${p[1]}`).join(" ");
  const path=document.createElementNS("http://www.w3.org/2000/svg","path");path.setAttribute("d",pathData);path.setAttribute("fill","none");path.setAttribute("stroke",colors[index%colors.length]);path.setAttribute("stroke-width","5");path.setAttribute("stroke-linecap","round");path.setAttribute("stroke-linejoin","round");svg.append(path);const pathLength=path.getTotalLength();path.setAttribute("stroke-dasharray",String(pathLength));path.setAttribute("stroke-dashoffset",String(pathLength));
  const dot=document.createElementNS("http://www.w3.org/2000/svg","circle");dot.setAttribute("r","7");dot.setAttribute("fill",colors[index%colors.length]);svg.append(dot);
  const motion=document.createElementNS("http://www.w3.org/2000/svg","animateMotion");motion.setAttribute("dur","2.3s");motion.setAttribute("path",pathData);motion.setAttribute("fill","freeze");dot.append(motion);motion.beginElement();
  requestAnimationFrame(()=>{path.style.transition="stroke-dashoffset 2.3s ease";path.setAttribute("stroke-dashoffset","0")});
  window.setTimeout(()=>{dot.remove();ladderBusy=false;$("ladder-status").textContent=`${ladderNames[index]} → ${ladderOutcomes[route.col]}`;},2400);
}
$("make-ladder").addEventListener("click",makeLadder);
$("ladder-again").addEventListener("click",makeLadder);
$("set-players").addEventListener("click",setupPlayers);
$("ladder-reset").addEventListener("click",()=>{
  if(ladderBusy)return;
  $("player-count").value="4";$("ladder-level").value="normal";ladderNames=[];ladderOutcomes=[];rungs=[];
  $("player-fields").replaceChildren();
  setupPlayers();$("ladder-status").textContent="참가자 이름과 결과를 입력하세요.";
});
$("show-all").addEventListener("click",()=>{
  if(ladderBusy)return;if(!ladderReady){$("ladder-status").textContent="먼저 사다리를 시작해 주세요.";return}
  const results=$("all-results");results.replaceChildren();
  ladderNames.forEach((name,index)=>{
    const route=walk(index),card=document.createElement("div");card.className="result";card.append(document.createTextNode(name));
    const value=document.createElement("b");value.textContent=ladderOutcomes[route.col];card.append(value);results.append(card);
  });
  $("ladder-status").textContent="전체 참가자의 결과입니다.";
});
setupPlayers();
</script>
</body>
</html>
"""

st.components.v1.html(APP, height=1550, scrolling=True)
