import sqlite3
from flask import Flask, request, redirect, url_for, session, render_template_string
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'gaming_portal_secret_key'

def init_db():
    conn = sqlite3.connect('games.db')
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password TEXT)')
    conn.commit()
    conn.close()

BASE_STYLE = """
<style>
    body { margin: 0; font-family: 'Segoe UI', sans-serif; background: #0b0e14; color: #e2e8f0; }
    nav { background: #131823; padding: 15px 40px; display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #00f2fe; }
    .logo { font-size: 24px; font-weight: bold; color: #00f2fe; text-decoration: none; }
    .nav-links a { color: #fff; text-decoration: none; margin-left: 20px; }
    .btn { background: linear-gradient(45deg, #00f2fe, #4facfe); color: #0b0e14; padding: 10px 20px; border-radius: 6px; font-weight: bold; text-decoration: none; border: none; cursor: pointer; display: inline-block; }
    .btn-danger { background: #ef4444; color: white; }
    .container { max-width: 1000px; margin: 40px auto; padding: 0 20px; }
    .banner { background: #1a202c; padding: 40px; border-radius: 15px; text-align: center; border: 1px solid #00f2fe44; margin-bottom: 40px; }
    .banner h1 { color: #00f2fe; margin-bottom: 10px; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 25px; }
    .card { background: #161b26; border: 1px solid #2d3748; border-radius: 12px; padding: 25px; text-align: center; }
    .form-box { max-width: 400px; margin: 60px auto; background: #161b26; padding: 30px; border-radius: 12px; border: 1px solid #00f2fe44; }
    .inp { width: 100%; padding: 12px; margin: 10px 0 20px 0; background: #0b0e14; border: 1px solid #2d3748; color: white; border-radius: 6px; box-sizing: border-box; }
    .error { color: #ef4444; background: #ef444422; padding: 10px; border-radius: 6px; margin-bottom: 15px; text-align: center; }
    canvas { background: #05070a; border: 2px solid #00f2fe; border-radius: 10px; display: block; margin: 20px auto; }
</style>
"""

NAVBAR = """
<nav>
    <a href="/" class="logo">🎮 NEXUS GAMING</a>
    <div class="nav-links">
        <a href="/">Home</a>
        {% if user %}
            <span style="color: #00f2fe; margin-left: 20px;">👤 {{ user }}</span>
            <a href="/logout" class="btn btn-danger">Chiqish</a>
        {% else %}
            <a href="/login">Kirish</a>
            <a href="/register" class="btn">Ro'yxatdan o'tish</a>
        {% endif %}
    </div>
</nav>
"""

HOME_HTML = BASE_STYLE + NAVBAR + """
<div class="container">
    <div class="banner">
        <h1>Haqiqiy Brauzer O'yinlari</h1>
        <p>O'yinni tanlang va hoziroq o'ynashni boshlang!</p>
    </div>
    <div class="grid">
        <div class="card">
            <h2>🐍 Neon Iloncha</h2>
            <p>Olmalarni yeb ilonchani o'stiring.</p>
            <a href="/play/snake" class="btn">O'ynash</a>
        </div>
        <div class="card">
            <h2>🔢 Sirli Sonni Top</h2>
            <p>1 dan 100 gacha yashiringan sonni toping.</p>
            <a href="/play/guess" class="btn">O'ynash</a>
        </div>
        <div class="card">
            <h2>✂️ Tosh, Qaychi, Qog'oz</h2>
            <p>Botga qarshi tezkor bellashuv.</p>
            <a href="/play/rps" class="btn">O'ynash</a>
        </div>
    </div>
</div>
"""


SNAKE_HTML = BASE_STYLE + NAVBAR + """
<div class="container" style="text-align: center;">
    <h2>🐍 Ochko: <span id="score" style="color: #00f2fe;">0</span></h2>
    <p>Klaviatura strelkalari bilan boshqaring</p>
    <canvas id="game" width="400" height="400"></canvas>
    <a href="/play/snake" class="btn">Qaytadan</a>
    <a href="/" class="btn" style="background: #2d3748; color: white;">Orqaga</a>
</div>
<script>
    const canvas = document.getElementById("game"), ctx = canvas.getContext("2d");
    let box = 20, score = 0, snake = [{x: 180, y: 200}], d;
    let food = {x: Math.floor(Math.random()*19+1)*box, y: Math.floor(Math.random()*19+1)*box};
    document.addEventListener("keydown", e => {
        if(e.keyCode == 37 && d != "RIGHT") d = "LEFT";
        else if(e.keyCode == 38 && d != "DOWN") d = "UP";
        else if(e.keyCode == 39 && d != "LEFT") d = "RIGHT";
        else if(e.keyCode == 40 && d != "UP") d = "DOWN";
    });
    function draw() {
        ctx.fillStyle = "#05070a"; ctx.fillRect(0, 0, 400, 400);
        snake.forEach((s, i) => { ctx.fillStyle = i == 0 ? "#00f2fe" : "#4facfe"; ctx.fillRect(s.x, s.y, box, box); });
        ctx.fillStyle = "#ef4444"; ctx.fillRect(food.x, food.y, box, box);
        let sx = snake[0].x, sy = snake[0].y;
        if(d == "LEFT") sx -= box; if(d == "UP") sy -= box; if(d == "RIGHT") sx += box; if(d == "DOWN") sy += box;
        if(sx == food.x && sy == food.y) { score++; document.getElementById("score").innerText = score; food = {x: Math.floor(Math.random()*19+1)*box, y: Math.floor(Math.random()*19+1)*box}; }
        else snake.pop();
        let head = {x: sx, y: sy};
        if(sx < 0 || sy < 0 || sx >= 400 || sy >= 400 || snake.some(s => s.x == head.x && s.y == head.y)) { clearInterval(game); alert("O'yin tugadi! Ochko: " + score); }
        snake.unshift(head);
    }
    let game = setInterval(draw, 120);
</script>
"""

GUESS_HTML = BASE_STYLE + NAVBAR + """
<div class="form-box" style="text-align: center;">
    <h2 style="color: #00f2fe;">🔢 Sirli Sonni Top</h2>
    <input class="inp" type="number" id="gIn" placeholder="1 dan 100 gacha son">
    <a href="javascript:void(0)" class="btn" onclick="chk()">Tekshirish</a>
    <h3 id="msg" style="color: #fbbf24;"></h3>
    <a href="/" style="color: #00f2fe;">← Orqaga</a>
</div>
<script>
    let sec = Math.floor(Math.random() * 100) + 1, att = 0;
    function chk() {
        let v = Number(document.getElementById("gIn").value), m = document.getElementById("msg"); att++;
        if(v === sec) m.innerText = "🎉 Topdingiz! Urinishlar: " + att;
        else m.innerText = v < sec ? "⬆️ Kattaroq son ayting!" : "⬇️ Kichikroq son ayting!";
    }
</script>
"""

RPS_HTML = BASE_STYLE + NAVBAR + """
<div class="form-box" style="text-align: center;">
    <h2 style="color: #00f2fe;">✂️ Tosh, Qaychi, Qog'oz</h2>
    <a href="javascript:void(0)" class="btn" onclick="rps('Tosh')">🪨 Tosh</a>
    <a href="javascript:void(0)" class="btn" onclick="rps('Qaychi')">✂️ Qaychi</a>
    <a href="javascript:void(0)" class="btn" onclick="rps('Qogoz')">📄 Qog'oz</a>
    <h3 id="res" style="color: #fbbf24; margin-top: 20px;"></h3>
    <a href="/" style="color: #00f2fe;">← Orqaga</a>
</div>
<script>
    function rps(u) {
        let c = ['Tosh', 'Qaychi', 'Qogoz'], b = c[Math.floor(Math.random()*3)];
        if(u === b) document.getElementById("res").innerText = "🤝 Durrang! Bot: " + b;
        else if((u=='Tosh'&&b=='Qaychi')||(u=='Qaychi'&&b=='Qogoz')||(u=='Qogoz'&&b=='Tosh')) document.getElementById("res").innerText = "🎉 Yutdingiz! Bot: " + b;
        else document.getElementById("res").innerText = "😢 Yutqazdingiz! Bot: " + b;
    }
</script>
"""

def auth_page(title, btn, is_log, err):
    e_box = f'<div class="error">{err}</div>' if err else ''
    lnk = '<a href="/register" style="color:#00f2fe">Royxatdan otish</a>' if is_log else '<a href="/login" style="color:#00f2fe">Kirish</a>'
    inp_pw = '<input class="inp" type="pass' + 'word" name="pw" required placeholder="Parol">'
    sub_btn = '<input class="btn" style="width:100%" type="sub' + 'mit" value="' + btn + '">'
    return render_template_string(BASE_STYLE + NAVBAR + f'<div class="form-box"><h2 style="color:#00f2fe">{title}</h2>{e_box}<form method="POST"><input class="inp" type="text" name="username" required placeholder="Login">{inp_pw}{sub_btn}</form><p style="text-align:center">{lnk}</p></div>', user=None)

@app.route('/')
def home(): return render_template_string(HOME_HTML, user=session.get('user'))

@app.route('/play/<g>')
def play(g):
    pages = {'snake': SNAKE_HTML, 'guess': GUESS_HTML, 'rps': RPS_HTML}
    return render_template_string(pages[g], user=session.get('user')) if g in pages else redirect('/')

@app.route('/register', methods=['GET', 'POST'])
def register():
    err = None
    if request.method == 'POST':
        try:
            conn = sqlite3.connect('games.db')
            conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (request.form['username'], generate_password_hash(request.form['pw'])))
            conn.commit(); conn.close()
            return redirect('/login')
        except sqlite3.IntegrityError: err = "Bu login band!"
    return auth_page("Ro'yxatdan o'tish", "Akkaunt ochish", False, err)

@app.route('/login', methods=['GET', 'POST'])
def login():
    err = None
    if request.method == 'POST':
        conn = sqlite3.connect('games.db')
        u = conn.execute("SELECT password FROM users WHERE username = ?", (request.form['username'],)).fetchone()
        conn.close()
        if u and check_password_hash(u[0], request.form['pw']):
            session['user'] = request.form['username']
            return redirect('/')
        err = "Login yoki parol xato!"
    return auth_page("Tizimga kirish", "Kirish", True, err)

@app.route('/logout')
def logout(): session.pop('user', None); return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
