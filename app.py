
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="A Little Surprise 🌷",
    page_icon="🌷",
    layout="wide"
)

html = """
<!DOCTYPE html>
<html>
<head>
<style>
body {
    background: linear-gradient(135deg,#ffe0ed,#fff1f5);
    font-family: Georgia,serif;
    text-align:center;
    color:#71364e;
}
.container { padding:50px 15px; }
h1 { font-size:40px; }
button {
    background:#e75480;
    color:white;
    border:0;
    border-radius:40px;
    padding:16px 30px;
    font-size:18px;
    cursor:pointer;
}
#gift { display:none; }
.flowers { font-size:65px; margin:35px 0; }
.card {
    background:#ffffffbb;
    padding:25px;
    border-radius:25px;
    max-width:500px;
    margin:auto;
    line-height:1.8;
}
</style>
</head>
<body>
<div class="container" id="intro">
    <h1>Hey Beautiful 🌷</h1>
    <p>I have something special for you...</p>
    <button onclick="openGift()">Open Your Surprise 💌</button>
</div>

<div class="container" id="gift">
    <h1>These flowers are for you ❤️</h1>
    <div class="flowers">🌷 🌸 🌹 🌻 🌺</div>
    <div class="card">
        <h2>A little something for you</h2>
        I wish I could give you these flowers in person,
        but until then, here's a little garden made just for you.
        <br><br>
        May your smile always be as beautiful as these flowers.
        <br><br>
        Never forget how special you are. ❤️
        <h3>With lots of love 💗</h3>
    </div>
</div>

<script>
function openGift() {
    document.getElementById("intro").style.display="none";
    document.getElementById("gift").style.display="block";
}
</script>
</body>
</html>
"""

components.html(html, height=850, scrolling=True)
