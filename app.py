
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="The 7 Doors of Manisha",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
#MainMenu, footer, header {visibility:hidden;}
.block-container {padding:0!important;max-width:100%!important;}
iframe {border:0!important;}
</style>
""", unsafe_allow_html=True)

html = r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The 7 Doors of Manisha</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700&family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;1,500&display=swap');

*{box-sizing:border-box}
body{margin:0;background:#080b13;color:#f5e9d2;font-family:'DM Sans',sans-serif}
button{font-family:inherit}
#world{
 min-height:1050px;position:relative;overflow:hidden;padding:35px 18px 70px;
 background:
 radial-gradient(ellipse at 50% 110%,#253c43 0%,transparent 48%),
 radial-gradient(ellipse at 10% 10%,#39284b 0%,transparent 35%),
 radial-gradient(ellipse at 90% 20%,#172b42 0%,transparent 35%),
 linear-gradient(160deg,#090d19,#101725 65%,#101e24);
}
#world:before{
 content:"";position:absolute;inset:0;pointer-events:none;opacity:.45;
 background-image:
 radial-gradient(1px 1px at 10% 15%,#fff,transparent),
 radial-gradient(2px 2px at 40% 8%,#e7d4a8,transparent),
 radial-gradient(1px 1px at 75% 23%,#fff,transparent),
 radial-gradient(2px 2px at 90% 55%,#fff,transparent),
 radial-gradient(1px 1px at 25% 68%,#fff,transparent),
 radial-gradient(2px 2px at 60% 80%,#e7d4a8,transparent);
}
.wrap{max-width:900px;margin:auto;position:relative;z-index:1}
.topline{display:flex;justify-content:space-between;align-items:center;gap:10px}
.brand{font:11px Cinzel,serif;letter-spacing:3px;color:#d7bd91}
.sound{
 border:1px solid #ffffff30;background:#ffffff09;color:#e8d9bc;
 border-radius:30px;padding:9px 13px;font-size:11px;cursor:pointer
}
.hero{text-align:center;padding:54px 10px 28px}
.kicker{font:11px Cinzel,serif;letter-spacing:5px;color:#d4b989}
h1{
 font:500 clamp(39px,8vw,76px)/1.08 Cinzel,serif;
 margin:17px 0 12px;color:#f5e6c8;
 text-shadow:0 0 35px #d6b46a35
}
h1 span{color:#d7b982}
.subtitle{max-width:570px;margin:0 auto;color:#b7bdc9;line-height:1.8;font-size:14px}
.divider{
 height:1px;max-width:260px;margin:25px auto;
 background:linear-gradient(90deg,transparent,#c4a66f,transparent)
}
.progressarea{max-width:550px;margin:22px auto 32px}
.progtext{display:flex;justify-content:space-between;color:#c8b995;font-size:11px;letter-spacing:1px;margin-bottom:9px}
.track{height:5px;background:#ffffff16;border-radius:10px;overflow:hidden}
#progress{height:100%;width:0%;background:linear-gradient(90deg,#b68d51,#f1d9a1);transition:.5s}
.doors{
 display:grid;grid-template-columns:repeat(4,1fr);gap:13px;
 max-width:740px;margin:0 auto
}
.door{
 position:relative;min-height:180px;border:1px solid #bda06a55;
 border-radius:90px 90px 12px 12px;
 background:linear-gradient(150deg,#29303d,#151b27 65%,#242c35);
 cursor:pointer;color:#ead8b5;padding:19px 8px 14px;
 transition:.3s;overflow:hidden
}
.door:hover:not(.locked){transform:translateY(-7px);border-color:#e3c58c;box-shadow:0 12px 35px #0008,0 0 20px #d2b17422}
.door:before{
 content:"";position:absolute;inset:8px 8px 8px;
 border:1px solid #bda06a45;border-radius:80px 80px 7px 7px;
 pointer-events:none
}
.door:after{
 content:"";position:absolute;top:48%;left:50%;width:7px;height:7px;
 border-radius:50%;background:#d6b879;box-shadow:0 0 10px #e7c986;
 transform:translate(27px,-50%)
}
.door .num{font:10px Cinzel,serif;letter-spacing:2px;color:#bca77f}
.door .symbol{font-size:36px;margin:17px 0 11px;display:block;filter:drop-shadow(0 0 9px #d6bd8050)}
.door .name{font:12px Cinzel,serif;letter-spacing:1px}
.door .status{display:block;font-size:10px;color:#a9b2ba;margin-top:9px}
.door.done{background:linear-gradient(150deg,#39453d,#1a2d2a);border-color:#a8bd91}
.door.done .status{color:#c9e5a9}
.door.locked{opacity:.42;cursor:not-allowed;filter:grayscale(.5)}
.door.current{border-color:#e6cb8e;box-shadow:0 0 25px #d9b76a22}
.instruction{text-align:center;color:#9ca8b4;font-size:12px;margin:22px auto}
#intro{
 text-align:center;max-width:550px;margin:0 auto 20px;
 padding:25px;border:1px solid #ffffff20;border-radius:16px;
 background:#ffffff08
}
.gold{color:#e2c48d}
.mainbtn,.action{
 border:0;border-radius:30px;padding:13px 23px;
 background:linear-gradient(120deg,#e9d4a7,#b99461);
 color:#1a1a1b;font-weight:700;letter-spacing:1px;font-size:11px;
 cursor:pointer;transition:.2s
}
.mainbtn:hover,.action:hover{transform:translateY(-2px);filter:brightness(1.1)}
#overlay{
 display:none;position:fixed;inset:0;z-index:10;
 background:#050810dc;backdrop-filter:blur(9px);
 padding:18px;overflow:auto;align-items:center;justify-content:center
}
.modal{
 width:min(100%,550px);padding:30px 23px;border-radius:20px;
 border:1px solid #c6a66b65;
 background:radial-gradient(ellipse at top,#343044,#141a26 65%);
 box-shadow:0 20px 80px #000a;text-align:center;
 animation:rise .35s ease
}
@keyframes rise{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
.modal-kicker{font:10px Cinzel,serif;letter-spacing:3px;color:#d5b982}
.modal h2{font:500 29px Cinzel,serif;color:#f2dfba;margin:12px 0}
.modal p{font-size:13px;line-height:1.8;color:#c1c7d0}
.challenge{margin:22px 0}
.textinput{
 width:min(100%,300px);padding:13px 15px;border:1px solid #c7aa72;
 border-radius:9px;background:#0c111d;color:#fff;text-align:center;
 font-size:16px;letter-spacing:3px;outline:none
}
.action{margin:8px 4px}
.choice{
 display:block;width:min(100%,350px);margin:10px auto;padding:13px;
 border:1px solid #ffffff30;border-radius:10px;background:#ffffff09;
 color:#e8deca;cursor:pointer;transition:.2s
}
.choice:hover{border-color:#e5c58a;background:#ffffff17}
.choice.correct{border-color:#9fc58b;background:#536f4430}
.choice.wrong{border-color:#c77b7b}
.feedback{min-height:27px;font-size:12px;color:#e9c991;margin:13px}
.close{
 background:none;border:1px solid #ffffff30;color:#bdc3ca;
 border-radius:30px;padding:9px 17px;cursor:pointer;font-size:11px
}
.gridgame{display:grid;grid-template-columns:repeat(4,1fr);gap:9px;max-width:340px;margin:18px auto}
.tile{
 min-height:58px;border-radius:10px;border:1px solid #ffffff27;
 background:#ffffff0b;color:#e8d8b7;font-size:23px;cursor:pointer
}
.tile.revealed{background:#b79a6230;border-color:#d9bb82}
.tile.matched{background:#657e5638;border-color:#a4c48d;opacity:.7}
.sequence{font-size:30px;letter-spacing:12px;padding:20px;color:#f1d7a1}
.mazegrid{display:grid;grid-template-columns:repeat(3,65px);gap:7px;justify-content:center;margin:18px}
.mazegrid button{
 height:55px;border-radius:9px;background:#ffffff0d;border:1px solid #ffffff28;
 color:#e7d3aa;font-size:19px;cursor:pointer
}
.mazegrid button.selected{background:#9b86524a;border-color:#e2c48d}
.wordbank{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:18px auto}
.wordbank button{
 background:#ffffff10;border:1px solid #d4b47b66;color:#f2dfbc;
 padding:11px 13px;border-radius:9px;cursor:pointer
}
.wordbank button.used{opacity:.3;pointer-events:none}
#finalroom{display:none;text-align:center;padding:45px 15px 20px;animation:rise 1s ease}
#finalroom h2{font:500 clamp(35px,7vw,58px) Cinzel,serif;color:#f3dba9}
.finalbox{
 max-width:580px;margin:25px auto;padding:30px 24px;
 border:1px solid #d4b77a88;border-radius:18px;
 background:linear-gradient(145deg,#ffffff13,#ffffff04)
}
.finalbox p{font:16px/1.9 'Playfair Display',serif;color:#e7d9c5}
.seal{font:11px Cinzel,serif;letter-spacing:3px;color:#d5b77e;margin-top:24px}
#toast{color:#d9c38e;font-size:12px;min-height:20px;margin:15px}
@media(max-width:600px){
 .doors{grid-template-columns:repeat(2,1fr);gap:10px}
 .door{min-height:155px}
 .hero{padding-top:35px}
 #world{padding:22px 12px 50px}
 .modal{padding:25px 15px}
}
</style>
</head>
<body>
<div id="world">
 <div class="wrap">
  <div class="topline">
   <div class="brand">THE HIDDEN KINGDOM</div>
   <button class="sound" onclick="toggleSound()" id="soundbtn">SOUND: OFF</button>
  </div>

  <div class="hero" id="hero">
   <div class="kicker">AN ADVENTURE CREATED FOR ONE PERSON</div>
   <h1>THE 7 DOORS<br><span>OF MANISHA</span></h1>
   <div class="subtitle">
    Beyond these doors lies a little adventure.
    Seven challenges. Seven keys. One secret waiting at the end.
    <br><span class="gold">The kingdom has been waiting for you.</span>
   </div>
   <div class="divider"></div>
  </div>

  <div id="intro">
   <div class="gold" style="font:11px Cinzel;letter-spacing:3px">YOUR ADVENTURE BEGINS</div>
   <p style="font:19px 'Playfair Display';color:#e9ddc8">
    "Not every treasure is hidden in a chest.
    Some are discovered along the way."
   </p>
   <button class="mainbtn" onclick="begin()">ENTER THE KINGDOM</button>
  </div>

  <div id="gamearea" style="display:none">
   <div class="progressarea">
    <div class="progtext"><span>YOUR JOURNEY</span><span id="progresslabel">0 / 7 DOORS OPEN</span></div>
    <div class="track"><div id="progress"></div></div>
   </div>
   <div class="doors" id="doors"></div>
   <div class="instruction">Unlock each door to reveal the next part of your adventure.</div>
   <div id="toast"></div>
  </div>

  <div id="finalroom">
   <div class="kicker">THE LAST DOOR HAS OPENED</div>
   <h2>Welcome,<br>Manisha.</h2>
   <div style="font-size:55px;margin:15px">✧</div>
   <div class="finalbox">
    <div class="seal">A LITTLE SOMETHING FOR YOU</div>
    <p>
     You made it through all seven doors.
     Every little challenge was just a reason to make you pause,
     play, smile and enjoy a moment that was made especially for you.
    </p>
    <p>
     There are a million ordinary things in a day.
     I hope this one becomes a tiny memory you keep.
    </p>
    <p style="font-size:23px;color:#f1d6a5">
     Never stop being your wonderful self.
    </p>
    <div class="divider"></div>
    <div class="seal">THE KINGDOM'S MOST SPECIAL GUEST</div>
    <div style="font:25px Cinzel;color:#f1d8aa;margin-top:12px">MANISHA</div>
   </div>
   <button class="mainbtn" onclick="celebrate()">MAKE THE STARS SHINE</button>
   <p id="celebrateText" style="font:italic 17px 'Playfair Display';color:#e5cfa7"></p>
  </div>
 </div>
</div>

<div id="overlay">
 <div class="modal">
  <div class="modal-kicker" id="doorlabel">THE FIRST DOOR</div>
  <h2 id="puzzletitle">A Secret Awaits</h2>
  <p id="puzzledesc"></p>
  <div class="challenge" id="challenge"></div>
  <div class="feedback" id="feedback"></div>
  <button class="close" onclick="closeModal()">RETURN TO THE KINGDOM</button>
 </div>
</div>

<script>
const names = [
 "The Secret Code","The Odd One Out","The Memory Trial",
 "The Riddle Room","The Memory Vault","The Hidden Path","The Final Message"
];
const symbols = ["⌘","✦","◈","♜","❖","➤","♛"];
let unlocked=0, activeDoor=0, soundOn=false, audioCtx=null;
let memoryCards=[],memoryOpen=[],matched=0,lock=false;
let sequence=[],sequenceIndex=0,mazeSteps=0;

function beep(freq=500,duration=.09){
 if(!soundOn)return;
 try{
  audioCtx=audioCtx||new(window.AudioContext||window.webkitAudioContext)();
  let o=audioCtx.createOscillator(),g=audioCtx.createGain();
  o.connect(g);g.connect(audioCtx.destination);
  o.frequency.value=freq;o.type="sine";
  g.gain.setValueAtTime(.07,audioCtx.currentTime);
  g.gain.exponentialRampToValueAtTime(.001,audioCtx.currentTime+duration);
  o.start();o.stop(audioCtx.currentTime+duration);
 }catch(e){}
}
function toggleSound(){
 soundOn=!soundOn;
 document.getElementById("soundbtn").innerText="SOUND: "+(soundOn?"ON":"OFF");
 beep(650);
}
function begin(){
 document.getElementById("intro").style.display="none";
 document.getElementById("gamearea").style.display="block";
 drawDoors();beep(500);
}
function drawDoors(){
 let root=document.getElementById("doors");root.innerHTML="";
 for(let i=0;i<7;i++){
  let done=i<unlocked,available=i===unlocked;
  let b=document.createElement("button");
  b.className="door "+(done?"done ":"")+(available?"current ":"")+(i>unlocked?"locked":"");
  b.innerHTML=`<span class="num">DOOR 0${i+1}</span>
   <span class="symbol">${done?"✧":i>unlocked?"♙":symbols[i]}</span>
   <span class="name">${names[i]}</span>
   <span class="status">${done?"UNLOCKED":i>unlocked?"LOCKED":"OPEN CHALLENGE"}</span>`;
  b.onclick=()=>openDoor(i);root.appendChild(b);
 }
 document.getElementById("progress").style.width=(unlocked/7*100)+"%";
 document.getElementById("progresslabel").innerText=unlocked+" / 7 DOORS OPEN";
}
function openDoor(i){
 if(i>unlocked){document.getElementById("toast").innerText="This door is still locked. Solve the previous challenge first.";beep(180);return}
 activeDoor=i;
 document.getElementById("overlay").style.display="flex";
 document.getElementById("doorlabel").innerText="DOOR 0"+(i+1)+" • CHALLENGE";
 document.getElementById("feedback").innerText="";
 renderPuzzle(i);beep(450);
}
function closeModal(){document.getElementById("overlay").style.display="none";drawDoors()}
function puzzle(title,desc,content){
 document.getElementById("puzzletitle").innerText=title;
 document.getElementById("puzzledesc").innerText=desc;
 document.getElementById("challenge").innerHTML=content;
}
function feedback(s){document.getElementById("feedback").innerText=s}
function solve(){
 unlocked=Math.max(unlocked,activeDoor+1);
 beep(800,.2);
 document.getElementById("feedback").innerText="DOOR UNLOCKED. A new path has opened.";
 setTimeout(()=>{
  closeModal();
  if(unlocked===7){
   document.getElementById("gamearea").style.display="none";
   document.getElementById("hero").style.display="none";
   document.getElementById("finalroom").style.display="block";
   window.scrollTo({top:0,behavior:"smooth"});
   sparkle();
  }else{
   document.getElementById("toast").innerText="Beautifully done. Door "+(unlocked+1)+" is now available.";
   drawDoors();
  }
 },1000);
}
function renderPuzzle(i){
 if(i===0){
  puzzle("The Secret Code","The castle speaks backwards. Decode this word: 'THGIL'. Enter the word to open the door.",
   `<div class="sequence">T H G I L</div><input class="textinput" id="answer" placeholder="ENTER CODE" maxlength="12"><br><button class="action" onclick="checkText('LIGHT')">UNLOCK</button>`);
 }
 if(i===1){
  puzzle("The Odd One Out","One symbol is different. Find it. Trust your eyes.",
   `<div style="display:grid;grid-template-columns:repeat(3,75px);gap:12px;justify-content:center;margin:20px">
    ${["✦","✦","✦","✦","✧","✦","✦","✦","✦"].map((s,n)=>`<button class="tile" onclick="oddPick(${n})">${s}</button>`).join("")}
   </div>`);
 }
 if(i===2){
  sequence=["◆","●","▲","✦"];sequenceIndex=0;
  puzzle("The Memory Trial","Memorise this sequence. It will disappear. Then repeat it in the correct order.",
   `<div class="sequence" id="sequence">${sequence.join(" ")}</div><button class="action" id="ready" onclick="showSequenceInput()">I'M READY</button><div id="seqinput"></div>`);
 }
 if(i===3){
  puzzle("The Riddle Room","I have cities but no houses, forests but no trees, and rivers but no water. What am I?",
   `<button class="choice" onclick="riddle(this,false)">A painting</button>
    <button class="choice" onclick="riddle(this,true)">A map</button>
    <button class="choice" onclick="riddle(this,false)">A book</button>
    <button class="choice" onclick="riddle(this,false)">A dream</button>`);
 }
 if(i===4){
  let deck=["☾","✦","♛","❀","☾","✦","♛","❀"];
  deck.sort(()=>Math.random()-.5);memoryCards=deck;memoryOpen=[];matched=0;lock=false;
  puzzle("The Memory Vault","Find all four matching pairs. Flip two cards at a time.",
   `<div class="gridgame" id="memorygrid">${deck.map((s,n)=>`<button class="tile" id="card${n}" onclick="flipCard(${n})">?</button>`).join("")}</div><div id="pairs" style="font-size:12px;color:#d8c18d">PAIRS FOUND: 0 / 4</div>`);
 }
 if(i===5){
  mazeSteps=0;
  puzzle("The Hidden Path","A safe route has been hidden. Follow the correct sequence of directions to reach the exit.",
   `<p style="color:#e2c38b">START → RIGHT → DOWN → DOWN → RIGHT → EXIT</p>
    <div class="mazegrid">
     <button onclick="maze('UP')">↑</button><button onclick="maze('UP')">↑</button><button onclick="maze('RIGHT')">→</button>
     <button onclick="maze('LEFT')">←</button><button onclick="maze('DOWN')">↓</button><button onclick="maze('DOWN')">↓</button>
     <button onclick="maze('LEFT')">←</button><button onclick="maze('RIGHT')">→</button><button onclick="maze('RIGHT')">→</button>
    </div><div id="mazestate">Choose your first move.</div>`);
 }
 if(i===6){
  let words=["YOU","MAKE","THIS","WORLD","BRIGHTER"];
  let order=[];
  puzzle("The Final Message","The last door has one final lock. Arrange the words into the sentence that feels right.",
   `<div id="wordresult" style="min-height:45px;padding:12px;border-bottom:1px solid #ffffff40;color:#edce96;font:20px 'Playfair Display'"></div>
    <div class="wordbank">${words.map((w,n)=>`<button id="word${n}" onclick="addWord(${n})">${w}</button>`).join("")}</div>
    <button class="action" onclick="checkWords()">UNLOCK THE FINAL DOOR</button>
    <button class="close" onclick="resetWords()">RESET</button>`);
 }
}
function checkText(expected){
 let a=(document.getElementById("answer").value||"").trim().toUpperCase();
 if(a===expected)solve();else feedback("Not quite. Look at the word from the other direction.");
}
function oddPick(n){
 if(n===4)solve();else feedback("Not that one. Look carefully at the shape.");
}
function showSequenceInput(){
 document.getElementById("sequence").innerText="THE SEQUENCE HAS VANISHED";
 document.getElementById("ready").style.display="none";
 document.getElementById("seqinput").innerHTML=
 `<div style="display:flex;justify-content:center;gap:8px;flex-wrap:wrap">
 ${["◆","●","▲","✦"].map(s=>`<button class="tile" style="width:58px" onclick="sequenceTap('${s}')">${s}</button>`).join("")}
 </div><div id="seqprogress" style="font-size:12px;margin-top:12px;color:#d7c18f">REPEAT THE SEQUENCE</div>`;
}
function sequenceTap(s){
 if(s===sequence[sequenceIndex]){
  sequenceIndex++;
  document.getElementById("seqprogress").innerText="CORRECT: "+sequenceIndex+" / 4";
  beep(550+sequenceIndex*100);
  if(sequenceIndex===4)solve();
 }else{
  sequenceIndex=0;feedback("Almost! Start the sequence again.");
  document.getElementById("seqprogress").innerText="TRY AGAIN: 0 / 4";
 }
}
function riddle(el,yes){
 if(yes){el.classList.add("correct");solve()}
 else{el.classList.add("wrong");feedback("Not quite. Think of something that shows places.")}
}
function flipCard(n){
 if(lock||memoryOpen.includes(n)||document.getElementById("card"+n).classList.contains("matched"))return;
 let b=document.getElementById("card"+n);b.innerText=memoryCards[n];b.classList.add("revealed");
 memoryOpen.push(n);beep(400);
 if(memoryOpen.length===2){
  lock=true;
  let [a,c]=memoryOpen;
  if(memoryCards[a]===memoryCards[c]){
   document.getElementById("card"+a).classList.add("matched");
   document.getElementById("card"+c).classList.add("matched");
   matched++;document.getElementById("pairs").innerText="PAIRS FOUND: "+matched+" / 4";
   memoryOpen=[];lock=false;beep(750);
   if(matched===4)solve();
  }else{
   setTimeout(()=>{
    document.getElementById("card"+a).innerText="?";
    document.getElementById("card"+c).innerText="?";
    document.getElementById("card"+a).classList.remove("revealed");
    document.getElementById("card"+c).classList.remove("revealed");
    memoryOpen=[];lock=false;
   },750);
  }
 }
}
const path=["RIGHT","DOWN","DOWN","RIGHT"];
function maze(dir){
 if(dir===path[mazeSteps]){
  mazeSteps++;beep(550);
  document.getElementById("mazestate").innerText="PATH FOUND: "+mazeSteps+" / 4";
  if(mazeSteps===4)solve();
 }else{
  mazeSteps=0;beep(160);
  document.getElementById("mazestate").innerText="A dead end! Start from the beginning.";
 }
}
let chosen=[];
const wordOrder=["YOU","MAKE","THIS","WORLD","BRIGHTER"];
function addWord(n){
 let word=wordOrder[n];
 if(chosen.includes(word))return;
 chosen.push(word);
 document.getElementById("word"+n).classList.add("used");
 document.getElementById("wordresult").innerText=chosen.join(" ");
}
function resetWords(){
 chosen=[];
 document.getElementById("wordresult").innerText="";
 wordOrder.forEach((w,n)=>document.getElementById("word"+n).classList.remove("used"));
}
function checkWords(){
 if(chosen.join(" ")===wordOrder.join(" "))solve();
 else feedback("The words need a little rearranging.");
}
function sparkle(){
 for(let i=0;i<65;i++){
  let x=document.createElement("div");
  x.innerText=["✦","·","✧"][Math.floor(Math.random()*3)];
  x.style.cssText=`position:fixed;z-index:30;left:${Math.random()*100}vw;top:${Math.random()*100}vh;color:#f3d59b;font-size:${12+Math.random()*18}px;pointer-events:none;animation:rise 2s ease`;
  document.body.appendChild(x);setTimeout(()=>x.remove(),2200);
 }
}
function celebrate(){
 sparkle();beep(880,.3);
 document.getElementById("celebrateText").innerText="A little magic, for a person worth celebrating.";
}
</script>
</body>
</html>
"""

components.html(html, height=1100, scrolling=True)
