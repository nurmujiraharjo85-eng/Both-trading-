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
                signal_text = custom_text or (
            "<b>⚡ SCALPER SIGNAL (M1)</b>\n"
            "Pair: <b>XAUUSD</b> | Arah: <b>🟢 BUY</b>\n"
            "────────────────────\n"
            "• EMA 9: <code>2651.40</code>\n"
            "• EMA 21: <code>2648.90</code>\n"
            "• Zona: <b>Demand M1</b>\n"
            "────────────────────\n"
            "• Entry: <code>2650.00</code>\n"
            "• Stop Loss (SL): <code>2647.00</code>\n"
            "• Take Profit 1 (TP1): <code>2653.50</code>"
    )
    

    send_telegram_message(signal_text)
    print("Pesan berhasil dikirim ke Telegram.")
    
