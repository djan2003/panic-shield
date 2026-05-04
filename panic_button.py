import os
import sys
import json
import subprocess
import queue
import pyaudio
from vosk import Model, KaldiRecognizer

# === CONFIGURATION ===
KEYWORD = "panic"  # Changed from 'oops' for better recognition
MODEL_PATH = "model" # Path to the vosk model directory
CMD_MINIMIZE = ["wmctrl", "-k", "on"] # Command to hide windows
CMD_RESTORE = ["wmctrl", "-k", "off"] # Command to restore windows
CMD_PANIC_TERM = ["gnome-terminal", "--", "htop"] # Terminal command
FAKE_WORK_URL = "https://github.com/torvalds/linux" # URL to open for "fake work"
# You can enable/disable actions here
ENABLE_BROWSER = True
ENABLE_TERMINAL = True

# Audio settings
SAMPLE_RATE = 16000
CHUNK_SIZE = 8000

def trigger_panic():
    print(f"\n[!] KEYWORD '{KEYWORD}' DETECTED!")
    print("[*] Hiding windows...")
    try:
        subprocess.run(CMD_MINIMIZE, check=True)
    except Exception as e:
        print(f"Error hiding windows: {e}")
        # Fallback to xdotool if wmctrl fails
        subprocess.run(["xdotool", "key", "super+d"])

    if ENABLE_TERMINAL:
        print("[*] Launching htop...")
        try:
            subprocess.Popen(CMD_PANIC_TERM)
        except Exception as e:
            print(f"Error launching terminal: {e}")

    if ENABLE_BROWSER:
        print(f"[*] Opening fake work: {FAKE_WORK_URL}")
        try:
            # Use xdg-open to open the default browser
            subprocess.Popen(["xdg-open", FAKE_WORK_URL])
        except Exception as e:
            print(f"Error launching browser: {e}")

def main():
    if not os.path.exists(MODEL_PATH):
        print(f"Error: Model not found at '{MODEL_PATH}'.")
        print("Please download a model from https://alphacephei.com/vosk/models")
        print("And extract it to the 'model' directory.")
        sys.exit(1)

    model = Model(MODEL_PATH)
    # Ограничиваем словарь только нашим ключевым словом и специальным токеном [unk] для шума
    # Это КРИТИЧЕСКИ повышает точность распознавания именно этого слова.
    rec = KaldiRecognizer(model, SAMPLE_RATE, f'["{KEYWORD}", "[unk]"]')

    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16,
                    channels=1,
                    rate=SAMPLE_RATE,
                    input=True,
                    frames_per_buffer=CHUNK_SIZE)
    stream.start_stream()

    print(f"[*] Listening for keyword: '{KEYWORD}'...")
    print("Press Ctrl+C to stop.")

    try:
        while True:
            data = stream.read(CHUNK_SIZE, exception_on_overflow=False)
            if len(data) == 0:
                break
            
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get("text", "").strip()
                if text:
                    print(f"Detected: {text}")
                
                # "Железный" фильтр: реагируем ТОЛЬКО если распознано именно наше слово
                if text == KEYWORD:
                    trigger_panic()
            else:
                # Проверяем также частичные результаты для мгновенной реакции, 
                # но только на очень точное совпадение
                partial = json.loads(rec.PartialResult())
                p_text = partial.get("partial", "").strip()
                if p_text == KEYWORD:
                    trigger_panic()
                    rec.Reset()

    except KeyboardInterrupt:
        print("\n[*] Stopping...")
    finally:
        stream.stop_stream()
        stream.close()
        p.terminate()

if __name__ == "__main__":
    main()
