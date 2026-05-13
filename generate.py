#!/usr/bin/env python3
"""Generate the complete Gomoku v5.0 HTML file with AI v5.0 engine."""

import os

OUTPUT_PATH = r"C:\Users\Administrator\WorkBuddy\2026-05-13-task-1\index.html"

html_content = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>五子棋 · Gomoku v5.0</title>
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--bg0:#0d0d14;--bg1:#141422;--glass:rgba(255,255,255,0.04);--glass-border:rgba(255,255,255,0.10);--gold:#c8a84b;--gold-l:#e8c96a;--gold-d:#8a6e28;--red:#e05555;--green:#4ecb71;--blue:#4a9eff;--text:#e8e8f0;--text2:#9090a8;--r:12px}
html{height:100%}
body{min-height:100vh;background:var(--bg0);background-image:radial-gradient(ellipse 80% 60% at 20% 10%,rgba(60,40,120,0.35) 0%,transparent 60%),radial-gradient(ellipse 60% 50% at 80% 90%,rgba(30,80,160,0.25) 0%,transparent 60%);display:flex;flex-direction:column;align-items:center;color:var(--text);font-family:'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif;padding:20px 12px 40px;overflow-x:hidden}
.game-title{display:flex;align-items:center;gap:12px;margin-bottom:20px;user-select:none}
.game-title h1{font-size:1.9rem;font-weight:800;letter-spacing:8px;background:linear-gradient(135deg,var(--gold-l) 0%,var(--gold) 50%,var(--gold-d) 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.game-title .title-icon{font-size:1.6rem;filter:drop-shadow(0 0 8px rgba(200,168,75,0.6))}
.main-layout{display:flex;gap:20px;align-items:flex-start;width:100%;max-width:920px}
.side-panel{width:220px;flex-shrink:0;display:flex;flex-direction:column;gap:14px}
.panel-card{background:var(--glass);border:1px solid var(--glass-border);border-radius:var(--r);padding:16px 14px;backdrop-filter:blur(12px);box-shadow:0 4px 24px rgba(0,0,0,0.4)}
.panel-card h3{font-size:0.72rem;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:var(--text2);margin-bottom:12px}
.ctrl-item{display:flex;flex-direction:column;gap:5px;margin-bottom:10px}
.ctrl-item:last-child{margin-bottom:0}
.ctrl-item label{font-size:0.8rem;color:var(--text2)}
select{width:100%;background:rgba(255,255,255,0.06);border:1px solid var(--glass-border);border-radius:8px;color:var(--text);padding:7px 10px;font-size:0.85rem;cursor:pointer;outline:none;transition:border-color .2s;appearance:none;-webkit-appearance:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8' viewBox='0 0 12 8'%3E%3Cpath d='M1 1l5 5 5-5' stroke='%239090a8' stroke-width='1.5' fill='none' stroke-linecap='round'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 10px center;padding-right:28px}
select:focus{border-color:var(--gold)}
select option{background:#1c1c30;color:#e8e8f0}
.btn{width:100%;padding:9px 0;border:none;border-radius:8px;font-size:0.88rem;font-weight:600;cursor:pointer;transition:all .18s;letter-spacing:.5px}
.btn-primary{background:linear-gradient(135deg,#c8a84b,#e8c050);color:#0d0d14;box-shadow:0 4px 18px rgba(200,168,75,0.35)}
.btn-primary:hover{transform:translateY(-1px);box-shadow:0 6px 24px rgba(200,168,75,0.5)}
.btn-primary:active{transform:translateY(0)}
.btn-secondary{background:rgba(255,255,255,0.07);border:1px solid var(--glass-border);color:var(--text2)}
.btn-secondary:hover{background:rgba(255,255,255,0.12);color:var(--text)}
.score-pair{display:flex;gap:8px}
.score-item{flex:1;background:rgba(255,255,255,0.04);border:1px solid var(--glass-border);border-radius:10px;padding:10px 6px;text-align:center}
.score-item .sc-label{font-size:0.7rem;color:var(--text2);margin-bottom:4px}
.score-item .sc-num{font-size:1.8rem;font-weight:800;color:var(--gold-l)}
.score-item.active-turn{border-color:var(--gold);box-shadow:0 0 0 1px var(--gold-d),0 0 16px rgba(200,168,75,0.2)}
.turn-card{display:flex;align-items:center;gap:10px;padding:10px 14px;background:rgba(255,255,255,0.04);border:1px solid var(--glass-border);border-radius:10px}
.turn-stone{width:24px;height:24px;border-radius:50%;flex-shrink:0}
.turn-stone.black{background:radial-gradient(circle at 38% 35%,#6a6a6a,#111 70%);box-shadow:inset 0 -2px 4px rgba(0,0,0,0.5),0 2px 6px rgba(0,0,0,0.5)}
.turn-stone.white{background:radial-gradient(circle at 38% 35%,#fff,#ccc 70%);box-shadow:inset 0 -2px 4px rgba(0,0,0,0.2),0 2px 6px rgba(0,0,0,0.4);border:1px solid #999}
.turn-info{flex:1}
.turn-name{font-size:0.9rem;font-weight:700;color:var(--text)}
.turn-sub{font-size:0.72rem;color:var(--text2)}
.think-row{display:flex;align-items:center;gap:8px;height:28px}
.think-dots{display:none;gap:4px;align-items:center}
.think-dots span{width:6px;height:6px;border-radius:50%;background:var(--gold);animation:dotBounce 1.1s ease-in-out infinite}
.think-dots span:nth-child(2){animation-delay:.18s}
.think-dots span:nth-child(3){animation-delay:.36s}
@keyframes dotBounce{0%,80%,100%{transform:scale(.7);opacity:.5}40%{transform:scale(1.1);opacity:1}}
.think-dots.show{display:flex}
.think-text{font-size:0.78rem;color:var(--gold);font-weight:600;display:none}
.think-text.show{display:block;animation:fadeInOut 1.4s ease-in-out infinite}
@keyframes fadeInOut{0%,100%{opacity:.6}50%{opacity:1}}
.hist-list{max-height:110px;overflow-y:auto;font-size:0.75rem;line-height:1.6;color:var(--text2);scrollbar-width:thin;scrollbar-color:rgba(255,255,255,0.1) transparent}
.hist-list::-webkit-scrollbar{width:4px}
.hist-list::-webkit-scrollbar-thumb{background:rgba(255,255,255,0.12);border-radius:2px}
.hm{display:inline-block;margin:1px 2px}
.hm.b{color:var(--text);font-weight:600}
.hm.w{color:var(--text2)}
.board-section{flex:1;display:flex;flex-direction:column;align-items:center}
.board-wrap{position:relative;border-radius:10px;box-shadow:0 0 0 1px rgba(200,168,75,0.25),0 0 0 6px rgba(120,80,10,0.6),0 16px 60px rgba(0,0,0,0.7);overflow:visible}
canvas#board{display:block;border-radius:6px;cursor:crosshair}
.overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,0.72);z-index:200;align-items:center;justify-content:center;backdrop-filter:blur(6px)}
.overlay.show{display:flex}
.win-box{background:linear-gradient(145deg,#1c1c2e,#14142a);border:1px solid rgba(200,168,75,0.3);border-radius:20px;padding:44px 56px;text-align:center;box-shadow:0 0 0 1px rgba(200,168,75,0.12),0 32px 80px rgba(0,0,0,0.8);animation:popIn .35s cubic-bezier(.34,1.56,.64,1);max-width:360px;width:90%}
@keyframes popIn{from{transform:scale(.6);opacity:0}to{transform:scale(1);opacity:1}}
.win-icon{font-size:3.8rem;margin-bottom:10px;display:block}
.win-box h2{font-size:1.9rem;font-weight:800;margin-bottom:8px;color:var(--text)}
.win-box .win-detail{color:var(--text2);font-size:0.9rem;margin-bottom:28px}
.win-actions{display:flex;gap:12px;justify-content:center}
.win-actions .btn{width:120px;padding:11px 0}
.confetti-container{position:fixed;inset:0;pointer-events:none;z-index:199;overflow:hidden}
.confetti-piece{position:absolute;top:-20px;width:8px;height:8px;opacity:0;animation:confettiFall linear forwards}
@keyframes confettiFall{0%{transform:translateY(0) rotate(0deg);opacity:1}100%{transform:translateY(110vh) rotate(720deg);opacity:0}}
@media(max-width:700px){.main-layout{flex-direction:column;align-items:center}.side-panel{width:100%;max-width:480px;flex-direction:row;flex-wrap:wrap}.panel-card{flex:1;min-width:200px}}
</style>
</head>
<body>
<div class="game-title"><span class="title-icon">&#9823;</span><h1>五 子 棋</h1><span class="title-icon">&#9823;</span></div>
<div class="main-layout">
<div class="side-panel">
<div class="panel-card"><h3>游戏设置</h3>
<div class="ctrl-item"><label>对战模式</label><select id="modeSelect"><option value="pvp">&#128101; 人 vs 人</option><option value="pva" selected>&#129489; 人 vs AI</option><option value="ava">&#129302; AI vs AI</option></select></div>
<div class="ctrl-item" id="diffWrap"><label>AI 难度</label><select id="diffSelect"><option value="1">&#128032; 入门</option><option value="2">&#127793; 初级</option><option value="3">&#9889; 中级</option><option value="4">&#128293; 高级</option><option value="5" selected>&#128128; 大师</option></select></div>
<div class="ctrl-item" id="pColorWrap"><label>执子颜色</label><select id="pColorSelect"><option value="black">&#9899; 黑棋（先手）</option><option value="white">&#9898; 白棋（后手）</option></select></div>
<button class="btn btn-primary" id="btnStart" style="margin-top:4px">&#9654; 开始游戏</button>
<button class="btn btn-secondary" id="btnUndo" style="margin-top:8px">&#8617; 悔棋</button>
</div>
<div class="panel-card"><h3>当前状态</h3>
<div class="turn-card"><div class="turn-stone black" id="turnStone"></div><div class="turn-info"><div class="turn-name" id="turnName">黑棋落子</div><div class="turn-sub" id="turnSub">第 1 手</div></div></div>
<div class="think-row" style="margin-top:10px;padding-left:4px"><div class="think-dots" id="thinkDots"><span></span><span></span><span></span></div><div class="think-text" id="thinkText">AI 思考中&#8230;</div></div></div>
<div class="panel-card"><h3>比分</h3><div class="score-pair"><div class="score-item" id="sc0"><div class="sc-label" id="scName0">&#9899; 黑棋</div><div class="sc-num" id="scVal0">0</div></div><div class="score-item" id="sc1"><div class="sc-label" id="scName1">&#9898; 白棋</div><div class="sc-num" id="scVal1">0</div></div></div></div>
<div class="panel-card"><h3>落子记录</h3><div class="hist-list" id="histList"></div></div>
</div>
<div class="board-section"><div class="board-wrap"><canvas id="board"></canvas></div></div>
</div>
<div class="overlay" id="overlay"><div class="win-box"><span class="win-icon" id="winIcon">&#127942;</span><h2 id="winTitle">黑棋获胜！</h2><p class="win-detail">共落子 <strong id="winMoves">0</strong> 步</p><div class="win-actions"><button class="btn btn-primary" id="btnReplay">再来一局</button><button class="btn btn-secondary" id="btnClose">关闭</button></div></div></div>
<div class="confetti-container" id="confettiBox"></div>
<script>
'use strict';
/* ── constants ─────────────────────────────────────────────── */
const N=15,EMPTY=0,BLACK=1,WHITE=2;
const D4=[[0,1],[1,0],[1,1],[1,-1]];

/* ── DOM refs ──────────────────────────────────────────────── */
const cvs=document.getElementById('board'),ctx=cvs.getContext('2d');
const $=id=>document.getElementById(id);
const modeEl=$('modeSelect'),diffEl=$('diffSelect'),pColEl=$('pColorSelect'),
      btnStart=$('btnStart'),btnUndo=$('btnUndo');
const turnStone=$('turnStone'),turnName=$('turnName'),turnSub=$('turnSub'),
      thinkDots=$('thinkDots'),thinkText=$('thinkText');
const scName0=$('scName0'),scName1=$('scName1'),
      scVal0=$('scVal0'),scVal1=$('scVal1'),
      sc0El=$('sc0'),sc1El=$('sc1'),histList=$('histList');
const overlay=$('overlay'),winIcon=$('winIcon'),winTitle=$('winTitle'),
      winMovesEl=$('winMoves'),diffWrap=$('diffWrap'),pColWrap=$('pColorWrap'),
      confettiBox=$('confettiBox');

/* ── board sizing ──────────────────────────────────────────── */
let CELL,PAD,BPX;
function calcSize(){
  const vw=window.innerWidth>700?Math.min(window.innerWidth-280,620):Math.min(window.innerWidth-24,560);
  const vh=window.innerHeight-100,avail=Math.min(vw,vh,580);
  BPX=Math.max(300,avail);
  CELL=Math.floor((BPX-6)/(N-1));
  PAD=Math.ceil((BPX-CELL*(N-1))/2);
  BPX=CELL*(N-1)+PAD*2;
  cvs.width=cvs.height=BPX;
  cvs.style.width=cvs.style.height=BPX+'px';
}
calcSize();
window.addEventListener('resize',()=>{calcSize();drawBoard();});

/* ── game state ────────────────────────────────────────────── */
let board,history,curP,gameOver,scores,lastMv,winLine,aiRunning,aiTimer,mode,playerColor,diff;
scores=[0,0];

function initGame(){
  clearTimeout(aiTimer);
  board=Array.from({length:N},()=>new Int8Array(N));
  history=[];curP=BLACK;gameOver=false;lastMv=null;winLine=[];aiRunning=false;
  thinkOff();histList.innerHTML='';
  mode=modeEl.value;diff=parseInt(diffEl.value);
  playerColor=pColEl.value==='white'?WHITE:BLACK;
  diffWrap.style.display=mode==='pvp'?'none':'block';
  pColWrap.style.display=mode==='pva'?'block':'none';
  updateNames();drawBoard();updateTurnUI();scheduleAI();
}

function updateNames(){
  if(mode==='pvp'){scName0.textContent='\u26AB 黑棋';scName1.textContent='\u26AA 白棋';}
  else if(mode==='pva'){
    if(playerColor===BLACK){scName0.textContent='\u26AB 你';scName1.textContent='\uD83E\uDD16 AI';}
    else{scName0.textContent='\u26AB AI';scName1.textContent='\uD83E\uDD16 你';}
  }else{scName0.textContent='\u26AB AI-黑';scName1.textContent='\uD83E\uDD16 AI-白';}
}

/* ── drawing ───────────────────────────────────────────────── */
function drawBoard(){
  const S=BPX;
  const bg=ctx.createLinearGradient(0,0,S,S);
  bg.addColorStop(0,'#c49030');bg.addColorStop(0.4,'#b8832a');bg.addColorStop(1,'#a07020');
  ctx.fillStyle=bg;ctx.fillRect(0,0,S,S);
  ctx.save();
  for(let i=0;i<S;i+=4){ctx.globalAlpha=0.018+(i%16===0?0.025:0);ctx.fillStyle=i%8===0?'#000':'#fff';ctx.fillRect(0,i,S,2);}
  ctx.restore();
  ctx.save();ctx.strokeStyle='rgba(90,55,5,0.75)';ctx.lineWidth=1;
  for(let i=0;i<N;i++){const x=PAD+i*CELL,y=PAD+i*CELL;ctx.beginPath();ctx.moveTo(x,PAD);ctx.lineTo(x,PAD+(N-1)*CELL);ctx.stroke();ctx.beginPath();ctx.moveTo(PAD,y);ctx.lineTo(PAD+(N-1)*CELL,y);ctx.stroke();}
  ctx.strokeStyle='rgba(60,35,0,0.9)';ctx.lineWidth=2.5;ctx.strokeRect(PAD,PAD,(N-1)*CELL,(N-1)*CELL);
  ctx.restore();
  [[3,3],[3,7],[3,11],[7,3],[7,7],[7,11],[11,3],[11,7],[11,11]].forEach(([r,c])=>{ctx.beginPath();ctx.arc(PAD+c*CELL,PAD+r*CELL,CELL*0.1,0,Math.PI*2);ctx.fillStyle='rgba(60,35,0,0.8)';ctx.fill();});
  ctx.save();
  const fsz=Math.max(9,Math.floor(CELL*0.26));
  ctx.font=fsz+"px 'SF Mono',monospace";ctx.fillStyle='rgba(80,50,5,0.5)';ctx.textAlign='center';ctx.textBaseline='middle';
  const COL='ABCDEFGHJKLMNOP';
  for(let i=0;i<N;i++){ctx.fillText(COL[i],PAD+i*CELL,PAD-Math.max(10,fsz+2));ctx.fillText(i+1,PAD-Math.max(10,fsz+2),PAD+i*CELL);}
  ctx.restore();
  for(let r=0;r<N;r++)for(let c=0;c<N;c++)if(board[r][c])drawStone(r,c,board[r][c],1);
  if(lastMv){
    const px=PAD+lastMv.c*CELL,py=PAD+lastMv.r*CELL,s=CELL*0.19;
    ctx.save();ctx.strokeStyle=lastMv.p===BLACK?'rgba(255,235,60,0.9)':'rgba(220,60,60,0.9)';ctx.lineWidth=1.8;
    ctx.beginPath();ctx.moveTo(px-s,py-s);ctx.lineTo(px-s*0.35,py-s*0.35);ctx.moveTo(px+s,py-s);ctx.lineTo(px+s*0.35,py-s*0.35);
    ctx.moveTo(px+s,py+s);ctx.lineTo(px+s*0.35,py+s*0.35);ctx.moveTo(px-s,py+s);ctx.lineTo(px-s*0.35,py+s*0.35);ctx.stroke();ctx.restore();
  }
  if(winLine.length>=2){
    ctx.save();ctx.strokeStyle='rgba(255,70,70,0.92)';ctx.lineWidth=CELL*0.22;ctx.lineCap='round';
    ctx.shadowColor='rgba(255,120,60,0.8)';ctx.shadowBlur=12;
    ctx.beginPath();
    let sorted=[...winLine].sort((a,b)=>a.r!==b.r?a.r-b.r:a.c-b.c);
    ctx.moveTo(PAD+sorted[0].c*CELL,PAD+sorted[0].r*CELL);
    ctx.lineTo(PAD+sorted[sorted.length-1].c*CELL,PAD+sorted[sorted.length-1].r*CELL);
    ctx.stroke();ctx.restore();
  }
}

function drawStone(r,c,p,alpha){
  const px=PAD+c*CELL,py=PAD+r*CELL,R=CELL*0.44;
  ctx.save();ctx.globalAlpha=alpha;ctx.shadowColor='rgba(0,0,0,0.55)';ctx.shadowBlur=8;ctx.shadowOffsetX=2;ctx.shadowOffsetY=3;
  const gr=ctx.createRadialGradient(px-R*0.32,py-R*0.34,R*0.04,px,py,R);
  if(p===BLACK){gr.addColorStop(0,'#5e5e5e');gr.addColorStop(0.3,'#1e1e1e');gr.addColorStop(1,'#040404');}
  else{gr.addColorStop(0,'#ffffff');gr.addColorStop(0.45,'#ededea');gr.addColorStop(1,'#adadaa');}
  ctx.beginPath();ctx.arc(px,py,R,0,Math.PI*2);ctx.fillStyle=gr;ctx.fill();
  ctx.shadowColor='transparent';
  const hl=ctx.createRadialGradient(px-R*0.26,py-R*0.3,0,px-R*0.06,py-R*0.08,R*0.6);
  hl.addColorStop(0,p===BLACK?'rgba(255,255,255,0.18)':'rgba(255,255,255,0.82)');
  hl.addColorStop(0.7,'rgba(255,255,255,0.04)');hl.addColorStop(1,'rgba(255,255,255,0)');
  ctx.beginPath();ctx.arc(px,py,R,0,Math.PI*2);ctx.fillStyle=hl;ctx.fill();
  if(p===WHITE){ctx.beginPath();ctx.arc(px,py,R,0,Math.PI*2);ctx.strokeStyle='rgba(160,160,150,0.6)';ctx.lineWidth=0.8;ctx.stroke();}
  ctx.restore();
}

/* ── game logic ────────────────────────────────────────────── */
function place(r,c,p){
  if(board[r][c]!==EMPTY||gameOver)return false;
  board[r][c]=p;lastMv={r,c,p};history.push({r,c,p});addHist(r,c,p);drawBoard();
  const wl=checkWin(r,c,p);
  if(wl){winLine=wl;drawBoard();setTimeout(()=>endGame(p),150);return true;}
  if(history.length===N*N){endGame(0);return true;}
  curP=p===BLACK?WHITE:BLACK;updateTurnUI();return true;
}

function addHist(r,c,p){
  const sp=document.createElement('span');
  sp.className='hm '+(p===BLACK?'b':'w');
  sp.textContent=(p===BLACK?'\u26AB':'\u26AA')+'ABCDEFGHJKLMNOP'[c]+(r+1)+' ';
  histList.appendChild(sp);histList.scrollTop=histList.scrollHeight;
}

function checkWin(r,c,p){
  for(const[dr,dc]of D4){
    let cells=[{r,c}];
    for(let s=1;s<=4;s++){const nr=r+dr*s,nc=c+dc*s;if(nr<0||nr>=N||nc<0||nc>=N||board[nr][nc]!==p)break;cells.push({r:nr,c:nc});}
    for(let s=1;s<=4;s++){const nr=r-dr*s,nc=c-dc*s;if(nr<0||nr>=N||nc<0||nc>=N||board[nr][nc]!==p)break;cells.push({r:nr,c:nc});}
    if(cells.length>=5)return cells;
  }
  return null;
}

function endGame(winner){
  gameOver=true;thinkOff();
  if(winner===BLACK){
    scores[0]++;winTitle.textContent=mode==='pvp'?'\u26AB 黑棋获胜！':mode==='ava'?'\u26AB AI-黑获胜！':playerColor===BLACK?'你赢了！':'AI 获胜！';
    winIcon.textContent=(mode==='pva'&&playerColor===BLACK)?'\uD83C\uDFC6':'\u26AB';
  }else if(winner===WHITE){
    scores[1]++;winTitle.textContent=mode==='pvp'?'\u26AA 白棋获胜！':mode==='ava'?'\u26AA AI-白获胜！':playerColor===WHITE?'你赢了！':'AI 获胜！';
    winIcon.textContent=(mode==='pva'&&playerColor===WHITE)?'\uD83C\uDFC6':'\u26AA';
  }else{winTitle.textContent='\uD83E\uDD1D 平局！';winIcon.textContent='\uD83E\uDD1D';}
  scVal0.textContent=scores[0];scVal1.textContent=scores[1];winMovesEl.textContent=history.length;
  overlay.classList.add('show');
  if(winner&&!(mode==='pva'&&winner!==playerColor))launchConfetti();
}

function launchConfetti(){
  const colors=['#c8a84b','#e8c050','#4ecb71','#4a9eff','#e05555','#ff8f40','#cc66ff'];
  confettiBox.innerHTML='';
  for(let i=0;i<80;i++){
    const el=document.createElement('div');el.className='confetti-piece';
    el.style.cssText='left:'+Math.random()*100+'%;width:'+(6+Math.random()*6)+'px;height:'+(6+Math.random()*10)+'px;border-radius:'+(Math.random()<0.5?'50%':'2px')+';background:'+colors[Math.floor(Math.random()*colors.length)]+';animation-duration:'+(1.5+Math.random()*2)+'s;animation-delay:'+Math.random()*0.8+'s;';
    confettiBox.appendChild(el);
  }
  setTimeout(()=>confettiBox.innerHTML='',4000);
}

function updateTurnUI(){
  turnStone.className='turn-stone '+(curP===BLACK?'black':'white');
  if(mode==='pvp'){turnName.textContent=curP===BLACK?'黑棋落子':'白棋落子';}
  else if(mode==='pva'){turnName.textContent=curP===playerColor?'轮到你了':'AI 思考中';}
  else{turnName.textContent=curP===BLACK?'AI-黑落子':'AI-白落子';}
  turnSub.textContent='第 '+(history.length+1)+' 手';
  sc0El.classList.toggle('active-turn',curP===BLACK);sc1El.classList.toggle('active-turn',curP===WHITE);
}

/* ── click handler ─────────────────────────────────────────── */
cvs.addEventListener('click',e=>{
  if(gameOver||aiRunning)return;
  if(mode==='ava')return;
  if(mode==='pva'&&curP!==playerColor)return;
  const rect=cvs.getBoundingClientRect();
  const col=Math.round((e.clientX-rect.left-PAD)/CELL);
  const row=Math.round((e.clientY-rect.top-PAD)/CELL);
  if(row<0||row>=N||col<0||col>=N)return;
  if(place(row,col,curP)){if(!gameOver)scheduleAI();}
});

btnStart.addEventListener('click',initGame);
btnUndo.addEventListener('click',()=>{
  if(mode==='ava'||history.length===0||gameOver)return;
  if(mode==='pva'&&aiRunning)return;
  const steps=(mode==='pva'&&history.length>=2)?2:1;
  for(let i=0;i<steps&&history.length>0;i++){const m=history.pop();board[m.r][m.c]=EMPTY;}
  curP=history.length%2===0?BLACK:WHITE;lastMv=history.length?history[history.length-1]:null;winLine=[];
  histList.innerHTML='';history.forEach(m=>addHist(m.r,m.c,m.p));
  drawBoard();updateTurnUI();
});
$('btnReplay').addEventListener('click',()=>{overlay.classList.remove('show');initGame();});
$('btnClose').addEventListener('click',()=>{overlay.classList.remove('show');});

/* ── AI scheduling ─────────────────────────────────────────── */
function scheduleAI(){
  if(gameOver)return;
  const isAI=mode==='ava'||(mode==='pva'&&curP!==playerColor);
  if(!isAI)return;
  thinkOn();aiRunning=true;
  const bases=[220,400,600,800,1050];
  const delay=Math.max(180,bases[diff-1]+(Math.random()-0.5)*350);
  aiTimer=setTimeout(()=>{
    if(gameOver){thinkOff();aiRunning=false;return;}
    const mv=aiMove(curP,diff);thinkOff();aiRunning=false;
    if(mv){place(mv.r,mv.c,curP);if(!gameOver)scheduleAI();}
  },delay);
}

function thinkOn(){thinkDots.classList.add('show');thinkText.classList.add('show');}
function thinkOff(){thinkDots.classList.remove('show');thinkText.classList.remove('show');}

/* ═══════════════════════════════════════════════════════════════
   AI v5.0 — 终极版引擎
   ═══════════════════════════════════════════════════════════════ */

const T_FIVE=1,T_L4=2,T_R4=3,T_L3=4,T_R3=5,T_L2=6,T_R2=7;

/* ── position weight table ─────────────────────────────────── */
const POS_W=new Int16Array(N*N);
for(let r=0;r<N;r++)for(let c=0;c<N;c++){
  const d=Math.abs(r-7)+Math.abs(c-7);
  POS_W[r*N+c]=Math.max(0,15-d)*3;
}

/* ── line scanner: count consecutive p-stones + blocks ────── */
function scanLine(r,c,dr,dc,p){
  let cnt=1,rblk=0,cblk=0;
  for(let s=1;s<=5;s++){const nr=r+dr*s,nc=c+dc*s;
    if(nr<0||nr>=N||nc<0||nc>=N){rblk++;break;}
    if(board[nr][nc]===p)cnt++;else if(board[nr][nc]===EMPTY)break;else{rblk++;break;}}
  for(let s=1;s<=5;s++){const nr=r-dr*s,nc=c-dc*s;
    if(nr<0||nr>=N||nc<0||nc>=N){cblk++;break;}
    if(board[nr][nc]===p)cnt++;else if(board[nr][nc]===EMPTY)break;else{cblk++;break;}}
  return{cnt,blk:rblk+cblk};
}

/* ── analyze a point's threat types after placing p ────────── */
function analyzePoint(r,c,p){
  const types=[];
  board[r][c]=p;
  for(const[dr,dc]of D4){
    const{cnt,blk}=scanLine(r,c,dr,dc,p);
    if(cnt>=5)types.push(T_FIVE);
    else if(cnt===4&&blk===0)types.push(T_L4);
    else if(cnt===4&&blk===1)types.push(T_R4);
    else if(cnt===3&&blk===0)types.push(T_L3);
    else if(cnt===3&&blk===1)types.push(T_R3);
    else if(cnt===2&&blk===0)types.push(T_L2);
    else if(cnt===2&&blk===1)types.push(T_R2);
  }
  board[r][c]=EMPTY;
  return types;
}

/* ── evalMove: combination-aware heuristic ─────────────────── */
function evalMove(r,c,p){
  const op=3-p;
  let score=0;
  const atk=analyzePoint(r,c,p);
  if(atk.includes(T_FIVE)){score+=50000000;}
  else{
    let aL4=0,aR4=0,aL3=0,aR3=0,aL2=0,aR2=0;
    for(const t of atk){
      if(t===T_L4)aL4++;else if(t===T_R4)aR4++;
      else if(t===T_L3)aL3++;else if(t===T_R3)aR3++;
      else if(t===T_L2)aL2++;else if(t===T_R2)aR2++;
    }
    if(aL4>=1)score+=5000000;
    else if(aR4>=2)score+=3000000;
    else if(aR4>=1&&aL3>=1)score+=2500000;
    else if(aL3>=2)score+=2000000;
    else if(aR4>=1)score+=80000;
    else if(aL3>=1){score+=50000;if(aR3>=1)score+=30000;}
    else if(aR3>=2)score+=20000;
    else if(aL2>=1)score+=3000;
    else if(aR2>=1)score+=600;
  }
  const def=analyzePoint(r,c,op);
  if(def.includes(T_FIVE)){score+=45000000;}
  else{
    let dL4=0,dR4=0,dL3=0,dR3=0,dL2=0,dR2=0;
    for(const t of def){
      if(t===T_L4)dL4++;else if(t===T_R4)dR4++;
      else if(t===T_L3)dL3++;else if(t===T_R3)dR3++;
      else if(t===T_L2)dL2++;else if(t===T_R2)dR2++;
    }
    if(dL4>=1)score+=4500000;
    else if(dR4>=2)score+=2800000;
    else if(dR4>=1&&dL3>=1)score+=2300000;
    else if(dL3>=2)score+=1800000;
    else if(dR4>=1)score+=60000;
    else if(dL3>=1){score+=35000;if(dR3>=1)score+=25000;}
    else if(dR3>=2)score+=15000;
    else if(dL2>=1)score+=2000;
    else if(dR2>=1)score+=400;
  }
  score+=POS_W[r*N+c];
  return score;
}

/* ── evalBoard: deduplicated segment scanning ──────────────── */
function evalBoard(ap){
  const op=3-ap;
  let aS=0,oS=0;
  for(let r=0;r<N;r++)for(let c=0;c<N;c++){
    if(board[r][c]!==ap)continue;
    for(let di=0;di<4;di++){
      const[dr,dc]=D4[di];
      /* only count each segment from its left/top endpoint */
      if(dr===0&&dc===1&&c>0&&board[r][c-1]===ap)continue;
      if(dr===1&&dc===0&&r>0&&board[r-1][c]===ap)continue;
      if(dr===1&&dc===1&&r>0&&c>0&&board[r-1][c-1]===ap)continue;
      if(dr===1&&dc===-1&&r>0&&c<N-1&&board[r-1][c+1]===ap)continue;
      let cnt=0,tr=r,tc=c;
      while(tr>=0&&tr<N&&tc>=0&&tc<N&&board[tr][tc]===ap){cnt++;tr+=dr;tc+=dc;}
      let blk=0;
      if(tr<0||tr>=N||tc<0||tc>=N||board[tr][tc]!==EMPTY)blk++;
      const hr=r-dr,hc=c-dc;
      if(hr<0||hr>=N||hc<0||hc>=N||board[hr][hc]!==EMPTY)blk++;
      if(cnt>=5)aS+=10000000;
      else if(cnt===4&&blk===0)aS+=1000000;
      else if(cnt===4&&blk===1)aS+=100000;
      else if(cnt===3&&blk===0)aS+=50000;
      else if(cnt===3&&blk===1)aS+=5000;
      else if(cnt===2&&blk===0)aS+=3000;
      else if(cnt===2&&blk===1)aS+=500;
      else if(cnt===1&&blk===0)aS+=50;
      if(cnt<=2)aS+=POS_W[r*N+c];
    }
  }
  for(let r=0;r<N;r++)for(let c=0;c<N;c++){
    if(board[r][c]!==op)continue;
    for(let di=0;di<4;di++){
      const[dr,dc]=D4[di];
      if(dr===0&&dc===1&&c>0&&board[r][c-1]===op)continue;
      if(dr===1&&dc===0&&r>0&&board[r-1][c]===op)continue;
      if(dr===1&&dc===1&&r>0&&c>0&&board[r-1][c-1]===op)continue;
      if(dr===1&&dc===-1&&r>0&&c<N-1&&board[r-1][c+1]===op)continue;
      let cnt=0,tr=r,tc=c;
      while(tr>=0&&tr<N&&tc>=0&&tc<N&&board[tr][tc]===op){cnt++;tr+=dr;tc+=dc;}
      let blk=0;
      if(tr<0||tr>=N||tc<0||tc>=N||board[tr][tc]!==EMPTY)blk++;
      const hr=r-dr,hc=c-dc;
      if(hr<0||hr>=N||hc<0||hc>=N||board[hr][hc]!==EMPTY)blk++;
      if(cnt>=5)oS+=9000000;
      else if(cnt===4&&blk===0)oS+=900000;
      else if(cnt===4&&blk===1)oS+=90000;
      else if(cnt===3&&blk===0)oS+=45000;
      else if(cnt===3&&blk===1)oS+=4500;
      else if(cnt===2&&blk===0)oS+=2700;
      else if(cnt===2&&blk===1)oS+=450;
      else if(cnt===1&&blk===0)oS+=45;
      if(cnt<=2)oS+=POS_W[r*N+c];
    }
  }
  return aS-oS;
}

/* ── candidate generation ──────────────────────────────────── */
function getCands(dist){
  const set=new Set();
  for(let r=0;r<N;r++)for(let c=0;c<N;c++){
    if(board[r][c]===EMPTY)continue;
    for(let dr=-dist;dr<=dist;dr++)for(let dc=-dist;dc<=dist;dc++){
      const nr=r+dr,nc=c+dc;
      if(nr>=0&&nr<N&&nc>=0&&nc<N&&board[nr][nc]===EMPTY)set.add(nr*N+nc);
    }
  }
  if(set.size===0){const c7=Math.floor(N/2);return[{r:c7,c:c7}];}
  const arr=[];set.forEach(v=>{arr.push({r:(v/N)|0,c:v%N});});
  return arr;
}

/* ── checkKillMove: instant win/loss check ─────────────────── */
function checkKillMove(p){
  const op=3-p;
  const cands=getCands(2);
  /* score and sort so we check high-value first */
  const scored=cands.map(m=>({r:m.r,c:m.c,s:evalMove(m.r,m.c,p)}));
  scored.sort((a,b)=>b.s-a.s);
  /* check if any move wins immediately */
  for(const m of scored){
    board[m.r][m.c]=p;
    if(checkWin(m.r,m.c,p)){board[m.r][m.c]=EMPTY;return{r:m.r,c:m.c};}
    board[m.r][m.c]=EMPTY;
  }
  /* check if opponent has a winning threat we must block */
  const oScored=cands.map(m=>({r:m.r,c:m.c,s:evalMove(m.r,m.c,op)}));
  oScored.sort((a,b)=>b.s-a.s);
  for(const m of oScored){
    board[m.r][m.c]=op;
    if(checkWin(m.r,m.c,op)){board[m.r][m.c]=EMPTY;return{r:m.r,c:m.c};}
    board[m.r][m.c]=EMPTY;
  }
  return null;
}

/* ── VCF: Victory by Continuous Fours ──────────────────────── */
function vcf(atkP,maxDepth){
  const defP=3-atkP;
  const MAX_NODES=400000;
  const MAX_TIME=600;
  let nodes=0;
  const t0=performance.now();
  function overtime(){return nodes>=MAX_NODES||(performance.now()-t0)>MAX_TIME;}

  function findFours(p){
    /* find all empty points where placing p creates a four (cnt=4,blk<=1) */
    const cands=getCands(1);
    const fours=[];
    for(const m of cands){
      board[m.r][m.c]=p;
      let hasFour=false;
      for(const[dr,dc]of D4){
        const{cnt,blk}=scanLine(m.r,m.c,dr,dc,p);
        if(cnt===4&&blk<=1){hasFour=true;break;}
      }
      board[m.r][m.c]=EMPTY;
      if(hasFour)fours.push(m);
    }
    return fours;
  }

  function findThreats(){
    /* from defender perspective: find all points where attacker has a four */
    const cands=getCands(1);
    const threats=new Map();
    for(const m of cands){
      board[m.r][m.c]=atkP;
      for(const[dr,dc]of D4){
        const{cnt,blk}=scanLine(m.r,m.c,dr,dc,atkP);
        if(cnt===4&&blk<=1){
          threats.set(m.r*N+m.c,m);
          break;
        }
      }
      board[m.r][m.c]=EMPTY;
    }
    return threats;
  }

  function solve(depth,isAtk){
    if(overtime()||depth<=0)return false;
    nodes++;
    if(isAtk){
      /* attacker tries to create a four that defender cannot fully block */
      const fours=findFours(atkP);
      if(fours.length===0)return false;
      for(const m of fours){
        board[m.r][m.c]=atkP;
        /* check if this directly wins (five in a row) */
        let wins=false;
        for(const[dr,dc]of D4){
          const{cnt}=scanLine(m.r,m.c,dr,dc,atkP);
          if(cnt>=5){wins=true;break;}
        }
        if(wins){board[m.r][m.c]=EMPTY;return true;}
        /* check defender's threats after this move */
        if(!solve(depth-1,false)){board[m.r][m.c]=EMPTY;return true;}
        board[m.r][m.c]=EMPTY;
        if(overtime())return false;
      }
      return false;
    }else{
      /* defender: find all threat points attacker created; must block each */
      const threats=findThreats();
      if(threats.size===0)return false; /* no threat = VCF fails for attacker */
      if(threats.size>=2)return true;  /* double four = defender can't block both */
      const pt=threats.values().next().value;
      board[pt.r][pt.c]=defP;
      const ok=solve(depth-1,true);
      board[pt.r][pt.c]=EMPTY;
      return ok;
    }
  }

  return solve(maxDepth,true)?null:0;
  /* returns null (not a direct move) or 0 if no VCF found */
}

/* ── negamax with alpha-beta + PVS + killer heuristic ──────── */
const MAX_TIME_MS=2800;
const MAX_NODES=600000;
const INF=99999999;
const KILLER_COUNT=2;
let killerSlots;   /* killerSlots[ply] = [slot0, slot1] */
let historyH;      /* historyH[r*N+c] = bonus */
let nodeCount;
let searchT0;

function timeUp(){return nodeCount>=MAX_NODES||(performance.now()-searchT0)>MAX_TIME_MS;}

function quickScore(r,c,p){
  let s=0;
  for(const[dr,dc]of D4){
    let cnt=0;
    for(let i=1;i<=4;i++){const nr=r+dr*i,nc=c+dc*i;if(nr<0||nr>=N||nc<0||nc>=N||board[nr][nc]!==p)break;cnt++;}
    for(let i=1;i<=4;i++){const nr=r-dr*i,nc=c-dc*i;if(nr<0||nr>=N||nc<0||nc>=N||board[nr][nc]!==p)break;cnt++;}
    if(cnt>=4)s+=100000;else if(cnt>=3)s+=10000;else if(cnt>=2)s+=1000;
  }
  return s*10;
}

function sortInternal(cands,ply,p){
  const len=cands.length;
  for(let i=0;i<len;i++){
    const m=cands[i];
    const base=quickScore(m.r,m.c,p);
    let killer=0;
    if(killerSlots[ply][0]===m.r*N+m.c)killer=50000;
    else if(killerSlots[ply][1]===m.r*N+m.c)killer=50000;
    const hist=historyH[m.r*N+m.c]||0;
    m._s=base+killer+hist;
  }
  cands.sort((a,b)=>b._s-a._s);
}

function topN(cands,n){
  if(cands.length<=n)return cands;
  cands.sort((a,b)=>b.s-a.s);
  return cands.slice(0,n);
}

function negamax(depth,alpha,beta,p,ply){
  if(timeUp())return 0;
  if(depth<=0)return evalBoard(p);

  let cands;
  if(ply===0){
    cands=getCands(2);
    cands=cands.map(m=>({r:m.r,c:m.c,s:evalMove(m.r,m.c,p)}));
    cands=topN(cands,20);
  }else{
    cands=getCands(2);
    cands=cands.map(m=>({r:m.r,c:m.c,s:evalMove(m.r,m.c,p)}));
    const topByDepth=[10,12,14,16];
    const nIdx=Math.min(depth-1,topByDepth.length-1);
    const n=topByDepth[nIdx>=0?nIdx:0];
    cands=topN(cands,n);
    sortInternal(cands,ply,p);
  }

  nodeCount++;
  let best=-INF;
  const first=true;

  for(let i=0;i<cands.length;i++){
    const m=cands[i];
    board[m.r][m.c]=p;

    /* check if this move wins */
    let wins=false;
    for(const[dr,dc]of D4){const{cnt}=scanLine(m.r,m.c,dr,dc,p);if(cnt>=5){wins=true;break;}}
    if(wins){board[m.r][m.c]=EMPTY;updateKiller(ply,m);return INF-depth;}

    let val;
    if(i===0){
      val=-negamax(depth-1,-beta,-alpha,3-p,ply+1);
    }else{
      /* PVS null-window search */
      val=-negamax(depth-1,-alpha-1,-alpha,3-p,ply+1);
      if(val>alpha&&val<beta){
        val=-negamax(depth-1,-beta,-alpha,3-p,ply+1);
      }
    }
    board[m.r][m.c]=EMPTY;

    if(val>best){
      best=val;
      updateKiller(ply,m);
    }
    if(val>alpha)alpha=val;
    if(alpha>=beta)break;
    if(timeUp())return best;
  }
  return best;
}

function updateKiller(ply,m){
  const key=m.r*N+m.c;
  if(killerSlots[ply][0]!==key){
    killerSlots[ply][1]=killerSlots[ply][0];
    killerSlots[ply][0]=key;
  }
}

function updateHistory(m,depth){
  historyH[m.r*N+m.c]+=depth*depth;
}

/* ── iterative deepening ───────────────────────────────────── */
function iterativeDeep(p,maxDepth){
  killerSlots=[];
  for(let i=0;i<maxDepth+4;i++)killerSlots.push([0,0]);
  historyH=new Float64Array(N*N);
  nodeCount=0;
  searchT0=performance.now();

  let cands=getCands(2);
  cands=cands.map(m=>({r:m.r,c:m.c,s:evalMove(m.r,m.c,p)}));
  cands=topN(cands,20);

  let bestMove=cands[0]||{r:7,c:7};

  for(let d=1;d<=maxDepth;d++){
    if(timeUp())break;
    let alpha=-INF,beta=INF;
    let bestVal=-INF;

    for(let i=0;i<cands.length;i++){
      const m=cands[i];
      board[m.r][m.c]=p;
      nodeCount++;
      let wins=false;
      for(const[dr,dc]of D4){const{cnt}=scanLine(m.r,m.c,dr,dc,p);if(cnt>=5){wins=true;break;}}
      let val;
      if(wins){val=INF;}
      else if(i===0){
        val=-negamax(d-1,-beta,-alpha,3-p,1);
      }else{
        val=-negamax(d-1,-alpha-1,-alpha,3-p,1);
        if(val>alpha&&val<beta){
          val=-negamax(d-1,-beta,-alpha,3-p,1);
        }
      }
      board[m.r][m.c]=EMPTY;
      if(val>bestVal){bestVal=val;bestMove=m;}
      if(val>alpha)alpha=val;
      updateHistory(m,d);
      if(timeUp())break;
    }
    /* re-order root candidates by bestVal for next iteration */
    if(d<maxDepth){
      for(let i=0;i<cands.length;i++){
        const m=cands[i];
        board[m.r][m.c]=p;
        const ev=-evalBoard(3-p);
        board[m.r][m.c]=EMPTY;
        m.s=ev;
      }
      cands.sort((a,b)=>b.s-a.s);
      cands=cands.slice(0,20);
    }
    if(bestVal>=INF-100)return bestMove; /* found forced win */
  }
  return bestMove;
}

/* ── main AI decision ──────────────────────────────────────── */
function aiMove(p,d){
  if(history.length===0)return{r:7,c:7};

  /* difficulty 1: random with center bias */
  if(d<=1){
    const cands=getCands(2);
    if(cands.length===0)return{r:7,c:7};
    let best=null,bestS=-1;
    for(const m of cands){
      const s=POS_W[m.r*N+m.c]+Math.random()*500;
      if(s>bestS){bestS=s;best=m;}
    }
    return best;
  }

  /* difficulty 2: greedy with noise */
  if(d===2){
    const cands=getCands(2);
    const scored=cands.map(m=>({r:m.r,c:m.c,s:evalMove(m.r,m.c,p)+Math.random()*2000}));
    scored.sort((a,b)=>b.s-a.s);
    return scored[0]||{r:7,c:7};
  }

  /* difficulty 3: depth 3 + noise */
  if(d===3){
    const km=checkKillMove(p);
    if(km)return km;
    const cands=getCands(2);
    const scored=cands.map(m=>({r:m.r,c:m.c,s:evalMove(m.r,m.c,p)+Math.random()*800}));
    scored.sort((a,b)=>b.s-a.s);
    const top=scored.slice(0,12);
    let bestM=top[0],bestV=-INF;
    for(const m of top){
      board[m.r][m.c]=p;
      const v=-negamax(2,-INF,INF,3-p,1);
      board[m.r][m.c]=EMPTY;
      if(v>bestV){bestV=v;bestM=m;}
    }
    return bestM;
  }

  /* difficulty 4: depth 6 + checkKillMove */
  if(d===4){
    const km=checkKillMove(p);
    if(km)return km;
    return iterativeDeep(p,6);
  }

  /* difficulty 5: full strength */
  /* instant win/loss */
  const km=checkKillMove(p);
  if(km)return km;
  /* VCF search */
  vcf(p,16);
  /* iterative deepening max depth 10 */
  return iterativeDeep(p,10);
}
</script>
</body>
</html>'''

with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Generated {OUTPUT_PATH}")
print(f"File size: {os.path.getsize(OUTPUT_PATH):,} bytes")
print(f"Line count: {html_content.count(chr(10))+1}")
