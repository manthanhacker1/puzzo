
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="A Garden For You",
    page_icon="🌹",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
header, footer, #MainMenu,
[data-testid="stHeader"] {
    display: none !important;
}
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}
[data-testid="stAppViewContainer"] {
    background: #100f16;
}
</style>
""", unsafe_allow_html=True)

html = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    overflow: hidden;
    font-family: Georgia, serif;
    color: #fff4ed;
    background: #100f16;
}

.scene {
    height: 100vh;
    min-height: 700px;
    width: 100%;
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(ellipse at 50% 75%, #493040 0%, transparent 55%),
        linear-gradient(180deg, #171923 0%, #322332 55%, #151a19 100%);
}

.glow {
    position: absolute;
    width: 450px;
    height: 450px;
    top: 5%;
    left: 50%;
    transform: translateX(-50%);
    background: #f7b9a0;
    opacity: .08;
    filter: blur(100px);
    border-radius: 50%;
}

.stars {
    position: absolute;
    inset: 0;
    pointer-events: none;
}

.star {
    position: absolute;
    width: 2px;
    height: 2px;
    background: #ffe4c9;
    border-radius: 50%;
    animation: twinkle 3s infinite alternate;
}

@keyframes twinkle {
    from { opacity: .15; transform: scale(.7); }
    to { opacity: .9; transform: scale(1.8); }
}

.intro {
    position: absolute;
    z-index: 10;
    inset: 0;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 25px;
    background: linear-gradient(180deg, #171923, #29202c);
    transition: opacity 1.5s, visibility 1.5s;
}

.intro.hide {
    opacity: 0;
    visibility: hidden;
}

.eyebrow {
    font-family: Arial, sans-serif;
    text-transform: uppercase;
    letter-spacing: 6px;
    font-size: 10px;
    color: #e5bca7;
    margin-bottom: 30px;
}

h1 {
    font-size: clamp(38px, 7vw, 70px);
    font-weight: normal;
    line-height: 1.15;
    color: #f8e6d9;
}

.intro p {
    margin-top: 22px;
    font-size: 17px;
    color: #c8b4b0;
    line-height: 1.8;
}

.open {
    margin-top: 45px;
    border: 1px solid #d9ad9c;
    background: transparent;
    color: #f8e6d9;
    padding: 17px 35px;
    letter-spacing: 3px;
    text-transform: uppercase;
    font-size: 10px;
    cursor: pointer;
    transition: .4s;
}

.open:hover {
    background: #d9ad9c;
    color: #211923;
    box-shadow: 0 0 35px #d9ad9c55;
}

.garden {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 75%;
    opacity: 0;
    transition: opacity 2s;
}

.garden.show {
    opacity: 1;
}

.ground {
    position: absolute;
    bottom: -5%;
    width: 100%;
    height: 24%;
    background: radial-gradient(ellipse at 50% 0%, #495444, #18221d 70%);
    border-radius: 50% 50% 0 0;
    filter: blur(5px);
}

.flower {
    position: absolute;
    bottom: 12%;
    width: 190px;
    height: 440px;
    transform-origin: bottom center;
    transform: scale(0.05);
    opacity: 0;
}

.garden.show .flower {
    animation: grow 2.8s cubic-bezier(.2,.8,.2,1) forwards,
               sway 5s ease-in-out infinite 2.8s;
}

@keyframes grow {
    0% {
        transform: scale(0.05) translateY(100px);
        opacity: 0;
    }
    100% {
        transform: scale(var(--scale, 1)) translateY(0);
        opacity: 1;
    }
}

@keyframes sway {
    0%, 100% { rotate: -1deg; }
    50% { rotate: 2deg; }
}

.petal {
    transform-box: fill-box;
    transform-origin: center bottom;
    opacity: 0;
}

.garden.show .petal {
    animation: petalOpen 1.4s ease-out forwards;
}

@keyframes petalOpen {
    0% {
        transform: scale(.05) rotate(-20deg);
        opacity: 0;
    }
    100% {
        transform: scale(1) rotate(0);
        opacity: 1;
    }
}

.leaf {
    transform-box: fill-box;
    transform-origin: bottom center;
    animation: leafMove 4s ease-in-out infinite alternate;
}

@keyframes leafMove {
    from { transform: rotate(-3deg); }
    to { transform: rotate(4deg); }
}

.pollen {
    position: absolute;
    bottom: 20%;
    width: 3px;
    height: 3px;
    border-radius: 50%;
    background: #ffe0a9;
    box-shadow: 0 0 10px #ffdfad;
    animation: float 8s linear infinite;
    pointer-events: none;
}

@keyframes float {
    0% {
        transform: translate(0,0);
        opacity: 0;
    }
    20% { opacity: .8; }
    100% {
        transform: translate(60px,-650px);
        opacity: 0;
    }
}

.letter {
    position: absolute;
    z-index: 5;
    top: 7%;
    left: 50%;
    transform: translate(-50%,30px);
    width: min(90%,430px);
    text-align: center;
    opacity: 0;
    transition: 2s;
    pointer-events: none;
}

.letter.show {
    opacity: 1;
    transform: translate(-50%,0);
}

.letter small {
    letter-spacing: 5px;
    text-transform: uppercase;
    color: #dfb9a4;
    font: 10px Arial,sans-serif;
}

.letter h2 {
    margin: 17px 0;
    font-size: clamp(25px,5vw,39px);
    font-weight: normal;
    color: #f9e6d8;
}

.letter p {
    color: #d3c2be;
    font-size: 15px;
    line-height: 1.9;
}

.signature {
    margin-top: 20px;
    font-style: italic;
    color: #e5b49f;
    font-size: 19px;
}

@media(max-width:600px) {
    .garden { height: 65%; }
    .flower {
        width: 125px;
        height: 320px;
    }
    .letter { top: 4%; }
    .letter p { font-size: 12px; }
}
</style>
</head>

<body>
<div class="scene">

    <div class="glow"></div>
    <div class="stars" id="stars"></div>

    <div class="intro" id="intro">
        <div class="eyebrow">A little something, just for you</div>

        <h1>Some flowers<br>for someone special.</h1>

        <p>
            If I could, I'd bring you a garden.<br>
            Until then, let me bring one to you.
        </p>

        <button class="open" onclick="startGarden()">
            Discover your garden
        </button>
    </div>

    <div class="letter" id="letter">
        <small>Made with love</small>

        <h2>For You, Beautiful</h2>

        <p>
            Some things are too beautiful to be put into words.
            Flowers are one of them.
            And somehow, so are you.

            <br><br>

            I wish I could hand you these in person,
            see your smile, and make this moment real.

            <br><br>

            Until that day, here's a little piece of beauty
            that belongs entirely to you.
        </p>

        <div class="signature">
            Always thinking of you.
        </div>
    </div>

    <div class="garden" id="garden">
        <div id="plants"></div>
        <div class="ground"></div>
    </div>

</div>

<script>
const starContainer = document.getElementById("stars");

for (let i = 0; i < 75; i++) {
    let star = document.createElement("div");
    star.className = "star";
    star.style.left = Math.random() * 100 + "%";
    star.style.top = Math.random() * 85 + "%";
    star.style.animationDelay = Math.random() * 4 + "s";
    starContainer.appendChild(star);
}

function makeFlower(type) {
    let petals = "";
    let count = type === "rose" ? 22 : type === "tulip" ? 8 : 14;

    for (let i = 0; i < count; i++) {
        let angle = (360 / count) * i;
        let color;

        if (type === "rose") {
            color = ["#b94760", "#e58b91", "#f2b0a9"][i % 3];
        } else if (type === "tulip") {
            color = i % 2 === 0 ? "#bd5265" : "#e99098";
        } else {
            color = i % 2 === 0 ? "#f4d5c0" : "#e7a3a2";
        }

        let rx = type === "rose" ? 15 : type === "tulip" ? 19 : 12;
        let ry = type === "rose" ? 40 : type === "tulip" ? 43 : 36;

        petals += `
            <ellipse class="petal"
                cx="95"
                cy="80"
                rx="${rx}"
                ry="${ry}"
                fill="${color}"
                transform="rotate(${angle} 95 105)"
                style="animation-delay:${1.8 + i * .035}s;"
            />
        `;
    }

    let center = type === "rose"
        ? `<circle cx="95" cy="105" r="23" fill="#a83e54"/>
           <path d="M85 110 Q95 85 106 105 Q99 117 90 115"
           fill="#e6a18e"/>`
        : type === "tulip"
        ? `<ellipse cx="95" cy="105" rx="12" ry="15" fill="#b94e57"/>`
        : `<circle cx="95" cy="105" r="13" fill="#b98143"/>
           <circle cx="95" cy="105" r="7" fill="#e6c278"/>`;

    return `
        <svg class="plant-svg" viewBox="0 0 190 440">
            <defs>
                <linearGradient id="stem${type}" x1="0" x2="1">
                    <stop offset="0%" stop-color="#304c38"/>
                    <stop offset="100%" stop-color="#82946a"/>
                </linearGradient>
            </defs>

            <path d="M95 405 Q78 280 95 110"
                fill="none"
                stroke="url(#stem${type})"
                stroke-width="7"
                stroke-linecap="round"/>

            <g class="leaf">
                <path d="M90 315 Q22 245 36 302 Q48 337 90 315Z"
                    fill="#526d48"/>
                <path d="M89 315 Q48 288 36 302"
                    fill="none" stroke="#a0ae7c" stroke-width="1"/>
            </g>

            <g class="leaf">
                <path d="M96 260 Q165 190 152 251 Q140 281 96 260Z"
                    fill="#647d50"/>
                <path d="M96 260 Q136 227 152 251"
                    fill="none" stroke="#a0ae7c" stroke-width="1"/>
            </g>

            <g class="leaf">
                <path d="M92 365 Q37 326 46 365 Q61 389 92 365Z"
                    fill="#415d3d"/>
            </g>

            <g>
                ${petals}
                ${center}
            </g>
        </svg>
    `;
}

function startGarden() {
    document.getElementById("intro").classList.add("hide");

    const garden = document.getElementById("garden");
    garden.classList.add("show");

    const plants = document.getElementById("plants");

    const flowers = [
        {type:"rose", left:"12%", delay:0, scale:.85},
        {type:"tulip", left:"30%", delay:.5, scale:1},
        {type:"daisy", left:"49%", delay:1, scale:.92},
        {type:"rose", left:"68%", delay:1.5, scale:1.05},
        {type:"tulip", left:"84%", delay:2, scale:.8}
    ];

    flowers.forEach(f => {
        const el = document.createElement("div");
        el.className = "flower";
        el.style.left = f.left;
        el.style.setProperty("--scale", f.scale);
        el.style.animationDelay =
            f.delay + "s," + (f.delay + 2.8) + "s";
        el.innerHTML = makeFlower(f.type);
        plants.appendChild(el);
    });

    for (let i = 0; i < 30; i++) {
        const pollen = document.createElement("div");
        pollen.className = "pollen";
        pollen.style.left = Math.random() * 100 + "%";
        pollen.style.animationDelay = Math.random() * 8 + "s";
        pollen.style.animationDuration = (6 + Math.random() * 6) + "s";
        garden.appendChild(pollen);
    }

    setTimeout(() => {
        document.getElementById("letter").classList.add("show");
    }, 5000);
}
</script>

</body>
</html>
"""

components.html(
    html,
    height=850,
    scrolling=False
)
