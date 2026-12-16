import streamlit as st

st.set_page_config(page_title="랜덤 결정 게임", page_icon="🎲", layout="wide")
st.title("🎲 랜덤 결정 게임 모음")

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
.participant-bar,.history-heading{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:16px 0 8px;color:#59617c}
.participant-list{display:flex;flex-wrap:wrap;gap:8px;min-height:38px}
.participant-chip{padding:7px 12px;border:1px solid #e5e1ff;border-radius:999px;background:#f5f3ff;color:#6255bd}
.participant-chip.selected{background:#6855e8;color:white;border-color:#6855e8}
.draw-box{position:relative;min-height:180px;margin-top:16px;padding:22px;border:7px solid #845631;border-radius:20px;background:linear-gradient(145deg,#c9945d,#a96d3e);box-shadow:inset 0 5px 0 #e0b47f,0 12px 24px #5f47251c}
.draw-box:before{content:"";position:absolute;inset:8px;border:1px solid #f0c58c77;border-radius:10px;pointer-events:none}
.draw-box.shaking{animation:box-shake .12s linear 6}
@keyframes box-shake{0%,100%{transform:translateX(0) rotate(0)}25%{transform:translateX(-7px) rotate(-1deg)}75%{transform:translateX(7px) rotate(1deg)}}
.lot.paper-shuffling{animation:paper-tumble .72s ease-in-out}
@keyframes paper-tumble{0%,100%{transform:translate(0,0) rotate(0)}20%{transform:translate(-22px,-18px) rotate(-14deg)}45%{transform:translate(24px,15px) rotate(16deg)}70%{transform:translate(-12px,20px) rotate(-9deg)}}
.lot.paper-reveal{z-index:2;animation:paper-reveal .48s cubic-bezier(.2,.8,.25,1.25) both}
@keyframes paper-reveal{0%{opacity:.55;transform:translateY(12px) rotateX(75deg) scale(.82)}65%{opacity:1;transform:translateY(-7px) rotateX(-8deg) scale(1.08)}100%{transform:translateY(0) rotateX(0) scale(1)}}
.lots{position:relative;display:grid;grid-template-columns:repeat(auto-fit,minmax(86px,1fr));gap:11px}
.lot{display:flex;min-width:0;min-height:102px;flex-direction:column;align-items:center;justify-content:center;gap:3px;padding:9px 5px;border:1px solid #e4d7b6;border-radius:11px;background:linear-gradient(145deg,#fffdf5,#f7edcf);color:#716044;box-shadow:0 4px 8px #553c241c}
.lot:hover{background:#fff8df;color:#5543c8}
.lot .paper-tag{font-size:.63rem;letter-spacing:.08em;color:#9b8968}
.lot .paper-mark{font-size:1.6rem;line-height:1.1}
.lot .paper-result{font-size:.76rem;font-weight:750}
.lot.open{background:linear-gradient(145deg,#fff,#f3f0ff);color:#5146a8;border-color:#b9aefa}
.lot.win{background:linear-gradient(145deg,#e9fff2,#d9f6e5);color:#187346;border-color:#9cdbb1}
.lot.lose{background:linear-gradient(145deg,#f6f7fa,#e9ebf1);color:#70798c;border-color:#d4d8e2}
.draw-empty{position:relative;padding:26px 8px;text-align:center;color:#fff4df;font-weight:700}
.history-card{margin-top:16px;padding:16px;border:1px solid #ececf5;border-radius:16px;background:#fbfbff}
.history-heading{margin:0 0 8px}
.history-heading h3{margin:0;color:#3d4562}
.history-heading span{font-size:.86rem;color:#838aa0}
.lot-history{display:grid;gap:7px;margin:0;padding:0;list-style:none}
.lot-history li{display:flex;align-items:center;gap:10px;padding:9px 11px;border-radius:11px;background:white;border:1px solid #eceef5;color:#59617c}
.history-number{font-size:.8rem;color:#9298aa;min-width:52px}
.history-name{flex:1;font-weight:700}
.history-win{color:#18804a;font-weight:750}.history-lose{color:#7d8495;font-weight:700}
.dice-tray,.card-tray{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;min-height:110px;margin:18px 0}
.die{display:grid;place-items:center;position:relative;width:82px;height:82px;border:1px solid #dedcf1;border-radius:20px;background:linear-gradient(145deg,#fff,#eeedff);color:#5146d8;box-shadow:0 9px 18px #3b35701c;font-size:1.75rem;font-weight:850}
.die.rolling{animation:dice-roll .18s ease-in-out infinite alternate}
@keyframes dice-roll{from{transform:translateY(-5px) rotate(-8deg)}to{transform:translateY(5px) rotate(8deg)}}
.game-result{text-align:center;min-height:34px;margin:10px;color:#5547c8;font-size:1.12rem;font-weight:800}
.playing-card{display:flex;flex-direction:column;justify-content:space-between;width:88px;height:124px;padding:10px;border:1px solid #e3e5ee;border-radius:13px;background:linear-gradient(145deg,#fff,#f8f8fc);box-shadow:0 7px 15px #30365018;animation:card-deal .35s ease-out both}
.playing-card.red{color:#d8465c}.playing-card.black{color:#333a53}
.playing-card .card-rank{font-size:1.25rem;font-weight:850}.playing-card .card-suit{align-self:center;font-size:2rem}
@keyframes card-deal{from{opacity:0;transform:translateY(18px) rotate(8deg) scale(.88)}to{opacity:1;transform:translateY(0) rotate(0) scale(1)}}
.tournament-options{width:100%;margin:8px 0 12px}
.tournament-board{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;margin-top:16px}
.match-card{padding:14px;border:1px solid #e9eaf4;border-radius:15px;background:#fbfbff}
.match-title{margin:0 0 9px;color:#8a8fa2;font-size:.78rem;font-weight:800}
.match-choice{display:block;width:100%;margin-top:7px;text-align:left;background:white;border:1px solid #e7e8f1}
.match-choice.chosen{background:#eeeaff;color:#5543c8;border-color:#aaa0f3}
.champion{padding:20px;border-radius:16px;background:linear-gradient(130deg,#fff5d9,#ffe8b5);color:#895c10;text-align:center;font-size:1.3rem;font-weight:850}
.coffee-names{width:100%;max-width:560px;min-height:160px}
.coffee-result{min-height:92px;display:grid;place-items:center;margin:18px 0;padding:16px;border:1px dashed #d9d4f5;border-radius:18px;background:linear-gradient(120deg,#f8f6ff,#f0fbf8);color:#5748cc;font-size:1.4rem;font-weight:850}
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
<header class="hero"><div class="hero-copy"><span class="hero-label">TODAY'S MINI GAMES</span><h2>오늘의 결정을 랜덤하게!</h2><p>모임에서 바로 쓰는 일곱 가지 랜덤 도구</p></div><span class="hero-icon" aria-hidden="true">🎲</span></header>
<nav class="tabs" aria-label="게임 선택">
<button class="tab active" data-tab="roulette">🎯 룰렛</button>
<button class="tab" data-tab="draw">🎟️ 제비뽑기</button>
<button class="tab" data-tab="ladder">🪜 사다리타기</button>
<button class="tab" data-tab="dice">🎲 주사위</button>
<button class="tab" data-tab="cards">🂠 카드 뽑기</button>
<button class="tab" data-tab="lunch">🍽️ 점심 토너먼트</button>
<button class="tab" data-tab="coffee">☕ 커피 내기</button>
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
<div class="card"><h2>제비뽑기</h2><p class="muted">참가자 이름을 등록하고, 제비를 흔들어 한 장씩 뽑아보세요.</p>
<div class="row"><input id="player-name" type="text" maxlength="24" placeholder="참가자 이름 입력"><button id="add-player">참가자 추가</button><button class="danger" id="remove-player" disabled>선택 삭제</button></div>
<div class="participant-bar"><strong id="participant-count">참가자 0명</strong><span id="participant-help">삭제할 이름을 선택하세요</span></div><div class="participant-list" id="participants"></div>
<div class="row" style="margin-top:14px"><label>당첨 인원 <input id="winner-count" type="number" min="1" max="60" value="2" style="width:82px"></label><button class="primary" id="make-lots">제비 만들기</button><button id="shake-box" disabled>상자 흔들기</button></div>
<p class="status" id="lot-status" aria-live="polite">참가자를 추가한 뒤 제비를 만들어 주세요.</p>
<div class="draw-box" id="draw-box"><div class="lots" id="lots"></div><div class="draw-empty" id="draw-empty">🎟️ 제비 상자를 준비해 주세요</div></div>
<div class="history-card"><div class="history-heading"><h3>뽑기 결과</h3><span id="draw-progress">아직 뽑은 제비가 없습니다</span></div><ol class="lot-history" id="lot-history"></ol></div>
<div class="actions"><button id="lot-again" disabled>다시 뽑기</button><button class="danger" id="lot-reset">초기화</button></div>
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
<section class="panel" id="dice">
<div class="card"><h2>주사위</h2><p class="muted">주사위 개수와 면 수를 정하고 공정하게 굴려보세요.</p>
<div class="row"><label>개수 <select id="dice-count"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>8</option><option>10</option></select></label>
<label>면 수 <select id="dice-sides"><option>4</option><option selected>6</option><option>8</option><option>10</option><option>12</option><option>20</option><option>100</option></select></label>
<button class="primary" id="dice-roll">굴리기</button><button id="dice-again">다시 굴리기</button><button class="danger" id="dice-reset">초기화</button></div>
<div class="dice-tray" id="dice-tray"></div><div class="game-result" id="dice-total" aria-live="polite">🎲 주사위를 굴려보세요</div><p class="status" id="dice-status"></p>
</div></section>
<section class="panel" id="cards">
<div class="card"><h2>카드 뽑기</h2><p class="muted">조커 없는 52장 카드 덱에서 중복 없이 뽑습니다.</p>
<div class="row"><label>한 번에 <select id="card-count"><option selected>1</option><option>2</option><option>3</option><option>5</option></select>장</label>
<span class="status" id="deck-left">남은 카드 52장</span><button class="primary" id="draw-cards">카드 뽑기</button><button class="danger" id="cards-reset">덱 섞기</button></div>
<div class="card-tray" id="card-tray"></div><p class="status" id="card-status">카드를 뽑으면 여기에 공개됩니다.</p>
</div></section>
<section class="panel" id="lunch">
<div class="card"><h2>점심 메뉴 토너먼트</h2><p class="muted">2·4·8·16개 메뉴로 대결하고, 각 대진에서 더 먹고 싶은 메뉴를 선택하세요.</p>
<textarea class="tournament-options" id="lunch-options" rows="8">김치찌개
돈까스
제육볶음
비빔밥
마라탕
초밥
햄버거
파스타
칼국수
삼겹살
부대찌개
쌀국수
떡볶이
냉면
치킨
피자</textarea>
<div class="actions"><button class="primary" id="lunch-start">토너먼트 시작</button><button id="lunch-next" disabled>다음 라운드</button><button class="danger" id="lunch-reset">초기화</button></div>
<p class="status" id="lunch-status" aria-live="polite">메뉴를 입력하고 토너먼트를 시작하세요.</p><div id="lunch-board"></div>
</div></section>
<section class="panel" id="coffee">
<div class="card"><h2>커피 내기</h2><p class="muted">이름을 한 줄에 하나씩 적으면 한 명을 무작위로 뽑습니다.</p>
<textarea class="coffee-names" id="coffee-names" rows="5">민수
지수
현우
수빈</textarea>
<div class="actions"><button class="primary" id="coffee-pick">커피 살 사람 뽑기</button><button class="danger" id="coffee-reset">초기화</button></div>
<div class="coffee-result" id="coffee-result">☕ 누가 커피를 살까요?</div><p class="status" id="coffee-status" aria-live="polite">참가자를 입력한 뒤 뽑아보세요.</p>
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

let players=[],selectedPlayer="",lotEntries=[],lotOpened=new Set(),lotStarted=false,lotShaking=false,lotTarget=0;
function updateLotControls(){
  const canEdit=!lotStarted&&!lotShaking;
  $("player-name").disabled=!canEdit;$("add-player").disabled=!canEdit;
  $("remove-player").disabled=!canEdit||!selectedPlayer;$("winner-count").disabled=lotStarted||lotShaking;
  $("make-lots").disabled=lotStarted||lotShaking;$("shake-box").disabled=!lotStarted||lotShaking||lotOpened.size===lotEntries.length;
  $("lot-again").disabled=!lotStarted||lotShaking;$("lot-reset").disabled=lotShaking;
}
function renderPlayers(){
  const list=$("participants");list.replaceChildren();
  players.forEach(name=>{
    const chip=document.createElement("button");chip.className="participant-chip"+(selectedPlayer===name?" selected":"");
    chip.textContent=name;chip.setAttribute("aria-pressed",String(selectedPlayer===name));chip.disabled=lotStarted||lotShaking;
    chip.addEventListener("click",()=>{selectedPlayer=selectedPlayer===name?"":name;renderPlayers();updateLotControls()});
    list.append(chip);
  });
  updateParticipantCount();
  $("participant-help").textContent=lotStarted?"명단을 바꾸려면 초기화해 주세요.":"삭제할 이름을 선택하세요.";
  updateLotControls();
}
function updateParticipantCount(){
  const remaining=lotStarted?lotEntries.length-lotOpened.size:0;
  $("participant-count").textContent=`참가자: ${players.length}명 · 남은 제비: ${remaining}개 · 뽑은 제비: ${lotOpened.size}개`;
}
function addPlayer(){
  if(lotStarted||lotShaking)return;
  const input=$("player-name"),name=input.value.trim();
  if(!name)return;
  if(players.includes(name)){$("lot-status").textContent="이미 등록된 이름입니다.";return}
  if(players.length>=60){$("lot-status").textContent="참가자는 최대 60명까지 등록할 수 있어요.";return}
  players.push(name);selectedPlayer="";input.value="";$("lot-status").textContent=`${name} 참가자를 추가했어요.`;
  renderPlayers();input.focus();
}
function drawLots(){
  if(lotShaking)return false;
  const winners=Number($("winner-count").value);
  if(players.length<2){$("lot-status").textContent="참가자를 2명 이상 등록해 주세요.";return false}
  if(!Number.isInteger(winners)||winners<1||winners>players.length){
    $("lot-status").textContent=`당첨 인원은 1~${players.length}명으로 입력해 주세요.`;return false;
  }
  lotTarget=winners;lotEntries=shuffled(players.map(name=>({name,won:false})));
  shuffled(lotEntries.map((_,index)=>index)).slice(0,lotTarget).forEach(index=>lotEntries[index].won=true);
  lotOpened=new Set();lotStarted=true;$("lot-history").replaceChildren();$("draw-empty").hidden=true;
  $("draw-progress").textContent=`뽑은 0 / ${lotEntries.length} · 당첨 0 / ${lotTarget}`;
  $("lot-status").textContent=`제비 ${lotEntries.length}개를 준비했어요. 상자를 흔든 뒤 원하는 제비를 눌러보세요.`;
  renderLots();renderPlayers();updateLotControls();return true;
}
function renderLots(){
  const box=$("lots");box.replaceChildren();
  lotEntries.forEach((entry,index)=>{
    const button=document.createElement("button"),opened=lotOpened.has(index);
    button.className="lot"+(opened?` open ${entry.won?"win":"lose"}`:"");
    const tag=document.createElement("span");tag.className="paper-tag";tag.textContent=`제비 ${String(index+1).padStart(2,"0")}`;
    const mark=document.createElement("strong");mark.className="paper-mark";mark.textContent=opened?entry.name:"?";
    const result=document.createElement("span");result.className="paper-result";result.textContent=opened?(entry.won?"🎉 당첨":"꽝"):"열어보기";
    button.append(tag,mark,result);button.disabled=opened||lotShaking;
    if(!opened)button.addEventListener("click",()=>revealLot(index));
    box.append(button);
  });
}
function animatePapers(){
  if(window.matchMedia("(prefers-reduced-motion: reduce)").matches)return;
  [...$("lots").querySelectorAll(".lot:not(.open)")].forEach(paper=>{
    if(typeof paper.animate!=="function"){paper.classList.add("paper-shuffling");return}
    const frames=[{transform:"translate(0,0) rotate(0) scale(1)"}];
    for(let i=0;i<5;i++){
      const x=randomInt(81)-40,y=randomInt(61)-30,angle=randomInt(61)-30;
      frames.push({transform:`translate(${x}px,${y}px) rotate(${angle}deg) scale(1.04)`});
    }
    frames.push({transform:"translate(0,0) rotate(0) scale(1)"});
    paper.animate(frames,{duration:720,easing:"ease-in-out"});
  });
}
function revealLot(index){
  if(!lotStarted||lotShaking||lotOpened.has(index))return;
  const entry=lotEntries[index];lotOpened.add(index);
  const row=document.createElement("li"),number=document.createElement("span"),name=document.createElement("span"),result=document.createElement("span");
  number.className="history-number";number.textContent=`${lotOpened.size}번째`;
  name.className="history-name";name.textContent=entry.name;
  result.className=entry.won?"history-win":"history-lose";result.textContent=entry.won?"🎉 당첨":"꽝";
  row.append(number,name,result);$("lot-history").append(row);
  updateParticipantCount();
  renderLots();
  const revealed=$("lots").children[index];revealed.classList.add("paper-reveal");
  const wonCount=lotEntries.filter((ticket,i)=>ticket.won&&lotOpened.has(i)).length;
  $("draw-progress").textContent=`뽑은 ${lotOpened.size} / ${lotEntries.length} · 당첨 ${wonCount} / ${lotTarget}`;
  $("lot-status").textContent=lotOpened.size===lotEntries.length?"모든 제비를 확인했어요!":`${entry.name}: ${entry.won?"당첨!":"꽝"} · 남은 제비 ${lotEntries.length-lotOpened.size}개`;
  updateLotControls();
}
function shakeBox(){
  if(!lotStarted||lotShaking||lotOpened.size===lotEntries.length)return;
  lotShaking=true;$("lot-status").textContent="상자를 흔들어 제비를 섞는 중…";updateLotControls();renderLots();
  const box=$("draw-box");box.classList.remove("shaking");void box.offsetWidth;box.classList.add("shaking");
  animatePapers();
  window.setTimeout(()=>{
    const slots=[],pending=[];
    lotEntries.forEach((entry,index)=>{if(!lotOpened.has(index)){slots.push(index);pending.push(entry)}});
    const mixed=shuffled(pending);slots.forEach((slot,index)=>lotEntries[slot]=mixed[index]);
    box.classList.remove("shaking");lotShaking=false;renderLots();updateLotControls();
    $("lot-status").textContent="제비를 섞었어요. 원하는 제비를 선택하세요.";
  },720);
}
$("add-player").addEventListener("click",addPlayer);
$("player-name").addEventListener("keydown",event=>{if(event.key==="Enter")addPlayer()});
$("remove-player").addEventListener("click",()=>{
  if(!selectedPlayer||lotStarted||lotShaking)return;
  players=players.filter(name=>name!==selectedPlayer);selectedPlayer="";$("lot-status").textContent="선택한 참가자를 삭제했어요.";renderPlayers();
});
$("make-lots").addEventListener("click",drawLots);$("lot-again").addEventListener("click",drawLots);
$("shake-box").addEventListener("click",shakeBox);
$("lot-reset").addEventListener("click",()=>{
  if(lotShaking)return;
  players=[];selectedPlayer="";lotEntries=[];lotOpened=new Set();lotStarted=false;lotTarget=0;
  $("player-name").value="";$("winner-count").value="2";$("lots").replaceChildren();$("lot-history").replaceChildren();
  $("draw-empty").hidden=false;$("draw-progress").textContent="아직 뽑은 제비가 없습니다";
  $("lot-status").textContent="참가자를 추가한 뒤 제비를 만들어 주세요.";renderPlayers();
});
renderPlayers();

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

let diceBusy=false,diceTimer=null;
function renderDice(values,rolling,sides){
  const tray=$("dice-tray");tray.replaceChildren();
  values.forEach(value=>{
    const die=document.createElement("div");die.className="die"+(rolling?" rolling":"");die.setAttribute("aria-label",`주사위 ${value}`);
    const face=document.createElement("strong");face.textContent=rolling?"🎲":String(value);
    const type=document.createElement("small");type.textContent=`D${sides}`;die.append(face,type);tray.append(die);
  });
}
function setDiceBusy(busy){
  diceBusy=busy;$("dice-count").disabled=busy;$("dice-sides").disabled=busy;
  $("dice-roll").disabled=busy;$("dice-again").disabled=busy;$("dice-reset").disabled=busy;
}
function rollDice(){
  if(diceBusy)return;
  const count=Number($("dice-count").value),sides=Number($("dice-sides").value);
  if(!Number.isInteger(count)||count<1||count>10||!Number.isInteger(sides)||sides<2)return;
  setDiceBusy(true);$("dice-total").textContent="주사위를 굴리는 중…";
  let ticks=0;
  diceTimer=window.setInterval(()=>{
    ticks++;
    renderDice(Array.from({length:count},()=>randomInt(sides)+1),true,sides);
    if(ticks>=10){
      window.clearInterval(diceTimer);diceTimer=null;
      const values=Array.from({length:count},()=>randomInt(sides)+1);
      renderDice(values,false,sides);$("dice-total").textContent=`합계 ${values.reduce((sum,value)=>sum+value,0)}`;
      $("dice-status").textContent=`${count}개의 D${sides} 주사위를 굴렸어요.`;setDiceBusy(false);
    }
  },75);
}
$("dice-roll").addEventListener("click",rollDice);$("dice-again").addEventListener("click",rollDice);
$("dice-reset").addEventListener("click",()=>{
  if(diceBusy)return;$("dice-tray").replaceChildren();$("dice-total").textContent="🎲 주사위를 굴려보세요";$("dice-status").textContent="";
});

const cardSuits=[{symbol:"♠",color:"black"},{symbol:"♥",color:"red"},{symbol:"♦",color:"red"},{symbol:"♣",color:"black"}];
const cardRanks=["A","2","3","4","5","6","7","8","9","10","J","Q","K"];
let cardDeck=[],drawnCards=[];
function resetDeck(){
  cardDeck=shuffled(cardSuits.flatMap(suit=>cardRanks.map(rank=>({rank:rank,suit:suit.symbol,color:suit.color}))));
  drawnCards=[];$("card-tray").replaceChildren();$("deck-left").textContent="남은 카드 52장";$("card-status").textContent="새 덱을 섞었어요. 카드를 뽑아보세요.";
}
function renderCards(){
  const tray=$("card-tray");tray.replaceChildren();
  drawnCards.forEach(card=>{
    const face=document.createElement("div");face.className=`playing-card ${card.color}`;
    const rank=document.createElement("span");rank.className="card-rank";rank.textContent=card.rank;
    const suit=document.createElement("span");suit.className="card-suit";suit.textContent=card.suit;
    face.append(rank,suit);tray.append(face);
  });
  $("deck-left").textContent=`남은 카드 ${cardDeck.length}장`;
}
function drawCards(){
  const count=Number($("card-count").value);
  if(!Number.isInteger(count)||count<1||count>cardDeck.length){$("card-status").textContent="덱에 남은 카드 수만큼 선택해 주세요.";return}
  const pulled=Array.from({length:count},()=>cardDeck.pop());drawnCards.push(...pulled);renderCards();
  $("card-status").textContent=`${pulled.map(card=>card.rank+card.suit).join(", ")} 카드를 뽑았습니다.`;
}
$("draw-cards").addEventListener("click",drawCards);$("cards-reset").addEventListener("click",resetDeck);
resetDeck();

let lunchMatches=[],lunchChampion="",lunchReady=false;
function renderLunchTournament(){
  const board=$("lunch-board");board.replaceChildren();
  if(lunchChampion){
    const result=document.createElement("div");result.className="champion";result.textContent=`🏆 오늘의 점심 메뉴: ${lunchChampion}`;
    board.append(result);$("lunch-status").textContent="토너먼트 우승 메뉴가 결정됐어요!";$("lunch-next").disabled=true;return;
  }
  if(!lunchReady){$("lunch-next").disabled=true;return}
  const label={16:"16강",8:"8강",4:"준결승",2:"결승"}[lunchMatches.length]||"메뉴 대결";
  const wins=lunchMatches.filter(match=>match.winner).length;
  $("lunch-status").textContent=`${label}: ${wins} / ${lunchMatches.length} 경기 선택 완료`;
  lunchMatches.forEach((match,index)=>{
    const card=document.createElement("div");card.className="match-card";
    const heading=document.createElement("p");heading.className="match-title";heading.textContent=`${label} · ${index+1}번 대결`;card.append(heading);
    ["left","right"].forEach(side=>{
      const choice=document.createElement("button");choice.className="match-choice"+(match.winner===side?" chosen":"");
      choice.textContent=match[side];choice.disabled=Boolean(match.winner);
      choice.addEventListener("click",()=>{if(match.winner)return;match.winner=side;renderLunchTournament()});
      card.append(choice);
    });
    board.append(card);
  });
  const complete=lunchMatches.every(match=>match.winner);
  $("lunch-next").disabled=!complete;$("lunch-next").textContent=lunchMatches.length===1?"우승 메뉴 발표":"다음 라운드";
}
function startLunchTournament(){
  const entries=$("lunch-options").value.split(/\r?\n/).map(item=>item.trim()).filter(Boolean);
  if(![2,4,8,16].includes(entries.length)){
    $("lunch-status").textContent="메뉴를 2, 4, 8 또는 16개 입력해 주세요.";return;
  }
  const draw=shuffled(entries);lunchMatches=[];
  for(let i=0;i<draw.length;i+=2)lunchMatches.push({left:draw[i],right:draw[i+1],winner:null});
  lunchChampion="";lunchReady=true;renderLunchTournament();
}
function nextLunchRound(){
  if(!lunchReady||lunchMatches.some(match=>!match.winner))return;
  const winners=lunchMatches.map(match=>match[match.winner]);
  if(winners.length===1){lunchChampion=winners[0];renderLunchTournament();return}
  lunchMatches=[];
  for(let i=0;i<winners.length;i+=2)lunchMatches.push({left:winners[i],right:winners[i+1],winner:null});
  renderLunchTournament();
}
$("lunch-start").addEventListener("click",startLunchTournament);
$("lunch-next").addEventListener("click",nextLunchRound);
$("lunch-reset").addEventListener("click",()=>{
  lunchMatches=[];lunchChampion="";lunchReady=false;$("lunch-board").replaceChildren();
  $("lunch-status").textContent="메뉴를 입력하고 토너먼트를 시작하세요.";$("lunch-next").disabled=true;$("lunch-next").textContent="다음 라운드";
});

let coffeeTimer=null,coffeeBusy=false;
function pickCoffeeBuyer(){
  if(coffeeBusy)return;
  const names=$("coffee-names").value.split(/\r?\n/).map(name=>name.trim()).filter(Boolean);
  if(names.length<2){$("coffee-status").textContent="이름을 2명 이상 입력해 주세요.";return}
  coffeeBusy=true;$("coffee-pick").disabled=true;$("coffee-names").disabled=true;$("coffee-reset").disabled=true;
  $("coffee-status").textContent="공정하게 추첨 중…";
  const winner=names[randomInt(names.length)];let ticks=0;
  coffeeTimer=window.setInterval(()=>{
    $("coffee-result").textContent=`☕ ${names[randomInt(names.length)]}`;
    if(++ticks>=12){
      window.clearInterval(coffeeTimer);coffeeTimer=null;coffeeBusy=false;
      $("coffee-result").textContent=`☕ ${winner} 님 당첨!`; $("coffee-status").textContent="이번 커피는 이 분이 쏩니다.";
      $("coffee-pick").disabled=false;$("coffee-names").disabled=false;$("coffee-reset").disabled=false;
    }
  },80);
}
$("coffee-pick").addEventListener("click",pickCoffeeBuyer);
$("coffee-reset").addEventListener("click",()=>{
  if(coffeeBusy)return;$("coffee-result").textContent="☕ 누가 커피를 살까요?";$("coffee-status").textContent="참가자를 입력한 뒤 뽑아보세요.";
});
</script>
</body>
</html>
"""

st.components.v1.html(APP, height=1550, scrolling=True)
