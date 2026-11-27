
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Manisha's Secret Garden",
    page_icon="🌷",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    #MainMenu, footer, header {visibility: hidden;}
    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }
    iframe {
        border: none !important;
    }
</style>
""", unsafe_allow_html=True)

html = r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;1,500&display=swap');

* { box-sizing: border-box; }

body {
    margin: 0;
    background: #090e1c;
    color: #fff;
    font-family: 'DM Sans', sans-serif;
}

#game {
    min-height: 850px;
    padding: 30px 18px 50px;
    position: relative;
    overflow: hidden;
    text-align: center;
    background:
      radial-gradient(ellipse at 50% 110%, #263d45 0%, transparent 55%),
      radial-gradient(ellipse at 15% 10%, #35264c 0%, transparent 40%),
      linear-gradient(160deg, #101326, #101e2b 60%, #142b31);
}

#game:before {
    content: "";
    position: absolute;
    inset: 0;
    opacity: .45;
    pointer-events: none;
    background-image:
      radial-gradient(2px 2px at 10% 20%, white, transparent),
      radial-gradient(2px 2px at 75% 15%, white, transparent),
      radial-gradient(1px 1px at 45% 35%, white, transparent),
      radial-gradient(2px 2px at 90% 60%, white, transparent),
      radial-gradient(1px 1px at 20% 75%, white, transparent),
      radial-gradient(2px 2px at 65% 80%, white, transparent);
}

.content {
    position: relative;
    z-index: 2;
    max-width: 700px;
    margin: auto;
}

.eyebrow {
    color: #e9c9a8;
    font-size: 11px;
    letter-spacing: 4px;
    text-transform: uppercase;
    margin-top: 18px;
}

h1 {
    font-family: 'Playfair Display', serif;
    font-weight: 500;
    font-size: clamp(38px, 7vw, 65px);
    margin: 15px 0 10px;
    line-height: 1.1;
}

h1 span {
    color: #f2c8d7;
    font-style: italic;
}

.subtitle {
    color: #c2c6d2;
    font-size: 15px;
    line-height: 1.7;
    max-width: 490px;
    margin: 15px auto 25px;
}

.panel {
    background: rgba(255,255,255,.065);
    border: 1px solid rgba(255,255,255,.14);
    border-radius: 22px;
    padding: 22px;
    backdrop-filter: blur(12px);
    margin: 20px auto;
}

.primary {
    border: 0;
    border-radius: 50px;
    padding: 14px 27px;
    color: #241b29;
    background: linear-gradient(120deg, #f7d8c5, #edb9d0);
    font-size: 14px;
    font-weight: 700;
    cursor: pointer;
    transition: .25s;
    box-shadow: 0 8px 30px #e8a9c52b;
}

.primary:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 35px #e8a9c55c;
}

#progress-wrap {
    width: min(100%, 440px);
    margin: 20px auto;
}

.progress-label {
    display: flex;
    justify-content: space-between;
    color: #d9d5e1;
    font-size: 12px;
    margin-bottom: 8px;
}

.track {
    height: 7px;
    background: #ffffff1a;
    border-radius: 20px;
    overflow: hidden;
}

#bar {
    height: 100%;
    width: 0%;
    background: linear-gradient(90deg, #f3c3d1, #f4d6aa);
    border-radius: 20px;
    transition: width .4s;
}

#garden {
    height: 320px;
    max-width: 620px;
    margin: 15px auto;
    position: relative;
    border-radius: 25px;
    overflow: hidden;
    border: 1px solid #ffffff20;
    background:
      radial-gradient(ellipse at 50% 100%, #34504b 0%, transparent 60%),
      linear-gradient(180deg, #172039, #1a3540);
}

#garden:before {
    content: "";
    position: absolute;
    bottom: -75px;
    left: -10%;
    width: 120%;
    height: 160px;
    border-radius: 50%;
    background: #203d38;
    box-shadow: 0 -15px 50px #6b9a7430;
}

.moon {
    position: absolute;
    right: 12%;
    top: 35px;
    width: 55px;
    height: 55px;
    border-radius: 50%;
    background: #f8e8c8;
    box-shadow: 0 0 35px #f8e8c86b;
}

.flower {
    position: absolute;
    bottom: 45px;
    font-size: 32px;
    filter: drop-shadow(0 0 8px #f3b8d1);
    animation: sway 4s ease-in-out infinite alternate;
}
.flower.one { left: 13%; }
.flower.two { left: 75%; bottom: 60px; animation-delay: .6s; }
.flower.three { left: 43%; bottom: 25px; animation-delay: 1s; }

@keyframes sway {
    from { transform: rotate(-9deg); }
    to { transform: rotate(9deg); }
}

.firefly {
    position: absolute;
    z-index: 4;
    width: 34px;
    height: 34px;
    border: none;
    border-radius: 50%;
    background: radial-gradient(circle, #fffbd3 0%, #f7d77c 25%, #e9bb4b55 60%, transparent 72%);
    box-shadow: 0 0 22px 8px #f5d36a45;
    cursor: pointer;
    animation: float 2.4s ease-in-out infinite alternate;
    transition: opacity .2s;
}

.firefly:after {
    content: "✦";
    position: absolute;
    color: #fff9d9;
    font-size: 18px;
    left: 9px;
    top: 5px;
}

@keyframes float {
    from { transform: translateY(-8px); }
    to { transform: translateY(10px); }
}

#feedback {
    min-height: 65px;
    color: #f1d6df;
    font-family: 'Playfair Display', serif;
    font-size: 19px;
    line-height: 1.5;
    padding: 12px;
}

#final {
    display: none;
    animation: appear 1.2s ease both;
}

@keyframes appear {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.final-card {
    background: linear-gradient(145deg, #fff2e8, #f5dce7);
    color: #382838;
    border-radius: 25px;
    padding: 30px 24px;
    margin: 20px auto;
    box-shadow: 0 15px 60px #0005;
}

.final-card h2 {
    font-family: 'Playfair Display', serif;
    font-size: 34px;
    font-weight: 500;
    margin: 8px 0 15px;
}

.final-card p {
    line-height: 1.8;
    font-size: 15px;
}

#certificate {
    border: 1px dashed #b98b9f;
    padding: 15px;
    margin-top: 20px;
    border-radius: 15px;
    font-size: 12px;
    letter-spacing: 1px;
}

#restart {
    margin-top: 15px;
    background: transparent;
    color: #e9c9d7;
    border: 1px solid #ffffff55;
    border-radius: 30px;
    padding: 11px 20px;
    cursor: pointer;
}

.small {
    font-size: 11px;
    color: #aeb4c6;
    margin-top: 18px;
}

@media(max-width: 480px) {
    #game { padding: 20px 12px 35px; }
    #garden { height: 290px; }
    .panel { padding: 17px; }
}
</style>
</head>
<body>
<div id="game">
  <div class="content">

    <div class="eyebrow">A little mission made just for you</div>
    <h1>The Secret<br><span>Garden</span></h1>

    <div class="subtitle" id="intro">
      Manisha, this garden has been hiding five little lights.
      Your mission is to find them all. Each one has a little
      something waiting just for you.
    </div>

    <div id="start-panel" class="panel">
      <div style="font-size:13px;color:#f0d6e0;letter-spacing:2px;">
        YOUR SECRET MISSION
      </div>
      <h2 style="font-family:'Playfair Display';font-weight:500;">
        Catch 5 fireflies
      </h2>
      <p style="color:#c4c6d3;font-size:13px;line-height:1.7;">
        Look closely inside the garden. Tap or click each glowing
        firefly before it disappears.
      </p>
      <button class="primary" onclick="startGame()">ACCEPT THE MISSION</button>
    </div>

    <div id="play-area" style="display:none;">
      <div id="progress-wrap">
        <div class="progress-label">
          <span>GARDEN PROGRESS</span>
          <span id="count">0 / 5 FOUND</span>
        </div>
        <div class="track"><div id="bar"></div></div>
      </div>

      <div id="garden">
        <div class="moon"></div>
        <div class="flower one">✿</div>
        <div class="flower two">✿</div>
        <div class="flower three">✿</div>
      </div>

      <div id="feedback">Your first little light is waiting...</div>
    </div>

    <div id="final">
      <div class="final-card">
        <div style="font-size:12px;letter-spacing:3px;color:#986c82;">
          MISSION COMPLETE
        </div>
        <h2>You found them all, Manisha.</h2>
        <p>
          You came looking for five little lights.
          But here's a thought: some people bring their own
          light wherever they go.
        </p>
        <p>
          You have a way of making ordinary moments feel
          a little more beautiful. I hope you never forget
          how special that is.
        </p>
        <p style="font-family:'Playfair Display';font-size:21px;">
          Keep being wonderfully you.
        </p>
        <div id="certificate">
          <strong>OFFICIALLY CERTIFIED</strong><br><br>
          Keeper of the Secret Garden<br>
          <span style="font-family:'Playfair Display';font-size:23px;">
            Manisha
          </span><br><br>
          Awarded for finding all five lights
        </div>
      </div>
      <p style="color:#e7c9d6;font-family:'Playfair Display';font-size:20px;">
        P.S. The garden looks better because you visited.
      </p>
      <button id="restart" onclick="location.reload()">PLAY AGAIN</button>
    </div>

    <div class="small">A tiny corner of the internet, made just for Manisha.</div>
  </div>
</div>

<script>
const compliments = [
  "One found. A little reminder: your smile is someone's favourite view.",
  "Two found. You make even the simplest moments feel memorable.",
  "Three found. Never underestimate the good energy you bring.",
  "Four found. The world needs more people who are simply, genuinely you.",
  "Five found. Looks like the garden was waiting for its favourite person."
];

const positions = [
  [18, 25], [68, 20], [45, 55], [80, 65], [25, 70],
  [55, 35], [12, 50], [72, 42], [38, 18], [88, 30]
];

let found = 0;
let active = false;
let usedPositions = [];

function startGame() {
    document.getElementById("start-panel").style.display = "none";
    document.getElementById("play-area").style.display = "block";
    active = true;
    spawnFirefly();
}

function spawnFirefly() {
    if (!active || found >= 5) return;

    const garden = document.getElementById("garden");
    const old = document.querySelector(".firefly");
    if (old) old.remove();

    let available = positions.filter((p, i) => !usedPositions.includes(i));
    if (available.length === 0) usedPositions = [];

    let index;
    do {
        index = Math.floor(Math.random() * positions.length);
    } while (usedPositions.includes(index));

    usedPositions.push(index);

    const pos = positions[index];
    const fly = document.createElement("button");
    fly.className = "firefly";
    fly.setAttribute("aria-label", "Catch firefly");
    fly.style.left = pos[0] + "%";
    fly.style.top = pos[1] + "%";

    fly.onclick = function() {
        if (!active) return;
        found++;

        document.getElementById("count").innerText = found + " / 5 FOUND";
        document.getElementById("bar").style.width = (found * 20) + "%";
        document.getElementById("feedback").innerText = compliments[found - 1];

        fly.remove();

        if (found === 5) {
            active = false;
            setTimeout(showFinal, 1300);
        } else {
            setTimeout(spawnFirefly, 650);
        }
    };

    garden.appendChild(fly);
}

function showFinal() {
    document.getElementById("play-area").style.display = "none";
    document.getElementById("final").style.display = "block";
    confetti();
}

function confetti() {
    const colors = ["#f5d0df", "#f7d98b", "#d9e8c5", "#ffffff"];
    for (let i = 0; i < 55; i++) {
        const bit = document.createElement("div");
        bit.style.position = "fixed";
        bit.style.zIndex = "20";
        bit.style.left = Math.random() * 100 + "vw";
        bit.style.top = "-15px";
        bit.style.width = "7px";
        bit.style.height = "7px";
        bit.style.borderRadius = "50%";
        bit.style.background = colors[Math.floor(Math.random() * colors.length)];
        bit.style.pointerEvents = "none";
        bit.style.transition = "transform 3s linear, opacity 3s";
        document.body.appendChild(bit);

        setTimeout(() => {
            bit.style.transform =
              "translateY(" + (window.innerHeight + 50) + "px) rotate(500deg)";
            bit.style.opacity = "0";
        }, 50);

        setTimeout(() => bit.remove(), 3300);
    }
}
</script>
</body>
</html>
"""

components.html(html, height=900, scrolling=False)
