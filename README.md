# 🤖 Jarvis - Python Voice Assistant

A simple voice-activated assistant built with Python that listens for a wake word and executes voice commands.

---

## 📋 Features

- 🎙️ Wake word detection — say **"Jarvis"** to activate
- 🌐 Open websites by voice (Google, YouTube, LinkedIn)
- 🔊 Text-to-speech responses using `pyttsx3`
- 🚪 Exit by saying **"exit"**

---

## 🛠️ Requirements

- Python 3.7+
- Microphone
- Internet connection (for Google Speech Recognition)

### Install dependencies

```bash
pip install speechrecognition pyttsx3 pyaudio
```

> **Note:** If `pyaudio` fails to install on Windows, download the wheel from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install manually.

---

## 🚀 Usage

```bash
python main.py
```

1. The assistant will greet you on startup
2. Say **"Jarvis"** to wake it up
3. After it responds **"ya"**, give a command
4. Say **"exit"** to quit

---

## 🗣️ Supported Commands

| Voice Command     | Action               |
|-------------------|----------------------|
| `open google`     | Opens google.com     |
| `open youtube`    | Opens youtube.com    |
| `open linkedin`   | Opens linkedin.com   |
| `exit`            | Closes the assistant |

---

## 📁 Project Structure

```
project/
└── main.py
```

---

## ⚙️ How It Works

1. Microphone listens continuously in a loop
2. Audio is sent to **Google Speech Recognition API** to convert speech to text
3. If the wake word **"Jarvis"** is detected, it listens for a follow-up command
4. The command is matched and the corresponding action is executed
5. `pyttsx3` speaks a response back to the user

---

## 🐛 Known Issues

- Requires an active internet connection for speech recognition
- Background noise may affect wake word detection
- `pyttsx3` engine is reinitialized on each call to avoid a known loop bug on Windows

---

## 🔮 Future Improvements

- [ ] Add more commands (play music, get weather, set reminders)
- [ ] Add date and time responses
- [ ] Google Search by voice
- [ ] Offline speech recognition support

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).