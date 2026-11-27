
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="A Garden for Manisha",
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
    background: #100e14;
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
    background: #100e14;
    font-family: Georgia, serif;
    overflow: hidden;
    color: #f9e8e1;
}

.scene {
    height: 100vh;
    min-height: 720px;
    width: 100%;
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(ellipse at 50% 60%, #593344 0%, transparent 55%),
        linear-gradient(180deg, #17151f 0%, #352632 60%, #111c18 100%);
}

.ambient {
    position: absolute;
    width: 450px;
    height: 450px;
    border-radius: 50%;
    background: #e89caa;
    filter: blur(130px);
    opacity: .12;
    top: 20%;
    left: 50%;
    transform: translateX(-50%);
}

.stars {
    position: absolute;
    inset: 0;
}

.star {
    position: absolute;
    background: #ffe4cc;
    border-radius: 50%;
    animation: sparkle 3s infinite alternate;
}

@keyframes sparkle {
    from {opacity: .1; transform: scale(.6);}
    to {opacity: .9; transform: scale(1.7);}
}

/* Opening screen */

.intro {
    position: absolute;
    inset: 0;
    z-index: 20;
    background: linear-gradient(145deg,#17151f,#392533);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 25px;
    transition: 1.5s;
}

.intro.hide {
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
}

.topline {
    font-family: Arial,sans-serif;
    font-size: 10px;
    letter-spacing: 7px;
    text-transform: uppercase;
    color: #d9a89f;
    margin-bottom: 32px;
}

.intro h1 {
    font-weight: normal;
    font-size: clamp(42px,8vw,76px);
    line-height: 1.2;
    color: #f8e6dd;
}

.intro h1 span {
    color: #e9a7ac;
    font-style: italic;
}

.intro p {
    margin-top: 25px;
    line-height: 2;
    font-size: 15px;
    color: #c9b8b6;
}

.open-btn {
    margin-top: 42px;
    background: transparent;
    color: #f8dfd5;
    border: 1px solid #c9948e;
    padding: 17px 35px;
    font-size: 10px;
    letter-spacing: 4px;
    cursor: pointer;
    transition: .4s;
}

.open-btn:hover {
    background: #d69c9b;
    color: #251923;
    box-shadow: 0 0 35px #df9c9b55;
}

/* Garden */

.garden {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 72%;
    opacity: 0;
    transition: 2s;
}

.garden.show {
    opacity: 1;
}

.ground {
    position: absolute;
    bottom: -12%;
    width: 100%;
    height: 35%;
    border-radius: 50% 50% 0 0;
    background:
        radial-gradient(ellipse at 50% 0%,#526147,#233126 65%,#111a15);
    filter: blur(4px);
}

.flower {
    position: absolute;
    bottom: 9%;
    width: 180px;
    height: 410px;
    opacity: 0;
    transform-origin: bottom center;
}

.garden.show .flower {
    animation:
        grow 2.7s cubic-bezier(.2,.8,.2,1) forwards,
        sway 5s ease-in-out infinite 2.8s;
}

@keyframes grow {
    0% {
        transform: scale(.03) translateY(130px);
        opacity: 0;
    }
    100% {
        transform: scale(var(--scale,1)) translateY(0);
        opacity: 1;
    }
}

@keyframes sway {
    0%,100% { rotate: -1.5deg; }
    50% { rotate: 2deg; }
}

.plant-svg {
    width: 100%;
    height: 100%;
    overflow: visible;
}

.leaf {
    transform-box: fill-box;
    transform-origin: bottom center;
    animation: leafSway 4s ease-in-out infinite alternate;
}

@keyframes leafSway {
    from {transform: rotate(-4deg);}
    to {transform: rotate(5deg);}
}

.petal {
    opacity: 0;
    transform-box: fill-box;
    transform-origin: center bottom;
}

.garden.show .petal {
    animation: bloom 1.5s ease-out forwards;
}

@keyframes bloom {
    from {
        transform: scale(.05) rotate(-25deg);
        opacity: 0;
    }
    to {
        transform: scale(1) rotate(0);
        opacity: 1;
    }
}

/* Personal message */

.note-button {
    position: absolute;
    z-index: 8;
    bottom: 7%;
    left: 50%;
    transform: translateX(-50%);
    background: #dca5a0;
    border: none;
    color: #291c25;
    padding: 15px 27px;
    letter-spacing: 2px;
    font-size: 10px;
    cursor: pointer;
    opacity: 0;
    transition: 1s;
    white-space: nowrap;
}

.note-button.show {
    opacity: 1;
}

.note {
    position: absolute;
    inset: 0;
    z-index: 15;
    background: #17131cdd;
    backdrop-filter: blur(12px);
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 20px;
    opacity: 0;
    visibility: hidden;
    transition: 1s;
}

.note.show {
    opacity: 1;
    visibility: visible;
}

.letter {
    max-width: 490px;
    width: 100%;
    padding: 42px 30px;
    text-align: center;
    background: linear-gradient(145deg,#f6e7dd,#ead3cf);
    color: #553541;
    box-shadow: 0 20px 90px #0008;
    position: relative;
}

.letter:before {
    content: "";
    position: absolute;
    inset: 10px;
    border: 1px solid #c99b97;
    pointer-events: none;
}

.letter small {
    font-family: Arial,sans-serif;
    font-size: 9px;
    letter-spacing: 5px;
    color: #a46c70;
    text-transform: uppercase;
}

.letter h2 {
    font-size: clamp(30px,6vw,45px);
    font-weight: normal;
    font-style: italic;
    margin: 22px 0;
    color: #8c4c61;
}

.letter p {
    font-size: 15px;
    line-height: 2;
    color: #684b53;
}

.letter .signature {
    font-size: 20px;
    font-style: italic;
    margin-top: 25px;
    color: #a64d68;
}

.close {
    position: relative;
    z-index: 2;
    margin-top: 28px;
    border: 1px solid #b77e81;
    background: transparent;
    padding: 10px 24px;
    color: #684b53;
    cursor: pointer;
    font-size: 10px;
    letter-spacing: 2px;
}

.pollen {
    position: absolute;
    width: 3px;
    height: 3px;
    background: #ffe4b5;
    border-radius: 50%;
    box-shadow: 0 0 9px #ffe2ac;
    animation: float 8s linear infinite;
    pointer-events: none;
}

@keyframes float {
    0% {transform: translateY(0);opacity:0;}
    20% {opacity:.8;}
    100% {transform: translate(45px,-650px);opacity:0;}
}

@media(max-width:600px) {
    .garden {height: 63%;}
    .flower {
        width: 110px;
        height: 310px;
    }
    .letter {padding: 35px 23px;}
    .letter p {font-size: 13px;}
}
</style>
</head>

<body>

<div class="scene">

    <div class="ambient"></div>
    <div class="stars" id="stars"></div>

    <!-- Opening -->

    <div class="intro" id="intro">

        <div class="topline">A little surprise for someone special</div>

        <h1>
            Dear <span>Manisha</span>,
        </h1>

        <p>
            I wanted to give you something beautiful.<br>
            Something that would make you smile.<br>
            So I made a little world just for you.
        </p>

        <button class="open-btn" onclick="startGarden()">
            OPEN YOUR LITTLE WORLD
        </button>

    </div>

    <!-- Garden -->

    <div class="garden" id="garden">
        <div id="plants"></div>
        <div class="ground"></div>
    </div>

    <!-- Letter button -->

    <button class="note-button" id="noteButton" onclick="openNote()">
        A LITTLE LETTER FOR YOU
    </button>

    <!-- Personal letter -->

    <div class="note" id="note">

        <div class="letter">

            <small>A little note from me</small>

            <h2>For Manisha</h2>

            <p>
                If flowers could talk, I think they would tell you
                how beautiful this world becomes when you smile.

                <br><br>

                I may not always have the perfect words,
                and I may not always be able to give you
                everything you deserve...

                <br><br>

                But if I could, I'd bring you a thousand flowers,
                just to see that one smile of yours.

                <br><br>

                These flowers will eventually fade,
                but the reason I made this little garden
                will always remain special.

                <br><br>

                I hope this makes your day a little brighter.
            </p>

            <div class="signature">
                With love, just for you.
            </div>

            <button class="close" onclick="closeNote()">
                BACK TO YOUR GARDEN
            </button>

        </div>

    </div>

</div>

<script>

/* Stars */

const stars = document.getElementById("stars");

for(let i=0;i<90;i++){
    const s=document.createElement("div");
    s.className="star";
    s.style.left=Math.random()*100+"%";
    s.style.top=Math.random()*90+"%";
    s.style.animationDelay=Math.random()*4+"s";
    const size=1+Math.random()*2;
    s.style.width=size+"px";
    s.style.height=size+"px";
    stars.appendChild(s);
}

/* Flower generator */

function createRose(){

    let petals="";

    const colors=[
        "#a93655",
        "#c64d68",
        "#e17b8b",
        "#f0a4a9",
        "#d9657d"
    ];

    // Outer rose petals
    for(let i=0;i<12;i++){
        const angle=i*30;
        petals+=`
            <ellipse
                class="petal"
                cx="90"
                cy="65"
                rx="19"
                ry="39"
                fill="${colors[i%colors.length]}"
                transform="rotate(${angle} 90 100)"
                style="animation-delay:${1.5+i*.05}s"
            />
        `;
    }

    // Inner rose petals
    for(let i=0;i<9;i++){
        const angle=i*40;
        petals+=`
            <ellipse
                class="petal"
                cx="90"
                cy="80"
                rx="12"
                ry="27"
                fill="${colors[(i+2)%colors.length]}"
                transform="rotate(${angle} 90 100)"
                style="animation-delay:${2+i*.06}s"
            />
        `;
    }

    petals+=`
        <circle cx="90" cy="100" r="12" fill="#9d354f"/>
        <path d="M84 102 Q88 88 98 96 Q100 106 90 109"
            fill="#ed9a9d"/>
    `;

    return `
    <svg class="plant-svg" viewBox="0 0 180 410">

        <defs>
            <linearGradient id="stemGradient" x1="0" x2="1">
                <stop offset="0%" stop-color="#344c36"/>
                <stop offset="100%" stop-color="#82986d"/>
            </linearGradient>
        </defs>

        <path d="M90 395 Q72 240 90 100"
            stroke="url(#stemGradient)"
            stroke-width="7"
            fill="none"
            stroke-linecap="round"/>

        <g class="leaf">
            <path d="M83 300 Q20 235 32 285 Q48 320 83 300Z"
                fill="#58724b"/>
            <path d="M83 300 Q47 267 32 285"
                stroke="#a4b184" fill="none"/>
        </g>

        <g class="leaf">
            <path d="M91 245 Q157 175 150 235 Q137 272 91 245Z"
                fill="#657e51"/>
            <path d="M91 245 Q133 206 150 235"
                stroke="#a4b184" fill="none"/>
        </g>

        <g class="leaf">
            <path d="M85 355 Q37 322 42 357 Q58 381 85 355Z"
                fill="#405a3b"/>
        </g>

        <g>
            ${petals}
        </g>

    </svg>`;
}

/* Create garden */

function startGarden(){

    document.getElementById("intro").classList.add("hide");

    const garden=document.getElementById("garden");
    garden.classList.add("show");

    const plants=document.getElementById("plants");

    const flowerData=[
        {left:"5%",delay:0,scale:.75},
        {left:"20%",delay:.4,scale:.95},
        {left:"37%",delay:.8,scale:.82},
        {left:"54%",delay:1.2,scale:1.05},
        {left:"70%",delay:1.6,scale:.9},
        {left:"85%",delay:2,scale:.72}
    ];

    flowerData.forEach(f=>{

        const flower=document.createElement("div");

        flower.className="flower";
        flower.style.left=f.left;
        flower.style.setProperty("--scale",f.scale);

        flower.style.animationDelay=
            `${f.delay}s,${f.delay+2.8}s`;

        flower.innerHTML=createRose();

        plants.appendChild(flower);
    });

    // Floating golden pollen

    for(let i=0;i<35;i++){

        const p=document.createElement("div");

        p.className="pollen";
        p.style.left=Math.random()*100+"%";
        p.style.bottom=(10+Math.random()*30)+"%";
        p.style.animationDelay=Math.random()*8+"s";
        p.style.animationDuration=(6+Math.random()*8)+"s";

        garden.appendChild(p);
    }

    // Reveal personal letter button

    setTimeout(()=>{
        document.getElementById("noteButton").classList.add("show");
    },5500);

}

function openNote(){
    document.getElementById("note").classList.add("show");
}

function closeNote(){
    document.getElementById("note").classList.remove("show");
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
