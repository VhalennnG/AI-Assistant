# **AI Voice Assistant for macOS (Offline • Ollama • Python)**

AI Assistant ini adalah aplikasi **voice-controlled** untuk macOS yang dapat membuka aplikasi seperti Chrome, WhatsApp, VSCode, Finder, Spotify, Notes, Terminal, dan lainnya — **hanya dengan perintah suara dalam Bahasa Indonesia**.

Proyek ini berjalan **sepenuhnya offline** menggunakan **Ollama** + **DeepSeek-R1:8B**, dipadukan dengan Python untuk eksekusi perintah sistem.

Asisten ini sangat cocok sebagai **portfolio AI Engineer / Software Engineer**, menunjukkan integrasi AI LLM dengan eksekusi perintah OS, speech recognition, dan command routing.

---

## ✨ Fitur Utama

### 🎤 **Voice Commands (Bahasa Indonesia)**

Contoh perintah:

- “Buka Chrome”
- “Buka Chrome lalu cari tutorial Next.js”
- “Buka Chrome dan buka YouTube”
- “Buka VSCode”
- “Buka Terminal”
- “Buka Spotify”
- “Buka WhatsApp desktop”
- “Buka Finder”

### 🧠 **LLM Offline dengan Ollama**

- Menggunakan model **DeepSeek-R1:8B**
- Tidak perlu API Key
- Tidak perlu internet
- Privasi terjaga 100%

### 💻 **Control macOS Apps**

Asisten dapat mengeksekusi perintah tertentu:

- `open -a "Google Chrome"`
- `open -a "Visual Studio Code"`
- `open -a "Finder"`
- dll

Termasuk menambahkan search query ke Chrome otomatis.

### 🗣️ Speech Recognition

- Menggunakan Python speech recognition
- Mendengarkan suara secara real time
- Diteruskan ke model LLM untuk interpretasi perintah

---

## 🛠️ **Tech Stack**

- **Python 3**
- **Ollama**
- **DeepSeek-R1:8B (Local LLM)**
- **SpeechRecognition**
- **PyAudio**
- **macOS command automation**

---

## 📦 Instalasi

### **1. Install Ollama**

Download dari website resmi:

```
https://ollama.com
```

### **2. Install Model DeepSeek**

```bash
ollama pull deepseek-r1:8b
```

### **3. Clone Repository**

```bash
git clone https://github.com/username/ai-mac-voice-assistant
cd ai-mac-voice-assistant
```

### **4. Buat Virtual Environment**

```bash
python3 -m venv venv
source venv/bin/activate
```

### **5. Install Dependencies**

```bash
pip install -r requirements.txt
```

---

## ▶️ **Menjalankan Aplikasi**

Cukup jalankan:

```bash
python main.py
```

Asisten akan mulai mendengarkan suara Anda.

---

## 🎯 Cara Menggunakan

Setelah aplikasi berjalan, cukup ucapkan perintah:

**Contoh:**

- “Buka Chrome”
- “Buka Chrome lalu cari aplikasi AI Assistant”
- “Buka Chrome dan buka YouTube”
- “Buka VSCode”
- “Buka Finder”
- “Buka Terminal”

Asisten akan melakukan interpretasi perintah → LLM → menjalankan perintah macOS.
