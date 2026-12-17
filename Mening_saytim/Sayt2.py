from flask import Flask, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Do'stim — Matchday & AI Arena</title>
  <style>
    :root {
      --bg: #070b14;
      --card: rgba(255, 255, 255, 0.06);
      --border: rgba(255, 255, 255, 0.14);
      --accent: #22c55e;
      --accent-2: #38bdf8;
      --text: #f8fafc;
      --muted: #94a3b8;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    }

    body {
      background: radial-gradient(circle at 20% 20%, rgba(34, 197, 94, 0.14), transparent 40%),
                  radial-gradient(circle at 80% 30%, rgba(56, 189, 248, 0.15), transparent 45%),
                  var(--bg);
      color: var(--text);
      min-height: 100vh;
      overflow-x: hidden;
    }

    canvas#particles {
      position: fixed;
      inset: 0;
      z-index: -1;
    }

    .container {
      max-width: 960px;
      margin: 0 auto;
      padding: 40px 20px 70px;
    }

    .hero {
      background: var(--card);
      border: 1px solid var(--border);
      backdrop-filter: blur(14px);
      border-radius: 24px;
      padding: 36px;
      box-shadow: 0 20px 60px rgba(0, 0, 0, 0.45);
    }

    .badge {
      display: inline-block;
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 600;
      background: rgba(34, 197, 94, 0.16);
      color: #86efac;
      border: 1px solid rgba(34, 197, 94, 0.35);
      margin-bottom: 16px;
    }

    h1 {
      font-size: clamp(2rem, 5vw, 3.2rem);
      line-height: 1.12;
      margin-bottom: 14px;
      background: linear-gradient(90deg, #ffffff, #86efac, #7dd3fc);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .subtitle {
      color: var(--muted);
      font-size: 1.05rem;
      line-height: 1.6;
      max-width: 680px;
      margin-bottom: 26px;
    }

    .actions {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
    }

    button {
      cursor: pointer;
      border: none;
      border-radius: 14px;
      padding: 13px 20px;
      font-size: 0.98rem;
      font-weight: 600;
      transition: transform 0.15s ease, box-shadow 0.2s ease, opacity 0.2s ease;
    }

    button:hover {
      transform: translateY(-2px);
    }

    button:active {
      transform: translateY(0);
    }

    .btn-primary {
      background: linear-gradient(135deg, var(--accent), #16a34a);
      color: #041309;
      box-shadow: 0 10px 25px rgba(34, 197, 94, 0.3);
    }

    .btn-secondary {
      background: rgba(255, 255, 255, 0.08);
      color: var(--text);
      border: 1px solid var(--border);
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(270px, 1fr));
      gap: 20px;
      margin-top: 24px;
    }

    .card {
      background: var(--card);
      border: 1px solid var(--border);
      backdrop-filter: blur(12px);
      border-radius: 20px;
      padding: 24px;
    }

    .card h2 {
      font-size: 1.15rem;
      margin-bottom: 10px;
    }

    .card p {
      color: var(--muted);
      font-size: 0.94rem;
      line-height: 1.55;
      margin-bottom: 16px;
    }

    .stat-big {
      font-size: 2.2rem;
      font-weight: 800;
      color: #4ade80;
      margin: 8px 0 14px;
    }

    .arena-box {
      position: relative;
      height: 170px;
      border-radius: 16px;
      background: rgba(2, 6, 23, 0.75);
      border: 1px dashed rgba(148, 163, 184, 0.35);
      overflow: hidden;
      margin-bottom: 14px;
    }

    #ball {
      position: absolute;
      width: 46px;
      height: 46px;
      border-radius: 50%;
      display: grid;
      place-items: center;
      font-size: 24px;
      background: radial-gradient(circle at 30% 30%, #ffffff, #cbd5e1 65%, #475569);
      box-shadow: 0 0 22px rgba(56, 189, 248, 0.55);
      user-select: none;
      transition: transform 0.08s ease;
    }

    .pill-row {
      display: flex;
      justify-content: space-between;
      font-size: 0.9rem;
      color: var(--muted);
    }

    .pill-row strong {
      color: var(--text);
    }

    .verdict {
      margin-top: 24px;
      padding: 18px 22px;
      border-radius: 18px;
      background: rgba(56, 189, 248, 0.1);
      border: 1px solid rgba(56, 189, 248, 0.28);
      color: #e0f2fe;
      font-size: 0.96rem;
      line-height: 1.55;
    }
  </style>
</head>
<body>
  <canvas id="particles"></canvas>

  <main class="container">
    <section class="hero">
      <div class="badge">PYTHON + FLASK • LIVE DEMO</div>
      <h1>Futboldan keyingi energiya shu yerda!</h1>
      <p class="subtitle">
        Bu sahifa bitta Python fayl ichida yaratilgan interaktiv maydon. Sichqonchani harakatlantir,
        to‘pni tutib gol ur yoki kayfiyat darajangni tekshir — ko‘ramiz, seni qoyil qoldira oladimi.
      </p>
      <div class="actions">
        <button class="btn-primary" onclick="boostEnergy()">⚡ Energiyani oshir</button>
        <button class="btn-secondary" onclick="randomQuote()">🔥 Motivatsion zarba</button>
      </div>
    </section>

    <section class="grid">
      <div class="card">
        <h2>⚽ Reflex Gol O‘yini</h2>
        <p>Har safar bosganingda to‘p joyini o‘zgartiradi. 10 soniya ichida nechta gol ura olasan?</p>
        <div class="arena-box" id="arena">
          <div id="ball" title="Bos!">⚽</div>
        </div>
        <div class="pill-row">
          <span>Gollar: <strong id="goals">0</strong></span>
          <span>Vaqt: <strong id="timer">10.0s</strong></span>
        </div>
      </div>

      <div class="card">
        <h2>🔋 O‘yinchi Energiyasi</h2>
        <p>Futboldan keyingi jismoniy va ruhiy quvvat ko‘rsatkichi:</p>
        <div class="stat-big" id="energy">85%</div>
        <p id="status-text">Holat: Zo‘r formada, yana bir taym o‘ynasa bo‘ladi.</p>
      </div>
    </section>

    <div class="verdict" id="quote-box">
      <strong>Hakim fikri:</strong> Haqiqiy ustunlik chiroyli so‘zda emas, bir necha daqiqada ishlaydigan natijada ko‘rinadi.
    </div>
  </main>

  <script>
    // Zarrachalar animatsiyasi
    const canvas = document.getElementById("particles");
    const ctx = canvas.getContext("2d");
    let particles = [];

    function resizeCanvas() {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
      particles = Array.from({ length: 55 }, () => ({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        r: Math.random() * 2.5 + 1,
        vx: (Math.random() - 0.5) * 0.7,
        vy: (Math.random() - 0.5) * 0.7
      }));
    }

    function drawParticles() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "rgba(134, 239, 172, 0.45)";
      for (const p of particles) {
        p.x += p.vx;
        p.y += p.vy;
        if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
        if (p.y < 0 || p.y > canvas.height) p.vy *= -1;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fill();
      }
      requestAnimationFrame(drawParticles);
    }

    window.addEventListener("resize", resizeCanvas);
    resizeCanvas();
    drawParticles();

    // Energiya hisoblagichi
    let energy = 85;
    function boostEnergy() {
      energy = energy >= 100 ? 75 : Math.min(100, energy + 15);
      document.getElementById("energy").textContent = energy + "%";
      const status = document.getElementById("status-text");
      if (energy === 100) {
        status.textContent = "Holat: Maksimal quvvat! Maydonda to‘xtatib bo‘lmaydi.";
      } else if (energy >= 85) {
        status.textContent = "Holat: Zo‘r formada, yana bir taym o‘ynasa bo‘ladi.";
      } else {
        status.textContent = "Holat: Yengil tiklanish rejimi yoqildi.";
      }
    }

    // Iqtiboslar
    const quotes = [
      "Maydonda ham, kodda ham eng muhimi — birinchi teginish va aniq qaror.",
      "Ko‘pchilik gapiradi, lekin ishga tushgan kod darhol natija beradi.",
      "Bugungi futbol kayfiyati + ozgina kod = tayyor mini-proyekt."
    ];
    let qIndex = 0;
    function randomQuote() {
      qIndex = (qIndex + 1) % quotes.length;
      document.getElementById("quote-box").innerHTML =
        `<strong>Hakim fikri:</strong> ${quotes[qIndex]}`;
    }

    // Reflex gol o'yini
    const arena = document.getElementById("arena");
    const ball = document.getElementById("ball");
    const goalsEl = document.getElementById("goals");
    const timerEl = document.getElementById("timer");

    let goals = 0;
    let timeLeft = 10.0;
    let gameActive = false;
    let intervalId = null;

    function moveBall() {
      const maxX = Math.max(0, arena.clientWidth - ball.clientWidth - 8);
      const maxY = Math.max(0, arena.clientHeight - ball.clientHeight - 8);
      const x = Math.floor(Math.random() * maxX) + 4;
      const y = Math.floor(Math.random() * maxY) + 4;
      ball.style.left = x + "px";
      ball.style.top = y + "px";
    }

    moveBall();

    ball.addEventListener("click", () => {
      if (!gameActive) {
        goals = 0;
        timeLeft = 10.0;
        gameActive = true;
        goalsEl.textContent = goals;
        clearInterval(intervalId);
        intervalId = setInterval(() => {
          timeLeft = Math.max(0, +(timeLeft - 0.1).toFixed(1));
          timerEl.textContent = timeLeft.toFixed(1) + "s";
          if (timeLeft <= 0) {
            clearInterval(intervalId);
            gameActive = false;
            alert(`Vaqt tugadi! Natija: ${goals} ta gol. Yana urinish uchun to'pni bos!`);
          }
        }, 100);
      }
      goals += 1;
      goalsEl.textContent = goals;
      moveBall();
    });
  </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

if __name__ == "__main__":
    app.run(debug=True)