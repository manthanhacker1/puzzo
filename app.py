
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>A Little Surprise For You 🌷</title>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  min-height: 100vh;
  overflow-x: hidden;
  font-family: Georgia, serif;
  background: linear-gradient(135deg,#ffe0ed,#fff1f5,#f8d5ff);
  color: #71364e;
  text-align: center;
}

.screen {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 25px;
}

h1 {
  font-size: clamp(32px,7vw,55px);
  margin-bottom: 18px;
}

p {
  font-size: 19px;
  line-height: 1.7;
}

button {
  margin-top: 30px;
  padding: 16px 32px;
  border: none;
  border-radius: 50px;
  background: #e75480;
  color: white;
  font-size: 17px;
  cursor: pointer;
  box-shadow: 0 8px 25px #e7548060;
  transition: .3s;
}

button:hover {
  transform: scale(1.08);
}

#surprise {
  display: none;
  animation: fadeIn 2s ease;
}

.bouquet {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 12px;
  margin: 35px 0;
  max-width: 500px;
}

.flower {
  font-size: clamp(55px,12vw,90px);
  animation: bloom 2s ease backwards;
  filter: drop-shadow(0 5px 8px #d46c9580);
}

.flower:nth-child(2) { animation-delay: .3s; }
.flower:nth-child(3) { animation-delay: .6s; }
.flower:nth-child(4) { animation-delay: .9s; }
.flower:nth-child(5) { animation-delay: 1.2s; }
.flower:nth-child(6) { animation-delay: 1.5s; }

.message {
  max-width: 550px;
  padding: 28px;
  background: #ffffffa8;
  border: 1px solid #fff;
  border-radius: 25px;
  box-shadow: 0 10px 35px #d77caa35;
  backdrop-filter: blur(10px);
}

.message p {
  font-size: 18px;
}

.heart {
  position: fixed;
  bottom: -30px;
  pointer-events: none;
  animation: floatUp 6s linear forwards;
  z-index: 5;
}

@keyframes bloom {
  0% { transform: scale(0) rotate(-40deg); opacity: 0; }
  70% { transform: scale(1.2); }
  100% { transform: scale(1); opacity: 1; }
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(25px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes floatUp {
  to {
    transform: translateY(-110vh) rotate(360deg);
    opacity: 0;
  }
}

.signature {
  margin-top: 22px;
  font-style: italic;
  color: #c04d79;
  font-size: 20px;
}

.music {
  position: fixed;
  bottom: 20px;
  right: 15px;
  margin: 0;
  padding: 12px 17px;
  font-size: 14px;
}
</style>
</head>

<body>

<section class="screen" id="intro">
  <div style="font-size:75px">💌</div>
  <h1>Hey Beautiful 🌷</h1>
  <p>
    I have something special for you...<br>
    A little happiness, wrapped in flowers.
  </p>
  <button onclick="openSurprise()">
    Open Your Surprise 🌸
  </button>
</section>

<section class="screen" id="surprise">

  <h1>These flowers are for you 💗</h1>

  <p>Because someone as special as you deserves a garden.</p>

  <div class="bouquet">
    <span class="flower">🌷</span>
    <span class="flower">🌸</span>
    <span class="flower">🌹</span>
    <span class="flower">🌻</span>
    <span class="flower">🌷</span>
    <span class="flower">🌺</span>
  </div>

  <div class="message">
    <h2 style="margin-bottom:18px">A little something for you ❤️</h2>

    <p>
      I wish I could give you these flowers in person,
      but until then, here's a little garden made just for you.
      <br><br>
      May your smile always be as beautiful as these flowers.
      <br><br>
      Never forget how special you are. 🌷
    </p>

    <div class="signature">
      With lots of love ❤️
    </div>
  </div>

  <p style="margin-top:30px">
    Keep smiling, my favourite human 🦋
  </p>

</section>

<button class="music" id="musicBtn" onclick="toggleMusic()">
  🎵 Play Music
</button>

<audio id="music" loop>
  <source src="music.mp3" type="audio/mpeg">
</audio>

<script>
function openSurprise() {
  document.getElementById("intro").style.display = "none";
  document.getElementById("surprise").style.display = "flex";

  createHearts();

  // Music starts after her click
  const music = document.getElementById("music");
  music.play().then(() => {
    document.getElementById("musicBtn").innerText = "⏸ Pause Music";
  }).catch(() => {});
}

function createHearts() {
  setInterval(() => {
    const heart = document.createElement("div");
    heart.className = "heart";
    heart.innerHTML = ["❤️","💕","🌸","✨","🦋"][
      Math.floor(Math.random()*5)
    ];

    heart.style.left = Math.random()*100 + "vw";
    heart.style.fontSize = (18+Math.random()*22) + "px";

    document.body.appendChild(heart);

    setTimeout(() => heart.remove(),6000);
  },350);
}

function toggleMusic() {
  const music = document.getElementById("music");
  const btn = document.getElementById("musicBtn");

  if (music.paused) {
    music.play().then(() => {
      btn.innerText = "⏸ Pause Music";
    }).catch(() => {});
  } else {
    music.pause();
    btn.innerText = "🎵 Play Music";
  }
}
</script>

</body>
</html>
