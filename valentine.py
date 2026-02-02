from flask import Flask, render_template_string

app = Flask(__name__)

YOUR_NAME = "Hardik"
THEIR_NAME = "Mansi"

LETTER_TEXT = f"""
        Dear {THEIR_NAME},
        Every moment with you is magical. 
        You make my world brighter and happier.
        I hope this Valentine's Day fills your heart with as much joy as you give me.
        Will you be my Valentine? 💖
"""

COLLAGE_PHOTOS = [
    "static/1N7A1156.JPG?auto=format&fit=crop&w=400&q=80",
    "static/IMG_4141.JPG?auto=format&fit=crop&w=400&q=80",
    "static/1N7A1243.JPG?auto=format&fit=crop&w=400&q=80"
]

FLOAT_PHOTOS = [
    "static/9c4f3ffb-6e99-4c9d-bd33-d9e858f2c89e.JPG?auto=format&fit=crop&w=400&q=80",
    "static/IMG_4270.JPG?auto=format&fit=crop&w=400&q=80",
    "static/IMG_3313.JPG?auto=format&fit=crop&w=400&q=80",
    "static/IMG_4150.JPG?auto=format&fit=crop&w=400&q=80"
]

# Generate collage HTML in Python to avoid $ conflicts
collage_html = "".join([f'<img src="{url}"/>' for url in COLLAGE_PHOTOS])

# Generate float photos array as JS string
float_photos_js = "[" + ",".join([f'"{url}"' for url in FLOAT_PHOTOS]) + "]"

@app.route("/")
def letter():
    return render_template_string(f"""
<!DOCTYPE html>
<html>
<head>
<title>💌 Manhar Forever</title>
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap" rel="stylesheet">
<style>
body {{
    background:url('static/IMG_4148.JPG');
    background-size:cover;
    background-position:center;
    background-repeat:no-repeat;
    background-attatchment:fixed;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
    margin:0;
    font-family:Arial, sans-serif;
    overflow:hidden;
}}
.letter {{
    background:rgba(255,255,255,0.85);
    padding:30px;
    border-radius:20px;
    width:90%;
    max-width:500px;
    position:relative;
    text-align:left;
    box-shadow:0 0 20px rgba(0,0,0,0.1);
}}
#text {{
    font-family:'Great Vibes', cursive;
    font-size:22px;
    color:#e6005c;
    min-height:200px;
}}
.buttons {{
    margin-top:20px;
    text-align:center;
}}
button {{
    padding:12px 25px;
    margin:10px;
    border:none;
    border-radius:12px;
    font-size:16px;
    cursor:pointer;
}}
#yes {{background:#ff4d6d;color:white;}}
#no {{
    background:#ccc;
    color:#666;
    position:absolute;
    top:50%;
    left:50%;
    cursor:not-allowed;
}}
.collage {{
    display:grid;
    grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
    gap:10px;
    margin-top:20px;
}}
.collage img {{
    width: 100%;
    height: 250px; /* fixed height to crop all images */
    object-fit: cover; /* crops while maintaining aspect ratio */
    object-position:left center;
    border-radius: 15px;
    transition: transform 0.3s;
}}
.collage img:hover {{
    transform: scale(1.1) rotate(5deg);
}}
.message {{
    font-family:'Great Vibes', cursive;
    font-size:28px;
    color:#e6005c;
    margin-top:20px;
    text-align:center;
}}
.floating-img {{
    position:absolute;
    border-radius:15px;
    opacity:0.9;
    pointer-events:none;
    transition: transform 0.3s;
}}

@keyframes heartbeat {{
    0%,100% {{ transform: scale(1); }}
    25%,75% {{ transform: scale(1.2); }}
    50% {{ transform: scale(1); }}
}}
.heartbeat {{
    display:inline-block;
    animation: heartbeat 1s infinite;
}}
                                                                   
</style>
</head>
<body>
<div class="letter" id="letter">
    <div id="text"></div>
    <div class="buttons" id="buttons" style="display:none;">
        <button id="yes" onclick="showCollage()">Yes 💖</button>
        <button id="no">No 💖</button>
    </div>
</div>

<script>
// Typewriter effect
const text = `{LETTER_TEXT}`;
let i = 0;
function typeLetter(){{
    if(i < text.length){{
        document.getElementById("text").innerHTML += text.charAt(i);
        i++;
        setTimeout(typeLetter, 50);
    }} else {{
        document.getElementById("buttons").style.display = "block";
    }}
}}
typeLetter();

// No button float
setInterval(function(){{
    const n = document.getElementById("no");
    const letter = document.getElementById("letter");
    const maxX = letter.clientWidth - n.offsetWidth;
    const maxY = letter.clientHeight - n.offsetHeight;
    n.style.left = Math.random()*maxX + "px";
    n.style.top = Math.random()*maxY + "px";
}}, 800);

// Show collage + floating images
const floatPhotos = {float_photos_js};

function showCollage(){{
    const letter = document.getElementById("letter");
    letter.innerHTML = `
        <div class="message heartbeat">Happy Valentine's Day 💖</div>
        <div class="collage">
            {collage_html}
        </div>
        <div class="message">You make every moment brighter, {THEIR_NAME}! 💕</div>
    `;

    // Floating small images
    setInterval(function(){{
        const img = document.createElement("img");
        img.src = floatPhotos[Math.floor(Math.random()*floatPhotos.length)];
        img.className = "floating-img";
        img.style.width = 40 + Math.random()*20 + "px"; // 40-60px
        img.style.top = window.innerHeight + "px";
        img.style.left = Math.random()*window.innerWidth + "px";
        img.style.opacity = 0.7 + Math.random()*0.3;
        document.body.appendChild(img);

        let dx = (Math.random()*2-1);
        let dy = -(0.5 + Math.random()*1);
        let angle = 0;
        let move = setInterval(function(){{
            let x = parseFloat(img.style.left);
            let y = parseFloat(img.style.top);
            img.style.left = x+dx + "px";
            img.style.top = y+dy + "px";
            angle += 1;
            img.style.transform = "rotate("+angle+"deg)";
            img.style.opacity -= 0.002;
            if(y < -100 || img.style.opacity <= 0){{
                clearInterval(move);
                img.remove();
            }}
        }}, 30);
    }}, 400);
}}
</script>
</body>
</html>
""")

if __name__ == "__main__":
    app.run(debug=True)
