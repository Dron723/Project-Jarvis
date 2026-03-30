# 🤖 Jarvis Desktop Assistant

A modular, voice-controlled desktop assistant built in Python.
Inspired by Jarvis, this app runs in the background and lets you control your system using **voice commands, claps, and (soon) gestures**.

---

## ✨ Features

- 🎤 **Voice Commands**
  - Say things like:
    - `daddy's home` → cinematic startup sequence
    - `open youtube` / `otvori youtube`

- 👏 **Clap Detection**
  - Double clap triggers startup feature

- 🎬 **Cinematic Startup**
  - Speaks welcome message
  - Plays music with fade-in effect

- 🌐 **App Control**
  - Opens YouTube in browser

- 🖥 **System Tray App**
  - Runs in background
  - Tray icon with exit option

- 🧠 **Modular Architecture**
  - Easily extend with new features

---

## 🧱 Project Structure

```
jarvis-demo/
│
├── main.py
├── controller.py
├── tray_app.py
├── config.py
├── app.py
│
├── audio/
├── features/
├── services/
│
├── assets/
├── inputs/
└── vosk-model-small-en-us-0.15/
```

---

## 🚀 Getting Started

### 1. Clone the repo

```
git clone https://github.com/Dron723/jarvis-demo.git
cd jarvis-demo
```

---

### 2. Create virtual environment

```
py -3.11 -m venv .venv311
.venv311\Scripts\activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

If you don’t have a requirements file yet:

```
pip install vosk sounddevice numpy pyttsx3 pygame pystray pillow pyautogui
```

---

### 4. Download Vosk model

Download from:
👉 https://alphacephei.com/vosk/models

Use:

```
vosk-model-small-en-us-0.15
```

Extract it into:

```
jarvis-demo/vosk-model-small-en-us-0.15/
```

---

### 5. Run the app

```
python main.py
```

---

## 🖥 Build as Executable

To create a standalone `.exe`:

```
pyinstaller --noconsole --onefile \
--icon assets/tray_icon.ico \
--add-data "assets;assets" \
--add-data "inputs;inputs" \
--add-data "vosk-model-small-en-us-0.15;vosk-model-small-en-us-0.15" \
--add-binary ".venv311\Lib\site-packages\vosk\*.dll;vosk" \
main.py
```

Then run:

```
dist/main.exe
```

---

## ⚙️ Configuration

Edit `config.py` to adjust:

- Clap sensitivity
- Voice trigger phrases
- Music file
- Cooldowns

---

## 🧠 Future Plans

- ✋ Hand gesture control (MediaPipe)
- 🧠 Command parsing system
- 🎮 App launcher (Chrome, VS Code, etc.)
- 🎤 Wake word ("Jarvis")
- ⚙️ Settings UI in tray

---

## ⚠️ Notes

- Vosk model is **not included** (too large)
- Microphone permissions must be enabled
- Works best on **Windows**

---

## 👨‍💻 Author

Built by Bruno Landeka Novotny 🚀
Junior Software Developer exploring AI + desktop automation

---

## ⭐ If you like this project

Give it a star ⭐ and feel free to contribute!
