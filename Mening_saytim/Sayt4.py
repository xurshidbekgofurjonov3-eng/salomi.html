from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>VAULT // Matrix & Cipher Lab</title>
  <style>
    :root {
      --bg: #08090f;
      --surface: rgba(18, 22, 36, 0.82);
      --border: rgba(255, 255, 255, 0.12);
      --gold: #f59e0b;
      --teal: #14b8a6;
      --rose: #f43f5e;
      --text: #f8fafc;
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
        radial-gradient(circle at 12% 18%, rgba(245, 158, 11, 0.12), transparent 40%),
        radial-gradient(circle at 88% 82%, rgba(20, 184, 166, 0.14), transparent 44%),
        var(--bg);
      color: var(--text);
      min-height: 100vh;
      padding: 36px 20px 72px;
    }

    .container {
      max-width: 980px;
      margin: 0 auto;
    }

    .header {
      background: var(--surface);
      border: 1px solid var(--border);
      backdrop-filter: blur(14px);
      border-radius: 24px;
      padding: 30px;
      margin-bottom: 22px;
    }

    .pill {
      display: inline-block;
      padding: 5px 12px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.06em;
      background: rgba(245, 158, 11, 0.15);
      color: #fcd34d;
      border: 1px solid rgba(245, 158, 11, 0.35);
      margin-bottom: 12px;
    }

    h1 {
      font-size: clamp(1.85rem, 4.5vw, 2.85rem);
      margin-bottom: 10px;
      background: linear-gradient(90deg, #ffffff, #fcd34d, #5eead4);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .sub {
      color: var(--muted);
      line-height: 1.6;
      max-width: 720px;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(310px, 1fr));
      gap: 20px;
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      backdrop-filter: blur(12px);
      border-radius: 22px;
      padding: 24px;
    }

    .card h2 {
      font-size: 1.15rem;
      margin-bottom: 8px;
    }

    .card p {
      color: var(--muted);
      font-size: 0.92rem;
      line-height: 1.5;
      margin-bottom: 16px;
    }

    /* Xotira matritsasi */
    .matrix {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
      max-width: 270px;
      margin: 0 auto 16px;
    }

    .tile {
      aspect-ratio: 1;
      border-radius: 16px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.14);
      cursor: pointer;
      transition: transform 0.1s ease, background 0.15s ease, box-shadow 0.15s ease;
    }

    .tile:active {
      transform: scale(0.95);
    }

    .tile.lit {
      background: var(--gold);
      border-color: #fde68a;
      box-shadow: 0 0 24px rgba(245, 158, 11, 0.75);
    }

    .tile.ok {
      background: var(--teal);
      box-shadow: 0 0 20px rgba(20, 184, 166, 0.65);
    }

    .tile.err {
      background: var(--rose);
      box-shadow: 0 0 20px rgba(244, 63, 94, 0.7);
    }

    .row-between {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-top: 10px;
    }

    button {
      cursor: pointer;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 10px 16px;
      font-weight: 600;
      font-size: 0.92rem;
      background: rgba(255, 255, 255, 0.08);
      color: var(--text);
      transition: background 0.2s ease, transform 0.12s ease;
    }

    button:hover {
      background: rgba(245, 158, 11, 0.2);
      transform: translateY(-1px);
    }

    /* Shifrlash */
    textarea, input[type="number"] {
      width: 100%;
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.16);
      background: rgba(2, 6, 23, 0.75);
      color: var(--text);
      padding: 11px 13px;
      font-size: 0.94rem;
      margin-bottom: 12px;
    }

    .btn-pair {
      display: flex;
      gap: 10px;
      margin-bottom: 12px;
    }

    .btn-pair button {
      flex: 1;
    }

    .output-box {
      min-height: 76px;
      border-radius: 12px;
      padding: 12px;
      background: rgba(20, 184, 166, 0.09);
      border: 1px solid rgba(20, 184, 166, 0.28);
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.9rem;
      word-break: break-word;
      color: #ccfbf1;
    }
  </style>
</head>
<body>
  <div class="container">
    <header class="header">
      <div class="pill">PYTHON FULL-STACK • API + MATRIX</div>
      <h1>Xotira Matritsasi va Shifrlash Seyfi</h1>
      <p class="sub">
        Chap tomonda diqqat va xotira zanjirini sinab ko‘r, o‘ng tomonda esa matnlaringni
        to‘g‘ridan-to‘g‘ri Python backend API orqali shifrla va och.
      </p>
    </header>

    <main class="grid">
      <section class="card">
        <h2>🧩 Xotira Reaktori (3×3)</h2>
        <p id="game-status">"Boshlash" tugmasini bos — katakchalar yonish tartibini eslab qol.</p>

        <div class="matrix" id="matrix">
          <div class="tile" data-i="0"></div>
          <div class="tile" data-i="1"></div>
          <div class="tile" data-i="2"></div>
          <div class="tile" data-i="3"></div>
          <div class="tile" data-i="4"></div>
          <div class="tile" data-i="5"></div>
          <div class="tile" data-i="6"></div>
          <div class="tile" data-i="7"></div>
          <div class="tile" data-i="8"></div>
        </div>

        <div class="row-between">
          <button onclick="startGame()">▶ Boshlash</button>
          <span>Bosqich: <strong id="level-num">0</strong></span>
        </div>
      </section>

      <section class="card">
        <h2>🔐 Python Shifrlash Mashinasi</h2>
        <p>Matn va siljish kalitini kirit — server Python kodida qayta ishlab qaytaradi.</p>

        <textarea id="plain-text" rows="3" placeholder="Maxfiy xabaringni shu yerga yoz..."></textarea>
        <input id="shift-key" type="number" min="1" max="25" value="7" />

        <div class="btn-pair">
          <button onclick="processCipher('encode')">🔒 Shifrlash</button>
          <button onclick="processCipher('decode')">🔓 Ochish</button>
        </div>

        <div class="output-box" id="cipher-result">Natija shu yerda chiqadi...</div>
      </section>
    </main>
  </div>

  <script>
    // Xotira o'yini logikasi
    const tiles = Array.from(document.querySelectorAll(".tile"));
    const statusText = document.getElementById("game-status");
    const levelEl = document.getElementById("level-num");

    let sequence = [];
    let userStep = 0;
    let locked = true;

    function sleep(ms) {
      return new Promise((r) => setTimeout(r, ms));
    }

    async function flashTile(index, cls = "lit", duration = 360) {
      const el = tiles[index];
      el.classList.add(cls);
      await sleep(duration);
      el.classList.remove(cls);
    }

    async function nextRound() {
      locked = true;
      userStep = 0;
      sequence.push(Math.floor(Math.random() * 9));
      levelEl.textContent = sequence.length;
      statusText.textContent = "Kuzatib tur...";
      await sleep(500);

      for (const idx of sequence) {
        await flashTile(idx, "lit", 340);
        await sleep(160);
      }

      locked = false;
      statusText.textContent = "Endi xuddi shu tartibda bos!";
    }

    function startGame() {
      sequence = [];
      nextRound();
    }

    tiles.forEach((tile) => {
      tile.addEventListener("click", async () => {
        if (locked) return;
        const idx = Number(tile.dataset.i);

        if (idx === sequence[userStep]) {
          flashTile(idx, "ok", 180);
          userStep++;
          if (userStep === sequence.length) {
            locked = true;
            statusText.textContent = "Ajoyib! Keyingi bosqichga o‘tildi...";
            await sleep(650);
            nextRound();
          }
        } else {
          locked = true;
          flashTile(idx, "err", 450);
          statusText.textContent = `Xato! Sen ${sequence.length - 1} ta bosqichdan o‘tding. Yana sinab ko‘r.`;
        }
      });
    });

    // Python API orqali shifrlash
    async function processCipher(mode) {
      const text = document.getElementById("plain-text").value;
      const shift = Number(document.getElementById("shift-key").value) || 1;
      const out = document.getElementById("cipher-result");

      if (!text.trim()) {
        out.textContent = "Avval biror matn yozing.";
        return;
      }

      const res = await fetch("/api/cipher", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, shift, mode })
      });
      const data = await res.json();
      out.textContent = data.result;
    }
  </script>
</body>
</html>
"""

def transform_text(text: str, shift: int, mode: str) -> str:
    if mode == "decode":
        shift = -shift
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)

@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

@app.route("/api/cipher", methods=["POST"])
def api_cipher():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", ""))
    shift = int(data.get("shift", 3))
    mode = str(data.get("mode", "encode"))
    return jsonify({"result": transform_text(text, shift, mode)})

if __name__ == "__main__":
    app.run(debug=True)