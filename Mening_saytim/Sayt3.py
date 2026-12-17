from flask import Flask, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>NEBULA // Interactive Lab</title>
  <style>
    :root {
      --bg: #05070f;
      --panel: rgba(13, 19, 36, 0.72);
      --line: rgba(125, 211, 252, 0.18);
      --cyan: #38bdf8;
      --violet: #a855f7;
      --emerald: #34d399;
      --amber: #fbbf24;
      --text: #f1f5f9;
      --muted: #94a3b8;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: "Inter", "Segoe UI", system-ui, sans-serif;
    }

    body {
      background:
        radial-gradient(circle at 15% 15%, rgba(168, 85, 247, 0.16), transparent 42%),
        radial-gradient(circle at 85% 25%, rgba(56, 189, 248, 0.16), transparent 45%),
        var(--bg);
      color: var(--text);
      min-height: 100vh;
      overflow-x: hidden;
    }

    canvas#network {
      position: fixed;
      inset: 0;
      z-index: -1;
    }

    .wrap {
      max-width: 1020px;
      margin: 0 auto;
      padding: 36px 20px 72px;
    }

    .top-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      margin-bottom: 24px;
      padding: 12px 18px;
      border-radius: 16px;
      background: var(--panel);
      border: 1px solid var(--line);
      backdrop-filter: blur(12px);
      font-size: 0.9rem;
    }

    .brand {
      font-weight: 700;
      letter-spacing: 0.08em;
      color: var(--cyan);
    }

    .live-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      color: var(--emerald);
      font-weight: 600;
    }

    .dot {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: var(--emerald);
      box-shadow: 0 0 12px var(--emerald);
      animation: pulse 1.6s infinite;
    }

    @keyframes pulse {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.45; transform: scale(0.8); }
    }

    .hero {
      background: var(--panel);
      border: 1px solid var(--line);
      backdrop-filter: blur(14px);
      border-radius: 24px;
      padding: 34px;
      margin-bottom: 22px;
    }

    h1 {
      font-size: clamp(1.9rem, 4.5vw, 3rem);
      line-height: 1.15;
      margin-bottom: 12px;
      background: linear-gradient(90deg, #f8fafc, #7dd3fc, #d8b4fe);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .desc {
      color: var(--muted);
      line-height: 1.6;
      max-width: 720px;
      margin-bottom: 22px;
    }

    .btn-row {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }

    button {
      cursor: pointer;
      border: 1px solid var(--line);
      border-radius: 12px;
      padding: 11px 16px;
      font-weight: 600;
      font-size: 0.92rem;
      background: rgba(255, 255, 255, 0.07);
      color: var(--text);
      transition: transform 0.14s ease, background 0.2s ease, border-color 0.2s ease;
    }

    button:hover {
      transform: translateY(-2px);
      background: rgba(56, 189, 248, 0.16);
      border-color: rgba(56, 189, 248, 0.45);
    }

    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 20px;
      margin-bottom: 22px;
    }

    .card {
      background: var(--panel);
      border: 1px solid var(--line);
      backdrop-filter: blur(12px);
      border-radius: 20px;
      padding: 22px;
    }

    .card h2 {
      font-size: 1.12rem;
      margin-bottom: 8px;
    }

    .card p {
      color: var(--muted);
      font-size: 0.92rem;
      line-height: 1.5;
      margin-bottom: 14px;
    }

    canvas#sketchpad {
      width: 100%;
      height: 220px;
      border-radius: 14px;
      background: rgba(2, 6, 23, 0.85);
      border: 1px solid rgba(148, 163, 184, 0.22);
      display: block;
      touch-action: none;
      margin-bottom: 12px;
    }

    .reaction-box {
      height: 170px;
      border-radius: 14px;
      display: grid;
      place-items: center;
      text-align: center;
      padding: 16px;
      font-weight: 700;
      font-size: 1.15rem;
      cursor: pointer;
      user-select: none;
      background: rgba(30, 41, 59, 0.75);
      border: 1px solid rgba(148, 163, 184, 0.25);
      transition: background 0.15s ease, transform 0.1s ease;
      margin-bottom: 12px;
    }

    .reaction-box.waiting {
      background: rgba(127, 29, 29, 0.45);
      border-color: rgba(248, 113, 113, 0.45);
    }

    .reaction-box.ready {
      background: rgba(6, 95, 70, 0.65);
      border-color: rgba(52, 211, 153, 0.65);
      color: #a7f3d0;
    }

    .terminal {
      background: #03050b;
      border: 1px solid rgba(56, 189, 248, 0.25);
      border-radius: 18px;
      padding: 18px;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.86rem;
      color: #cbd5e1;
      max-height: 180px;
      overflow-y: auto;
    }

    .log-line {
      margin-bottom: 6px;
    }

    .log-time {
      color: var(--cyan);
    }
  </style>
</head>
<body>
  <canvas id="network"></canvas>

  <div class="wrap">
    <header class="top-bar">
      <div class="brand">NEBULA // SYNTH LAB</div>
      <div class="live-pill"><span class="dot"></span> ONLINE</div>
    </header>

    <section class="hero">
      <h1>Vizual maydon va reaksiya laboratoriyasi</h1>
      <p class="desc">
        Bu sahifada sport yo‘q: orqa fonda bog‘langan tugunlar tarmog‘i ishlaydi, pastda esa
        neon iz qoldirib chizish doskasi, millisekundlik reaksiya o‘lchagich va jonli jurnal bor.
      </p>
      <div class="btn-row">
        <button onclick="setBrush('#38bdf8')">Moviy nur</button>
        <button onclick="setBrush('#c084fc')">Binafsha nur</button>
        <button onclick="setBrush('#34d399')">Zumrad nur</button>
        <button onclick="clearSketch()">Doskani tozalash</button>
      </div>
    </section>

    <section class="grid-2">
      <div class="card">
        <h2>✏️ Neon Chizish Doskasi</h2>
        <p>Sichqoncha yoki barmog‘ing bilan chiz — chiziqlar yorug‘lik izi bilan chiqadi.</p>
        <canvas id="sketchpad" width="460" height="220"></canvas>
        <p style="margin:0; font-size:0.84rem;">Faol rang: <strong id="color-label">Moviy nur</strong></p>
      </div>

      <div class="card">
        <h2>⚡ Reaksiya Tezligi (ms)</h2>
        <p>Maydon yashil rangga kirishi bilan darhol bos. Necha millisekundda javob berasan?</p>
        <div class="reaction-box" id="reaction-box">Boshlash uchun shu yerni bos</div>
        <p id="best-score" style="margin:0; font-size:0.88rem; color: var(--amber);">Eng yaxshi natija: hali yo‘q</p>
      </div>
    </section>

    <section class="card">
      <h2>🖥️ Sistema Jurnali</h2>
      <p>Sahifadagi harakatlaring real vaqtda shu yerda qayd etiladi:</p>
      <div class="terminal" id="terminal"></div>
    </section>
  </div>

  <script>
    // Jurnal funksiyasi
    const term = document.getElementById("terminal");
    function addLog(msg) {
      const now = new Date().toLocaleTimeString("uz-UZ", { hour12: false });
      const line = document.createElement("div");
      line.className = "log-line";
      line.innerHTML = `<span class="log-time">[${now}]</span> ${msg}`;
      term.prepend(line);
    }
    addLog("Sistema ishga tushdi. Neon kanallar faol.");

    // Bog'langan tugunlar fon animatsiyasi
    const netCanvas = document.getElementById("network");
    const nctx = netCanvas.getContext("2d");
    let nodes = [];
    const mouse = { x: null, y: null };

    function initNetwork() {
      netCanvas.width = window.innerWidth;
      netCanvas.height = window.innerHeight;
      const count = Math.min(85, Math.floor((netCanvas.width * netCanvas.height) / 18000));
      nodes = Array.from({ length: count }, () => ({
        x: Math.random() * netCanvas.width,
        y: Math.random() * netCanvas.height,
        vx: (Math.random() - 0.5) * 0.65,
        vy: (Math.random() - 0.5) * 0.65
      }));
    }

    function stepNetwork() {
      nctx.clearRect(0, 0, netCanvas.width, netCanvas.height);

      for (let i = 0; i < nodes.length; i++) {
        const a = nodes[i];
        a.x += a.vx;
        a.y += a.vy;
        if (a.x < 0 || a.x > netCanvas.width) a.vx *= -1;
        if (a.y < 0 || a.y > netCanvas.height) a.vy *= -1;

        nctx.beginPath();
        nctx.arc(a.x, a.y, 2, 0, Math.PI * 2);
        nctx.fillStyle = "rgba(125, 211, 252, 0.7)";
        nctx.fill();

        for (let j = i + 1; j < nodes.length; j++) {
          const b = nodes[j];
          const dist = Math.hypot(a.x - b.x, a.y - b.y);
          if (dist < 125) {
            nctx.strokeStyle = `rgba(125, 211, 252, ${(1 - dist / 125) * 0.22})`;
            nctx.lineWidth = 1;
            nctx.beginPath();
            nctx.moveTo(a.x, a.y);
            nctx.lineTo(b.x, b.y);
            nctx.stroke();
          }
        }

        if (mouse.x !== null) {
          const mDist = Math.hypot(a.x - mouse.x, a.y - mouse.y);
          if (mDist < 155) {
            nctx.strokeStyle = `rgba(192, 132, 252, ${(1 - mDist / 155) * 0.45})`;
            nctx.beginPath();
            nctx.moveTo(a.x, a.y);
            nctx.lineTo(mouse.x, mouse.y);
            nctx.stroke();
          }
        }
      }
      requestAnimationFrame(stepNetwork);
    }

    window.addEventListener("resize", initNetwork);
    window.addEventListener("mousemove", (e) => {
      mouse.x = e.clientX;
      mouse.y = e.clientY;
    });
    initNetwork();
    stepNetwork();

    // Neon chizish doskasi
    const pad = document.getElementById("sketchpad");
    const pctx = pad.getContext("2d");
    let drawing = false;
    let brushColor = "#38bdf8";

    function fitPad() {
      const rect = pad.getBoundingClientRect();
      const temp = pctx.getImageData(0, 0, pad.width, pad.height);
      pad.width = Math.max(200, Math.floor(rect.width));
      pad.height = Math.max(150, Math.floor(rect.height));
      pctx.putImageData(temp, 0, 0);
      pctx.lineCap = "round";
      pctx.lineJoin = "round";
      pctx.lineWidth = 4;
    }

    function setBrush(color) {
      brushColor = color;
      const names = {
        "#38bdf8": "Moviy nur",
        "#c084fc": "Binafsha nur",
        "#34d399": "Zumrad nur"
      };
      document.getElementById("color-label").textContent = names[color] || color;
      addLog(`Chizish rangi o‘zgartirildi: ${names[color] || color}.`);
    }

    function clearSketch() {
      pctx.clearRect(0, 0, pad.width, pad.height);
      addLog("Chizish doskasi tozalandi.");
    }

    function getPos(e) {
      const r = pad.getBoundingClientRect();
      const clientX = e.touches ? e.touches[0].clientX : e.clientX;
      const clientY = e.touches ? e.touches[0].clientY : e.clientY;
      return {
        x: (clientX - r.left) * (pad.width / r.width),
        y: (clientY - r.top) * (pad.height / r.height)
      };
    }

    pad.addEventListener("mousedown", (e) => {
      drawing = true;
      const pos = getPos(e);
      pctx.beginPath();
      pctx.moveTo(pos.x, pos.y);
    });

    pad.addEventListener("mousemove", (e) => {
      if (!drawing) return;
      const pos = getPos(e);
      pctx.strokeStyle = brushColor;
      pctx.shadowColor = brushColor;
      pctx.shadowBlur = 12;
      pctx.lineTo(pos.x, pos.y);
      pctx.stroke();
    });

    window.addEventListener("mouseup", () => {
      if (drawing) {
        drawing = false;
        pctx.shadowBlur = 0;
      }
    });

    pad.addEventListener("touchstart", (e) => {
      e.preventDefault();
      drawing = true;
      const pos = getPos(e);
      pctx.beginPath();
      pctx.moveTo(pos.x, pos.y);
    }, { passive: false });

    pad.addEventListener("touchmove", (e) => {
      e.preventDefault();
      if (!drawing) return;
      const pos = getPos(e);
      pctx.strokeStyle = brushColor;
      pctx.shadowColor = brushColor;
      pctx.shadowBlur = 12;
      pctx.lineTo(pos.x, pos.y);
      pctx.stroke();
    }, { passive: false });

    window.addEventListener("touchend", () => {
      drawing = false;
      pctx.shadowBlur = 0;
    });

    fitPad();

    // Reaksiya o'lchagich
    const rBox = document.getElementById("reaction-box");
    const bestEl = document.getElementById("best-score");
    let state = "idle"; // idle | waiting | ready
    let startTime = 0;
    let waitTimer = null;
    let bestMs = null;

    rBox.addEventListener("click", () => {
      if (state === "idle") {
        state = "waiting";
        rBox.className = "reaction-box waiting";
        rBox.textContent = "Yashil rangni kut...";
        const delay = 1200 + Math.random() * 2600;
        waitTimer = setTimeout(() => {
          state = "ready";
          rBox.className = "reaction-box ready";
          rBox.textContent = "HOZIR BOS!";
          startTime = performance.now();
        }, delay);
      } else if (state === "waiting") {
        clearTimeout(waitTimer);
        state = "idle";
        rBox.className = "reaction-box";
        rBox.textContent = "Erta bosib yubording! Qayta urinish uchun bos";
        addLog("Reaksiya testi: erta bosish qayd etildi.");
      } else if (state === "ready") {
        const ms = Math.round(performance.now() - startTime);
        state = "idle";
        rBox.className = "reaction-box";
        rBox.textContent = `Natija: ${ms} ms — Yana sinash uchun bos`;
        if (bestMs === null || ms < bestMs) {
          bestMs = ms;
          bestEl.textContent = `Eng yaxshi natija: ${bestMs} ms`;
        }
        addLog(`Reaksiya vaqti: ${ms} ms.`);
      }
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