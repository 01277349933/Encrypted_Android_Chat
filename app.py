<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Encrypted Android Chat – SyntecxHub</title>
  <style>
    /* ── Reset & base ── */
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: 'Segoe UI', sans-serif;
      background: #1a1a2e;
      color: #e0e0e0;
      height: 100vh;
      display: flex;
      flex-direction: column;
    }

    /* ── Header ── */
    header {
      background: linear-gradient(135deg, #6a0dad, #3b0076);
      padding: 14px 20px;
      display: flex;
      align-items: center;
      gap: 12px;
      box-shadow: 0 2px 10px rgba(0,0,0,0.4);
    }
    header .lock-icon { font-size: 1.4rem; }
    header h1  { font-size: 1.1rem; font-weight: 700; }
    header small { font-size: 0.72rem; color: #c8a8ff; }
    .badge {
      margin-left: auto;
      background: #00d17a;
      color: #000;
      font-size: 0.65rem;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 20px;
      letter-spacing: 0.5px;
    }

    /* ── Main layout ── */
    .container {
      display: flex;
      flex: 1;
      overflow: hidden;
    }

    /* ── Sidebar ── */
    .sidebar {
      width: 240px;
      background: #16213e;
      border-right: 1px solid #2a2a5a;
      display: flex;
      flex-direction: column;
      padding: 16px 12px;
      gap: 16px;
    }
    .sidebar label { font-size: 0.75rem; color: #9090b8; text-transform: uppercase; letter-spacing: 1px; }
    .sidebar input {
      background: #0f3460;
      border: 1px solid #3a3a7a;
      color: #fff;
      border-radius: 8px;
      padding: 8px 10px;
      font-size: 0.85rem;
      width: 100%;
      margin-top: 6px;
    }

    .key-info {
      background: #0f3460;
      border: 1px solid #3a3a7a;
      border-radius: 10px;
      padding: 12px;
      font-size: 0.75rem;
    }
    .key-info .kl { color: #9090b8; margin-bottom: 4px; }
    .key-info .kv { color: #c8a8ff; word-break: break-all; font-family: monospace; font-size: 0.7rem; }

    .risk-box {
      background: #3b0000;
      border: 1px solid #7a0000;
      border-radius: 10px;
      padding: 10px 12px;
      font-size: 0.72rem;
      color: #ffaaaa;
      line-height: 1.5;
    }
    .risk-box strong { display: block; margin-bottom: 4px; color: #ff6b6b; }

    /* ── Chat area ── */
    .chat-area {
      flex: 1;
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }

    .messages {
      flex: 1;
      overflow-y: auto;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .msg-bubble {
      max-width: 75%;
      border-radius: 14px;
      padding: 10px 14px;
      font-size: 0.85rem;
      line-height: 1.5;
    }
    .msg-bubble.me {
      align-self: flex-end;
      background: linear-gradient(135deg, #6a0dad, #3b0076);
      border-bottom-right-radius: 4px;
    }
    .msg-bubble.other {
      align-self: flex-start;
      background: #16213e;
      border: 1px solid #2a2a5a;
      border-bottom-left-radius: 4px;
    }
    .msg-bubble .sender { font-size: 0.72rem; color: #c8a8ff; font-weight: 600; margin-bottom: 3px; }
    .msg-bubble .plaintext { margin-bottom: 6px; }
    .msg-bubble .enc-toggle {
      font-size: 0.67rem;
      color: #80d0a0;
      cursor: pointer;
      user-select: none;
    }
    .enc-payload {
      display: none;
      font-family: monospace;
      font-size: 0.62rem;
      color: #88cc88;
      background: rgba(0,0,0,0.3);
      border-radius: 6px;
      padding: 5px;
      margin-top: 5px;
      word-break: break-all;
    }
    .msg-bubble .ts { font-size: 0.65rem; color: #6060a0; margin-top: 4px; text-align: right; }

    /* ── Input bar ── */
    .input-bar {
      display: flex;
      gap: 8px;
      padding: 12px 16px;
      background: #16213e;
      border-top: 1px solid #2a2a5a;
    }
    .input-bar input {
      flex: 1;
      background: #0f3460;
      border: 1px solid #3a3a7a;
      color: #fff;
      border-radius: 24px;
      padding: 10px 16px;
      font-size: 0.9rem;
      outline: none;
    }
    .input-bar input:focus { border-color: #6a0dad; }
    .input-bar button {
      background: linear-gradient(135deg, #6a0dad, #3b0076);
      border: none;
      color: #fff;
      border-radius: 50%;
      width: 44px;
      height: 44px;
      font-size: 1.2rem;
      cursor: pointer;
      transition: transform 0.1s;
    }
    .input-bar button:hover { transform: scale(1.08); }

    /* ── Error toast ── */
    #toast {
      display: none;
      position: fixed;
      bottom: 70px;
      left: 50%;
      transform: translateX(-50%);
      background: #c0392b;
      color: #fff;
      padding: 8px 20px;
      border-radius: 20px;
      font-size: 0.8rem;
      z-index: 999;
    }

    /* ── Scrollbar ── */
    .messages::-webkit-scrollbar { width: 5px; }
    .messages::-webkit-scrollbar-track { background: transparent; }
    .messages::-webkit-scrollbar-thumb { background: #3a3a7a; border-radius: 3px; }
  </style>
</head>
<body>

<header>
  <span class="lock-icon">🔐</span>
  <div>
    <h1>Encrypted Android Chat</h1>
    <small>AES-256 CBC · SyntecxHub Internship</small>
  </div>
  <span class="badge">ENCRYPTED</span>
</header>

<div class="container">
  <!-- Sidebar -->
  <aside class="sidebar">
    <div>
      <label>Your Nickname</label>
      <input type="text" id="nicknameInput" value="Alice" maxlength="20" />
    </div>

    <div class="key-info">
      <div class="kl">🔑 AES-256 Key (SHA-256 derived)</div>
      <div class="kv" id="keyDisplay">Loading…</div>
    </div>

    <div class="risk-box">
      <strong>⚠️ Key Storage Risks</strong>
      Never hardcode keys in source. Use Android Keystore for hardware-backed storage. Derive keys from password + PBKDF2 salt. Always use fresh IVs (enforced here).
    </div>
  </aside>

  <!-- Chat -->
  <div class="chat-area">
    <div class="messages" id="messages">
      <div style="text-align:center; color:#4040a0; font-size:0.8rem; margin-top:20px;">
        🔒 Messages are encrypted with AES-256 CBC before storage.<br>
        Click <em>"Show encrypted"</em> on any bubble to see the raw ciphertext.
      </div>
    </div>

    <div class="input-bar">
      <input type="text" id="msgInput" placeholder="Type a message…" autocomplete="off" />
      <button id="sendBtn" title="Send">➤</button>
    </div>
  </div>
</div>

<div id="toast"></div>

<script>
  const API    = '';
  const ROOM   = 'general';
  let myNick   = 'Alice';
  let lastCount = 0;

  // ── Show derived key hex in sidebar ──────────
  async function showKey() {
    // Derive the same key client-side just for display (SHA-256 of passphrase)
    const enc  = new TextEncoder().encode('SyntecxHub@2024!');
    const hash = await crypto.subtle.digest('SHA-256', enc);
    const hex  = Array.from(new Uint8Array(hash)).map(b => b.toString(16).padStart(2,'0')).join('');
    document.getElementById('keyDisplay').textContent = hex;
  }
  showKey();

  // ── Toast helper ─────────────────────────────
  function showToast(msg) {
    const t = document.getElementById('toast');
    t.textContent = msg;
    t.style.display = 'block';
    setTimeout(() => { t.style.display = 'none'; }, 3000);
  }

  // ── Render messages ───────────────────────────
  function renderMessages(messages) {
    const box   = document.getElementById('messages');
    const isMe  = nick => nick === myNick;
    const atBottom = box.scrollHeight - box.scrollTop - box.clientHeight < 60;

    // Only add new ones
    const newMsgs = messages.slice(lastCount);
    newMsgs.forEach((m, i) => {
      const bubble = document.createElement('div');
      bubble.className = 'msg-bubble ' + (isMe(m.sender) ? 'me' : 'other');

      const id = 'enc-' + (lastCount + i);

      bubble.innerHTML = `
        <div class="sender">${m.sender}</div>
        <div class="plaintext">${escHtml(m.decrypted)}</div>
        <div class="enc-toggle" onclick="toggleEnc('${id}')">🔍 Show encrypted</div>
        <div class="enc-payload" id="${id}">${escHtml(m.encrypted)}</div>
        <div class="ts">${m.timestamp} · ${m.status === 'decrypted' ? '✅ decrypted' : '❌ error'}</div>
      `;
      box.appendChild(bubble);
    });

    lastCount = messages.length;
    if (atBottom || newMsgs.length > 0) box.scrollTop = box.scrollHeight;
  }

  function toggleEnc(id) {
    const el  = document.getElementById(id);
    const btn = el.previousElementSibling;
    if (el.style.display === 'block') {
      el.style.display = 'none';
      btn.textContent  = '🔍 Show encrypted';
    } else {
      el.style.display = 'block';
      btn.textContent  = '🔒 Hide encrypted';
    }
  }

  function escHtml(str) {
    return str.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  }

  // ── Fetch messages ────────────────────────────
  async function fetchMessages() {
    try {
      const res  = await fetch(`${API}/api/messages?room=${ROOM}`);
      const data = await res.json();
      renderMessages(data.messages);
    } catch (e) {
      console.error('Fetch error:', e);
    }
  }

  // ── Send message ──────────────────────────────
  async function sendMessage() {
    myNick = document.getElementById('nicknameInput').value.trim() || 'Anonymous';
    const input = document.getElementById('msgInput');
    const msg   = input.value.trim();
    if (!msg) return;

    input.value = '';
    input.focus();

    try {
      const res  = await fetch(`${API}/api/send`, {
        method:  'POST',
        headers: { 'Content-Type': 'application/json' },
        body:    JSON.stringify({ sender: myNick, message: msg, room: ROOM }),
      });
      const data = await res.json();
      if (data.error) { showToast('Error: ' + data.error); return; }
      await fetchMessages();
    } catch (e) {
      showToast('Send failed: ' + e.message);
    }
  }

  // ── Event listeners ───────────────────────────
  document.getElementById('sendBtn').addEventListener('click', sendMessage);
  document.getElementById('msgInput').addEventListener('keydown', e => {
    if (e.key === 'Enter') sendMessage();
  });
  document.getElementById('nicknameInput').addEventListener('input', e => {
    myNick = e.target.value.trim() || 'Anonymous';
  });

  // ── Poll for new messages every 2 s ──────────
  fetchMessages();
  setInterval(fetchMessages, 2000);
</script>
</body>
</html>
