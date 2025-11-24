import subprocess
import json
import sounddevice as sd
import soundfile as sf
from ollama import Client
from faster_whisper import WhisperModel

client = Client()

# ----------------------------------------------
# 1. Rekam Suara
# ----------------------------------------------
def record_audio():
    print("🎙️ Rekam suara 5 detik...")
    duration = 5
    samplerate = 16000

    audio = sd.rec(int(duration * samplerate), samplerate=samplerate,
                   channels=1, dtype="float32")
    sd.wait()

    sf.write("voice.wav", audio, samplerate)
    print("✅ Rekaman disimpan.")
    return "voice.wav"


# ----------------------------------------------
# 2. Transkripsi Suara (Faster Whisper)
# ----------------------------------------------
def transcribe_whisper(path="voice.wav"):
    print("⚡ Faster-Whisper sedang transcribe...")
    model = WhisperModel("tiny", device="cpu")
    segments, info = model.transcribe(path, language="id")

    text = " ".join([seg.text for seg in segments])
    return text.strip()


# ----------------------------------------------
# 3. LLM: Ubah teks → JSON Command
# ----------------------------------------------
def ask_llm(text):
    print("🤖 DeepSeek memproses perintah...")

    prompt = f"""
Ubah kalimat berikut menjadi JSON command dengan format:

[
  {{
    "action": "...",
    "query": "...",
    "url": "..."
  }}
]

Rules:
- Jika ada lebih dari 1 aksi, buat array dengan beberapa objek.
- Action boleh:
  - "open_app"
  - "chrome_open"
  - "chrome_search"
  - "chrome_youtube"
  - "open_url"
- query hanya untuk search
- url hanya untuk open_url
- Jika user bilang "buka WhatsApp", action = open_app, query = "WhatsApp"
- Jika user bilang "buka chrome", action = chrome_open
- Jika user bilang "buka chrome dan cari ...", gunakan chrome_search
- Jika user bilang "buka youtube", gunakan chrome_youtube

Kalimat user: "{text}"

JSON ONLY. Jangan menambahkan penjelasan apa pun.
"""

    res = client.generate(
        model="deepseek-r1:8b",
        prompt=prompt
    )

    json_str = res["response"]
    print("🔍 Raw JSON:", json_str)

    try:
        return json.loads(json_str)
    except:
        print("⚠️ JSON gagal dibaca, memperbaiki dengan heuristic...")

        # fallback: coba ambil JSON di dalam teks
        try:
            start = json_str.index("[")
            end = json_str.rindex("]") + 1
            return json.loads(json_str[start:end])
        except:
            return []


# ----------------------------------------------
# 4. Eksekusi Perintah Sistem MacOS
# ----------------------------------------------
def execute_one(cmd):
    action = cmd.get("action")
    query = cmd.get("query", "")
    url = cmd.get("url", "")

    print("▶️ Menjalankan:", cmd)

    # ----- APP OPEN -----
    if action == "open_app":
        subprocess.Popen(["open", "-a", query])

    # ----- OPEN CHROME -----
    elif action == "chrome_open":
        subprocess.Popen(["open", "-a", "Google Chrome"])

    # ----- CHROME GOOGLE SEARCH -----
    elif action == "chrome_search":
        q = query.replace(" ", "+")
        subprocess.Popen([
            "open", "-a", "Google Chrome",
            f"https://www.google.com/search?q={q}"
        ])

    # ----- CHROME YOUTUBE -----
    elif action == "chrome_youtube":
        if query:
            q = query.replace(" ", "+")
            subprocess.Popen([
                "open", "-a", "Google Chrome",
                f"https://www.youtube.com/results?search_query={q}"
            ])
        else:
            subprocess.Popen(["open", "-a", "Google Chrome", "https://youtube.com"])

    # ----- OPEN URL LANGSUNG -----
    elif action == "open_url":
        subprocess.Popen(["open", "-a", "Google Chrome", url])

    else:
        print("⚠️ Tidak tahu action:", action)


def execute_command(commands):
    if not isinstance(commands, list):
        commands = [commands]

    for cmd in commands:
        execute_one(cmd)


# ----------------------------------------------
# 5. MAIN
# ----------------------------------------------
def main():
    path = record_audio()

    text = transcribe_whisper(path)
    print("🔊 Kamu bilang:", text)

    commands = ask_llm(text)
    print("🧩 Perintah hasil LLM:", commands)

    execute_command(commands)


if __name__ == "__main__":
    main()
