import time
import requests
from config import CHAT_ID, BOT_TOKEN, URL

TELEGRAM_API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

def send_message(text: str):
    """Отправка сообщения в Telegram"""
    try:
        requests.post(
            TELEGRAM_API_URL,
            data={"chat_id": CHAT_ID, "text": text},
            timeout=5
        )
    except Exception as e:
        print(f"Ошибка отправки в Telegram: {e}")

def check_site(url: str) -> bool:
    """Проверка доступности сайта"""
    try:
        resp = requests.get(url, timeout=5, verify=False)
        return resp.status_code == 200
    except requests.RequestException:
        return False

def main():
    last_status = None  # None = неизвестно, True = доступен, False = недоступен

    while True:
        status = check_site(URL)
        if status != last_status:
            if status:
                send_message(f"✅ {URL} доступен")
            else:
                send_message(f"❌ {URL} недоступен")
            last_status = status
        time.sleep(5)

if __name__ == "__main__":
    main()
