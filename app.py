from flask import Flask, render_template_string

app = Flask(__name__)

HER_NAME = "Geetanjali Dutta Paul"

HTML = f"""
<!DOCTYPE html>
<html>
<head>
<title>For You ❤️</title>

<script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>

<style>
body {{
    margin: 0;
    height: 100vh;
    background: linear-gradient(135deg, #ff4e8a, #ff9a9e);
    display: flex;
    justify-content: center;
    align-items: center;
    font-family: 'Comic Sans MS', cursive;
}}

.card {{
    background: rgba(255,255,255,0.95);
    padding: 40px;
    border-radius: 25px;
    text-align: center;
    box-shadow: 0 0 30px rgba(0,0,0,0.2);
}}

button {{
    padding: 15px 30px;
    margin: 15px;
    font-size: 20px;
    border-radius: 40px;
    border: none;
    cursor: pointer;
}}

#yes {{
    background: #ff3366;
    color: white;
}}

#no {{
    background: #999;
    color: white;
    position: absolute;
}}
</style>
</head>

<body>

<div class="card" id="card">
    <h1>Will you be my Valentine, {HER_NAME}? 💖</h1>
    <button id="yes" onclick="accept()">Yes 💕</button>
    <button id="no" onmouseover="runAway()">No 😄</button>
</div>

<audio id="music" loop>
  <source src="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3">
</audio>

<script>
function runAway() {{
    const b = document.getElementById("no");
    b.style.left = Math.random() * 80 + "vw";
    b.style.top = Math.random() * 80 + "vh";
}}

function accept() {{
    document.getElementById("card").innerHTML =
    `<h1>You just made my February ❤️</h1>
     <p>
     So it’s a <b>YES</b> already 🥰<br><br>
     Valentine’s Day is still <b>13 days away</b>…<br>
     but I couldn’t wait any longer 💖<br><br>
     Consider this an <b>early promise</b> 💍
     </p>`;

    document.getElementById("music").play();

    confetti({{
        particleCount: 300,
        spread: 120
    }});
}}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)

