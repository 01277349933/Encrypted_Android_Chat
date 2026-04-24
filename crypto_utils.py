"""
app.py – Encrypted Android Chat (Web Prototype)
Project 2 | SyntecxHub Internship
Author: [Your Name]

Run:
    pip install flask pycryptodome
    python app.py
    Open http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify, session
from crypto_utils import derive_key, encrypt_message, decrypt_message
import datetime
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)   # Flask session secret

# ──────────────────────────────────────────────
# Pre-shared passphrase (simulates Android app config)
# In a real app this would come from PBKDF2 + user password
# ──────────────────────────────────────────────
PASSPHRASE = 'SyntecxHub@2024!'
KEY        = derive_key(PASSPHRASE)

# In-memory message store  {room: [ {sender, encrypted, timestamp} ]}
message_store: dict[str, list] = {'general': []}


# ──────────────────────────────────────────────
# Routes
# ──────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/send', methods=['POST'])
def send_message():
    """
    Receive a plaintext message from the UI,
    encrypt it, store it, and return the encrypted form.
    """
    data    = request.get_json(force=True)
    sender  = data.get('sender', 'Anonymous').strip()
    message = data.get('message', '').strip()
    room    = data.get('room', 'general')

    if not message:
        return jsonify({'error': 'Empty message'}), 400

    try:
        encrypted  = encrypt_message(message, KEY)
        timestamp  = datetime.datetime.now().strftime('%H:%M:%S')

        entry = {
            'sender':    sender,
            'encrypted': encrypted,
            'timestamp': timestamp,
        }

        if room not in message_store:
            message_store[room] = []
        message_store[room].append(entry)

        return jsonify({
            'status':    'ok',
            'encrypted': encrypted,
            'timestamp': timestamp,
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/messages', methods=['GET'])
def get_messages():
    """
    Return all messages for a room.
    Each entry includes sender, encrypted payload, decrypted text, and timestamp.
    """
    room     = request.args.get('room', 'general')
    messages = message_store.get(room, [])

    result = []
    for entry in messages:
        try:
            decrypted = decrypt_message(entry['encrypted'], KEY)
            status    = 'decrypted'
        except Exception as e:
            decrypted = f'[Decryption error: {e}]'
            status    = 'error'

        result.append({
            'sender':    entry['sender'],
            'encrypted': entry['encrypted'],
            'decrypted': decrypted,
            'timestamp': entry['timestamp'],
            'status':    status,
        })

    return jsonify({'room': room, 'messages': result})


@app.route('/api/decrypt', methods=['POST'])
def decrypt_single():
    """Decrypt a single payload (utility endpoint)."""
    data    = request.get_json(force=True)
    payload = data.get('encrypted', '')

    try:
        plaintext = decrypt_message(payload, KEY)
        return jsonify({'decrypted': plaintext})
    except Exception as e:
        return jsonify({'error': f'Decryption failed: {e}'}), 400


@app.route('/api/clear', methods=['POST'])
def clear_messages():
    """Clear message history for a room."""
    room = request.get_json(force=True).get('room', 'general')
    message_store[room] = []
    return jsonify({'status': 'cleared'})


# ──────────────────────────────────────────────
# Entry point
# ──────────────────────────────────────────────
if __name__ == '__main__':
    print('[✓] Encrypted Android Chat (Web Prototype) running on http://localhost:5000')
    app.run(debug=True, host='0.0.0.0', port=5000)
