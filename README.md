# 🛡️ PanicShield

**The Stealth "Boss Button" for Linux. One word, zero tracks.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Platform: Linux](https://img.shields.io/badge/platform-Linux-lightgrey.svg)](https://www.linux.org/)

**PanicShield** is a voice-activated utility that helps you maintain your professional appearance instantly. Using offline AI speech recognition, it listens for a trigger word and immediately hides all non-work related windows, replacing them with a custom "work-mode" environment.

---

## ✨ Features

- 🎙️ **Voice Activated**: No need to touch your keyboard or mouse. Just say the keyword.
- 🔒 **100% Offline**: Powered by the Vosk engine. Your audio never leaves your machine.
- ⚡ **Ultra-Fast**: Sub-millisecond response time on X11 environments.
- 🎭 **Fake Work Mode**: Automatically opens terminal tools (htop) or work-related URLs (GitHub/Documentation).
- 🤫 **Stealthy**: Runs in the background with minimal footprint.

## 🚀 Quick Start

### 1. Install Dependencies

You'll need `wmctrl` for window management and some audio headers:

```bash
sudo apt update
sudo apt install wmctrl htop libasound2-dev portaudio19-dev python3-pip unzip
pip3 install vosk pyaudio
```

### 2. Setup the Voice Model

Download a lightweight model (e.g., English or Russian) and extract it to the project folder:

```bash
# English small model (~40MB)
wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
unzip vosk-model-small-en-us-0.15.zip
mv vosk-model-small-en-us-0.15 model
```

### 3. Run PanicShield

```bash
python3 panic_button.py
```

Say **"Panic"** to trigger the sequence!

## ⚙️ Configuration

Edit `panic_button.py` to customize your experience:

- `KEYWORD`: Change your magic word (e.g., "Oops", "System", "Ataas").
- `FAKE_WORK_URL`: Set the URL that opens when panic is triggered.
- `ENABLE_BROWSER / ENABLE_TERMINAL`: Toggle specific actions.

---

## 🛠️ Requirements

- OS: Linux (Tested on Ubuntu 22.04)
- Display Server: X11 (Wayland support coming soon)
- Python: 3.10+

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

*Disclaimer: Use responsibly. We are not responsible for any awkward conversations with your boss.* 😉
