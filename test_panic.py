import subprocess
import time

def trigger_panic():
    print("\n[!] ТРИГГЕР СРАБОТАЛ!")
    
    # 1. Сворачиваем все окна
    print("[*] Сворачиваю окна...")
    try:
        # wmctrl -k on включает режим "показать рабочий стол"
        subprocess.run(["wmctrl", "-k", "on"], check=True)
    except Exception as e:
        print(f"Ошибка при сворачивании: {e}")
        print("Убедитесь, что wmctrl установлен: sudo apt install wmctrl")
        return

    # 2. Ждем долю секунды и открываем htop
    time.sleep(0.3)
    print("[*] Запускаю htop в новом терминале...")
    try:
        subprocess.Popen(["gnome-terminal", "--", "htop"])
    except Exception as e:
        print(f"Ошибка при запуске терминала: {e}")

if __name__ == "__main__":
    print("=== ТЕСТ ПАНИК-КНОПКИ ===")
    print("Инструкция:")
    print("1. Откройте несколько любых окон (браузер, папки).")
    print("2. Нажмите ENTER в этой консоли.")
    print("3. Проверьте, что окна свернулись и открылся htop.")
    
    input("\nНажмите ENTER для проверки...")
    trigger_panic()
    
    print("\nТест завершен. Чтобы вернуть окна назад, введите в терминале: wmctrl -k off")
