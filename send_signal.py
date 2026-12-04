import os
import sys
import requests


def send_telegram_message(message: str) -> None:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()

    if not token or not chat_id:
        raise ValueError("TELEGRAM_BOT_TOKEN atau TELEGRAM_CHAT_ID belum diatur.")

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML",
    }

    response = requests.post(url, json=payload, timeout=15)
    response.raise_for_status()
    data = response.json()

    if not data.get("ok"):
        raise RuntimeError(f"Telegram API mengembalikan error: {data}")


if __name__ == "__main__":
    custom_text = " ".join(sys.argv[1:]).strip()
    signal_text = custom_text or (
        "<b>🔔 Muji Scalper Alert</b>\n"
        "Status: Uji coba koneksi GitHub → Telegram berhasil."
    )
    send_telegram_message(signal_text)
    print("Pesan berhasil dikirim ke Telegram.")
